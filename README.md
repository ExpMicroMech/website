# Experimental Micromechanical Characterization Research Group

Website of the group, built with Jekyll and served by GitHub Pages.
Live at https://expmicromech.github.io/website/

## Editing

- **Change a page:** edit its `.md` file (for example `people.md` or `_data/pubs.yml` for publications). You can do this in the GitHub web editor; the site rebuilds after you commit to `main`.
- **Add a page:** create a `.md` file with the header below, then add it to `_data/navigation.yml`.

      ---
      title: "My Page"
      permalink: /my-page/
      ---

- **Link to another page:** `[People]({{ "/people/" | relative_url }})`
- **Add an image:** put it in `assets/images/`, then use `![Description]({{ "/assets/images/name.jpg" | relative_url }})`
- **Add a YouTube video:** `{% include youtube.html id="VIDEO_ID" title="Description" %}`
- **Change the look:** `assets/css/site.css` and `_layouts/default.html`

## Blog

The Blog page lists the latest posts from https://bmatb.medium.com/.
A daily GitHub Action (`.github/workflows/medium-feed.yml`) saves them to `_data/medium.json`; do not edit that file by hand.
To update straight away, open Actions > "Update blog from Medium" > Run workflow.
GitHub pauses scheduled workflows after 60 days without repository activity; re-enable it from the same page.

## Paper count and recent research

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

`.github/workflows/youtube-views.yml` totals the views of the lecture playlists each Monday. It needs a free YouTube Data API v3 key, saved as the repository secret `YOUTUBE_API_KEY` (Settings → Secrets and variables → Actions). Without the key the workflow does nothing.
