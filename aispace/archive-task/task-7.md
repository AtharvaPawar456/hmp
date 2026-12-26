# Task 7 — Real thumbnails for 13 hardware projects

**Goal (user request, 2026-12-27):** take the 13 generated thumbnails in `C:\Users\Atharva Pawar\Downloads\hmp-imgs`, move them into the `hmp_assets` repo, commit that repo, then make the platform use them.
Projects: hardware #65, 68, 69, 70, 71, 74, 76, 82, 83, 84, 85, 86, 87 (the prompts from task 4).

## Findings

- The images are 13 PNGs, 1152×864 (4:3, the same shape as the other project photos), about 1.8–2.6 MB each (28 MB in all).
- **Convention in hmp_assets:** each project's photo lives in `assets/project_data/hardware/_<id>_<Product_Name_with_underscores>/file_1.jpg` (e.g. #72 → `_72_Automated_Inventory_Management_System_using_RFID_and_IoT/file_1.jpg`, a 400 KB JPG).
- **How the platform finds a project's image:** the `mainimgbasetxt` column of `mainapp_project_hardware` in `mydjtest/db.sqlite3` holds the raw.githubusercontent.com URL of that file. The 13 projects still point at the generic `promoimg.png` placeholder, so the Django app and the static site show the branded covers instead.
- The static-site generator already prefers a real photo URL over the cover, so no generator change is needed. Only the database rows change.
- `mydjtest/db.sqlite3` is tracked in git (in the mydjtest repo).
- hmp_assets already has an **untracked folder that isn't part of this task**: `assets/project_data/new-project-images/` (64 .webp files with UUID names). mydjtest also has uncommitted work of its own (task-index, task-28, hosting-research, and cp.txt, which stays untouched).

## Decisions (confirmed by user)

- Convert to `file_1.jpg` (quality 85, 1152×864).
- Delete the originals from `Downloads\hmp-imgs` once the copies are checked.
- Commit only the 13 new folders in hmp_assets and push to `main` (`new-project-images/` stays out).
- #70 already had a folder with 17 photos: the new image goes in as `thumbnail.jpg` next to them (nothing overwritten).
- Update the 13 rows in `mydjtest/db.sqlite3` (after a backup); don't commit mydjtest.

## Plan

- [x] **1. Investigate** (findings above).
- [x] **2. ✅ CONFIRMED: file format.** Recommended: convert each PNG to `file_1.jpg` (quality 85, same 1152×864 size, ~250–400 KB). This matches the other projects and is ~8× lighter for the Django site, which loads these files straight from GitHub. Alternative: keep the PNGs as they are (then the URL ends in `file_1.png`).
- [x] **3. Move into hmp_assets.** Create `assets/project_data/hardware/_<id>_<Product_Name>/file_1.jpg` for each project (the folder name built from the product name in the database, like the existing ones). Check that all 13 files open and have the right size. ✅ CONFIRMED: delete the originals from `Downloads\hmp-imgs` afterwards ("move"), or keep them as a backup?
- [x] **4. ✅ CONFIRMED: commit and push hmp_assets.** Commit only the 13 new folders, leaving the unrelated `new-project-images/` folder out. **The push is needed**, because the platform loads the images from GitHub's raw URLs, and they 404 until pushed.
- [x] **5. ✅ CONFIRMED: update the platform data.** Set `mainimgbasetxt` of the 13 rows in `mydjtest/db.sqlite3` to the new raw URLs (same pattern as #64, #66, #72). Back up the database first. Recommended: don't commit mydjtest (it has its own uncommitted work) unless you say so.
- [x] **6. Rebuild the static site** (`hmp-tools/build_site.py`) and verify: the 13 project pages and their cards use the new images (local light thumbnails), the 13 raw URLs answer 200, link check 0 broken, screenshot of a section page with several of them (e.g. IoT) reviewed.
- [x] **6a. (Added by user request, 2026-12-27) Hide craft projects #25–#29** (Leaf and Vegetable Printing Art, Recycled Bottle Bird Feeder, Clay Model of the Layers of the Earth, Paper Quilling Solar System Wall Hanging, Newspaper Basket and Eco-Craft Collection) via `hidden_projects` in `data/catalog.yaml`.
- [x] **7. Close task.** Move this file to `archive-task/`, update `task-index.md`. No commit of the hmp site unless you ask.

## Result (2026-12-27)

- 13 JPGs (126–296 KB, 1152×864) in `hmp_assets/assets/project_data/hardware/`; originals deleted from Downloads (the `hmp-imgs` folder removed).
- hmp_assets commit `2f98b39` "Add thumbnail images for 13 hardware projects", pushed to `main` (only the 13 files; `new-project-images/` left untracked). All 13 raw URLs return 200.
- `mydjtest/db.sqlite3`: 13 rows' `mainimgbasetxt` updated (backup in the session scratchpad, `dbbak/db.sqlite3.before-task7`). Not committed. 9 hardware projects still use the placeholder.
- Site rebuilt: 266 pages + 404, 185 projects (craft #25–#29 hidden, no links left to them). 14,279 links, 0 broken. IoT section screenshot reviewed: all the new images show on their cards.
