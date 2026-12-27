# Task 11 — 20 new cyber security projects + their image prompts

**Goal (user request, 2026-12-28):** add 20 new projects to Software → Cyber security (`/productinfo/software/cyber-security/`), and write one image-generation prompt per project in `aispace/img-prompts/img-prompts.md`. The user then generates the images, and I move them into hmp_assets, commit them and attach them to the platform (like tasks 7 and 10).

Projects (the user's grouping):
- **ZTNA** (no description given: I'd make it "Zero Trust Network Access (ZTNA) Gateway"), Dependency Vulnerability Dashboard, API Security Test Suite, Web Application Firewall Lite
- Phishing URL Detector, QR Code Safety Scanner, UPI and SMS Scam Message Classifier, Fake Website Look-alike Finder
- Home Network Device Scanner, Honeypot with Attack Dashboard, Intrusion Detection System with Snort or Suricata, Raspberry Pi DNS Ad and Malware Blocker, ARP Spoofing Detector, Firewall Rule Analyzer, DDoS Traffic Detection Model
- File Integrity Monitor, Ransomware Early Warning Agent, Digital Forensics Metadata Extractor, Zero-Knowledge Notes App, PII Detector and Redactor

## Findings

- Software projects are rows in `mainapp_project_software` (mydjtest db). The highest id is 36, so the new ones would be **37–56**.
- The 7 existing cyber projects (#1, 3–8) are **free college guides** (audience college, branches computer-it and sometimes ai-ds, levels diploma/BE/final-year), with difficulty, build time, tags and an HTML description of about 4 KB (tech, features, how it works).
- Section matching: the Cyber security section is checked first and matches `cyber*`, `security`, `firewall`, `encryption` and so on in the title or tags. Every new project gets the tag `cyber security`, so all 20 land there.
- With 20 more, Cyber security would grow from 7 to 27 items.

## Decisions (confirmed by user)

- **Split Cyber security into 4 sections:** App & web security, Phishing & fraud detection, Network security, Endpoint & data protection. A hidden-when-empty "Other cyber security" catch-all keeps future generic cyber projects in the cyber area. The 7 existing projects are pinned with `overrides`. The old `/productinfo/software/cyber-security/` page goes away (replaced by the 4 section pages).
- **Image prompts:** realistic photos (laptop/monitor with an abstract project dashboard in a real desk/lab setting, fitting objects, no readable text).
- **Publish after the images:** keep the 20 projects local until the images are attached, then publish once.

## Plan

- [x] **1. Investigate** (findings above).
- [x] **2. ✅ CONFIRMED: section layout (4 sections).** (a) One **Cyber security** section with all 27. (b) Split it into 4 sections, following your grouping: *App & web security*, *Phishing & fraud detection*, *Network security*, *Endpoint & data protection* (the 7 existing projects get sorted into them too).
- [x] **3. ✅ CONFIRMED: image style (realistic)** for the 20 prompts. (a) **Recommended:** realistic photos like the hardware thumbnails: a student's laptop or monitor on a desk or in a lab, showing a dashboard for that project (abstract UI, no readable text), with fitting real objects (Raspberry Pi, router, phone, QR card, server rack). (b) A bold, illustrated "cyber poster" style (neon, dark blue, icons).
- [x] **4. Write the 20 projects:** title, one-line highlight, tags, difficulty, build time, branches and levels, and a description in the existing format: overview, key features, tech stack, how it works (modules), what you'll learn. Projects that probe networks or websites get a **"use only on systems you own or have permission to test"** note. All free guides, like the existing cyber projects.
- [x] **5. Back up the db and insert** them as software ids 37–56 (and the catalog change for step 2b, if chosen).
- [x] **6. Image prompts:** one paragraph per project in `img-prompts.md`, headed "#<id> — <title>", 4:3 landscape at 1152×864. Name the image files starting with the id (e.g. `37-ztna.png`), like the hardware batch.
- [x] **7. Rebuild + verify:** the Cyber security section(s) show all items; link check 0 broken; overflow check at 320/375/768; screenshots reviewed.
- [x] **8. ✅ CONFIRMED: publish after the images.** (a) **Recommended:** keep it local until you send the images, then attach them and publish everything at once, so the live site never shows 20 placeholder tiles. (b) Publish now with placeholders, and again when the images are in.
- [x] **9. Later, when you send the images:** convert to 4:3 JPG, save in `hmp_assets/assets/project_data/software/<Project_Name>/file_1.jpg`, commit + push hmp_assets, point the 20 db rows to them, rebuild, commit + push the site, check live. *(Same steps as tasks 7 and 10.)* — done 2026-12-27 with the new `hmp-tools/attach_images.py` (hmp_assets 260ab78).
- [x] **10. Close task.** The db isn't committed unless you ask (as before).

## Additions requested 2026-12-28 (follow-up)

**Request:** "update the software category description too" and "this project page all content need to be filled properly".

Findings: the Software description lives in `mainapp_productcategory` (db) and still says "AI/ML, web development and blockchain projects — Django, ML, SaaS…". The Django project page also has detail sections that **no project fills yet** and the static site doesn't show: **Summary (abstract)**, **What's included** (source code, report, PPT, demo video, WhatsApp support, viva help…), **Components** (table), **Applications**, **FAQ** and **Viva questions**.

- [x] **7a. Software category description:** rewrite it for the real sections (cyber security in 4 areas, AI/ML, AI automations, coding for kids).
- [x] **7b. ✅ CONFIRMED (all 27 cyber projects): fill the detail fields** (summary, what's included, applications, FAQ, viva Q&A; components only where it makes sense) for the 20 new cyber projects, or for all 27 cyber projects.
- [x] **7c. Generator:** show these sections on every static project page that has them (Summary near the top; What's included as chips; Components table; Applications; FAQ and Viva questions as expandable lists), matching the Django page's order.

## Progress (2026-12-28)

- **Steps 4–7 done.** Software ids 37–56 are in `mydjtest/db.sqlite3` (backup `dbbak/db.sqlite3.before-task11` in the session scratchpad; tags de-duplicated afterwards). Free college guides with overview, features, tech stack, how it works, what you'll learn; 7 of them carry a "use responsibly / permission" note (#37, 39, 44, 45, 46, 47, 49: the ones that probe systems, networks or websites).
- `catalog.yaml`: Cyber security replaced by **App & web security (5)**, **Phishing & fraud detection (4)**, **Network security (10)**, **Endpoint & data protection (8)**, plus a hidden-when-empty "Other cyber security" catch-all (slug `cyber-security`). The 7 existing projects are pinned with overrides (#6 Risk Assessment Tool → App & web security, the least obvious one). Other software sections unchanged.
- 20 image prompts added to `img-prompts/img-prompts.md` ("cyber security batch").
- Verified locally: 303 pages, 16,182 links, 0 broken; no overflow at 320/375/768 on 5 pages; Software page and #47 screenshots reviewed.
- **Not published** (step 8): the hmp working tree now holds these uncommitted changes until the images arrive.
- **Waiting for the user's 20 images** (step 9).

Published 2026-12-28 in 533ef74; live check OK.
