# Task 23: Move all projects to a hidden catalogue

**Why:** the project concepts need tailoring by hand before they go public.
**Status:** approved 2027-01-01; old URLs redirect to `/productlist/` (B). "Hidden" only needs to be unlinked from the public site.

## How it will work

- `data/catalog.yaml` gets a `published:` list. It starts empty, so every project is unlisted.
  Publishing one is a single line, then a rebuild:
  ```yaml
  published:
    - {category: hardware, id: 2}
  ```
- `/hidden/productlist/` lists every **unpublished** project, grouped as the current projects page is.
  Its section and project pages live under `/hidden/productinfo/...`. A published project leaves the
  hidden catalogue and appears at its old public URL.
- Every page under `/hidden/` is `noindex`, is not in `sitemap.xml`, and no public page links to it.
  `robots.txt` is not changed (blocking `/hidden/` there would advertise the path).
- The public site is built only from published projects: lists, counts, related projects,
  featured cards, branch and class pages.
- While nothing is published: `/productlist/`, `/college/`, `/school/` and the category pages show
  "coming soon"; project counts, domain tiles and the featured block are hidden rather than showing 0.
- `hidden_projects` and `hidden_categories` keep their meaning: not built anywhere.

## Needs your decision

- [x] **Old public URLs** (323 project pages, plus section, branch and class pages):
  - A. "Coming soon" page with a WhatsApp button, `noindex` (recommended: shared links still make
    sense, and the real page returns at the same URL when published)
  - B. Redirect to `/productlist/`
  - C. 404

## Assumptions (tell me if any is wrong)

- The café WhatsApp service (software #36) is unlisted like the projects.
- Workshops, shops, internships, team and gallery stay public.
- The general wording on the home, about and contact pages ("guides in cyber security, AI/ML, IoT...")
  stays as it is.

## Steps (after approval)

- [x] 1. `data/catalog.yaml`: add `published: []` with a short comment.
- [x] 2. Generator: read and check `published` (an unknown category/id stops the build).
- [x] 3. Generator: build public pages from published projects only, with the empty states.
- [x] 4. Generator: build the hidden catalogue; add `noindex` support; keep it out of the sitemap;
  remove old output on each build.
- [x] 5. Generator: old URLs as decided above. The existing section redirects fall back to
  `/productlist/` when their target has no published project (today the build would stop).
- [x] 6. Rebuild with nothing published. Check: every route, no broken links, no public link into
  `/hidden/`, no `hidden/` entry in the sitemap, every hidden page `noindex`, mobile view.
- [x] 7. Test publishing one project, check it, then remove it again.
- [x] 8. Update `CLAUDE.md` and `README.md` with how to publish; update `aispace/docs/routes.md`.
- [x] 9. Close the task. Nothing committed or pushed.

## Before this goes live

- **Hidden is not private.** Anyone who has or guesses the URL can open `/hidden/productlist/`.
  The deploy workflow also publishes `data/` and `aispace/` (including all the project content
  files), and the same files are in the GitHub repo.
- The live site cannot change until task 21 is finished (GitHub Pages source set to "GitHub Actions").

## Result (2027-01-01)

- Nothing published: 60 public pages, 323 project pages under `/hidden/`, 366 redirects.
- All 783 routes return 200 on a temporary server; no broken links; no public link into `/hidden/`.
- Test-publishing hardware #2 worked and was reverted; an unknown id stops the build.
- Also: "1 guide" plurals, and the generator retries if a file is locked while clearing old output.
- Four older section redirects still point to the Software and Hardware pages ("coming soon").
