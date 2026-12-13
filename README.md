# hmp — HandMadeProjects static clone

A lightweight static copy of the HandMadeProjects site, hosted on GitHub Pages while the Render.com hosting of the Django app (`mydjtest`) is suspended.

**Live URL:** https://atharvapawar456.github.io/hmp/

- Plain HTML pages styled with Tailwind CSS from its CDN. No other JavaScript, and no build tools to install.
- `index.html` is the entry page.
- Images load from the existing `hmp_assets` repo through jsDelivr. Only the logo, favicon and workshop thumbnails are in [assets/](assets/).
- Forms are replaced by WhatsApp, Call and email buttons.

## What's included

Home, all projects (212 guides with a page each), project pages per category, College and School hubs, workshops (list and one page each), the shops directory (list and one page each), internships (openings and intern profiles), team, gallery, about, contact, privacy policy, terms of service, and a 404 page.

Not included, because they need a server: login, admin and the add/edit pages, search, shortlist/compare, enquiry forms.

## Updating the content

Every page is generated from the Django app's database by [tools/build_site.py](tools/build_site.py), which uses only the Python standard library:

```
python tools/build_site.py --src "C:/Users/<you>/Documents/GitHub/mydjtest"
```

`--src` is the root of the Django codebase, which must contain `db.sqlite3`. The script deletes and rebuilds only the folders and files it generates (listed at the top of the script), so `README.md`, `CLAUDE.md`, `aispace/` and `tools/` are never touched. Commit and push the result to publish it.

Don't edit the generated HTML by hand, because the next build overwrites it. Change the script or the data instead.

## Publishing on GitHub Pages

1. Push to `main`.
2. In the repo, open **Settings → Pages**, set **Source** to *Deploy from a branch*, then choose branch `main` and folder `/ (root)`.
3. The site appears at https://atharvapawar456.github.io/hmp/ within a minute or two.

All internal links are relative, so the site works under the `/hmp/` sub-path. The exception is `404.html`, which uses `/hmp/` links because GitHub Pages can serve it from any depth. If the repo or a custom domain changes, update `SITE_URL` and `BASE_PATH` at the top of the script and rebuild.

## Previewing locally

Pages link to folders (`workshops/`), so open them through a local server rather than by double-clicking the files:

```
cd ..            # the folder that contains hmp/
python -m http.server 8000
```

Then open http://localhost:8000/hmp/.
