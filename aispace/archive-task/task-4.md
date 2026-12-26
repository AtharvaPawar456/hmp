# Task 4 — Thumbnail image-generation prompts for 13 hardware projects

**Goal (user request, 2026-12-27):** one paragraph per project, a text-to-image prompt for a project thumbnail, written to `aispace/img-prompts/img-prompts.md`. Projects: hardware #65, 68, 69, 70, 71, 74, 76, 82, 83, 84, 85, 86, 87. Style references: `assets/thumbs/7ccfc0be10069fbd-sm.webp` (the current #71 thumbnail) and `assets/thumbs/7eb39c89a74a02db-sm.webp` (the current #72 thumbnail).

No critical decisions: the style comes from the user's reference images and the hardware from each project's own data, so the plan was carried out directly.

## Plan

- [x] **1. Study the references.** Both are realistic phone-camera photos of a student-built prototype (ESP32 in a clear acrylic box, breadboard, jumper wires) placed in a real everyday Indian setting (street with auto-rickshaws, a kirana storeroom), with natural light and sometimes a hand or a laptop dashboard. 4:3, no text overlays.
- [x] **2. Collect project facts.** Title, summary, tags and hardware parts list for each of the 13 projects from `mydjtest/db.sqlite3`, so every prompt names the real components.
- [x] **3. Write the prompts.** One paragraph each: device + key parts, a setting matching how it's used, the action shown, then a shared style tail (photo realism, 4:3, no text, no CGI) so the set looks consistent.
- [x] **4. Save** to `aispace/img-prompts/img-prompts.md` with a short header explaining the style and how to use the file.
- [x] **5. Close task.** Move this file to `aispace/archive-task/` and update `task-index.md`.
