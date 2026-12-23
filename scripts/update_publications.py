#!/usr/bin/env python3
"""Save the journal paper count and the three latest papers from _data/pubs.yml.

Writes _data/publications.json, which the home page reads.
"""
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main():
    sections = yaml.safe_load((ROOT / "_data" / "pubs.yml").read_text(encoding="utf-8"))
    papers = [p for s in sections if s.get("numbering") == "journal" for p in s["items"]]
    if len(papers) < 3:
        raise SystemExit("Fewer than three journal papers found; data left unchanged.")
    total = len(papers)
    latest = []
    for i, p in enumerate(papers[:3]):
        url = "https://doi.org/" + p["doi"] if p.get("doi") else p.get("preprint", "")
        latest.append({"number": total - i, "title": p["title"], "url": url, "venue": p.get("journal", "")})
    data = {"journal_papers": total, "latest": latest}
    out = ROOT / "_data" / "publications.json"
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{total} journal papers")


if __name__ == "__main__":
    main()
