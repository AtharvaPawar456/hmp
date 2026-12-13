# Task 1 — Static HTML clone of HMP site for GitHub Pages

**Goal:** Render.com has suspended the HandMade Projects (Django, `mydjtest`) hosting. Build a basic, lightweight static clone of the site in this repo (`hmp`), using plain HTML and Tailwind CSS through its CDN, with `index.html` as the entry page, hosted on GitHub Pages.

**Source:** `C:\Users\Atharva Pawar\Documents\GitHub\mydjtest` (`cp.txt` excluded per CLAUDE.md).

## What the analysis found

- Django app with about 40 routes. The real content lives in `db.sqlite3`:
  - Projects: about 300 rows across `project_hardware` (71), `project_electrical` (52), `project_craft` (29), `project_science` (21), `project_mechanical` (20), `project_software` (18), `project_simulation` (1), plus legacy `productinfo` (87).
  - Workshops 28, shops (business directory) 32, internship openings 50, interns 2, team 6, collections 12, guides 3, learning paths 3, glossary 48, home slider images 32.
- **All images are already hosted externally** (raw.githubusercontent / jsDelivr from `hmp_assets`), so no image copying is needed. Only the logo and favicon come from `mainapp/static/mainapp/img`.
- Project descriptions (`prodinfo`) are stored as HTML that already uses Tailwind classes, so they render as-is with the Tailwind CDN.
- Live-only features with no static equivalent: login/logout, admin and "add/edit" pages, search suggestions, shortlist/compare, enquiry forms, PWA/service worker, analysis dashboard.

## Decisions (confirmed by user, 2026-12-14)

- Pages: **core set** (step 3 'Include' list only).
- Build: **pre-rendered HTML** via `tools/build_site.py`.
- Forms: **WhatsApp / Call / Email buttons**.
- Domain: **github.io only** — https://atharvapawar456.github.io/hmp/ (no CNAME); relative links throughout.

## Plan

- [x] **1. Setup** — create `CLAUDE.md` (exclude `/cp.txt`; archive finished tasks to `aispace/archive-task/`), `aispace/task-index.md` and this plan.
- [x] **2. Detailed analysis of the look and feel** — read `systemsetup/base.html` (header, nav, footer, brand colours, contact/WhatsApp numbers), `welcome.html` and its home sections, and the listing/detail templates for the pages chosen in step 3. Note the brand palette and the content to keep.
- [x] **3. ❓ CONFIRM: which pages to include.** Proposed:
  - **Include:** Home, All projects (grouped by category) + one detail page per project, Workshops list + detail, Shops list + detail, Internships (opportunities + intern profiles), Team, Gallery, About, Contact, Privacy Policy, Terms of Service, College hub, School hub.
  - **Include if you want (extra work, small):** Collections, Guides, Learning paths, Glossary, Policies.
  - **Leave out:** login/logout, admin, add/edit pages, search, shortlist/compare, posters, calculators, earn tasks, affiliate, AI content/accessories/YouTube (0 rows in DB), PWA.
- [x] **4. ❓ CONFIRM: how pages are produced.** Recommended: a small Python script `tools/build_site.py` in this repo that reads `mydjtest/db.sqlite3` and writes plain pre-rendered `.html` files (one per project/workshop/shop). The site then has **no JavaScript apart from the Tailwind CDN**, works with JS-light browsers, and is indexable by Google. Re-run the script whenever the DB changes. About 400 small HTML files will be added.
  - Alternative: about 10 HTML pages + JSON data files + a little vanilla JS that renders lists/details from `?id=`. Fewer files, but needs JS and is weaker for SEO.
- [x] **5. ❓ CONFIRM: URLs.** The site will be live at **https://atharvapawar456.github.io/hmp/**, under the `/hmp/` sub-path. Because of that, the build script will write **relative links only** (e.g. `../workshops/`), never root links like `/workshops/`, so it works under `/hmp/` and also opens locally.
  - Recommended: keep the old Django folder layout (`workshops/<slug>/index.html`, `productinfo/<category>/<id>-<slug>/index.html`, `allshops/`, `contactus/` ...). Old paths then line up one-to-one with the new site (`.../hmp/workshops/<slug>/`), which makes a later move to a custom domain easy.
  - Is a custom domain going to point here later? If yes, give me the domain and I'll add a `CNAME` file (the DNS change is on your side). If not, nothing to do.
- [x] **6. ❓ CONFIRM: forms.** GitHub Pages cannot process forms. Proposal: replace the contact/enquiry forms with WhatsApp, call and email buttons using the same numbers the live site shows.
- [x] **7. Shared layout** — one header/nav, footer and floating WhatsApp/call buttons, in a simple template inside the build script (Tailwind CDN with the brand colours set in `tailwind.config`, no custom CSS file unless needed).
- [x] **8. Build script** — `tools/build_site.py --db <path-to-mydjtest/db.sqlite3>`: reads the tables, escapes text, keeps the stored HTML descriptions, writes pages. Standard library only (no pip installs).
- [x] **9. Generate pages** — home (`index.html`), list and detail pages from step 3, static pages (About, Contact, Privacy, Terms), copy logo/favicon into `assets/`.
- [x] **10. GitHub Pages extras** — `404.html`, `robots.txt`, `sitemap.xml` with the new URLs, `.nojekyll`.
- [x] **11. Verify** — serve locally with `python -m http.server`, open the main pages, check for broken internal links with a small link-check script, and check mobile layout.
- [x] **12. Update `README.md`** — how to rebuild the site and how to enable GitHub Pages (Settings → Pages → branch `main`, root). I will not commit or push unless you ask.
- [x] **13. Close task** — mark done, move this file to `aispace/archive-task/`, update `task-index.md`, and report back.

## Outcome (2026-12-14)

- Built 267 pages + `404.html` (212 project pages, 7 category pages, 28 workshop pages, 5 shop pages, 2 intern profiles, hubs and static pages), plus `robots.txt`, `sitemap.xml`, `.nojekyll`.
- Verified: 12,691 internal links with 0 broken and none root-absolute; every page returns 200 when served under `/hmp/`; all 268 external images return 200 (a few jsDelivr 403s and timeouts during a parallel check passed on retry, which points to rate-limiting).
- Not committed or pushed; waiting for the user.
- Not visually checked in a browser in this session (no browser tool was available), so the layout should be eyeballed once.
