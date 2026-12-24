# Experimental Micromechanical Characterization Research Group

Website of the group, built with Jekyll and served by GitHub Pages. The `Publish site` workflow (.github/workflows/pages.yml) builds the site and the [Pagefind](https://pagefind.app/) search index on every push to main.
Live at https://www.expmicromech.com/

## Editing

- **Change a page:** edit its `.md` file (for example `people.md` or `_data/pubs.yml` for publications). You can do this in the GitHub web editor; the site rebuilds after you commit to `main`.
- **Add a page:** create a `.md` file with the header below, then add it to `_data/navigation.yml`.

      ---
      title: "My Page"
      permalink: /my-page/
      ---

- **Link to another page:** `[People]({{ "/people/" | relative_url }})`
- **Add an image:** put it in `assets/images/`, then use `![Description]({{ "/assets/images/name.jpg" | relative_url }})`
- **Add a YouTube video:** `{% include youtube.html id="VIDEO_ID" title="Description" %}` and save a 960×540 still as `assets/images/video/VIDEO_ID.webp`
- **Change the look:** `assets/css/site.css` and `_layouts/default.html`

## Blog

The Blog page lists the latest posts from https://bmatb.medium.com/.
A daily GitHub Action (`.github/workflows/medium-feed.yml`) saves them to `_data/medium.json`; do not edit that file by hand.
To update straight away, open Actions > "Update blog from Medium" > Run workflow.
GitHub pauses scheduled workflows after 60 days without repository activity; re-enable it from the same page.

## Paper count and recent publications

The home page shows the number of journal papers and the three highest-numbered ones, read from `_data/pubs.yml`. Add a new paper at the top of its section there; numbering is automatic.
A GitHub Action (`.github/workflows/paper-count.yml`) updates `_data/publications.json` every Monday and whenever `_data/pubs.yml` changes; do not edit that file by hand.
Each new entry needs a number and full stop, a title in "quotes" and a link.

## Preview locally

    bundle install
    bundle exec jekyll serve

## History

Ported from https://sites.google.com/site/expmicromechandchar/ in December 2026.
See [docs/CHANGES.md](docs/CHANGES.md) for the corrections made and items still to check.

## Lecture view counts

The totals on the Teaching page come from `_data/youtube.json`. They are a December 2026 snapshot; edit that file to refresh them.

## Past news from Bluesky

A GitHub Action (`.github/workflows/past-news.yml`) runs every Monday. It adds new posts from @expmicromech.com (no replies or reposts) to the year lists on the News summary page (`news-all.md`), as dated, text-only lines with a "Read more" link. Trim or fold them into the summary from time to time. You can edit or delete those lines; they are not added again. `_data/past_news_state.json` records the latest post already handled. To run it straight away, open Actions > "Add Bluesky posts to Past news" > Run workflow.

## People photos

Add a square picture (about 400 × 400 pixels, JPG) to `assets/images/people/mugshots/`, named after the person, for example `ruth-birch.jpg`. It replaces the generic image automatically. Names and links are in `_data/team.yml`.

## Weekly link check

A GitHub Action (`.github/workflows/link-check.yml`) runs every Wednesday using `scripts/check_links.py`. A link that returns 404/410, or whose domain no longer exists, on two checks a week apart is replaced with the newest copy in the Internet Archive's Wayback Machine. DOI links are never replaced. Anything replaced, or needing a person, is reported in a GitHub issue called "Link check report"; the full list for each run is on the run's summary page in Actions. Generated data such as the publication list is not edited.

## Visitor statistics

Put the Ometra site ID (the part before `.js` in the tracking snippet) in `ometra_id` in `_config.yml`. This adds the script and a short footer note to every page. Review the numbers by signing in at ometra.io.

## Weekly site report

`.github/workflows/weekly-report.yml` runs `scripts/weekly_report.py` at midday (Vancouver time) every Monday. It checks every page on the live site, internal links, titles, descriptions, alt text, `llms.txt`, the security certificate, the other scheduled jobs, new publications listed under Ben's ORCID and content that is going out of date. The report is saved to `docs/status/latest.md` and posted as a GitHub issue assigned to the site owner (last week's issue is closed). GitHub may start scheduled jobs a little late.

To run it at any time: Actions, then "Weekly site report", then "Run workflow".

### Email delivery

GitHub sends the issue notification to the address in the owner's GitHub notification settings. To have the report sent directly to the UBC address as well, add these under Settings, Secrets and variables, Actions: `SMTP_SERVER`, `SMTP_USERNAME`, `SMTP_PASSWORD` and, if needed, `SMTP_PORT` (default 587), `SMTP_FROM` and `REPORT_TO`. Use an app password for a mail account set up for sending, and never put a password in a file.
