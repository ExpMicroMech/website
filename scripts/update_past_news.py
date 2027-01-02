#!/usr/bin/env python3
"""Add new posts from the group's Bluesky account to Past news in news-all.md.

Only original posts (no replies or reposts) newer than the date in
_data/past_news_state.json are added, as a dated, text-only line with a
"Read more" link. Lines can be edited by hand afterwards; they are not rewritten.
"""
import html
import json
import re
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ACTOR = "expmicromech.com"
API = "https://public.api.bsky.app/xrpc/"
ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "news-all.md"
STATE = ROOT / "_data" / "past_news_state.json"


def get(method, **params):
    url = API + method + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def new_posts(since):
    posts, cursor = [], ""
    while True:
        data = get("app.bsky.feed.getAuthorFeed", actor=ACTOR, limit=100,
                   filter="posts_no_replies", cursor=cursor)
        older = False
        for item in data["feed"]:
            post = item["post"]
            if item.get("reason") or post["author"]["handle"] != ACTOR:
                continue  # reposts and pins
            if post["record"]["createdAt"] > since:
                posts.append(post)
            else:
                older = True
        cursor = data.get("cursor")
        if older or not cursor:
            return sorted(posts, key=lambda p: p["record"]["createdAt"])


def name(match):
    try:
        profile = get("app.bsky.actor.getProfile", actor=match.group(1))
        return profile.get("displayName") or match.group(1)
    except OSError:
        return match.group(1)


def link_of(post):
    for facet in post["record"].get("facets", []):
        for feature in facet["features"]:
            if feature["$type"].endswith("#link") and feature["uri"].startswith("http"):
                # Encode anything Markdown, HTML or Liquid could act on.
                return urllib.parse.quote(feature["uri"], safe=":/?#@!$&=+,;%~-._")
    return f"https://bsky.app/profile/{ACTOR}/post/{post['uri'].rsplit('/', 1)[1]}"


def clean(record):
    raw = record["text"].encode("utf-8")
    spans = sorted((f["index"]["byteStart"], f["index"]["byteEnd"])
                   for f in record.get("facets", [])
                   if any(x["$type"].endswith("#link") for x in f["features"]))
    for start, end in reversed(spans):
        raw = raw[:start] + raw[end:]
    text = raw.decode("utf-8", "ignore")
    text = re.sub(r"(?:https?://|www\.)\S+", "", text)
    text = re.sub(r"@([\w-]+(?:\.[\w-]+)+)", name, text)
    text = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]", "", text)  # emoji
    text = re.sub(r"#(?=\w)", "", text)
    text = re.sub(r"(?<=\s):(?=\s|$)", "", text)  # colons left after removed emoji
    text = " ".join(text.split()).rstrip(" :-–—,")
    text = re.sub(r"\s+(?:and|at|here)$", "", text).rstrip(" :-–—,")  # left before a link
    if not text:
        text = "New post on Bluesky"
    if text[-1] not in ".!?…":
        text += "."
    # Stop post text being read as Markdown, HTML or Liquid.
    text = html.escape(text, quote=False)
    return re.sub(r"([\\`*_\[\]{}|])", lambda m: f"&#{ord(m.group(1))};", text)


def insert(page, year, line):
    heading = f"### {year}\n{{: #y{year}}}\n\n"
    if heading not in page:
        first = re.search(r"^### \d{4}$", page, re.M).start()
        page = page[:first] + heading + "\n" + page[first:]
        page = page.replace("Jump to ", f"Jump to [{year}](#y{year}), ", 1)
    return page.replace(heading, heading + line + "\n", 1)


def main():
    state = json.loads(STATE.read_text(encoding="utf-8"))
    posts = new_posts(state["last"])
    if not posts:
        print("No new posts")
        return
    page = PAGE.read_text(encoding="utf-8")
    for post in posts:  # oldest first, so the newest ends up on top
        created = post["record"]["createdAt"]
        day = datetime.fromisoformat(created.replace("Z", "+00:00")).astimezone(ZoneInfo("America/Vancouver"))
        line = f"- **{day.day} {day:%B %Y}:** {clean(post['record'])} [Read more]({link_of(post)})"
        page = insert(page, day.year, line)
        state["last"] = created
    PAGE.write_text(page, encoding="utf-8")
    STATE.write_text(json.dumps(state) + "\n", encoding="utf-8")
    print(f"Added {len(posts)} posts")


if __name__ == "__main__":
    main()
