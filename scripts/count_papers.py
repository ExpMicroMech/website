#!/usr/bin/env python3
"""Count the numbered journal papers in publications.md into _data/publications.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
END = "\n## Conference Publications"  # numbered lists after this are not journal papers


def main():
    text = (ROOT / "publications.md").read_text(encoding="utf-8")
    if END not in text:
        raise SystemExit("'Conference Publications' heading not found; count left unchanged.")
    # Count entries, not the highest number, so repeated numbers do not matter.
    count = len(re.findall(r"^\d+\\?\.\s", text.split(END)[0], re.M))
    if not count:
        raise SystemExit("No numbered papers found; count left unchanged.")
    out = ROOT / "_data" / "publications.json"
    out.write_text(json.dumps({"journal_papers": count}) + "\n", encoding="utf-8")
    print(f"{count} journal papers")


if __name__ == "__main__":
    main()
