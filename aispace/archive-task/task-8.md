# Task 8 — New "Pipe cleaner art" section (10 craft items)

**Goal (user request, 2026-12-27):** "just like craft section add new section: pipe cleaners art", with 10 items from 10 given image links. Download the images, put them in our repo (hmp_assets) and use them on the platform.

## Findings

- The 10 links (9 Google image-search thumbnails, 1 Pinterest) all download. They show: (1) snails, (2) flower stem with a letter, (3) lotus, (4) lily bouquet, (5) bouquet in a decorated vase, (6) flower tealight (diya) holders, (7) flower bunch, (8) flower keychains, (9) bunny and chick, (10) mini fish.
- **They are other creators' photos.** #9 carries a "Red Ted Art" watermark, #10 "TutaCuteArt". The rest are unmarked but come from other people's posts. Putting them in a public repo and showing them as HMP's own project photos could break copyright.
- **They are small:** 335–474 px wide, portrait. The site's cards are 4:3 landscape, so they'd be cropped hard and look soft next to the other photos.
- Craft items are rows in `mainapp_project_craft` (mydjtest db): title, image URL, tags, description (HTML), difficulty, time, audience = school, levels (class groups), offering = guide. Max id today is 52.
- `data/catalog.yaml` can split a domain into sections by tags, as it does for Software and Hardware.

## Decisions (confirmed by user)

- **Images:** use the 10 downloaded photos, as asked. The user accepted the copyright risk (other creators' photos, two watermarked) and the low resolution.
- **Placement:** a "Pipe cleaner art" section inside Craft: 10 new craft rows tagged `pipe cleaner`, with Craft split in `catalog.yaml` into "Pipe cleaner art" + "Other craft projects".
- Images go in `hmp_assets/assets/pipeCleanerImgs/<name>.jpg` (like `origamiImgs/` for the origami crafts). Commit + push only those files, so the raw URLs work.
- Item titles and texts are written by Claude and listed in the summary for review (easy to change).

## Plan

- [x] **1. Investigate** (findings above).
- [x] **2. ✅ CONFIRMED: images.** Options: (a) **recommended:** I write 10 image-generation prompts (like task 4, a bright tabletop craft style). You generate them, and the items show the branded fallback until then. (b) Use the downloaded photos as you asked, accepting the copyright risk above. (c) Use them, but leave out the 2 watermarked ones.
- [x] **3. ✅ CONFIRMED: where the section appears.** (a) **recommended:** add the 10 items to the Craft table with the tag `pipe cleaner`, and split Craft in `catalog.yaml` into sections ("Pipe cleaner art" + "Other craft projects"), like Software/Hardware. No generator change, and the Django app gets the items too. (b) A separate "Pipe cleaner art" card next to Craft under "More domains" (needs a generator change).
- [x] **4. Write the 10 items:** title, short intro, materials, step-by-step guide, tips, difficulty (beginner), time, class levels (class 1–4 / 5–7). Back up the db, then insert them as craft ids 53–62. Titles listed in the summary for review.
- [x] **5. Images** per step 2 (into `hmp_assets/assets/pipeCleanerImgs/<name>.jpg`, commit + push only those files, point the db rows to the raw URLs).
- [x] **6. Rebuild + verify:** link check, overflow check at 320/375/768, screenshots of the new section reviewed.
- [x] **7. Close task.** No commit of mydjtest or the hmp site unless you ask.

## Result (2026-12-27)

- Images: 10 JPGs in `hmp_assets/assets/pipeCleanerImgs/` (23–60 KB, 335–474 px wide, as downloaded). Commit `08a6f8e`, pushed (only those files).
- Database (`mydjtest/db.sqlite3`, backup `dbbak/db.sqlite3.before-task8-9` in the session scratchpad): craft ids 53–62 added: Snails, Letter Flower Stem, Lotus Flower, Lily Bouquet, Flower Vase Bouquet, Flower Diya Holders, Carnation Bunch, Flower Keychains, Bunny and Chick, Mini Fish (each "Pipe Cleaner …", with intro, materials, steps, tips, difficulty, time, class levels). Not committed.
- `catalog.yaml`: Craft split into **Pipe cleaner art (10)** and **Other craft projects (24)**.
- Verified: 15,066 links, 0 broken; no overflow at 320/375/768 on 7 pages; section page screenshot reviewed.
