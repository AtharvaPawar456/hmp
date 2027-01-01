# Task 22: Fix local preview (404s) and check every route

Problem: on VS Code Live Server (port 5500) every page except the home page returned 404,
because the page folders are now in `templates/` (task 21).

## Steps

- [x] 1. Serve `templates/` at the site root in Live Server (`.vscode/settings.json`, local only).
- [x] 2. Intern profile pages: give them an `h1` (generator), rebuild.
- [x] 3. Check every route and link; write the list to `aispace/docs/routes.md`.

## Result

- Local preview: 427 of 427 routes return 200 (temporary Live Server engine with the same mapping).
  Restart Live Server (port 5500) to pick up the setting.
- Route list: `aispace/docs/routes.md`. No broken links or anchors.
- Rebuild changed only the footer year, sitemap dates and the two intern headings.
- Not changed: two shop cover images (`placehold.co` SVG links in the db) fail to thumbnail and show
  the initials block instead.
