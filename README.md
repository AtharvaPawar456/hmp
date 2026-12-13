# hmp — HandMadeProjects static clone

A lightweight static copy of the HandMadeProjects site, hosted on GitHub Pages while the Render.com hosting of the Django app (`mydjtest`) is suspended.

**Live URL:** https://atharvapawar456.github.io/hmp/

- Plain HTML pages styled with Tailwind CSS from its CDN. No other JavaScript, and no Python or build scripts in this repo.
- `index.html` is the entry page.
- Lists and cards use small local WebP thumbnails in [assets/thumbs/](assets/thumbs/) (about 20–40 KB each) so pages stay light on mobile data. Tapping a photo opens the full-size original from the `hmp_assets` repo.
- Forms are replaced by WhatsApp, Call and email buttons.

## What's included

Home; Projects (7 category cards, each opening that category's list, with a page per guide, 212 in total); College hub (branch cards) and School hub (class cards), each opening its own list; workshops (list and one page each), the shops directory (list and one page each), internships (openings and intern profiles), team (person cards, each opening a profile page), gallery, about, contact, privacy policy, terms of service, and a 404 page.

Not included, because they need a server: login, admin and the add/edit pages, search, shortlist/compare, enquiry forms.

## Updating the content

The HTML here is generated from the Django app's database by a generator kept **outside** this repo, in `C:\Users\Atharva Pawar\Documents\GitHub\hmp-tools\build_site.py`. It needs Python 3 and Pillow:

```
python build_site.py --src "C:/Users/Atharva Pawar/Documents/GitHub/mydjtest" --out "C:/Users/Atharva Pawar/Documents/GitHub/hmp"
```

It deletes and rebuilds only the folders and files it generates, so `README.md`, `CLAUDE.md` and `aispace/` are never touched. Downloaded originals are cached in `hmp-tools/.cache/`, so rebuilds are fast. Commit and push the result to publish it.

Don't edit the generated HTML by hand, because the next build overwrites it.

## Publishing on GitHub Pages

1. Push to `main`.
2. In the repo, open **Settings → Pages**, set **Source** to *Deploy from a branch*, then choose branch `main` and folder `/ (root)`.
3. The site appears at https://atharvapawar456.github.io/hmp/ within a minute or two.

All internal links are relative, so the site works under the `/hmp/` sub-path. The exception is `404.html`, which uses `/hmp/` links because GitHub Pages can serve it from any depth. If the repo or a custom domain changes, update `SITE_URL` and `BASE_PATH` at the top of the generator and rebuild.

## Previewing locally

Pages link to folders (`workshops/`), so open them through a local server rather than by double-clicking the files:

```
cd ..            # the folder that contains hmp/
python -m http.server 8000
```

Then open http://localhost:8000/hmp/.
