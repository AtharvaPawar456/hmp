# hmp — HandMadeProjects static clone

A lightweight static copy of the HandMadeProjects site, hosted on GitHub Pages while the Render.com hosting of the Django app (`mydjtest`) is suspended.

**Live URL:** https://handmadeprojects.in/ (custom domain, set by the `CNAME` file). The old address https://atharvapawar456.github.io/hmp/ redirects there.

- Plain HTML pages styled with Tailwind CSS from its CDN. No other JavaScript, and no Python or build scripts in this repo.
- `index.html` is the entry page. The other pages are kept in [templates/](templates/) and served from the site root: `templates/productlist/index.html` is `/productlist/`. The home page, `404.html`, `assets/`, `robots.txt`, `sitemap.xml` and `CNAME` stay at the repo root.
- Lists and cards use small local WebP thumbnails in [assets/thumbs/](assets/thumbs/) (about 15–40 KB each) so pages stay light on mobile data. Tapping a photo opens the full-size original from the `hmp_assets` repo.
- Forms are replaced by WhatsApp, Call and email buttons.

## What's included

Home; **Projects**: Software and Hardware split into sections by tags (e.g. Cyber security, AI/ML, IoT, Medical, Agriculture), then Electrical, Science, Craft and Simulation, with a page per guide; College hub (branch cards) and School hub (class cards); workshops; the shops directory; internships; team (person cards, each opening a profile page); gallery, about, contact, privacy, terms and a 404 page.

The Mechanical category is hidden (see `data/catalog.yaml`). Not included, because they need a server: login, admin and the add/edit pages, search, shortlist/compare, enquiry forms.

## Project sections and hiding: `data/catalog.yaml`

[data/catalog.yaml](data/catalog.yaml) is the platform's dataset. It controls:

- `hidden_categories`: whole categories removed from the site (currently `mechanical`).
- `hidden_projects`: single projects to remove, e.g. `- {category: hardware, id: 12}`.
- `domains`: the sections of Software, Hardware and Craft. Each section has a slug, title, description and **keywords** matched against a project's title and tags. A project goes into the **first** section that matches, so put specific sections above broad ones. A keyword ending in `*` matches the start of a word (`health*` → healthcare).
- `overrides`: pin a project to a section whatever its keywords say.
- `services`: items shown as a **service for businesses** instead of a project guide ("Service for businesses", a demo call-to-action, no build facts) and left out of the guide count.
- `former_team`: team members shown under "Previous team members" on the Team page (their profiles stay, marked "Former team member"); everyone else is the current team.

Sections with no projects (currently Web apps and AI automations) are hidden automatically and appear once a project matches. The comments at the top of the file explain the rules. After editing, rebuild (below) and commit.

## Publishing a project

Projects are unlisted until you publish them. All unpublished ones are at `/hidden/productlist/` for review (not linked from the public site, `noindex`, left out of the sitemap; anyone with the address can still open it).

1. Tailor the project.
2. Add it to `published` in [data/catalog.yaml](data/catalog.yaml), replacing `published: []` for the first one:
   ```yaml
   published:
     - {category: hardware, id: 2}
   ```
   The id is the number at the start of the project's address (`/hidden/productinfo/hardware/2-anti-theft-flooring-system/`).
3. Rebuild (see below), check the page, then commit and push.

## Updating the content

The HTML here is generated from the Django app's database by a generator kept **outside** this repo, in `C:\Users\Atharva Pawar\Documents\GitHub\hmp-tools\build_site.py`. It needs Python 3, Pillow and PyYAML:

```
python build_site.py --src "C:/Users/Atharva Pawar/Documents/GitHub/mydjtest" --out "C:/Users/Atharva Pawar/Documents/GitHub/hmp"
```

- Site images (logo, favicon, workshop images, project covers) are read from the local `hmp_assets` checkout next to `mydjtest` (`hmp_assets/assets/site/mainapp/`), where mydjtest Task 27 moved them. Use `--assets <path>` if that checkout is elsewhere.
- The generator reads `data/catalog.yaml` first and stops with a clear message if it's invalid, before anything is changed.
- It deletes and rebuilds only the folders and files it generates, so `README.md`, `CLAUDE.md`, `CNAME`, `data/` and `aispace/` are never touched. Downloaded originals are cached in `hmp-tools/.cache/`, so rebuilds take under a minute.

Commit and push the result to publish it. Don't edit the generated HTML by hand, because the next build overwrites it.

## Publishing on GitHub Pages

1. Push to `main`. The **Deploy site** workflow ([.github/workflows/pages.yml](.github/workflows/pages.yml)) copies the repo and then the contents of `templates/` into one site folder and deploys it. It can also be run by hand from the Actions tab.
2. Settings → Pages: Source must be **GitHub Actions**, with the custom domain `handmadeprojects.in` and **Enforce HTTPS** ticked. With "Deploy from a branch", every page except the home page returns 404.

Internal links are relative to the served layout, not to the folders in the repo. The exception is `404.html`, which uses root links (`/…`) because GitHub Pages serves it from any depth. Canonical URLs and the sitemap use `SITE_URL` (`https://handmadeprojects.in/`). If the domain changes, update `SITE_URL` and `BASE_PATH` at the top of the generator and rebuild.

## Previewing locally

Use the **Live Server** extension in VS Code, with `templates/` mounted at the site root. Put this in `.vscode/settings.json` (git-ignored, so each machine needs its own):

```json
{
  "liveServer.settings.root": "/",
  "liveServer.settings.mount": [["/", "./templates"]]
}
```

Restart Live Server, then open http://127.0.0.1:5500/. A plain `python -m http.server` in the repo root shows only the home page, because it doesn't know about `templates/`.
