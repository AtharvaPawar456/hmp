# Task 2 — Organised navigation, light thumbnails, mobile check

**Goal:** make the static HMP site more organised and lighter on mobile data:
1. Team page: show person cards first; clicking a card opens that person's details.
2. Projects page: show category cards first; clicking a category opens that category's project list.
3. Investigate mobile responsiveness across the whole site and fix whatever isn't right.
4. Investigate the thumbnails/images in detail and make them proper.

All changes go in `tools/build_site.py`, then the site is rebuilt. Generated HTML is never hand-edited.

## Findings from the investigation (done before planning)

**Thumbnails / data use — the main problem**
- 102 of the 212 projects use the same generic `promoimg.png` as their thumbnail. The live Django site never showed that image: it showed a generated branded cover per project from `mydjtest/mainapp/static/mainapp/covers/<category>/<id>.webp` (154 files exist). The clone currently shows the placeholder for all 102. **This is a defect.**
- The real project photos are full-size originals: 111 unique images, **38.7 MB in total, about 357 KB each on average**. 59 are over 300 KB and 5 are over 1 MB (up to 4.4 MB). Every card thumbnail downloads the full original.
- The **home page hero images are 5.0 MB and 2.7 MB**, so a phone downloads 7.7 MB before the first screen appears.
- The current `/productlist/` page lists all 212 projects with images. The hardware category page alone has 71 images.

**Mobile responsiveness**
- Real 375px renders (inside a 375px iframe in headless Edge) of the home page and a project page show no horizontal overflow, a working menu, wrapping breadcrumbs and readable facts. *(Note: a plain headless screenshot at 375px looks cut off, but that's a tool quirk: Edge lays the page out at 496px. Not a site bug.)*
- The stored description HTML for all 225 projects, shops and people is clean: no fixed widths, wide tables, iframes or non-responsive grids.
- Not yet checked at phone width: category, hub, workshop, shop, internship, team, gallery, about, contact, legal and 404 pages, or 320px (small phones) and 768px (tablets). Step 7 covers these.

**Deploy status (2026-12-14):** you pushed `v1` (1685ca1). GitHub's "pages build and deployment" run for it was *in progress* and the live URL still showed the old placeholder. The re-check is in step 9.

## Decisions (confirmed by user, 2026-12-14)

- Thumbnails: **local small WebP** made with Pillow at build time (step 2).
- Hubs: **yes**, College/School become segment cards that open their own list pages (step 4).
- Team: **each person gets their own page** at `/ourteam/<name>/` (step 5).

## Plan

- [x] **1. Investigate** — image sizes, placeholders, mobile rendering method and deploy status (findings above).
- [x] **2. ❓ CONFIRMED: light thumbnails.** Recommended: at build time, use Pillow (already installed for mydjtest) to make small local WebP thumbnails in `assets/thumbs/`: about 480px wide and roughly 20–40 KB each, for project cards (real photo, or the branded cover instead of `promoimg`), the two home hero images, gallery images and shop cards. Detail pages keep the full image, but only that one image. This adds about 6–9 MB of small files to the repo and cuts card downloads by roughly 90%. Downloads are cached, so re-builds are fast.
  - Alternative: keep loading the remote originals and only swap `promoimg` for covers. No repo growth, but pages stay heavy.
- [x] **3. Projects page = category cards.** `/productlist/` shows only 7 category cards (one cover image, name, short description, guide count) and no project images. Each card opens `/productinfo/<category>/`, the existing per-category list. Old `#hardware`-style anchors go to the category pages.
- [x] **4. ❓ CONFIRMED: College / School hubs get the same treatment?** Recommended: yes. `/college/` shows branch cards (Computer/IT, Electrical, …) and `/school/` shows class cards (Class 1–4, …), each opening its own list page (`/college/<branch>/`, `/school/<class>/`, the same paths the Django site used). Today each hub shows 100+ project images on one page.
- [x] **5. ❓ CONFIRMED: Team = cards, then a details page.** Recommended: `/ourteam/` shows a grid of person cards (photo, name, role). Clicking one opens its own page `/ourteam/<name-slug>/` with the full bio, experience and LinkedIn/GitHub links. This needs no JavaScript and each person gets a shareable link.
  - Alternative: details expand in place on the same page. No extra pages, but all photos and bios load at once.
- [x] **6. Image polish (all pages).** Fixed aspect-ratio boxes so the page doesn't jump while images load, `loading="lazy"` and `decoding="async"` for everything below the fold, `width`/`height` attributes, a neutral fallback block when a project has no image, and better `alt` text. Add a "Back to <category>" link on project pages.
- [x] **7. Mobile sweep.** Screenshot every page type at 320px, 375px and 768px through a real-width iframe: home, projects (categories), a category, a project, both hubs plus one segment, workshops, a workshop, shops, a shop, internships, an intern, team, a person, gallery, about, contact, privacy, terms and 404. Fix anything that overflows, is cramped or is hidden behind the fixed bottom bar. Record what was fixed here.
- [x] **8. Rebuild and verify.** Rebuild, run the link checker (0 broken), check every external and local image URL loads, and compare page weights before and after (home, productlist, hardware category).
- [x] **9. Check the live deploy.** Confirm https://atharvapawar456.github.io/hmp/ serves the `v1` pages (home, productlist, workshops, team, sitemap). Once the task-2 changes are approved and you push them, check again.
- [x] **10. Close task.** Update README if anything about building changed (e.g. Pillow is now needed), move this file to `aispace/archive-task/`, update `task-index.md`. No commit or push unless you ask.

## Change of approach during the task (user, 2026-12-14)

- **"No py script, only plain HTML":** the generator was moved out of the repo to `C:\Users\Atharva Pawar\Documents\GitHub\hmp-tools\build_site.py` (a local folder, not under git). The `hmp` repo now holds only HTML, images and docs. The generator now takes `--out`. CLAUDE.md and README say so.
- Pillow is used on the local machine only to make the `.webp` thumbnails (user OK'd this).

## Outcome (2026-12-14)

- **Projects:** `/productlist/` shows 7 category cards, each opening `/productinfo/<category>/`. That page has a "← All categories" link.
- **Hubs:** `/college/` shows 9 branch cards and `/school/` shows class cards. Each opens its own list (`/college/<branch>/`, `/school/<class>/`). Cards on the same page never repeat a cover image.
- **Team:** `/ourteam/` shows 6 person cards, each opening `/ourteam/<name>/` with photo, role, experience, links, bio and a "More of the team" list.
- **Thumbnails:** 577 local WebP files in `assets/thumbs/`, 15 MB in total (sm 480px about 15 KB, md 960px about 39 KB, faces about 9 KB). That's above the 6–9 MB estimate because detail pages also use a local 960px image. Visitors download only the one image on the page they open. The 102 `promoimg` placeholders now show the Django site's branded covers. Every `<img>` has width/height, lazy loading below the fold and a fixed-ratio box. If a thumbnail can't be made, a neutral name block appears instead: this applies to the 2 shop images that are SVG text placeholders (placehold.co). Tapping a photo opens the full original.
- **Image weight per page, full scroll:** home 8.1 MB → 342 KB, Projects 39.6 MB → 161 KB, Hardware category 25.6 MB → 1.3 MB, gallery 16.0 MB → 439 KB.
- **Mobile sweep:** an automated horizontal-overflow check on 28 page types at 320, 375 and 768px passes 84/84, and screenshots were reviewed at 375 and 320px. Fixed: the contact-page email overflowing at 320px; the cramped bottom WhatsApp/Call bar under 360px; the contact-card padding on small phones; heading sizes on phones; icons shrinking; duplicate cover images on the hub and category cards.
- **Links:** 15,414 internal links checked, 0 broken.
- **Live deploy:** `v1` was confirmed live at https://atharvapawar456.github.io/hmp/ (deploy run succeeded 19:23 UTC; home, Projects, Workshops, Team and sitemap return 200). The task-2 changes are **not committed or pushed**. Re-check the live site after you push.
