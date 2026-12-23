# How to update this site

The site is built with [al-folio](https://github.com/alshedivat/al-folio) (Jekyll). You never need to build it yourself: **edit a file, commit, push to `master`**, and the GitHub Action in `.github/workflows/deploy.yml` rebuilds and publishes the site in about 5 minutes. Watch progress under the repo's **Actions** tab; a red ✗ means something didn't parse, and the log says where.

You can make every edit below directly on github.com (open the file, click the pencil, commit).

| I want to…                         | Edit this                                                      |
| ---------------------------------- | -------------------------------------------------------------- |
| Update my CV (web page **and** PDF) | `_data/cv.yml`                                                 |
| Add a paper                        | `_bibliography/papers.bib` (+ optional image)                  |
| Post a news item                   | new file in `_news/`                                           |
| Add or edit a research/software card | `_projects/*.md` (+ images in `assets/img/projects/`)        |
| Change the bio / home page         | `_pages/about.md`                                              |
| Change profile links (GitHub, ORCID, …) | `_data/socials.yml`                                       |
| Change my photo                    | replace `assets/img/prof_pic.jpg`                              |

---

## Update the CV

Everything lives in **`_data/cv.yml`**. Both the [/cv/](https://nihardalal.github.io/cv/) page and the downloadable PDF are generated from it, so they never drift apart.

- Add an item by copying a neighboring entry in the same section and editing it.
- Dates: `2026-09` or `2026`. Ongoing items: `end_date: present`.
- Markdown works in text: `**bold**`, `*italic*`, `[link text](https://…)`.
- Sections are the keys under `sections:` (e.g. `Presentations:`); rename, reorder, or add sections freely. All entries in one section must be the same kind (see the comment at the top of the file).
- PDF styling (theme, font, margins) is in `assets/rendercv/design.yaml`. Themes and options: <https://docs.rendercv.com/user_guide/yaml_input_structure/design/>.

If the PDF step fails (yellow warning on the Actions run), the site still deploys; open the **Render CV PDF** step log, which names the bad entry.

## Add a paper

1. On [INSPIRE](https://inspirehep.net/authors/2838294), open the paper → **cite** → BibTeX, and paste it at the top of `_bibliography/papers.bib`.
   - INSPIRE shortens long author lists to `and others`. If your name is cut off, replace the `author` field with the full list so your name appears (and is bolded automatically).
2. Add any of these lines inside the entry (each is optional):
   ```bibtex
   abbr          = {JCAP},           % venue badge; colors/links in _data/venues.yml
   arxiv         = {2507.04476},     % arXiv button
   html          = {https://doi.org/...},  % journal page button
   code          = {https://github.com/...},
   preview       = {my_paper.png},   % thumbnail from assets/img/publication_preview/
   selected      = {true},           % also list it on the home page
   note          = {Submitted to PASJ},
   inspirehep_id = {1234567},        % INSPIRE citation badge (number from the paper's INSPIRE URL)
   bibtex_show   = {true},           % "Bib" button
   abstract      = {...},            % "Abs" button
   ```
3. Thumbnail (optional): save a figure as PNG, ~600 px wide, in `assets/img/publication_preview/`.
4. When a preprint is published, swap in the journal BibTeX (or add `journal`, `volume`, `pages`, `doi`, `html`, and change `abbr`). Remember to also update the `Publications` section of `_data/cv.yml`.

## Post a news item

Create `_news/2027-01-15-short-name.md`:

```markdown
---
layout: post
date: 2027-01-15
inline: true
related_posts: false
---

Started my DOE SCGSR fellowship at [Argonne](https://www.anl.gov/).
```

The five most recent show on the home page; all of them are at `/news/`.

## Add a research or software card

Copy an existing file in `_projects/` (e.g. `roman_psf.md`) and edit the front matter:

```yaml
title: My new project
description: One-line summary shown on the card.
img: assets/img/projects/my_figure.png # card image (optional)
importance: 5 # order within its group (lower = first)
category: research # or: software
github: owner/repo # software only: shows repo stars (optional)
```

The page body is Markdown. To add a figure with zoom and a caption:

```liquid
{% include figure.liquid path="assets/img/projects/my_figure.png" class="img-fluid rounded z-depth-1" zoomable=true %}
<div class="caption">What the figure shows.</div>
```

For a GIF demo, drop the `.gif` in `assets/img/projects/` and include it the same way.

## The fun page (`/fun/`)

- **Recently watched** updates itself: the build reads the [Letterboxd RSS feed](https://letterboxd.com/niiharder/rss/) via `bin/fetch_letterboxd.py`, and the workflow also runs once a day, so new diary entries show up within ~24 h. Nothing to edit. (GitHub pauses scheduled workflows after 60 days with no commits; any push, or **Actions → Build and deploy site → Run workflow**, restarts it.)
- **Concert diary:** put the photo in `assets/img/fun/`, then add an entry to `_data/concerts.yml`:
  ```yaml
  - artist: "Snail Mail"
    photo: snail_mail.jpg
    date: 2025-04-12 # YYYY-MM-DD; use -01 if you don't remember the day
    venue: Newport Music Hall
    city: "Columbus, OH"
    spotify: https://open.spotify.com/artist/... # optional; blank = Spotify search link
    note: Lush tour # optional
  ```
  Shows are grouped by year, newest first; ones without a date go at the end. Any photo orientation works (the card crops a 4:5 thumbnail; clicking shows the full photo).
- **Columbus survival guide map:** add an entry to `_data/columbus_guide.yml`:
  ```yaml
  - name: "Lavash"
    category: food # food, bars, climbing, movies, art, music (or add a new category at the top)
    lat: 40.02313 # in Google Maps, right-click the spot and click the numbers to copy "lat, lon"
    lon: -83.01391
    note: "Get the shawarma." # optional
  ```
  Leave out `lat`/`lon` and the place is listed under the map without a pin; `closed: true` lists it as "(RIP)". The intro text is in `_pages/fun.md`.

## Getting figures out of a paper

The arXiv source (`https://arxiv.org/e-print/<id>`) is a `.tar.gz` with the original figure files. PNGs can be used directly; for PDF figures, export page 1 to PNG (e.g. `pdftoppm -png -r 150 -singlefile fig.pdf out`), around 1200 px wide for project pages and 600 px for publication thumbnails.

## Previewing locally (optional)

Not required. If you want to see changes before pushing, install Docker and run `docker compose up` in the repo, then open <http://localhost:8080>. Alternatively, push to any branch other than `master`: the Action builds it (showing errors) without publishing.

## Local customizations to know about

- `_includes/cv/render.liquid` (+ `rendercv_normal.liquid`, `rendercv_publications.liquid`) override the al-folio CV gem so every section of `cv.yml` shows on the web page, not only the built-in section names. If you upgrade the `al_folio_cv` gem version in the `Gemfile`, compare against the new upstream `templates/cv/render.liquid`.
- `.github/workflows/deploy.yml` builds the PDF CV as part of the deploy (al-folio's separate CV workflow is not used).
