# Task 17: Redirect pages for old section URLs

The catch-all sections of four domains are now empty because their projects
moved into new sections, so these URLs return 404:

- `productinfo/software/cyber-security/` (task 11)
- `productinfo/hardware/agriculture/` (task 12)
- `productinfo/software/ai-ml/` (task 15)
- `productinfo/hardware/basic-electronics/` (task 16)

Goal: each old URL opens a small page that sends the visitor on to the new place.

## Steps

- [x] 1. **Decision (user, 2026-12-29: category page):** the target of each old URL.
  Recommended: the category overview page (`productinfo/software/` or
  `productinfo/hardware/`), which shows that category's section cards, because
  the old projects are now spread over several sections.
- [x] 2. Add a `redirects` list to `data/catalog.yaml` (`from` path and `to` path).
- [x] 3. In `hmp-tools/build_site.py`: read and validate `redirects`. The build stops
  with an error if a `from` path is also a real page, or if a `to` path is not
  a page the build writes. Each redirect page uses a meta refresh plus
  `location.replace()`, a canonical link to the target, `noindex`, and a visible
  link to the target. The links stay relative, and redirect pages stay out of
  `sitemap.xml`.
- [x] 4. Rebuild, then check locally: the four old URLs land on the right page,
  the link check shows 0 broken links, and the sitemap has no redirect pages.
- [x] 5. Commit and push hmp (without `aispace/docs`), then check the four URLs on
  the live site.
- [x] 6. Close the task: archive this file and update the index.

Note: if a catch-all section gets projects again later, the build stops on step 3's
check, so you remove that redirect entry instead of it hiding a real page.

## Progress

Published 2026-12-29 in bf11b3a; live check on https://handmadeprojects.in/ OK on 2026-12-30 (all four old URLs redirect).
