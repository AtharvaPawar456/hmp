# Task 12 — 34 new agriculture projects + their image prompts

**Goal (user request, 2026-12-28):** add 34 projects to Hardware → Agriculture (`/productinfo/hardware/agriculture/`) "properly", in the same way as task 11 (full content, image prompts, images attached later).

Projects (the user's grouping):
1. **Crop protection & weather:** Solar Insect Light Trap, Animal Intrusion Alarm, Automatic Bird Scarer, Frost Alert System, Field Flood and Drainage Monitor
2. **Water & irrigation:** Borewell Water Level Monitor, Pump Dry-Run and Overload Protector, Canal Gate Automation Model, Rainwater Harvesting Monitor
3. **Farm robotics & seeding:** Weeding Robot Prototype, Pesticide Spraying Rover, Solar Grass Cutter Robot, Line-Following Farm Cart, Automatic Seedling Transplanter Model, Seed Germination Chamber
4. **Post-harvest & storage:** Grain Storage Monitor, Solar Crop Dryer with Controller, Cold Storage Temperature Logger, Egg Grading and Counting Machine, Onion Storage Spoilage Detector, Grain Moisture Meter, Smart Weighing Scale for Produce
5. **Livestock, dairy & fisheries:** Cattle Health Collar, Automatic Cattle Feeder, Dairy Shed Cooling Controller, Fish Pond Water Monitor, Automatic Fish Feeder, Poultry Egg Incubator
6. **Protected farming & farm energy:** Aquaponics Monitoring System, Vertical Farm Grow Light Controller, Mushroom Farm Climate Controller, Vermicompost Bed Monitor, Biogas Plant Monitor, Solar Water Pump Tracker

## Findings

- Hardware projects are rows in `mainapp_project_hardware` (highest id 87), so the new ones would be **88–121**.
- The 8 existing agriculture projects are college guides for EXTC/ECE, instrumentation (sometimes computer/IT, civil), diploma/BE, beginner–intermediate, 10–25 hrs, ESP32/Arduino based.
- Agriculture is the first Hardware section and matches `agri*`/`farm*` tags, so robots like the Weeding Robot stay in Agriculture rather than Robotics.
- Agriculture would grow from 8 to 42 projects.

## Decisions (confirmed by user)

- **Split Agriculture into 6 Hardware sections** (the user's groups); the 8 existing projects are sorted in.
- Same approach as task 11: full content incl. the detail fields, realistic image prompts, publish after the images.

## Plan

- [x] **1. Investigate** (findings above).
- [x] **2. ✅ CONFIRMED: section layout (6 sections).** (a) Split Agriculture into the 6 groups above as separate Hardware sections (like the cyber split), with the 8 existing projects sorted in. (b) Keep one Agriculture section with all 42.
- [x] **3. Write the 34 projects, fully filled from the start:** title, highlight, tags, difficulty, build time, branches and levels; description (overview, features, how it works, what you'll learn); plus **summary, what's included, components table (qty | part | purpose, no prices), applications, FAQ and viva Q&A**. Mains-powered builds (pumps, heaters, fans) get a safety note. *(Written in the hmp-tools scratch data; not yet in the db.)*
- [x] **4. Back up the db and insert** them as hardware ids 88–121, plus the catalog change for step 2. — done 2026-12-28 (backup `dbbak/db.sqlite3.before-task12`; 8 existing projects sorted in by overrides).
- [x] **5. Image prompts:** 34 paragraphs in `img-prompts.md` ("agriculture batch"), the same realistic style as the hardware batch (student prototype in real use on an Indian farm, shed, storage room or pond; 4:3; no text). Name files starting with the id. — done 2026-12-28, plus 9 existing hardware projects still on the placeholder (#57–60, 62, 63, 67, 78, 79).
- [x] **6. Rebuild + verify:** sections show all items; link check; overflow check; screenshots. — 337 pages, 6 sections × 7, other hardware counts unchanged, 18,014 links 0 broken, mobile 375 px OK. **The built pages are in the working tree but NOT committed: don't publish until the images are attached (or hide 88–121 first).**
- [x] **7. Publish after the images** (as with task 11). Until then the new projects stay out of any publish: if task 11's images arrive first, these 34 are hidden through `hidden_projects` in `catalog.yaml` for that publish (and the other way round).
- [x] **8. When the images arrive:** 4:3 JPG → `hmp_assets/assets/project_data/hardware/_<id>_<Name>/file_1.jpg`, commit + push, point the db rows, rebuild, publish, check live.
- [x] **9. Close task.** The db isn't committed unless you ask.

Published 2026-12-28 in 04c9402 (images: hmp_assets 078ed05, with 9 hardware placeholder photos); live check OK. /productinfo/hardware/agriculture/ is now 404 (projects moved to the 6 sections), like cyber-security before.
