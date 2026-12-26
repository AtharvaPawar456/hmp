# Task 5 — Improve the About page + image prompt for its photo

**Goal (user request, 2026-12-27):** improve `/aboutus/`, and give an image-generation prompt for a photo that suits the page and can replace the current Unsplash image.

All page changes go through the generator (`hmp-tools/build_site.py`, the `page_static` About block), then the site is rebuilt.

## Findings (current page, reviewed at 1280px and 375px)

- **The photo doesn't fit.** It's a stock photo of a web-analytics dashboard (bounce rates, page-load charts) with nothing to do with students building projects. It also loads from Unsplash (an outside site) at full size, while every other image on the site is a light local thumbnail.
- **The story text is out of date.** It names **mechanical**, **blockchain** and **web development** as domains, but Mechanical is now hidden and there are no blockchain or web-app projects. The real domains are cyber security, AI/ML, IoT, medical, agriculture, robotics, electrical, science, craft and coding for kids.
- **The page is thin.** It has a title + 4 stats, the story + photo, 3 text-only value cards and a CTA. It says nothing about **what HMP offers** (guides, workshops, internships, mentoring, websites for local shops), **who it's for** (college branches/diploma/final year vs school classes) or **the people behind it** (founder Atharva Pawar, co-founder Sahil Baikar, plus the team). The team page exists but the About page only links to it with a button.
- **The value cards** have no icons, so they look like plain text boxes.
- **Mobile** works (no overflow), but the page is long, mostly text, and nothing on it can be tapped through to the rest of the site.
- Facts available for the page (from the database / site settings, nothing invented): founded 2022, 190 project guides, 6 domains, 28 workshops, 7 internship openings, 6 team members, 5 listed local shops, office hours and reply time, 30 days of WhatsApp support.

## Decisions (confirmed by user)

- **Sections (step 3):** all four approved: What we offer, Who we help, People behind HMP, values with icons.
- **Story text (step 4):** update it with the real domains + "since 2022".
- **Photo (step 5):** a real site photo for now (gallery Slide 28, *Automatic 3 Phase Changer*, cropped from the bottom so the slide title band is cut off). Once `hmp_assets/assets/site/mainapp/img/about-story.jpg` exists, it's used automatically on the next build.
- **Team on the About page:** shows current members only, once task 6 (current vs previous team) is in.

## Plan

- [x] **1. Investigate** — screenshots and a content review (findings above).
- [x] **2. Image prompt.** Written to `aispace/img-prompts/img-prompts.md` ("About page — Our story image"): Indian engineering students building an ESP32 project with a mentor in a college lab, 3:2 landscape, in the same realistic style as the project thumbnails. *(Done now because it changes nothing on the site.)*
- [x] **3. ✅ CONFIRMED: which new sections to add.** Proposed new page order:
  1. **Hero:** title, one-line mission, the 4 stats (kept) + two buttons (Explore projects, Talk to us).
  2. **Our story** (text updated, see step 4) + the photo.
  3. **What we offer:** 4 tappable cards: Project guides (190) → Projects, Workshops (28) → Workshops, Internships (7 open) → Internships, 1:1 mentoring → Contact. Each card has an icon and one line.
  4. **Who we help:** two cards, *College students* (diploma, BE/BTech, final-year, by branch) → College hub, and *School students* (by class) → School hub.
  5. **What we stand for:** the existing 3 values, with icons.
  6. **The people behind HMP:** founder and co-founder highlighted, then small cards for the rest of the team → their profile pages.
  7. **CTA:** existing, plus the office hours / reply time line.
- [x] **4. ✅ CONFIRMED: update the story text.** Keep the "we turned a new leaf" message, but replace the domain list with the real current ones and add "since 2022". Wording drafted in the build, for you to review on the page.
- [x] **5. ✅ CONFIRMED: the photo until you generate the new one.** Recommended: use the generated image when it exists, saved to the `hmp_assets` checkout at `assets/site/mainapp/img/about-story.jpg` (where the other site images live). Until then, show a **real photo already on the site** (one of the gallery highlights) instead of the unrelated Unsplash dashboard. Either way it becomes a light local thumbnail.
- [x] **6. Build** the new About page in the generator (icons as small inline SVGs, no new libraries), rebuild.
- [x] **7. Verify.** Link check (0 broken); overflow check at 320/375/768px; screenshots at 1280px and 375px reviewed; the page weight compared with today's (the Unsplash photo is about 100 KB+ from an outside site).
- [x] **8. Close task.** Move this file to `aispace/archive-task/` and update `task-index.md`. No commit or push unless you ask (task 3's changes are also still waiting to be committed).

## Result (2026-12-27)

- New About page: hero with "since 2022" badge, 2 buttons and 4 stats; updated story + photo; What we offer (4 cards); Who we help (College 136 guides, School 54 guides); values with icons; the people behind HMP (Atharva and Sahil highlighted, then Yash and Joviel; current team only); CTA with office hours.
- Photo: gallery Slide 28 as a local thumbnail, scaled so the slide title (top) and white margin (bottom) are cut off. Save the generated image as `hmp_assets/assets/site/mainapp/img/about-story.jpg` (or .png/.webp) and rebuild: it then replaces the stand-in automatically, uncropped.
- Images on the page: 88 KB in all, all local (the external Unsplash photo is gone).
- Verified: 14,558 links, 0 broken; no overflow at 320/375/768; screenshots at 1280 and 375 reviewed.
