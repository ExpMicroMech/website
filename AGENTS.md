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

## PDF metadata

No PDF is committed with an email address in its metadata (author, creator and other information fields, or XMP). This repository is public, so the file must be clean at its first commit.

1. After adding or replacing a PDF, run `python3 scripts/clean_pdf_metadata.py` (needs `pip install pikepdf`).
2. Before committing, run `python3 scripts/clean_pdf_metadata.py --check`; it must report 0 files.

This covers metadata only. Addresses printed on a paper's pages, such as a corresponding author's, are part of the publication and stay as they are.

## Security

- Pin every GitHub Action to a full commit SHA, with the version in a comment.
- Give each workflow job only the permissions it uses. Never add `pull_request_target`.
- Text or links from outside services (Bluesky, Medium, Crossref and so on) are escaped before they reach a page.
- Never commit passwords, keys or tokens. Use GitHub Actions secrets.
- Pages have a content security policy (`_layouts/default.html`). Put scripts in `assets/js/`, never inline, and add any new outside service to the policy.
- `.well-known/security.txt` expires; move the date forward before then.

## External media archive

When adding a web page that mentions Dr Ben Britton:

- Save a dated copy, with a disclaimer, to `archived/` in the private repository `ExpMicroMech/media-archive`, and add it to that README.
- Never commit third-party page copies to this public repository.
- After the link, add `([archived Mon YYYY](Internet Archive snapshot URL){: .cache aria-label="Archived Mon YYYY: title"})`. Check that the snapshot shows the page and his name.
