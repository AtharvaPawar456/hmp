# Task 21: Pages in templates/, deployed by a GitHub Actions workflow

The user moved the generated page folders into `templates/` (2026-12-30). GitHub Pages
served the repo root, so pushing that layout would break every link.
**Decision (user, 2026-12-30): deploy workflow.** Pages stay in `templates/`, and a
workflow copies them to the site root on each push, so all URLs stay the same.

## Steps

- [x] 1. Generator (`hmp-tools/build_site.py`): write every page except the home page
  and `404.html` to `templates/<path>/index.html`. Root keeps `index.html`, `404.html`,
  `robots.txt`, `sitemap.xml`, `assets/`, `data/` and `CNAME`. The relative links
  don't change, because the served layout is the same. `clean()` removes the page
  folders in `templates/` (and any stale copies at the root).
- [x] 2. Add `.github/workflows/pages.yml` (YAML only, no Python): copy the repo minus
  `templates/`, then the contents of `templates/`, into `_site/`, and deploy that with
  the official Pages actions. It runs on a push to `main` and by hand.
- [x] 3. Rebuild. Assemble `_site/` locally the same way, then run the link check
  (0 broken) and a quick browser check.
- [x] 4. Zero-downtime switch:
  - [x] a. Commit and push only the workflow file. The root still has the old pages.
  - [x] b. **User:** GitHub → Settings → Pages → Source: "GitHub Actions".
  - [x] c. Re-run the workflow, and the live site deploys from it.
  - [x] d. Commit and push the `templates/` layout, then check the live site.
    The layout was pushed (6889d9d) while Source was still "Deploy from a branch", so
    pages other than home returned 404 until the user switched it and ran the workflow
    again (2027-01-01). Live check after that: 781/781 routes 200.
- [x] 5. Update `CLAUDE.md` and `README.md` (the layout, the workflow, local preview).
- [x] 6. Close the task.
