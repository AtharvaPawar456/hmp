# Task 6 — Team page: current and previous members

**Goal (user request, 2026-12-27):** split `/ourteam/` into **current team members** and **previous team members**.
- Previous: **Shubham** (Chief Marketing Officer), **Aakash** (Software Developer).
- Current: everyone else: Atharva (Founder & CEO), Sahil (Co-Founder), Yash (Software Developer), Joviel (Spoke Person).

The page is built by the generator (`hmp-tools/build_site.py`, `page_team`), so the change goes there, then the site is rebuilt.

## Plan

- [x] **1. ❓ CONFIRM: where the list of previous members is kept.** Recommended: a `former_team` list in `data/catalog.yaml` (names, case ignored), so you can move someone later without touching the generator. The build stops with a clear message if a name there matches nobody.
- [x] **2. ❓ CONFIRM: what previous members' pages look like.** Recommended:
  - `/ourteam/` shows **"Current team"** (4 cards) and then **"Previous team members"** (2 cards, slightly muted, with a "Former" badge). The cards still open their profiles.
  - Their profile pages stay (no broken links), with "Former team member" next to the role.
  - The "More of the team" list on every profile shows current members only.
  - The About page's "People behind HMP" section (task 5) shows current members only.
- [x] **3. Build** the change in the generator and rebuild.
- [x] **4. Verify.** Link check (0 broken); overflow check at 320/375/768px on `/ourteam/` and one profile; screenshots at 1280px and 375px reviewed.
- [x] **5. Close task.** Move this file to `aispace/archive-task/` and update `task-index.md`. No commit or push unless you ask.

## Result (2026-12-27)

- `former_team: [Shubham, Aakash]` in `data/catalog.yaml`; the build stops with a clear message if a name matches nobody (tested with "Akash"; nothing was written).
- `/ourteam/`: "Current team" (4) then "Previous team members" (2, muted, "Former" badge). Profiles of previous members say "Former team member"; the profile lists and the About page show current members only.
- Verified: 0 broken links; no overflow at 320/375/768 on the team page and 3 profiles; screenshots at 1280 and 375 reviewed.
