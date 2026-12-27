# Task 13: Remove the "Coding for kids" software section from the platform

Request: remove /productinfo/software/coding-for-kids/ and its items from the platform only (the Django db stays unchanged).

- [x] 1. Hide software #32–35 (the section's 4 projects) in `data/catalog.yaml` `hidden_projects`.
- [x] 2. Remove the `coding-for-kids` section definition from the Software sections.
- [x] 3. Rebuild; check the section page and the 4 project pages are gone and no links are broken.
- [x] 4. Publish together with task 11 (commit + push, live check).

Published 2026-12-28 in 533ef74; live check OK.
