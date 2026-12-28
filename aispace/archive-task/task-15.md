# Task 15: 48 new AI / ML software projects

Request: add 48 new projects (list from the user, 2026-12-28) to /productinfo/software/ai-ml/, "properly" (fully filled, like the cyber and agriculture batches).

Findings: AI / ML has 7 projects today (#25–31). Software ids end at 56, so the new ones are **#57–104**. The user's list comes in 6 groups: Generative AI & LLM apps (10), NLP & text (7), Computer vision (12), Prediction & analytics (10), Recommendation systems (5), Speech & audio (4).

## Steps

- [x] **1. ✅ CONFIRMED: split into 6 sections.** (a) **Recommended:** split AI / ML into 6 sections matching your groups (like cyber and agriculture), with the 7 existing projects sorted in. (b) Keep one AI / ML section with all 55.
- [x] **2. ✅ CONFIRMED: Sonnet writes the content** — added as Part B of [task-14.md](task-14.md) (48 rows, batches B14–B16, with a "Care" column for responsible-use notes). (a) **Recommended (your new approach):** add the 48 to the Sonnet handoff as task 14's "new projects" table: Sonnet writes everything (title fields, tags, difficulty, time, branches, levels, description, summary, applications, tools list, FAQ, viva questions) into `aispace/content/software/<id>.yaml`; I validate and import. (b) I write the content myself, as in tasks 11 and 12.
- [x] **3. Image prompts:** done 2026-12-28 — 48 realistic-photo prompts in `img-prompts.md` ("AI / ML batch"), same style as the cyber batch, file names `<id>-<words>.png`.
- [x] **4. Catalog:** done 2026-12-28 (6 sections after the cyber ones; "Other AI / ML" keeps the ai-ml slug as catch-all) — the section split from step 1, with group tags as keywords and overrides for #25–31.
- [x] **5. Import** (after the content is ready): validate the files, back up the db, insert #57–104, rebuild, verify (section counts, link check, mobile check, screenshots).
- [x] **6. Publish after the images** (as before): attach with `attach_images.py`, commit + push hmp_assets and the site, check live. Until then #57–104 stay out of any publish.
- [x] **7. Close task.** The db isn't committed unless you ask.

Published 2026-12-28 in 7a59b83 (images: hmp_assets 5720adb, a9519a9); live check OK.
