#!/usr/bin/env python3
"""Weekly link-rot check.

- A link is "dead" only if it returns 404 or 410, or its domain no longer exists.
  Blocks (403, 429, 999), server errors and timeouts are listed, never changed.
- A link dead on two checks at least six days apart is replaced with the latest
  working copy in the Internet Archive's Wayback Machine, if there is one.
- DOI and Handle links are never replaced (they are permanent identifiers).
- Live pages with no archived copy are sent to the Wayback Machine to be saved,
  a few each week, so a copy exists if they disappear later.
"""
import json
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "_data" / "link_check_state.json"
REPORT = ROOT / "link-report.md"  # not committed; used for the run summary
SKIP_DIRS = {".git", ".github", "docs", "scripts", "vendor", "_site", "assets", "redirects"}
# Rebuilt by other jobs, so edits here would be overwritten.
GENERATED = {"publications.json", "medium.json", "youtube.json",
             "past_news_state.json", "link_check_state.json"}
SKIP_HOSTS = ("expmicromech.com", "ometra.io", "web.archive.org", "fonts.googleapis.com",
              "fonts.gstatic.com", "schema.org", "localhost", "public.api.bsky.app")
PERMANENT = ("doi.org", "dx.doi.org", "hdl.handle.net")
URL = re.compile(r"""https?://(?:[^\s"'<>()\[\]{}|\\`]|\([^\s"'<>()]*\))+""")
AGENT = "Mozilla/5.0 (compatible; ExpMicroMech-linkcheck/1.0; +https://www.expmicromech.com/)"
SAVE_LIMIT = 15


def files():
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if (path.is_file() and path.suffix in {".md", ".html", ".yml", ".yaml", ".json"}
                and not SKIP_DIRS & set(rel.parts) and path.name not in GENERATED
                and path not in (REPORT,) and rel.name not in {"README.md", "_config.yml"}):
            yield path


def urls_in(text):
    for match in URL.finditer(text):
        yield match.group(0).rstrip(".,;:!*")


def host(url):
    return (urllib.parse.urlsplit(url).hostname or "").lower()


def fetch(url, timeout=25):
    safe = urllib.parse.quote(url, safe=":/?&=#%+,;@!$'()*-._~")
    req = urllib.request.Request(safe, headers={"User-Agent": AGENT, "Accept": "text/html,*/*"})
    return urllib.request.urlopen(req, timeout=timeout)


def check(url):
    target = html_unescape(url)
    for attempt in (1, 2):
        try:
            with fetch(target) as response:
                return "ok", response.status
        except urllib.error.HTTPError as err:
            if err.code in (404, 410):
                return "dead", err.code
            result = "unverified", err.code
        except urllib.error.URLError as err:
            gone = isinstance(err.reason, socket.gaierror) and err.reason.errno in (
                socket.EAI_NONAME, getattr(socket, "EAI_NODATA", socket.EAI_NONAME))
            result = ("dead", "no such domain") if gone else ("unverified", "no response")
        except Exception as err:  # noqa: BLE001 - report it, never stop the run
            result = "unverified", type(err).__name__
        time.sleep(3 * attempt)
    return result


def html_unescape(url):
    return url.replace("&amp;", "&")


def snapshot(url):
    """Return (lookup_worked, archived_url_or_None) for the newest good copy."""
    api = "https://archive.org/wayback/available?" + urllib.parse.urlencode({"url": html_unescape(url)})
    for attempt in (1, 2, 3):
        try:
            with fetch(api) as response:
                closest = json.load(response).get("archived_snapshots", {}).get("closest")
            if closest and closest.get("available") and closest.get("status") == "200":
                return True, closest["url"].replace("http://web.archive.org", "https://web.archive.org")
            return True, None
        except Exception:  # noqa: BLE001
            time.sleep(10 * attempt)
    return False, None


def replace_url(old, new, paths):
    # Match the whole address only, not the start of a longer one.
    pattern = re.compile(re.escape(old) + r"""(?![^\s"'<>()\[\]{}|\\`.,;:!*])(?![.,;:!][^\s"'<>)\]])""")
    changed = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        updated, n = pattern.subn(lambda _: new, text)
        if n:
            path.write_text(updated, encoding="utf-8")
            changed.append(str(path.relative_to(ROOT)))
    return changed


def main():
    dry = "--dry-run" in sys.argv
    found = {}
    for path in files():
        for url in urls_in(path.read_text(encoding="utf-8", errors="ignore")):
            h = host(url)
            if "." in h and not any(h == s or h.endswith("." + s) for s in SKIP_HOSTS):
                found.setdefault(url, set()).add(path)

    with ThreadPoolExecutor(8) as pool:
        results = dict(zip(found, pool.map(check, found)))

    state = json.loads(STATE.read_text()) if STATE.exists() else {"dead": {}, "saved": {}}
    today = date.today()
    replaced, waiting, manual, unverified = [], [], [], []
    dead_now = {}
    for url, (status, code) in sorted(results.items()):
        where = ", ".join(sorted(str(p.relative_to(ROOT)) for p in found[url]))
        if status == "unverified":
            unverified.append(f"- {url} ({code}) in {where}")
            if url in state["dead"]:
                dead_now[url] = state["dead"][url]
            continue
        if status != "dead":
            continue
        first = state["dead"].get(url, today.isoformat())
        dead_now[url] = first
        if (today - date.fromisoformat(first)).days < 6:
            waiting.append(f"- {url} ({code}) in {where}")
        elif host(url) in PERMANENT:
            manual.append(f"- {url} ({code}, DOI or Handle: check the identifier) in {where}")
        else:
            worked, archived = snapshot(url)
            if archived:
                changed = [] if dry else replace_url(url, archived, found[url])
                replaced.append(f"- {url} -> {archived} in {', '.join(changed) or where}")
                if changed:
                    del dead_now[url]
            else:
                why = "no archived copy" if worked else "archive lookup failed, will retry"
                manual.append(f"- {url} ({code}, {why}) in {where}")
    state["dead"] = dead_now

    # Ask the Wayback Machine to keep copies of live pages that have none.
    saved = []
    if not dry:
        candidates = [u for u, (s, _) in sorted(results.items())
                      if s == "ok" and u not in state["saved"] and host(u) not in PERMANENT]
        for url in candidates[:SAVE_LIMIT]:
            worked, archived = snapshot(url)
            if not worked:
                continue
            if not archived:
                try:
                    fetch("https://web.archive.org/save/" + html_unescape(url), timeout=60).close()
                    saved.append(url)
                except Exception:  # noqa: BLE001 - try again another week
                    continue
                time.sleep(5)
            state["saved"][url] = today.isoformat()

    lines = [f"# Link check, {today.isoformat()}", "",
             f"Checked {len(results)} links. Replaced {len(replaced)}, waiting for a second check "
             f"{len(waiting)}, need a person {len(manual)}, could not be verified {len(unverified)}. "
             f"Asked the archive to save {len(saved)} pages."]
    for title, items in (("Replaced with archived copies", replaced), ("Need a person", manual),
                         ("Dead on first check (will be rechecked next week)", waiting),
                         ("Could not be verified (site blocks checkers or was unavailable)", unverified)):
        if items:
            lines += ["", f"## {title}", ""] + items
    report = "\n".join(lines) + "\n"
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(report, encoding="utf-8")
    if not dry:
        STATE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        if replaced or manual:
            REPORT.write_text(report[:60000], encoding="utf-8")


if __name__ == "__main__":
    main()
