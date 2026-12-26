# Task 9 — AI automation item: WhatsApp retention marketing for cafés

**Goal (user request, 2026-12-27):** list the business idea from the video "I Tried Selling AI to Cafes in India" as an AI-automation item, written from HMP's perspective, **with no cost mentioned**. The idea: QR codes on café tables offer a small discount in exchange for name, phone and birthday; the data is stored; festive, promotional and birthday WhatsApp messages go out automatically to bring customers back.

## Findings

- Software's **AI automations** section exists in `data/catalog.yaml` (keywords: ai automation, ai agent*, agentic, workflow automation, n8n, zapier) but is hidden because it's empty. This item would be its first, so the section appears.
- Software items are rows in `mainapp_project_software` (mydjtest db), max id 35. Cost fields (`prodcost`, `price_note`) would stay empty (`*`).
- There's no image yet. A new item shows the branded fallback block until it has one.

## Decisions (confirmed by user)

- **A service for café and restaurant owners** (no student build guide), from HMP's perspective, with no cost mentioned.
- Stored as software id 36 in the db (offering stays `guide`, because the Django model only allows guide/kit). It's marked as a service in hmp's `data/catalog.yaml` (`services:` list), and the static-site generator then shows "Service for businesses" with a service call-to-action instead of "Free guide / Build time / Want this guide…". In the Django app it would still look like a guide (that hosting is suspended).
- `ai` in the tags would match the AI/ML section first, so an `overrides` entry pins it to **AI automations**.
- No audience/levels, so it stays out of the College/School hubs.

## Plan

- [x] **1. Investigate** (findings above).
- [x] **2. ✅ CONFIRMED: how it's framed (service).** (a) **recommended:** a project guide students build ("WhatsApp Retention Automation for Local Cafés": QR sign-up page, customer database, scheduled birthday/festive/offer messages through the WhatsApp Business API), plus one line that café owners can ask HMP to set it up. (b) A service listing for café/restaurant owners only.
- [x] **3. Write the item** as a service: title, highlight line, description (the problem, how it works, what's included, consent/opt-out, how to start), tags (`ai automation, whatsapp, …`). No audience. No prices, setup fees or monthly fees anywhere.
- [x] **3a. Generator:** `services:` list in `catalog.yaml` (validated) → service wording on the item page and its card. Override pinning it to AI automations.
- [x] **4. Back up the db and insert it** as software id 36. Rebuild: the AI automations section appears with this item.
- [x] **5. Image prompt** for its thumbnail in `aispace/img-prompts/img-prompts.md`. You generate it, and I add it the same way as task 7.
- [x] **6. Verify:** link check, page screenshot reviewed, confirm no ₹ or cost words on the page.
- [x] **7. Close task.** No commit of mydjtest or the hmp site unless you ask.

## Result (2026-12-27)

- Database: software id 36 "WhatsApp Retention Marketing for Cafés" (service text: how it works, what we set up, who it's for, get started; consent/opt-out included; no prices or fees). Not committed.
- `catalog.yaml`: `services: [{software, 36}]` and an override to `ai-automation`. The **AI automations** section now shows (1 item).
- Generator: `services` list validated; service items show "Software service", "Type: Service for businesses", a "Want this set up for your business?" WhatsApp/Call box with a service message, a "Service for businesses" chip on cards, page title "… | Service | HandMadeProjects", and they don't count as project guides (195).
- Verified: no ₹/price/cost/fee words on the page; links 0 broken; no overflow; screenshot reviewed. Image prompt added to `img-prompts/img-prompts.md` (shows the lettered fallback until the image is added).
