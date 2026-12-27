# Task 10 — Thumbnail for the café WhatsApp service (software #36)

**Goal (user request, 2026-12-28):** take the generated image `aispace/img-prompts/Gemini_Generated_Image_1ca2fc4507c356d8.png`, organise it into the hmp_assets repo, commit it, and use it as the thumbnail of `/productinfo/software/36-whatsapp-retention-marketing-for-cafes/`.

## Findings

- The image is 1344×756 PNG (16:9), ~2 MB. It shows a café table with a QR-code stand, a cappuccino, a croissant and a phone with a WhatsApp birthday-offer chat, which fits the service well.
- Project cards and the project page show images in a **4:3** box. A centred 4:3 crop (1008×756) keeps the QR stand, phone, coffee and croissant.
- Software photos in hmp_assets live in `assets/project_data/software/<Project_Name>/file_N.jpg` (no id prefix, e.g. `AIResume_Parser/file_2.jpg`).
- The image is untracked in the hmp repo (in `aispace/img-prompts/`). It shouldn't be committed there.
- The platform takes the image from `mainimgbasetxt` in `mydjtest/db.sqlite3` (currently the `promoimg.png` placeholder), same as task 7.

## Decisions (confirmed by user)

- Crop to 4:3 (1008×756, centred), JPG.
- Publish: commit + push the hmp site and check the live page.

## Plan

- [x] **1. Investigate** (findings above).
- [x] **2. ✅ CONFIRMED: crop.** Recommended: crop to 4:3 (1008×756, centred) and save as JPG (quality 88, ~150–250 KB), so it matches the other project photos everywhere (Django app too). Alternative: keep the full 16:9 picture as a JPG and let the site crop it on display.
- [x] **3. Organise:** save as `hmp_assets/assets/project_data/software/WhatsApp_Retention_Marketing_for_Cafes/file_1.jpg` (plain ASCII name, no "é", for a safe URL). Delete the PNG from `aispace/img-prompts/` (a move, as with task 7).
- [x] **4. Commit + push hmp_assets:** only this file, so the raw URL works. Check that the URL answers 200.
- [x] **5. Database:** back up, then point `mainimgbasetxt` of software #36 to the new URL. Don't commit mydjtest (as before).
- [x] **6. Rebuild + verify:** the service page and its card (AI automations section, Software page) show the new thumbnail; link check 0 broken; screenshot reviewed.
- [x] **7. ✅ CONFIRMED: publish.** Commit + push the hmp site and check the live page, so the thumbnail appears on tech.handmadeprojects.in.
- [x] **8. Close task:** archive this file, update the index.

## Result (2026-12-28)

- Image: `hmp_assets/assets/project_data/software/WhatsApp_Retention_Marketing_for_Cafes/file_1.jpg` (4:3, 1008×756, 156 KB). hmp_assets commit `87089db`, pushed; raw URL answers 200. The PNG was removed from `aispace/img-prompts/` (never committed).
- Database: software #36 `mainimgbasetxt` points to the new URL (backup `dbbak/db.sqlite3.before-task10` in the session scratchpad). Not committed.
- Site rebuilt: 15,071 links, 0 broken. hmp commit `b0d9a85`, pushed. Live after ~45 s: the service page and the AI automations section on tech.handmadeprojects.in show the new thumbnail.
