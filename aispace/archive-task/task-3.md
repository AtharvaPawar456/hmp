# Task 3 — Hide Mechanical, split Projects into tag-based sections, YAML dataset

**Goal (user request, 2026-12-26):**
1. Hide the whole Mechanical section (`/productinfo/mechanical/`) and all its projects from the platform.
2. On `/productlist/`, split projects into proper sections classified by tags:
   - **Software:** cyber security, AI/ML, web apps, AI automations, etc.
   - **Hardware:** IoT, basic electronics, medical, etc.
3. Manage this with a YAML file used as the platform's dataset.

All page changes go through the generator (`hmp-tools/build_site.py`, outside the repo), then the site is rebuilt. Generated HTML is never hand-edited.

## Findings from the investigation

**Live site / custom domain (checked 2026-12-26)**
- The task-2 deploy (94a9fcb) succeeded. A new commit **"Create CNAME"** (52627a7) on GitHub set the custom domain **tech.handmadeprojects.in**. Every github.io URL now 301-redirects there.
- **http://tech.handmadeprojects.in/** serves the site correctly (home, productlist, team profile return 200).
- **https:// doesn't work yet**: GitHub still serves its `*.github.io` certificate. GitHub normally issues the domain certificate automatically within about 24 hours, after which **Enforce HTTPS** can be ticked in Settings → Pages. This is on GitHub's side, not ours.
- **Breaks on the custom domain:** the site is now served from the domain root, not `/hmp/`. The 404 page uses `/hmp/...` links, so it's broken on the domain. Canonical URLs, `sitemap.xml`, `robots.txt` and og tags still point at `atharvapawar456.github.io/hmp/`. Normal pages work because their links are relative.
- My local `main` is **one commit behind** (the CNAME commit), so I'll pull before building and committing. There's also an untracked `/cp.txt` in the repo root (not read, per CLAUDE.md), and it must never be committed.

**Mechanical**
- 20 projects, used in no other category (`also_in_categories` is empty). Hiding the category removes them from the Projects page, home page, College hub, sitemap and their own pages.
- The College hub's **Mechanical (branch)** card stays, because 12 hardware/electrical projects are tagged for the mechanical branch. It drops the 20 mechanical-category projects.

**Tags (software 18, hardware 71 projects)**
- The tags are inconsistent. Some are a single string with spaces (`security cyber software`), and the hardware tags mix specific themes with `iot`/`esp32`. Matching therefore uses keywords in **tags + project title**.
- Prototype classification, with each project placed once in the first matching section (order set in the YAML):
  - **Software:** Cyber security 7 · AI/ML 7 · Coding for kids 4 · **Web apps 0 · AI automations 0** (no such projects yet).
  - **Hardware:** Medical & healthcare 8 · Agriculture 8 · Robotics 8 · IoT 39 · Basic electronics 7 · unmatched 1 (*Anti-theft Flooring System*, which lands in "Other hardware projects").
  - With multi-membership (a project shows in every matching section), IoT would hold 60 and basic electronics 53, i.e. most of the 71. That's why the priority order matters.

## Decisions (confirmed by user)

- YAML: **`data/catalog.yaml` in the hmp repo** (step 2).
- Overlaps: **one section per project**, first match in YAML order wins, with optional overrides (step 3).
- Empty sections: **hidden until they have a project** (step 4).
- Other domains: **"More domains" cards** (Electrical, Science, Craft, Simulation) below Software/Hardware (step 5).

## Plan

- [x] **1. Investigate** — deploy/domain status, mechanical usage, tag quality and a classification prototype (findings above).
- [x] **2. ❓ CONFIRMED: where the YAML lives.** Recommended: `data/catalog.yaml` **in the hmp repo**. It's a plain data file (not a script), so it stays in line with "plain HTML only", is versioned with the site, and you can edit it on GitHub. The generator reads it. Note that GitHub Pages also serves it publicly (it holds only section names and keywords). Alternative: keep it in `hmp-tools/` next to the generator.
- [x] **3. ❓ CONFIRMED: one section per project, or every matching section?** Recommended: **one section per project**, chosen by the order in the YAML (e.g. Medical is checked before IoT, so a medical IoT device sits under Medical). Optional per-project overrides in the YAML pin any project to a chosen section.
- [x] **4. ❓ CONFIRMED: sections with no projects yet** (Web apps, AI automations). Recommended: keep them in the YAML but **hide them on the site until they have at least 1 project**, so there are no empty pages. They appear automatically once matching projects exist.
- [x] **5. ❓ CONFIRMED: the other domains on `/productlist/`.** Recommended layout: a **Software** heading with its section cards, a **Hardware** heading with its section cards, then **More domains**: Electrical (52), Science (21), Craft (29) and Simulation (1) as the existing category cards. Mechanical is gone.
- [x] **6. Create `data/catalog.yaml`** with: `hidden_categories: [mechanical]`, `hidden_projects: []` (to hide single projects later), `sections` per domain (slug, title, description, keywords, order), an optional `overrides` list (project id → section) and the "Other …" fallback section. Comments at the top explain how to edit it.
- [x] **7. Generator: read the YAML.** Drop hidden categories and projects everywhere (pages, cards, hubs, home, related lists, sitemap). Classify software/hardware projects into sections. Write section pages at `/productinfo/<domain>/<section>/` (e.g. `/productinfo/software/cyber-security/`). Keep `/productinfo/software/` and `/productinfo/hardware/` as an overview of that domain's section cards. The generator stops with a clear error if the YAML is invalid.
- [x] **8. Projects page layout** as decided in step 5. Each section card shows one cover image (no repeats), a title, a description and a project count. Project pages get breadcrumbs and a "Back to <section>" link that point to their section.
- [x] **9. Custom domain fix.** Set the site address to `https://tech.handmadeprojects.in/` (base path `/`) for canonical, sitemap, robots and og tags, and make the 404 page's links work at the domain root. Relative links elsewhere stay as they are. *(https in canonical URLs is correct once GitHub issues the certificate, which it does on its own.)*
- [x] **10. Protect `cp.txt`.** Add `cp.txt` to a `.gitignore` in the repo so it can never be committed by accident.
- [x] **11. Rebuild and verify.** Link check (0 broken); no page, link or sitemap entry mentions a mechanical-category project; `/productinfo/mechanical/` is gone; section counts match the YAML rules; overflow check of the new pages at 320/375/768px; screenshots of the Projects page and one section page.
- [x] **12. Update docs.** README and CLAUDE.md get a short "how to edit `data/catalog.yaml`" note.
- [x] **12a. Hide two projects (user request, 2026-12-26).** Add hardware #16 *EBike Speed Controller System* and #37 *Guardian Briefcase* to `hidden_projects` in `data/catalog.yaml`, rebuild, and verify they're gone from all pages and the sitemap.
- [x] **13. Commit, push and check live** (you asked last time to commit and push. I'll confirm again before pushing this task). Pull the CNAME commit first, push, wait for the Pages deploy, then check http://tech.handmadeprojects.in/ (and https if the certificate is ready).
- [x] **14. Close task.** Move this file to `aispace/archive-task/` and update `task-index.md`.

## Notes during execution (2026-12-26)

- **mydjtest changed since task 2:** its commit `22c5e83` (Task 27) moved the logo, favicon, workshop images and project covers out of `mainapp/static/mainapp/` into the `hmp_assets` repo (`assets/site/mainapp/`). The generator now finds them in the local `hmp_assets` checkout next to mydjtest (new `--assets` option). Local images are now named by file content, so a future move won't rename every thumbnail. This change renames about 200 thumbnails once.
- **Classification review:** every software/hardware assignment was listed with the keyword that matched it, and four were fixed. Agriculture now comes before Medical (Plant Irrigation was in Medical through "plant health"). `soil` was replaced by `soil quality`/`soil ph` (Waste Segregation Bin was in Agriculture). Overrides pin #51 Car Wiper → Basic electronics and #2 Anti-theft Flooring → IoT (it was the only "Other" project).
- **Final sections:** Software: Cyber security 7, AI/ML 7, Coding for kids 4 (Web apps, AI automations empty → hidden). Hardware: Agriculture 8, Medical & healthcare 7, Robotics 7, IoT 41, Basic electronics 8. More domains: Electrical 52, Science 21, Craft 29, Simulation 1. 192 projects (212 − 20 mechanical).
- **Verification:** 273 pages + 404; 14,682 internal links, 0 broken; 0 pages or sitemap entries mention mechanical-category projects; `/productinfo/mechanical/` is gone; overflow check of 11 new or changed pages at 320/375/768px passes 33/33; screenshots of the Projects page and the Medical section reviewed. A bad YAML (unknown section, broken syntax) stops the build with a clear message before anything is deleted.
- **Custom domain:** sitemap, robots, canonical and og now use `https://tech.handmadeprojects.in/`; the 404 page uses root links. `.gitignore` keeps `cp.txt` out of git.

## Published (2026-12-27)

- Committed with tasks 4–9 as `22e8c3b` and pushed to `main`.
- Live check on https://tech.handmadeprojects.in/: home, About, Team (+ a former member's profile), Pipe cleaner art, AI automations, the café service and the IoT section answer 200; `/productinfo/mechanical/` and hidden craft #25 answer 404. HTTPS now works (http redirects to https), and the old github.io/hmp/ address redirects to the custom domain.
