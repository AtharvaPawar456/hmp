# Task 18: New domain, placeholder image prompts, commit docs

User request on 2026-12-30, which also approved these steps. The site moved to https://handmadeprojects.in/ (the user changed `CNAME` on GitHub).

## Steps

- [x] 1. Switch `SITE_URL` in `hmp-tools/build_site.py`, `CLAUDE.md` and `README.md` from `https://tech.handmadeprojects.in/` to `https://handmadeprojects.in/`; rebuild (canonical links, og:url and sitemap).
- [x] 2. Image prompts for the projects that still show the placeholder: 44 electrical and 21 science. Written by 2 Sonnet agents in the technical close-up style of the Basic electronics batch, checked (ids, file-name matching rule, style tail) and added to `aispace/img-prompts/img-prompts.md`.
- [x] 3. Commit the user's `aispace/docs` files and the `img-prompts.md` edit.
- [x] 4. Dropped from the pending list: committing the database changes (user decision; `mydjtest/db.sqlite3` stays uncommitted).
- [x] 5. Commit and push, then check the live site.
