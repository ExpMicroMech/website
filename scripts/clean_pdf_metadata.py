#!/usr/bin/env python3
"""Find and remove email addresses in PDF metadata.

  python3 scripts/clean_pdf_metadata.py          clean every PDF in the repository
  python3 scripts/clean_pdf_metadata.py --check  report only; exit 1 if any are found

Needs pikepdf (pip install pikepdf). Checks the document information fields and
all XMP metadata, including that of embedded images. A cleaned file is written
out afresh, so the old values cannot be recovered from it.
"""
import os
import re
import subprocess
import sys

import pikepdf

EMAIL = re.compile(r"[\w.+-]+(?:@|&#64;|&#x40;)[\w-]+(?:\.[\w-]+)+", re.I)


def texts(data):
    """XMP may be UTF-8 or UTF-16."""
    yield data.decode("utf-8", "ignore")
    if b"\x00" in data:
        yield data.replace(b"\x00", b"").decode("utf-8", "ignore")


def clean(path, check):
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        found = []
        for key in list(pdf.docinfo.keys()):
            if EMAIL.search(str(pdf.docinfo[key])):
                found.append(str(key))
                del pdf.docinfo[key]
        for obj in pdf.objects:
            if not isinstance(obj, (pikepdf.Dictionary, pikepdf.Stream)):
                continue
            meta = obj.get("/Metadata")
            if meta is None or not isinstance(meta, pikepdf.Stream):
                continue
            if any(EMAIL.search(t) for t in texts(meta.read_bytes())):
                found.append("XMP")
                del obj["/Metadata"]
        if found and not check:
            pdf.remove_unreferenced_resources()
            pdf.save(path)
    return found


def main():
    check = "--check" in sys.argv
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    names = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.pdf", "*.PDF"],
        cwd=root, capture_output=True, text=True, check=True).stdout.split("\0")
    hits = 0
    for name in filter(None, names):
        found = clean(os.path.join(root, name), check)
        if found:
            hits += 1
            print(f"{'found' if check else 'cleaned'}: {name} ({', '.join(sorted(set(found)))})")
    print(f"{hits} PDF file(s) with email addresses in metadata")
    return 1 if check and hits else 0


if __name__ == "__main__":
    sys.exit(main())
