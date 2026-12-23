#!/usr/bin/env python3
"""Save the journal paper count and the three latest papers from publications.md.

Writes _data/publications.json, which the home page reads.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
END = "\n## Conference Publications"  # numbered lists after this are not journal papers
ENTRY = re.compile(r"^(\d+)\\?\.\s+(.*)$", re.M)
TITLE = re.compile(r'["“](.+?)["”]')
URL = re.compile(r"https?://[^\s<>()\[\]]+")


def venue(rest):
    """Journal name from the text that follows the title."""
    rest = re.sub(r"\[[^\]]*\]\([^)]*\)|<[^>]*>|https?://\S+|#\w+", " ", rest)
    rest = re.split(r"\(\d{4}\)", rest)[0]
    rest = re.sub(r"\b(accepted for publication in|and preprint|in press)\b", " ", rest, flags=re.I)
    rest = " ".join(rest.split()).strip(" .,;:")
    rest = re.sub(r"^(and|in)\s+|\s+(and|or)$", "", rest).strip(" .,;:")
    return rest if len(rest) <= 90 else ""


def paper(number, line):
    title = TITLE.search(line)
    urls = [u.rstrip(".,;") for u in URL.findall(line)]
    if not title or not urls:
        raise SystemExit(f'Paper {number} needs a title in "quotes" and a link; data left unchanged.')
    return {
        "number": number,
        "title": title.group(1).strip().rstrip("."),
        "url": next((u for u in urls if "doi.org" in u), urls[0]),
        "venue": venue(line[title.end():]),
    }


def main():
    text = (ROOT / "publications.md").read_text(encoding="utf-8")
    if END not in text:
        raise SystemExit("'Conference Publications' heading not found; data left unchanged.")
    entries = [(int(n), line) for n, line in ENTRY.findall(text.split(END)[0])]
    if len(entries) < 3:
        raise SystemExit("Fewer than three numbered papers found; data left unchanged.")
    newest = sorted(entries, key=lambda e: e[0], reverse=True)[:3]
    data = {
        # Count entries, not the highest number, so repeated numbers do not matter.
        "journal_papers": len(entries),
        "latest": [paper(n, line) for n, line in newest],
    }
    out = ROOT / "_data" / "publications.json"
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(entries)} journal papers; latest: {[p['number'] for p in data['latest']]}")


if __name__ == "__main__":
    main()
