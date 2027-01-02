# Instructions for AI assistants

## Publication formatting

Publication lists follow the formatting of Dr Ben Britton's CV. This applies to the publications page, the data page, the latest papers on the home page and any new list.

- Italic: the venue name only (journal, conference proceedings, magazine, blog or preprint server).
- Upright: paper titles (in “curly quotes”), dataset titles, theses, reports, written evidence and book chapters. Zenodo and the university in a thesis entry are upright too.
- Bold: names of group trainees.

In `_data/pubs.yml`, the templates italicise `journal` automatically, except in the `data` and `theses` sections. Add `plain_venue: true` to a report, written evidence or book chapter. A hand-written reference in Markdown uses `*Venue name*`.

## Photos

Every photo and image added to the website has its EXIF, GPS, XMP and IPTC metadata removed before it is committed. This repository is public, so the file must be clean at its first commit.

1. If the file has an EXIF orientation other than 1, rotate the pixels to match first.
2. Run `exiftool -overwrite_original -all= --icc_profile:all <file>` (keeps the colour profile).
3. Check that `exiftool -G1 -s <file>` shows no EXIF, GPS, XMP or IPTC entries.
