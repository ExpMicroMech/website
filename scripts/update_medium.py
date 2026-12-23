#!/usr/bin/env python3
"""Copy the latest posts from the Medium RSS feed into _data/medium.json."""
import html
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED = "https://bmatb.medium.com/feed"
OUT = Path(__file__).resolve().parent.parent / "_data" / "medium.json"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}encoded"


def summary(body, limit=240):
    """First reasonably long paragraph, as plain text."""
    for para in re.findall(r"<p>(.*?)</p>", body, re.S):
        text = " ".join(html.unescape(re.sub(r"<[^>]+>", "", para)).split())
        if len(text) > 60:
            if len(text) <= limit:
                return text
            return text[:limit].rsplit(" ", 1)[0].rstrip(",;:—- ") + "…"
    return ""


def main():
    request = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        root = ET.fromstring(response.read())

    posts = []
    for item in root.findall("channel/item"):
        url = item.findtext("link", "").split("?")[0]
        if not url.startswith("https://"):
            continue
        posts.append({
            "title": item.findtext("title", "").strip(),
            "url": url,
            "date": parsedate_to_datetime(item.findtext("pubDate")).date().isoformat(),
            "summary": summary(item.findtext(CONTENT, "")),
        })

    # Fail loudly rather than replacing good data with an empty list.
    if not posts:
        raise SystemExit("No posts found in the feed; keeping the existing data.")

    OUT.write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved {len(posts)} posts")


if __name__ == "__main__":
    main()
