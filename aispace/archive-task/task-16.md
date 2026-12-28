# Task 16: 29 new Basic electronics hardware projects

Request: add 29 new projects (list from the user, 2026-12-28) to /productinfo/hardware/basic-electronics/, "properly"; image prompts should be **technical and eye-catching**.

Findings: Basic electronics has 8 projects today (#41, 44, 47, 48, 49, 51, 52, 53). Hardware ids end at 121, so the new ones are **#122–150**. The list comes in 4 groups: LED & light circuits (10), Alarms & detectors (11), sound/games/power gadgets (5: buzz wire, battery indicator, doorbell, mini piano, amplifier), motors & control (3: DC motor controller, temperature-controlled fan, IR counter turnstile).

## Steps

- [x] **1. ✅ CONFIRMED: split into 4 sections.** (a) **Recommended:** split Basic electronics into 4 sections: *LED & light circuits*, *Alarms & detectors*, *Sound, games & gadgets*, *Motors & control*, with the 8 existing sorted in (staircase lighting → LED & light; gas leak detector → Alarms; wireless power module → Sound, games & gadgets; rain cloth shade, car wiper, both solar trackers, touchless dispenser → Motors & control). (b) Keep one section with all 37.
- [x] **2. ✅ CONFIRMED: Sonnet writes it** — added as Part C of [task-14.md](task-14.md) (29 rows, batches B17–B18). (a) **Recommended:** Sonnet writes it, as Part C of task 14 (same format as the AI/ML Part B; components list with real parts like 555, 4017, LM386, BC547, LDR). (b) I write it.
- [x] **3. Image prompts:** done 2026-12-28 — 29 prompts in `img-prompts.md` ("Basic electronics batch") in a **technical, eye-catching style**: close-up macro shots of the real circuit on a breadboard or PCB, glowing LEDs, visible components and wires, dark workbench background with dramatic light, shallow depth of field; no readable text.
- [x] **4. Catalog:** done 2026-12-28 — the section split, with group tags as keywords; overrides for the 8 existing projects; "Other basic electronics" keeps the basic-electronics slug as catch-all.
- [x] **5. Import** (after the content is ready): validate, back up the db, insert #122–150, rebuild, verify (other hardware counts unchanged, links, mobile, screenshots).
- [x] **6. Publish after the images**, as before.
- [x] **7. Close task.** The db isn't committed unless you ask.

Published 2026-12-28 in 7a59b83 (images: hmp_assets 5720adb, a9519a9); live check OK.
