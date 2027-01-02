#!/usr/bin/env python3
"""Weekly site and status report.

Checks the live site, the automated jobs and the publication list, writes
docs/status/latest.md, opens a GitHub issue that notifies the site owner, and
emails the report if the SMTP secrets are set (see docs/MAINTENANCE.md).

Run locally with --dry-run to print the report without changing anything.
"""
import json
import os
import re
import smtplib
import socket
import ssl
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from email.message import EmailMessage
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.expmicromech.com"
REPO = os.environ.get("GITHUB_REPOSITORY", "ExpMicroMech/website")
ORCID = "0000-0001-5343-9365"
OWNER = "benjaminbritton"  # GitHub account to notify
# Written in two parts so address harvesters are less likely to pick it up.
RECIPIENT = os.environ.get("REPORT_TO") or "@".join(("ben.britton", "ubc.ca"))
# Scheduled jobs and how many days may pass between successful runs.
JOBS = {"pages.yml": None, "medium-feed.yml": 2, "paper-count.yml": 8,
        "past-news.yml": 8, "link-check.yml": 8}
# DOIs that Crossref lists for this ORCID but that should not be on the site.
IGNORE_DOIS = {
    "10.1002/admi.202400515",  # not Ben's paper, although Crossref lists his ORCID
}
AGENT = "ExpMicroMech-report/1.0 (+" + SITE + "/)"


def get(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as res:
        return res.status, res.read().decode("utf-8", "replace")


def status(url):
    try:
        return get(url)[0]
    except urllib.error.HTTPError as err:
        return err.code
    except Exception:  # noqa: BLE001
        return 0


def api(path):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    return json.loads(get(f"https://api.github.com/repos/{REPO}/{path}", headers)[1])


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.description, self.no_alt, self.links = "", "", [], set()
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta" and a.get("name") == "description":
            self.description = a.get("content") or ""
        elif tag == "img" and "alt" not in a:
            self.no_alt.append(a.get("src", "?"))
        if tag in ("a", "img", "script", "link"):
            url = a.get("href") or a.get("src")
            if url:
                self.links.add(url)
            for part in (a.get("srcset") or "").split(","):
                if part.strip():
                    self.links.add(part.split()[0])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def check_site():
    """Return (summary line, list of problems) for the live site."""
    problems = []
    sitemap = get(SITE + "/sitemap.xml")[1]
    urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
    if not urls:
        return "Sitemap is empty.", ["The sitemap lists no pages."]
    internal = {}
    for url in urls:
        if not url.endswith(("/", ".html")):
            internal.setdefault(url, SITE + "/sitemap.xml")
            continue
        try:
            body = get(url)[1]
        except Exception as err:  # noqa: BLE001
            problems.append(f"Page did not load: {url} ({getattr(err, 'code', type(err).__name__)})")
            continue
        page = Page()
        page.feed(body)
        if not page.title.strip() or len(page.title.strip()) > 70:
            problems.append(f"Title missing or over 70 characters: {url}")
        if not page.description or len(page.description) > 200:
            problems.append(f"Description missing or over 200 characters: {url}")
        problems += [f"Image with no alt text on {url}: {src}" for src in page.no_alt]
        for link in page.links:
            full = urllib.parse.urljoin(url, link).split("#")[0]
            if urllib.parse.urlsplit(full).netloc == urllib.parse.urlsplit(SITE).netloc:
                internal.setdefault(full, url)

    for name in ("/robots.txt", "/llms.txt"):
        try:
            text = get(SITE + name)[1]
        except Exception:  # noqa: BLE001
            problems.append(f"{name} did not load.")
            continue
        if "{{" in text or "{%" in text:
            problems.append(f"{name} contains unprocessed template code.")
        if name == "/llms.txt":
            for link in re.findall(r"\((https://www\.expmicromech\.com[^)\s]*)\)", text):
                internal.setdefault(link, SITE + name)

    with ThreadPoolExecutor(8) as pool:
        codes = dict(zip(internal, pool.map(status, internal)))
    problems += [f"Broken internal link ({code}): {link}, found on {internal[link]}"
                 for link, code in sorted(codes.items()) if code != 200]
    return f"{len(urls)} pages and {len(internal)} internal links and files checked.", problems


def certificate_days():
    host = urllib.parse.urlsplit(SITE).netloc
    ctx = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=30) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as tls:
            end = ssl.cert_time_to_seconds(tls.getpeercert()["notAfter"])
    return int((end - datetime.now(timezone.utc).timestamp()) // 86400)


def check_jobs():
    lines, problems = [], []
    now = datetime.now(timezone.utc)
    for workflow, max_age in JOBS.items():
        runs = api(f"actions/workflows/{workflow}/runs?per_page=30&status=completed")["workflow_runs"]
        if not runs:
            lines.append(f"- {workflow}: no completed runs yet")
            continue
        last = runs[0]
        when = datetime.fromisoformat(last["created_at"].replace("Z", "+00:00"))
        lines.append(f"- {workflow}: last run {last['conclusion']} on {when.date()}")
        if last["conclusion"] not in ("success", "cancelled", "skipped"):
            problems.append(f"The latest {workflow} run failed: {last['html_url']}")
        good = [r for r in runs if r["conclusion"] == "success"]
        if max_age and good:
            age = (now - datetime.fromisoformat(good[0]["created_at"].replace("Z", "+00:00"))).days
            if age > max_age:
                problems.append(f"{workflow} has not succeeded for {age} days.")
    return lines, problems


def norm(text):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", text.lower()))


def new_publications():
    """Journal and conference papers under Ben's ORCID that are not on the site."""
    listed = (ROOT / "_data" / "pubs.yml").read_text(encoding="utf-8").lower()
    flat = norm(listed)
    since = date.today().year - 2
    url = ("https://api.crossref.org/works?rows=100&sort=published&order=desc"
           f"&filter=orcid:{ORCID},from-pub-date:{since}-01-01")
    found = []
    for item in json.loads(get(url)[1])["message"]["items"]:
        doi = item["DOI"].lower()
        title = (item.get("title") or [""])[0]
        if item.get("type") not in ("journal-article", "proceedings-article", "book-chapter"):
            continue
        if doi in listed or doi in IGNORE_DOIS or (norm(title)[:60] and norm(title)[:60] in flat):
            continue
        found.append(f"- {title} (https://doi.org/{doi})")
    return found


def reminders():
    """Text on the site that goes out of date."""
    out = []
    today = date.today()
    skip = {"docs", "vendor", "_site", "news-all.md", "README.md"}
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        if skip & set(rel.parts) or rel.parts[0].startswith("."):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for month, year in re.findall(r"[Aa]s of ([A-Z][a-z]+) (\d{4})", text):
            try:
                stamp = datetime.strptime(f"{month} {year}", "%B %Y").date()
            except ValueError:
                continue
            if (today - stamp).days > 330:
                out.append(f"- {rel}: figures dated “as of {month} {year}” are due for a check.")
        if today.day <= 7 and "being installed" in text:
            out.append(f"- {rel}: says equipment is “being installed”. Still true?")
    if today.month in (8, 9):
        out.append("- Opportunities page: confirm the NSERC postdoctoral deadline and amount before 17 October.")
    return out


def safe(label, func, problems):
    try:
        return func()
    except Exception as err:  # noqa: BLE001 - a failed check is itself reported
        problems.append(f"The {label} check could not run ({type(err).__name__}: {err}).")
        return None


def build_report():
    problems, today = [], datetime.now(ZoneInfo("America/Vancouver")).date()
    site = safe("live site", check_site, problems)
    if site:
        problems += site[1]
    jobs = safe("automated jobs", check_jobs, problems)
    if jobs:
        problems += jobs[1]
    days = safe("security certificate", certificate_days, problems)
    if days is not None and days < 21:
        problems.append(f"The security certificate expires in {days} days.")

    expiry = re.search(r"^Expires: (\d{4}-\d\d-\d\d)", (ROOT / ".well-known" / "security.txt").read_text(), re.M)
    if expiry and (datetime.fromisoformat(expiry[1]).date() - today).days < 45:
        problems.append(f".well-known/security.txt expires on {expiry[1]}; move the date forward.")

    since = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    commits = safe("changes", lambda: api(f"commits?since={since}&per_page=100"), problems) or []
    issues = safe("open issues", lambda: api("issues?state=open&per_page=50"), problems) or []
    issues = [i for i in issues if "pull_request" not in i and not i["title"].startswith("Weekly site report")]
    state = ROOT / "_data" / "link_check_state.json"
    dead = json.loads(state.read_text()).get("dead", {}) if state.exists() else {}
    # Only list addresses that are still on the site.
    sources = "".join(f.read_text(encoding="utf-8", errors="ignore")
                      for f in ROOT.rglob("*") if f.suffix in (".md", ".yml", ".html")
                      and not {"docs", "_site", "vendor"} & set(f.relative_to(ROOT).parts))
    dead = {u: d for u, d in dead.items() if u in sources}
    papers = safe("publication", new_publications, problems)

    def section(title, items, empty):
        return ["", f"## {title}", ""] + (items or [empty])

    head = f"{len(problems)} problem(s) need attention." if problems else "No problems found."
    lines = [f"# ExpMicroMech site report, {today:%d %B %Y}", "", f"**Status:** {head}",
             (site[0] if site else "") + (f" Certificate valid for {days} more days." if days is not None else "")]
    lines += section("Problems", [f"- {p}" for p in problems[:60]], "None.")
    lines += section("Changes in the past week",
                     [f"- {c['commit']['author']['date'][:10]}: {c['commit']['message'].splitlines()[0]}"
                      for c in commits[:40]], "No changes.")
    lines += section("Automated jobs", jobs[0] if jobs else [], "Not checked.")
    lines += section("Possible new publications to add", papers or [],
                     "Not checked." if papers is None else "None found.")
    lines += section("External links that look dead", [f"- {u} (since {d})" for u, d in dead.items()], "None.")
    lines += section("Open issues", [f"- [#{i['number']} {i['title']}]({i['html_url']})" for i in issues], "None.")
    lines += section("Content reminders", reminders(), "Nothing due.")
    return today, head, "\n".join(lines) + "\n"


def open_issue(today, head, body):
    def gh(*args):
        return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout
    old = json.loads(gh("issue", "list", "--state", "open", "--search", "Weekly site report in:title",
                        "--json", "number,title"))
    text = f"@{OWNER}\n\n{body}"[:60000]
    gh("issue", "create", "--title", f"Weekly site report, {today.isoformat()}: {head}",
       "--body", text, "--assignee", OWNER)
    for issue in old:
        if issue["title"].startswith("Weekly site report"):
            gh("issue", "close", str(issue["number"]), "--comment", "Replaced by this week’s report.")


def send_email(today, head, body):
    server, user, password = (os.environ.get(k) for k in ("SMTP_SERVER", "SMTP_USERNAME", "SMTP_PASSWORD"))
    if not (server and user and password):
        print("::warning::Email not sent: SMTP secrets are not set. See 'Weekly site report' in README.md.")
        return
    msg = EmailMessage()
    msg["Subject"] = f"ExpMicroMech weekly report, {today.isoformat()}: {head}"
    msg["From"] = os.environ.get("SMTP_FROM") or user
    msg["To"] = RECIPIENT
    msg.set_content(body)
    port = int(os.environ.get("SMTP_PORT") or 587)
    ctx = ssl.create_default_context()
    if port == 465:
        with smtplib.SMTP_SSL(server, port, context=ctx, timeout=60) as smtp:
            smtp.login(user, password)
            smtp.send_message(msg)
    else:
        with smtplib.SMTP(server, port, timeout=60) as smtp:
            smtp.starttls(context=ctx)
            smtp.login(user, password)
            smtp.send_message(msg)
    print("Email sent.")


def main():
    today, head, body = build_report()
    print(body)
    if "--dry-run" in sys.argv:
        return
    out = ROOT / "docs" / "status" / "latest.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body, encoding="utf-8")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(body, encoding="utf-8")
    failed = []
    for name, step in (("issue", open_issue), ("email", send_email)):
        try:
            step(today, head, body)
        except Exception as err:  # noqa: BLE001 - try the other route too
            failed.append(f"{name}: {type(err).__name__} {getattr(err, 'stderr', '') or err}")
    if failed:
        sys.exit("Report written, but delivery failed. " + "; ".join(failed))


if __name__ == "__main__":
    main()
