"""
Build the static HandMadeProjects (HMP) clone for GitHub Pages.

Reads the Django app's SQLite database and writes plain, pre-rendered HTML
pages (Tailwind CSS via CDN, no other JavaScript) into this repository.

Usage (from the hmp repo root):
    python tools/build_site.py --src "C:/Users/<you>/Documents/GitHub/mydjtest"

--src is the root of the Django codebase (it must contain db.sqlite3 and
mainapp/static/mainapp/img). Re-run it whenever the database changes.

All internal links are relative, so the site works under the GitHub Pages
sub-path https://atharvapawar456.github.io/hmp/ (404.html is the one
exception: GitHub serves it from any depth, so it uses /hmp/ links).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sqlite3
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import quote

SITE_URL = "https://atharvapawar456.github.io/hmp/"
BASE_PATH = "/hmp/"
OUT = Path(__file__).resolve().parent.parent

# Folders / files this script owns. They are deleted and rebuilt on every run.
GENERATED_DIRS = [
    "assets", "productlist", "productinfo", "college", "school", "workshops",
    "allshops", "shop", "internship", "ourteam", "gallery", "aboutus",
    "contactus", "privacy-policy", "terms-of-service",
]
GENERATED_FILES = ["index.html", "404.html", "robots.txt", "sitemap.xml", ".nojekyll"]

# ---------------------------------------------------------------- contact info
PHONE1_DISPLAY, PHONE1_TEL, WA1 = "+91 81692 39027", "+918169239027", "918169239027"
PHONE2_DISPLAY, PHONE2_TEL, WA2 = "+91 93206 68111", "+919320668111", "919320668111"
EMAIL = "handmadeprojects2022@gmail.com"
WA_DEFAULT_MSG = "Hi HandMadeProjects, I have a query."
YOUTUBE = "https://www.youtube.com/@handmadeprojects3143"
INSTAGRAM = "https://www.instagram.com/handmadeprojects_2022/"

CATEGORIES = [  # slug, label, tile colour, short
    ("software", "Software", "blue", "S"),
    ("hardware", "Hardware", "orange", "H"),
    ("electrical", "Electrical", "yellow", "E"),
    ("mechanical", "Mechanical", "emerald", "M"),
    ("simulation", "Simulation", "violet", "Si"),
    ("science", "Science", "pink", "Sc"),
    ("craft", "Craft", "amber", "Cr"),
]
CAT_LABEL = {c[0]: c[1] for c in CATEGORIES}

LABELS = {
    "college": "College", "school": "School",
    "diploma": "Diploma", "be": "Engineering (BE/BTech)", "final-year": "Final-year / Major project",
    "pg": "Postgraduate (ME/MTech)",
    "class-1-4": "Class 1–4 (Primary)", "class-5-7": "Class 5–7 (Middle)",
    "class-8-10": "Class 8–10 (High school)", "class-11-12": "Class 11–12 (Senior)",
    "computer-it": "Computer / IT", "ai-ds": "AI & Data Science",
    "extc-ece": "Electronics & Telecom (EXTC/ECE)", "electrical": "Electrical (EE/EEE)",
    "mechanical": "Mechanical", "instrumentation": "Instrumentation", "civil": "Civil",
    "automobile": "Automobile", "biomedical": "Biomedical",
    "on-campus": "On campus", "online": "Online",
}
COLLEGE_BRANCHES = ["computer-it", "ai-ds", "extc-ece", "electrical", "mechanical",
                    "instrumentation", "civil", "automobile", "biomedical"]
SCHOOL_LEVELS = ["class-1-4", "class-5-7", "class-8-10", "class-11-12"]


# ---------------------------------------------------------------- helpers
def e(text) -> str:
    """HTML-escape a value; None and '*' (the DB's "empty") become ''."""
    if text is None or str(text).strip() == "*":
        return ""
    return html.escape(str(text).strip())


def blank(v) -> bool:
    return v is None or str(v).strip() in ("", "*")


def label(slug: str) -> str:
    return LABELS.get(slug, slug.replace("-", " ").title())


def slugify(text, fallback="item", max_length=60) -> str:
    """Same result as the Django app's url_slug() (django.utils.text.slugify)."""
    raw = "" if blank(text) else str(text)
    raw = unicodedata.normalize("NFKD", raw).encode("ascii", "ignore").decode("ascii")
    raw = re.sub(r"[^\w\s-]", "", raw.lower())
    raw = re.sub(r"[-\s]+", "-", raw).strip("-_")
    return raw[:max_length].strip("-") or fallback


def split_csv(v) -> list[str]:
    return [] if blank(v) else [s.strip() for s in str(v).split(",") if s.strip()]


def jlist(v):
    if blank(v):
        return []
    try:
        return json.loads(v)
    except (ValueError, TypeError):
        return []


RAW_HMP_ASSETS = (
    "https://raw.githubusercontent.com/AtharvaPawar456/hmp_assets/refs/heads/main/",
    "https://raw.githubusercontent.com/AtharvaPawar456/hmp_assets/main/",
)
CDN_HMP_ASSETS = "https://cdn.jsdelivr.net/gh/AtharvaPawar456/hmp_assets@main/"


def cdn(url: str) -> str:
    """GitHub raw -> jsDelivr for hmp_assets (same rule the Django app uses).
    Spaces (some asset folders have them) are percent-encoded so the URL is valid."""
    url = url.strip().replace(" ", "%20")
    for p in RAW_HMP_ASSETS:
        if url.startswith(p):
            return CDN_HMP_ASSETS + url[len(p):]
    return url


def media_list(raw) -> list[tuple[str, str]]:
    """Parse 'label|url; label|url' style fields -> [(label, url)]."""
    out = []
    if blank(raw):
        return out
    for part in str(raw).replace("\r", "\n").split("\n"):
        for chunk in part.split(";"):
            chunk = chunk.strip()
            if not chunk or chunk == "*":
                continue
            lbl, src = "", chunk
            if "|" in chunk:
                left, right = (x.strip() for x in chunk.split("|", 1))
                if right.startswith(("http", "data:")):
                    lbl, src = left, right
                elif left.startswith(("http", "data:")):
                    src, lbl = left, right
            if src.startswith(("http", "data:")):
                out.append((lbl, cdn(src) if src.startswith("http") else src))
    return out


def is_image(url: str) -> bool:
    path = url.split("?")[0].lower()
    return url.startswith("data:image") or path.endswith((".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"))


def wa_link(msg: str = WA_DEFAULT_MSG, number: str = WA1) -> str:
    return f"https://wa.me/{number}?text={quote(msg)}"


def img_src(raw) -> str:
    if blank(raw):
        return ""
    s = str(raw).strip()
    if s.startswith("http"):
        return cdn(s)
    if s.startswith("data:"):
        return s
    return "data:image/png;base64," + s  # legacy bare base64


# ---------------------------------------------------------------- icons (inline SVG)
ICON_WA = ('<svg class="h-5 w-5" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1s-.5-.1-.7.1-.8 1-1 1.2-.4.2-.7.1a8.2 8.2 0 0 1-4-3.5c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.5 13.5 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm0-21.6A11.8 11.8 0 0 0 1.9 17.9L.2 24l6.3-1.6A11.8 11.8 0 1 0 12 .2z"/></svg>')
ICON_PHONE = ('<svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M3 5a2 2 0 0 1 2-2h3.3a1 1 0 0 1 .9.7l1.5 4.5a1 1 0 0 1-.5 1.2l-2.3 1.1a11 11 0 0 0 5.5 5.5l1.1-2.3a1 1 0 0 1 1.2-.5l4.5 1.5a1 1 0 0 1 .7.9V19a2 2 0 0 1-2 2h-1C9.7 21 3 14.3 3 6V5z"/></svg>')
ICON_MAIL = ('<svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M3 8l7.9 5.3a2 2 0 0 0 2.2 0L21 8M5 19h14a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2z"/></svg>')


# ---------------------------------------------------------------- layout
NAV = [
    ("", "Home"), ("productlist/", "Projects"), ("workshops/", "Workshops"),
    ("allshops/", "Shops"), ("internship/", "Internships"), ("ourteam/", "Team"),
    ("gallery/", "Gallery"), ("aboutus/", "About"), ("contactus/", "Contact"),
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <meta name="theme-color" content="#4f46e5">
  <meta property="og:site_name" content="HandMadeProjects">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <link rel="icon" href="@@/assets/favicon.ico" sizes="any">
  <link rel="icon" href="@@/assets/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="@@/assets/logo-192.png">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{ theme: {{ extend: {{ colors: {{ brand: {{ 50:'#eef2ff',100:'#e0e7ff',200:'#c7d2fe',300:'#a5b4fc',400:'#818cf8',500:'#6366f1',600:'#4f46e5',700:'#4338ca',800:'#3730a3',900:'#312e81' }} }} }} }} }};
  </script>
</head>
"""


def header(active: str) -> str:
    def cls(path):
        on = path == active
        return ("text-brand-700 bg-brand-50" if on else "text-slate-600 hover:text-brand-700 hover:bg-slate-100")
    desktop = "".join(
        f'<a href="@@/{p}" class="px-3 py-2 rounded-lg {cls(p)}">{t}</a>' for p, t in NAV)
    mobile = "".join(
        f'<a href="@@/{p}" class="block py-2 text-sm font-medium {cls(p)} rounded px-2">{t}</a>' for p, t in NAV)
    return f"""<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col">
<header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-4">
    <a href="@@/" class="flex items-center gap-2 shrink-0">
      <img src="@@/assets/logo-96.webp" width="36" height="36" alt="HandMadeProjects logo" class="h-9 w-9 rounded-full object-cover">
      <span class="font-bold text-lg text-slate-900 tracking-tight">HandMade<span class="text-brand-600">Projects</span></span>
    </a>
    <nav class="hidden lg:flex items-center gap-1 text-sm font-medium">{desktop}</nav>
    <details class="lg:hidden relative">
      <summary class="list-none cursor-pointer p-2 rounded-lg border border-slate-200" aria-label="Open menu">
        <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
      </summary>
      <nav class="absolute right-0 mt-2 w-56 rounded-xl border border-slate-200 bg-white p-2 shadow-lg">{mobile}</nav>
    </details>
  </div>
</header>
<main id="main" class="flex-1">
"""


def footer(s: dict, stats: dict) -> str:
    year = date.today().year

    def col(title, links):
        items = "".join(f'<li><a href="@@/{p}" class="hover:text-white">{t}</a></li>' for p, t in links)
        return f'<div><p class="text-white font-semibold mb-3">{title}</p><ul class="space-y-2">{items}</ul></div>'
    cols = (
        col("Projects", [("college/", "College projects"), ("school/", "School projects"), ("productlist/", "All projects")])
        + col("Workshops", [("workshops/", "All workshops"), ("gallery/", "Gallery")])
        + col("Internships", [("internship/", "Open internships"), ("internship/#interns", "Our interns"), ("ourteam/", "Our team")])
        + col("Help", [("allshops/", "Local shops"), ("aboutus/", "About"), ("contactus/", "Contact us"),
                       ("privacy-policy/", "Privacy policy"), ("terms-of-service/", "Terms of service")])
    )
    return f"""</main>
<footer class="bg-slate-900 text-slate-300 pt-12 pb-24 md:pb-8 mt-12">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-sm">
    <nav aria-label="Footer" class="grid grid-cols-2 lg:grid-cols-4 gap-8">{cols}</nav>
    <div class="mt-10 grid gap-8 border-t border-slate-800 pt-8 md:grid-cols-2">
      <div>
        <p class="text-white font-bold text-lg">HandMadeProjects</p>
        <p class="mt-2 text-slate-400">Engineering, IoT, AI &amp; maker projects for students.</p>
        <p class="mt-3">Since {e(s.get('founded_year') or '2022')} · {stats['projects']} project guides · {stats['workshops']} workshops</p>
        <p class="mt-1 text-slate-400 text-xs">Office hours: {e(s.get('office_hours'))} · Reply: {e(s.get('reply_time'))}</p>
        <p class="mt-3 text-slate-500 text-xs">© 2022–{year}. All rights reserved.</p>
      </div>
      <div>
        <p class="text-white font-semibold mb-3">Contact</p>
        <p class="font-medium text-slate-200">Mr. Atharva Pawar (Founder)</p>
        <p class="text-slate-400"><a href="tel:{PHONE1_TEL}" class="hover:text-white">{PHONE1_DISPLAY}</a> · <a href="{wa_link()}" target="_blank" rel="noopener" class="hover:text-white">WhatsApp</a></p>
        <p class="text-slate-400 mt-1"><a href="tel:{PHONE2_TEL}" class="hover:text-white">{PHONE2_DISPLAY}</a> · <a href="{wa_link(number=WA2)}" target="_blank" rel="noopener" class="hover:text-white">WhatsApp</a> <span class="text-xs">(alt)</span></p>
        <p class="mt-2 font-medium text-slate-200">Mr. Sahil Baikar (Co-Founder)</p>
        <p class="text-slate-400 text-xs">Master's in SoC Design</p>
        <p class="mt-3 text-slate-400 text-xs"><a href="mailto:{EMAIL}" class="hover:text-white">{EMAIL}</a> · <a href="{YOUTUBE}" target="_blank" rel="noopener" class="hover:text-white">YouTube</a> · <a href="{INSTAGRAM}" target="_blank" rel="noopener" class="hover:text-white">Instagram</a></p>
      </div>
    </div>
  </div>
</footer>
<div class="hidden md:flex fixed bottom-5 right-5 z-40 flex-col gap-2">
  <a href="{wa_link()}" target="_blank" rel="noopener" title="WhatsApp {PHONE1_DISPLAY}" aria-label="WhatsApp {PHONE1_DISPLAY}" class="h-11 w-11 rounded-full bg-emerald-600 text-white flex items-center justify-center shadow-lg hover:bg-emerald-700">{ICON_WA}</a>
  <a href="tel:{PHONE1_TEL}" title="Call {PHONE1_DISPLAY}" aria-label="Call {PHONE1_DISPLAY}" class="h-11 w-11 rounded-full bg-brand-600 text-white flex items-center justify-center shadow-lg hover:bg-brand-700">{ICON_PHONE}</a>
</div>
<nav aria-label="Quick actions" class="md:hidden fixed inset-x-0 bottom-0 z-40 border-t border-slate-200 bg-white/95 backdrop-blur">
  <div class="grid h-16 grid-cols-3 gap-2 px-3 py-2 text-sm font-semibold">
    <a href="{wa_link()}" target="_blank" rel="noopener" class="flex items-center justify-center gap-2 rounded-xl bg-emerald-600 text-white">{ICON_WA}WhatsApp</a>
    <a href="tel:{PHONE1_TEL}" class="flex items-center justify-center gap-2 rounded-xl bg-brand-600 text-white">{ICON_PHONE}Call</a>
    <a href="@@/productlist/" class="flex items-center justify-center rounded-xl border border-slate-200 text-slate-800">Browse</a>
  </div>
</nav>
</body>
</html>
"""


def contact_buttons(msg: str = WA_DEFAULT_MSG) -> str:
    return f"""<div class="flex flex-wrap gap-3">
  <a href="{wa_link(msg)}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 rounded-full bg-emerald-600 text-white font-semibold px-5 py-3 hover:bg-emerald-700">{ICON_WA}WhatsApp us</a>
  <a href="tel:{PHONE1_TEL}" class="inline-flex items-center gap-2 rounded-full bg-brand-600 text-white font-semibold px-5 py-3 hover:bg-brand-700">{ICON_PHONE}Call {PHONE1_DISPLAY}</a>
  <a href="{wa_link(msg, WA2)}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 rounded-full border border-emerald-600 text-emerald-700 font-semibold px-5 py-3 hover:bg-emerald-50">{ICON_WA}WhatsApp (alt)</a>
  <a href="tel:{PHONE2_TEL}" class="inline-flex items-center gap-2 rounded-full border border-brand-600 text-brand-700 font-semibold px-5 py-3 hover:bg-brand-50">{ICON_PHONE}Call {PHONE2_DISPLAY}</a>
</div>"""


def breadcrumbs(items: list[tuple[str, str]]) -> str:
    parts = ['<a href="@@/" class="hover:text-brand-700">Home</a>']
    for path, text in items:
        parts.append('<span class="text-slate-300">/</span>')
        parts.append(f'<a href="@@/{path}" class="hover:text-brand-700">{text}</a>' if path is not None
                     else f'<span class="text-slate-700">{text}</span>')
    return f'<nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-2 text-sm text-slate-500 mb-6">{"".join(parts)}</nav>'


def container(inner: str) -> str:
    return f'<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">{inner}</div>'


def chip(text: str, tone: str = "slate") -> str:
    return f'<span class="inline-flex items-center rounded-full bg-{tone}-50 text-{tone}-700 border border-{tone}-100 px-2.5 py-0.5 text-xs font-medium">{text}</span>'


# ---------------------------------------------------------------- writer
class Site:
    def __init__(self, settings: dict, stats: dict):
        self.settings = settings
        self.stats = stats
        self.urls: list[str] = []

    def write(self, path: str, title: str, desc: str, body: str, active: str = "",
              og_image: str = "", is_404: bool = False):
        """path: '' for home, 'workshops/' for a folder page."""
        canonical = SITE_URL + path
        page = (HEAD.format(title=e(title), desc=e(desc)[:300], canonical=canonical,
                            og_image=og_image or SITE_URL + "assets/logo-512.png")
                + header(active) + body + footer(self.settings, self.stats))
        if is_404:
            prefix = BASE_PATH
            target = OUT / "404.html"
        else:
            depth = path.count("/")
            prefix = "../" * depth
            target = OUT / path / "index.html"
            self.urls.append(canonical)
        page = page.replace('href="@@/"', f'href="{prefix or "./"}"').replace("@@/", prefix)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")


# ---------------------------------------------------------------- data
def load(db_path: Path) -> dict:
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    q = lambda sql: [dict(r) for r in con.execute(sql)]  # noqa: E731

    projects = []
    for slug, _, _, _ in CATEGORIES:
        for r in q(f"SELECT * FROM mainapp_project_{slug} ORDER BY prodid"):
            r["cat"] = slug
            r["slug"] = slugify(r["productname"], "project")
            r["path"] = f"productinfo/{slug}/{r['prodid']}-{r['slug']}/"
            projects.append(r)

    settings = (q("SELECT * FROM mainapp_sitesettings LIMIT 1") or [{}])[0]
    data = {
        "projects": projects,
        "workshops": q("SELECT * FROM mainapp_workshop WHERE is_published=1 ORDER BY sort_order, title"),
        "shops": q("SELECT * FROM mainapp_businesswebinfo WHERE is_visible=1 ORDER BY bid"),
        "opportunities": q("SELECT * FROM mainapp_internopportunity WHERE is_visible=1 ORDER BY opid"),
        "interns": q("SELECT * FROM mainapp_interndetails ORDER BY internid"),
        "team": q("SELECT * FROM mainapp_teammember ORDER BY devid"),
        "slides": q("SELECT * FROM mainapp_homeimgs WHERE imgtitle NOT IN ('', '*') "
                    "AND imglink NOT IN ('', '*') ORDER BY timestamp DESC"),
        "settings": settings,
    }
    for w in data["workshops"]:
        w["path"] = f"workshops/{w['slug']}/"
    for s in data["shops"]:
        s["path"] = f"shop/{slugify(s['bname'], 'shop') if not re.fullmatch(r'[A-Za-z0-9_-]+', s['bname']) else s['bname']}/"
    for i in data["interns"]:
        i["path"] = f"internship/profile/{i['internid']}-{slugify(i['name'], 'intern')}/"
    con.close()
    return data


# ---------------------------------------------------------------- cards
def project_card(p: dict) -> str:
    img = img_src(p["mainimgbasetxt"])
    meta = []
    if not blank(p.get("difficulty")):
        meta.append(chip(e(p["difficulty"]).title(), "brand"))
    if not blank(p.get("est_time_hours")):
        meta.append(chip(e(p["est_time_hours"])))
    return f"""<a href="@@/{p['path']}" class="group flex flex-col rounded-2xl border border-slate-200 bg-white overflow-hidden hover:border-brand-300 hover:shadow-md transition">
  <div class="aspect-[4/3] bg-slate-100 overflow-hidden">{f'<img src="{e(img)}" alt="{e(p["productname"])}" loading="lazy" class="h-full w-full object-cover group-hover:scale-105 transition">' if img else ''}</div>
  <div class="p-4 flex flex-col flex-1">
    <span class="text-[10px] font-bold uppercase tracking-wider text-brand-600">{CAT_LABEL[p['cat']]}</span>
    <h3 class="font-semibold text-slate-900 mt-1 leading-snug">{e(p['productname'])}</h3>
    <p class="text-sm text-slate-500 mt-1 line-clamp-2">{e(p['highlighttitle'])}</p>
    <div class="mt-auto pt-3 flex flex-wrap gap-1.5">{''.join(meta)}</div>
  </div>
</a>"""


def grid(cards: list[str]) -> str:
    return f'<div class="grid gap-5 grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">{"".join(cards)}</div>'


def workshop_card(w: dict) -> str:
    aud = " · ".join(label(a) for a in split_csv(w["audience"]))
    return f"""<a href="@@/{w['path']}" class="group flex flex-col rounded-2xl border border-slate-200 bg-white overflow-hidden hover:border-brand-300 hover:shadow-md transition">
  <div class="aspect-[16/9] bg-slate-100 overflow-hidden"><img src="@@/assets/workshops/{e(w['slug'])}-640.webp" alt="{e(w['title'])}" loading="lazy" class="h-full w-full object-cover group-hover:scale-105 transition"></div>
  <div class="p-4 flex flex-col flex-1">
    <span class="text-[10px] font-bold uppercase tracking-wider text-brand-600">{aud} · {e(w['duration_minutes'])} min</span>
    <h3 class="font-semibold text-slate-900 mt-1 leading-snug">{e(w['title'])}</h3>
    <p class="text-sm text-slate-500 mt-1 line-clamp-2">{e(w['tagline'])}</p>
  </div>
</a>"""


def section_title(title: str, sub: str = "", link: tuple[str, str] | None = None, anchor: str = "") -> str:
    more = f'<a href="@@/{link[0]}" class="text-sm font-semibold text-brand-600 hover:text-brand-700 shrink-0">{link[1]} →</a>' if link else ""
    return f"""<div {f'id="{anchor}"' if anchor else ''} class="flex items-end justify-between gap-4 mb-6 scroll-mt-24">
  <div><h2 class="text-2xl font-bold text-slate-900">{title}</h2>{f'<p class="text-slate-500 text-sm mt-1">{sub}</p>' if sub else ''}</div>{more}
</div>"""


# ---------------------------------------------------------------- pages
def page_home(site: Site, d: dict):
    projects, workshops = d["projects"], d["workshops"]
    by_cat = {c[0]: [p for p in projects if p["cat"] == c[0]] for c in CATEGORIES}
    featured = []
    for slug, *_ in CATEGORIES:
        rows = by_cat[slug]
        pick = next((p for p in rows if str(p.get("featured")) == "1"), rows[-1] if rows else None)
        if pick:
            featured.append(project_card(pick))
    tiles = "".join(
        f"""<a href="@@/productinfo/{slug}/" class="group rounded-2xl border border-slate-200 bg-white p-4 hover:border-brand-300 hover:shadow-md transition text-center">
  <div class="mx-auto h-12 w-12 rounded-xl bg-{tone}-50 text-{tone}-600 flex items-center justify-center group-hover:bg-{tone}-500 group-hover:text-white transition text-xl font-bold">{short}</div>
  <p class="mt-3 text-sm font-semibold text-slate-900">{lbl}</p><p class="text-xs text-slate-500">{len(by_cat[slug])} guides</p></a>"""
        for slug, lbl, tone, short in CATEGORIES if by_cat[slug])
    steps = [("Pick", "a project, workshop or service"), ("Message on WhatsApp", "tell us what you need"),
             ("We confirm", "scope, date and what's included"),
             ("Build or attend", f"with {e(d['settings'].get('support_days') or 30)} days of WhatsApp support")]
    how = "".join(f"""<li class="flex items-start gap-3"><span class="h-8 w-8 shrink-0 rounded-full bg-brand-600 text-white font-bold flex items-center justify-center">{i}</span>
  <span><span class="block font-semibold text-slate-900">{a}</span><span class="text-sm text-slate-500">{b}</span></span></li>"""
                  for i, (a, b) in enumerate(steps, 1))
    sw = "https://raw.githubusercontent.com/AtharvaPawar456/hmp_assets/refs/heads/main/assets/homepageimg/SoftwareAi-projects.png"
    hw = "https://raw.githubusercontent.com/AtharvaPawar456/hmp_assets/refs/heads/main/assets/homepageimg/IoT-hardware-kits.png"
    body = f"""
<section class="relative overflow-hidden">
  <div class="absolute inset-0 bg-gradient-to-br from-brand-50 via-white to-violet-50"></div>
  <div class="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 md:py-24 grid lg:grid-cols-2 gap-12 items-center">
    <div>
      <p class="inline-flex items-center gap-2 rounded-full bg-white border border-slate-200 px-3 py-1 text-xs font-semibold text-brand-700 shadow-sm mb-5"><span class="h-1.5 w-1.5 rounded-full bg-emerald-500"></span>Engineering · IoT · AI · Student projects</p>
      <h1 class="text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight text-slate-900 leading-[1.1]">Learn to build real projects.<br><span class="text-transparent bg-clip-text bg-gradient-to-r from-brand-600 to-violet-600">Master your domain.</span></h1>
      <p class="mt-5 text-lg text-slate-600 max-w-xl">Step-by-step guides across software, hardware, IoT &amp; AI for students and makers — with source code, explanations, and mentoring, so you build it yourself and actually understand it.</p>
      <div class="mt-8 flex flex-wrap gap-3">
        <a href="@@/college/" class="rounded-full bg-brand-600 text-white font-semibold px-6 py-3 shadow-lg shadow-brand-600/25 hover:bg-brand-700">College projects</a>
        <a href="@@/school/" class="rounded-full bg-white border border-slate-200 text-slate-700 font-semibold px-6 py-3 hover:border-brand-300 hover:text-brand-700">School projects</a>
        <a href="@@/productlist/" class="rounded-full bg-white border border-slate-200 text-slate-700 font-semibold px-6 py-3 hover:border-brand-300 hover:text-brand-700">All guides</a>
      </div>
      <dl class="mt-10 grid grid-cols-3 gap-4 max-w-md">
        <div><dt class="text-2xl font-bold text-slate-900">{site.stats['projects']}</dt><dd class="text-xs text-slate-500">Project guides</dd></div>
        <div><dt class="text-2xl font-bold text-slate-900">{site.stats['categories']}</dt><dd class="text-xs text-slate-500">Domains</dd></div>
        <div><dt class="text-2xl font-bold text-slate-900">1:1</dt><dd class="text-xs text-slate-500">Mentoring support</dd></div>
      </dl>
    </div>
    <div class="grid grid-cols-2 gap-4">
      <a href="@@/productinfo/software/" class="col-span-2 sm:col-span-1 rounded-2xl bg-white border border-slate-200 shadow-xl shadow-slate-200/60 overflow-hidden hover:-translate-y-1 transition">
        <img src="{cdn(sw)}" alt="Software &amp; AI projects" class="aspect-[4/3] w-full object-cover">
        <div class="p-4"><span class="text-[10px] font-bold uppercase tracking-wider text-brand-600">Software</span><h3 class="font-semibold text-slate-900 mt-1">Software &amp; AI projects</h3><p class="text-sm text-slate-500 mt-1">Django, ML, SaaS &amp; blockchain guides you build step by step.</p></div>
      </a>
      <a href="@@/productinfo/hardware/" class="col-span-2 sm:col-span-1 sm:mt-8 rounded-2xl bg-white border border-slate-200 shadow-xl shadow-slate-200/60 overflow-hidden hover:-translate-y-1 transition">
        <img src="{cdn(hw)}" alt="IoT &amp; hardware kits" class="aspect-[4/3] w-full object-cover">
        <div class="p-4"><span class="text-[10px] font-bold uppercase tracking-wider text-orange-600">Hardware</span><h3 class="font-semibold text-slate-900 mt-1">IoT &amp; hardware kits</h3><p class="text-sm text-slate-500 mt-1">ESP32, Arduino, sensors, smart systems.</p></div>
      </a>
      <div class="col-span-2 rounded-2xl bg-slate-900 text-white p-5 flex items-center justify-between gap-4">
        <div><p class="text-sm text-slate-300">Need a mentor?</p><p class="font-semibold">Get 1:1 doubt-solving &amp; code reviews.</p></div>
        <a href="@@/contactus/" class="shrink-0 rounded-full bg-white text-slate-900 text-sm font-semibold px-4 py-2 hover:bg-brand-50">Get mentorship</a>
      </div>
    </div>
  </div>
</section>

<section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
  <div class="rounded-3xl border border-slate-200 bg-white p-6 sm:p-8">
    <h2 class="text-xl font-bold text-slate-900 mb-5">How it works</h2>
    <ol class="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">{how}</ol>
  </div>
</section>

<section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
  {section_title("Browse by domain", "Pick a domain to see every guide in it.", ("productlist/", "View all"))}
  <div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-7 gap-3">{tiles}</div>
</section>

<section class="bg-white border-y border-slate-100 py-14 mt-8">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    {section_title("Featured guides", "One pick from each category.", ("productlist/", "All guides"))}
    {grid(featured)}
  </div>
</section>

<section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-14">
  {section_title("Workshops for colleges &amp; schools", "Hands-on sessions we run on campus.", ("workshops/", "All workshops"))}
  {grid([workshop_card(w) for w in workshops[:4]])}
</section>

<section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-4">
  <div class="rounded-3xl border border-brand-100 bg-gradient-to-r from-brand-50 to-violet-50 px-6 py-8 sm:px-10 flex flex-col lg:flex-row items-center justify-between gap-6">
    <div class="text-center lg:text-left">
      <p class="text-xs font-bold uppercase tracking-wider text-brand-600 mb-1">Talk to us directly</p>
      <h2 class="text-xl sm:text-2xl font-bold text-slate-900">Contact us via Call / WhatsApp for any query or for mentoring</h2>
      <p class="mt-2 text-slate-600 font-semibold">{PHONE1_DISPLAY} · {PHONE2_DISPLAY} <span class="text-xs text-slate-400">(alt)</span></p>
    </div>
    {contact_buttons()}
  </div>
</section>
"""
    site.write("", "Engineering & School Project Guides | HandMadeProjects",
               "HandMadeProjects gives you step-by-step guides, source code, and mentoring across engineering, IoT, "
               "AI/ML, web development and blockchain — so you build your own projects and understand every part of them.",
               body, active="")


def page_productlist(site: Site, d: dict):
    projects = d["projects"]
    chips = "".join(
        f'<a href="#{slug}" class="rounded-full border border-slate-200 bg-white px-4 py-1.5 text-sm font-medium hover:border-brand-300 hover:text-brand-700">{lbl} <span class="text-slate-400">{sum(p["cat"] == slug for p in projects)}</span></a>'
        for slug, lbl, *_ in CATEGORIES if any(p["cat"] == slug for p in projects))
    sections = ""
    for slug, lbl, *_ in CATEGORIES:
        rows = [p for p in projects if p["cat"] == slug]
        if rows:
            sections += f'<section class="mt-12">{section_title(f"{lbl} projects", f"{len(rows)} guides", (f"productinfo/{slug}/", "Only " + lbl), anchor=slug)}{grid([project_card(p) for p in rows])}</section>'
    body = container(f"""{breadcrumbs([(None, "All projects")])}
<h1 class="text-3xl font-extrabold text-slate-900">All project guides</h1>
<p class="mt-2 text-slate-600">{len(projects)} step-by-step guides across {site.stats['categories']} domains. Jump to a domain:</p>
<div class="mt-5 flex flex-wrap gap-2">{chips}</div>
{sections}""")
    site.write("productlist/", "All Project Guides | HandMadeProjects",
               "Browse every HandMadeProjects guide: software, hardware/IoT, electrical, mechanical, simulation, science and craft projects.",
               body, active="productlist/")

    for slug, lbl, *_ in CATEGORIES:
        rows = [p for p in projects if p["cat"] == slug]
        if not rows:
            continue
        body = container(f"""{breadcrumbs([("productlist/", "All projects"), (None, lbl)])}
<h1 class="text-3xl font-extrabold text-slate-900">{lbl} projects</h1>
<p class="mt-2 mb-8 text-slate-600">{len(rows)} guides.</p>
{grid([project_card(p) for p in rows])}""")
        site.write(f"productinfo/{slug}/", f"{lbl} Project Guides | HandMadeProjects",
                   f"{lbl} project guides from HandMadeProjects — step by step, with source code and mentoring.",
                   body, active="productlist/")


def page_project(site: Site, d: dict, p: dict, related: list[dict]):
    img = img_src(p["mainimgbasetxt"])
    facts = []
    for key, name in (("difficulty", "Difficulty"), ("est_time_hours", "Build time")):
        if not blank(p.get(key)):
            facts.append((name, e(p[key]).title() if key == "difficulty" else e(p[key])))
    if split_csv(p.get("audience")):
        facts.append(("For", ", ".join(label(a) for a in split_csv(p["audience"]))))
    if split_csv(p.get("levels")):
        facts.append(("Level", ", ".join(label(a) for a in split_csv(p["levels"]))))
    if split_csv(p.get("branches")):
        facts.append(("Branches", ", ".join(label(a) for a in split_csv(p["branches"]))))
    facts.append(("Type", "Premium guide (with 1:1 mentoring)" if str(p.get("is_premium")) == "1" else "Free guide"))
    facts_html = "".join(f'<div class="flex justify-between gap-4 py-2 border-b border-slate-100 last:border-0"><dt class="text-slate-500">{k}</dt><dd class="text-right font-medium text-slate-800">{v}</dd></div>' for k, v in facts)
    tags = "".join(chip(e(t)) for t in split_csv(p.get("prodtags"))[:12])

    gallery = [(l, u) for l, u in media_list(p.get("gallery")) if is_image(u)]
    gallery_html = ""
    if gallery:
        gallery_html = '<section class="mt-10"><h2 class="text-xl font-bold text-slate-900 mb-4">Gallery</h2><div class="grid grid-cols-2 md:grid-cols-3 gap-4">' + "".join(
            f'<a href="{e(u)}" target="_blank" rel="noopener" class="block rounded-xl overflow-hidden border border-slate-200 bg-white"><img src="{e(u)}" alt="{e(l) or e(p["productname"])}" loading="lazy" class="w-full aspect-[4/3] object-cover"><span class="block px-3 py-2 text-xs text-slate-600">{e(l)}</span></a>'
            for l, u in gallery) + "</div></section>"
    links = [(l or "Document", u) for l, u in media_list(p.get("documents"))]
    links += [(l or "Video", u) for l, u in media_list(p.get("ytlinks"))]
    links += [(l or "Component", u) for l, u in media_list(p.get("components"))]
    links_html = ""
    if links:
        links_html = '<section class="mt-10"><h2 class="text-xl font-bold text-slate-900 mb-4">Documents &amp; links</h2><ul class="space-y-2">' + "".join(
            f'<li><a href="{e(u)}" target="_blank" rel="noopener" class="text-brand-700 hover:underline">{e(l)}</a></li>' for l, u in links) + "</ul></section>"
    info = "" if blank(p.get("prodinfo")) else str(p["prodinfo"])  # trusted HTML from the site's own DB
    msg = f"Hi HandMadeProjects, I'm interested in the project guide: {p['productname']} ({CAT_LABEL[p['cat']]}, ID {p['prodid']})."
    rel = f'<section class="mt-14">{section_title(f"More {CAT_LABEL[p["cat"]]} projects", link=(f"productinfo/{p["cat"]}/", "View all"))}{grid([project_card(r) for r in related])}</section>' if related else ""

    body = container(f"""{breadcrumbs([("productlist/", "All projects"), (f"productinfo/{p['cat']}/", CAT_LABEL[p['cat']]), (None, e(p['productname']))])}
<div class="grid lg:grid-cols-5 gap-8">
  <div class="lg:col-span-3">
    <div class="rounded-2xl overflow-hidden border border-slate-200 bg-white">{f'<img src="{e(img)}" alt="{e(p["productname"])}" class="w-full object-cover">' if img else ''}</div>
  </div>
  <div class="lg:col-span-2">
    <span class="text-xs font-bold uppercase tracking-wider text-brand-600">{CAT_LABEL[p['cat']]} project</span>
    <h1 class="mt-1 text-3xl font-extrabold text-slate-900 leading-tight">{e(p['productname'])}</h1>
    <p class="mt-3 text-lg text-slate-600">{e(p['highlighttitle'])}</p>
    <dl class="mt-6 rounded-2xl border border-slate-200 bg-white px-5 py-3 text-sm">{facts_html}</dl>
    <div class="mt-6 rounded-2xl bg-slate-900 text-white p-5">
      <p class="font-semibold">Want this guide, source code or mentoring?</p>
      <p class="text-sm text-slate-300 mt-1">Message us on WhatsApp — the project name is filled in for you.</p>
      <div class="mt-4 flex flex-wrap gap-3">
        <a href="{wa_link(msg)}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 rounded-full bg-emerald-500 text-white font-semibold px-5 py-2.5 hover:bg-emerald-600">{ICON_WA}WhatsApp</a>
        <a href="tel:{PHONE1_TEL}" class="inline-flex items-center gap-2 rounded-full bg-white text-slate-900 font-semibold px-5 py-2.5 hover:bg-brand-50">{ICON_PHONE}Call</a>
      </div>
    </div>
  </div>
</div>
{f'<div class="mt-8 flex flex-wrap gap-2">{tags}</div>' if tags else ''}
{f'<section class="mt-8 rounded-2xl border border-slate-200 bg-white p-6 overflow-x-auto">{info}</section>' if info else ''}
{gallery_html}
{links_html}
{rel}""")
    site.write(p["path"], f"{p['productname']} | {CAT_LABEL[p['cat']]} Project Guide | HandMadeProjects",
               blank(p["highlighttitle"]) and p["productname"] or p["highlighttitle"],
               body, active="productlist/", og_image=img if img.startswith("http") else "")


def page_audience(site: Site, d: dict, audience: str):
    rows = [p for p in d["projects"] if audience in split_csv(p.get("audience"))]
    if audience == "college":
        keys, field = COLLEGE_BRANCHES, "branches"
        title, intro = "College projects", "Engineering and diploma project guides, grouped by branch."
    else:
        keys, field = SCHOOL_LEVELS, "levels"
        title, intro = "School projects", "Science, craft and coding projects for school students, grouped by class."
    groups = []
    for k in keys:
        g = [p for p in rows if k in split_csv(p.get(field))]
        if g:
            groups.append((k, label(k), g))
    other = [p for p in rows if not any(k in split_csv(p.get(field)) for k in keys)]
    if other:
        groups.append(("other", "More projects", other))
    chips = "".join(f'<a href="#{k}" class="rounded-full border border-slate-200 bg-white px-4 py-1.5 text-sm font-medium hover:border-brand-300 hover:text-brand-700">{lbl} <span class="text-slate-400">{len(g)}</span></a>' for k, lbl, g in groups)
    sections = "".join(f'<section class="mt-12">{section_title(lbl, f"{len(g)} guides", anchor=k)}{grid([project_card(p) for p in g])}</section>' for k, lbl, g in groups)
    other_hub = ("school/", "School projects") if audience == "college" else ("college/", "College projects")
    body = container(f"""{breadcrumbs([(None, title)])}
<div class="flex flex-wrap items-end justify-between gap-4">
  <div><h1 class="text-3xl font-extrabold text-slate-900">{title}</h1><p class="mt-2 text-slate-600">{intro} {len(rows)} guides in total.</p></div>
  <a href="@@/{other_hub[0]}" class="text-sm font-semibold text-brand-600 hover:text-brand-700">{other_hub[1]} →</a>
</div>
<div class="mt-5 flex flex-wrap gap-2">{chips}</div>
{sections}""")
    site.write(f"{audience}/", f"{title} | HandMadeProjects", intro, body, active="productlist/")


def page_workshops(site: Site, d: dict):
    ws = d["workshops"]
    groups = [(a, [w for w in ws if a in split_csv(w["audience"])]) for a in ("college", "school")]
    sections = "".join(
        f'<section class="mt-10">{section_title(f"For {label(a).lower()}s", f"{len(g)} workshops", anchor=a)}{grid([workshop_card(w) for w in g])}</section>'
        for a, g in groups if g)
    s = d["settings"]
    body = container(f"""{breadcrumbs([(None, "Workshops")])}
<h1 class="text-3xl font-extrabold text-slate-900">Workshops for colleges &amp; schools</h1>
<p class="mt-2 text-slate-600 max-w-3xl">Hands-on, on-campus sessions where every team builds something that works. {len(ws)} workshops — message us to book one for your institution.</p>
<p class="mt-1 text-sm text-slate-500">{e(s.get('workshop_reschedule'))}</p>
<div class="mt-5">{contact_buttons("Hi HandMadeProjects, I'd like to book a workshop for our institution.")}</div>
{sections}""")
    site.write("workshops/", "Workshops for Colleges & Schools | HandMadeProjects",
               "Hands-on IoT, AI, coding, electronics and science workshops for colleges and schools.", body, active="workshops/")

    for w in ws:
        def ul(items):
            return '<ul class="list-disc pl-5 space-y-1 text-slate-700">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"

        def block(title, inner):
            return f'<section class="rounded-2xl border border-slate-200 bg-white p-6"><h2 class="text-lg font-bold text-slate-900 mb-3">{title}</h2>{inner}</section>' if inner else ""
        modules = jlist(w["modules"])
        mod_html = "".join(
            f'<li class="py-3 border-b border-slate-100 last:border-0"><div class="flex justify-between gap-4"><span class="font-semibold text-slate-900">{e(m.get("title"))}</span><span class="text-sm text-slate-500 shrink-0">{e(m.get("duration_min"))} min</span></div>'
            + (ul(m.get("topics") or []) if m.get("topics") else "") + "</li>"
            for m in modules if isinstance(m, dict))
        lab = jlist(w["hands_on_lab"])
        lab_html = f'<p class="font-semibold text-slate-900">{e(lab.get("title"))}</p><p class="mt-1 text-slate-700">{e(lab.get("description"))}</p>' if isinstance(lab, dict) and lab else ""
        faq = "".join(f'<details class="py-2 border-b border-slate-100 last:border-0"><summary class="cursor-pointer font-medium text-slate-900">{e(f.get("q"))}</summary><p class="mt-2 text-slate-700">{e(f.get("a"))}</p></details>'
                      for f in jlist(w["faq"]) if isinstance(f, dict))
        facts = [("Duration", f"{e(w['duration_minutes'])} minutes"),
                 ("For", ", ".join(label(a) for a in split_csv(w["audience"]))),
                 ("Levels", ", ".join(label(a) for a in split_csv(w["levels"]))),
                 ("Mode", ", ".join(label(m) for m in jlist(w["mode"]))),
                 ("Batch size", f"{e(w['batch_min'])}–{e(w['batch_max'])} students")]
        if split_csv(w.get("branches")):
            facts.insert(3, ("Branches", ", ".join(label(a) for a in split_csv(w["branches"]))))
        facts_html = "".join(f'<div class="flex justify-between gap-4 py-2 border-b border-slate-100 last:border-0"><dt class="text-slate-500">{k}</dt><dd class="text-right font-medium text-slate-800">{v}</dd></div>' for k, v in facts if v)
        msg = f"Hi HandMadeProjects, I'd like to book the workshop: {w['title']}."
        body = container(f"""{breadcrumbs([("workshops/", "Workshops"), (None, e(w['title']))])}
<div class="grid lg:grid-cols-5 gap-8">
  <div class="lg:col-span-3"><img src="@@/assets/workshops/{e(w['slug'])}-640.webp" alt="{e(w['title'])}" class="w-full rounded-2xl border border-slate-200 object-cover aspect-[16/9]"></div>
  <div class="lg:col-span-2">
    <span class="text-xs font-bold uppercase tracking-wider text-brand-600">Workshop</span>
    <h1 class="mt-1 text-3xl font-extrabold text-slate-900 leading-tight">{e(w['title'])}</h1>
    <p class="mt-3 text-lg text-slate-600">{e(w['tagline'])}</p>
    <dl class="mt-6 rounded-2xl border border-slate-200 bg-white px-5 py-3 text-sm">{facts_html}</dl>
  </div>
</div>
<div class="mt-8 grid lg:grid-cols-3 gap-6">
  <div class="lg:col-span-2 space-y-6">
    {block("Overview", f'<p class="text-slate-700">{e(w["overview"])}</p>' if not blank(w["overview"]) else "")}
    {block("Session plan", f'<ol>{mod_html}</ol>' if mod_html else "")}
    {block("Hands-on lab", lab_html)}
    {block("What students build", ul(jlist(w["what_students_build"])) if jlist(w["what_students_build"]) else "")}
    {block("Learning outcomes", ul(jlist(w["learning_outcomes"])) if jlist(w["learning_outcomes"]) else "")}
    {block("FAQ", faq)}
  </div>
  <div class="space-y-6">
    <section class="rounded-2xl bg-slate-900 text-white p-5"><p class="font-semibold">Book this workshop</p><p class="text-sm text-slate-300 mt-1">Message us — the workshop name is filled in.</p>
      <div class="mt-4 flex flex-wrap gap-3"><a href="{wa_link(msg)}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 rounded-full bg-emerald-500 text-white font-semibold px-5 py-2.5 hover:bg-emerald-600">{ICON_WA}WhatsApp</a>
      <a href="tel:{PHONE1_TEL}" class="inline-flex items-center gap-2 rounded-full bg-white text-slate-900 font-semibold px-5 py-2.5">{ICON_PHONE}Call</a></div></section>
    {block("Prerequisites", ul(jlist(w["prerequisites"])) if jlist(w["prerequisites"]) else "")}
    {block("Take home", ul(jlist(w["take_home"])) if jlist(w["take_home"]) else "")}
    {block("Tools &amp; software", ul(jlist(w["tools_software"])) if jlist(w["tools_software"]) else "")}
    {block("Hardware kit per team", ul(jlist(w["hardware_kit_per_team"])) if jlist(w["hardware_kit_per_team"]) else "")}
    {block("What the institution provides", ul(jlist(w["institution_requirements"])) if jlist(w["institution_requirements"]) else "")}
  </div>
</div>""")
        site.write(w["path"], f"{w['title']} | Workshop | HandMadeProjects", w["tagline"] or w["title"], body,
                   active="workshops/")


def page_shops(site: Site, d: dict):
    shops = d["shops"]

    def main_img(s):
        imgs = media_list(s["bmainimg"])
        return imgs[0][1] if imgs else ""
    cards = [f"""<a href="@@/{s['path']}" class="group flex flex-col rounded-2xl border border-slate-200 bg-white overflow-hidden hover:border-brand-300 hover:shadow-md transition">
  <div class="aspect-[4/3] bg-slate-100 overflow-hidden">{f'<img src="{e(main_img(s))}" alt="{e(s["bname"])}" loading="lazy" class="h-full w-full object-cover group-hover:scale-105 transition">' if main_img(s) else ''}</div>
  <div class="p-4"><span class="text-[10px] font-bold uppercase tracking-wider text-brand-600">{e(s['bcat'])}</span>
  <h3 class="font-semibold text-slate-900 mt-1">{e(s['bname']).replace('-', ' ')}</h3><p class="text-sm text-slate-500 mt-1 line-clamp-2">{e(s['bhighlight'])}</p></div></a>""" for s in shops]
    body = container(f"""{breadcrumbs([(None, "Shops")])}
<h1 class="text-3xl font-extrabold text-slate-900">Local shops directory</h1>
<p class="mt-2 mb-8 text-slate-600">Local businesses we've built websites for and recommend.</p>
{grid(cards)}""")
    site.write("allshops/", "Local Shops Directory | HandMadeProjects",
               "Local businesses listed on HandMadeProjects.", body, active="allshops/")

    for s in shops:
        img = main_img(s)
        gallery = [u for _, u in media_list(s["bgallery"]) if is_image(u)]
        owners = [u for _, u in media_list(s["bownerimgs"]) if is_image(u)]
        web = [u for _, u in media_list(s["bweblinks"])]
        yt = [u for _, u in media_list(s["bytlinks"])]
        tags = "".join(chip(e(t)) for t in split_csv(s["btags"]))
        imgs = lambda urls: '<div class="grid grid-cols-2 md:grid-cols-3 gap-4">' + "".join(  # noqa: E731
            f'<a href="{e(u)}" target="_blank" rel="noopener"><img src="{e(u)}" alt="{e(s["bname"])} photo" loading="lazy" class="w-full aspect-[4/3] object-cover rounded-xl border border-slate-200"></a>' for u in urls) + "</div>"
        linklist = lambda title, urls: f'<section class="mt-8"><h2 class="text-xl font-bold text-slate-900 mb-3">{title}</h2><ul class="space-y-1">' + "".join(  # noqa: E731
            f'<li><a href="{e(u)}" target="_blank" rel="noopener" class="text-brand-700 hover:underline break-all">{e(u)}</a></li>' for u in urls) + "</ul></section>" if urls else ""
        info = "" if blank(s["binfo"]) else str(s["binfo"])
        name = e(s["bname"]).replace("-", " ")
        body = container(f"""{breadcrumbs([("allshops/", "Shops"), (None, name)])}
<div class="grid lg:grid-cols-5 gap-8">
  <div class="lg:col-span-3">{f'<img src="{e(img)}" alt="{name}" class="w-full rounded-2xl border border-slate-200 object-cover">' if img else ''}</div>
  <div class="lg:col-span-2">
    <span class="text-xs font-bold uppercase tracking-wider text-brand-600">{e(s['bcat'])}</span>
    <h1 class="mt-1 text-3xl font-extrabold text-slate-900">{name}</h1>
    <p class="mt-3 text-lg text-slate-600">{e(s['bhighlight'])}</p>
    <div class="mt-4 flex flex-wrap gap-2">{tags}</div>
  </div>
</div>
{f'<section class="mt-8 rounded-2xl border border-slate-200 bg-white p-6 prose max-w-none">{info}</section>' if info else ''}
{f'<section class="mt-8"><h2 class="text-xl font-bold text-slate-900 mb-3">Gallery</h2>{imgs(gallery)}</section>' if gallery else ''}
{f'<section class="mt-8"><h2 class="text-xl font-bold text-slate-900 mb-3">Owners</h2>{imgs(owners)}</section>' if owners else ''}
{linklist("Website &amp; links", web)}
{linklist("Videos", yt)}""")
        site.write(s["path"], f"{name} | Shops | HandMadeProjects", s["bhighlight"] or name, body,
                   active="allshops/", og_image=img)


def person_card(name, role, sub, photo, href="") -> str:
    tag = "a" if href else "div"
    attr = f' href="@@/{href}"' if href else ""
    pic = (f'<img src="{e(photo)}" alt="{e(name)}" loading="lazy" class="h-24 w-24 rounded-full object-cover mx-auto border-4 border-brand-50">'
           if photo else f'<div class="h-24 w-24 rounded-full mx-auto bg-brand-100 text-brand-700 text-3xl font-bold flex items-center justify-center">{e(name)[:1]}</div>')
    return f"""<{tag}{attr} class="block rounded-2xl border border-slate-200 bg-white p-6 text-center hover:border-brand-300 hover:shadow-md transition">
  {pic}<h3 class="mt-4 font-semibold text-slate-900">{e(name)}</h3><p class="text-sm text-brand-700">{e(role)}</p><p class="mt-2 text-sm text-slate-500">{e(sub)}</p></{tag}>"""


def social(linkedin, github) -> str:
    out = []
    if not blank(linkedin):
        out.append(f'<a href="{e(linkedin)}" target="_blank" rel="noopener" class="text-brand-700 hover:underline">LinkedIn</a>')
    if not blank(github):
        out.append(f'<a href="{e(github)}" target="_blank" rel="noopener" class="text-brand-700 hover:underline">GitHub</a>')
    return " · ".join(out)


def page_internships(site: Site, d: dict):
    ops = d["opportunities"]
    op_cards = "".join(f"""<article class="rounded-2xl border border-slate-200 bg-white p-5 flex flex-col">
  <div class="flex flex-wrap gap-1.5">{chip(e(o['track']), 'brand')}{chip(e(o['mode']))}{chip(e(o['duration']))}</div>
  <h3 class="mt-3 font-semibold text-slate-900">{e(o['title'])}</h3>
  <p class="mt-1 text-sm text-slate-600">{e(o['description'])}</p>
  <p class="mt-3 text-sm"><span class="text-slate-500">Skills:</span> {e(o['skills'])}</p>
  <p class="mt-1 text-sm"><span class="text-slate-500">Stipend:</span> {e(o['stipend'])}</p>
  {f'<p class="mt-1 text-sm"><span class="text-slate-500">Apply by:</span> {e(o["apply_by"])}</p>' if not blank(o.get("apply_by")) else ''}
  <a href="{wa_link(f"Hi HandMadeProjects, I'd like to apply for the internship: {o['title']}.")}" target="_blank" rel="noopener" class="mt-4 inline-flex items-center justify-center gap-2 rounded-full bg-emerald-600 text-white font-semibold px-4 py-2 text-sm hover:bg-emerald-700">{ICON_WA}Apply on WhatsApp</a>
</article>""" for o in ops)
    interns = "".join(person_card(i["name"], i["role"], i["experience"], img_src(i["photo_base64"]), i["path"]) for i in d["interns"])
    body = container(f"""{breadcrumbs([(None, "Internships")])}
<h1 class="text-3xl font-extrabold text-slate-900">Internships</h1>
<p class="mt-2 text-slate-600 max-w-3xl">Work on real HandMadeProjects products and guides. Pick an opening and apply on WhatsApp.</p>
<section class="mt-10">{section_title("Open internships", f"{len(ops)} openings", anchor="opportunities")}
<div class="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">{op_cards}</div></section>
<section class="mt-14">{section_title("Our interns", anchor="interns")}
<div class="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">{interns}</div></section>""")
    site.write("internship/", "Internships | HandMadeProjects",
               "Internship openings at HandMadeProjects in software, hardware, AI and more.", body, active="internship/")

    for i in d["interns"]:
        info = "" if blank(i["metadata"]) else str(i["metadata"])
        cert = "" if blank(i.get("certificatelink")) else f'<a href="{e(i["certificatelink"])}" target="_blank" rel="noopener" class="text-brand-700 hover:underline">Certificate</a>'
        body = container(f"""{breadcrumbs([("internship/", "Internships"), (None, e(i['name']))])}
<div class="max-w-3xl mx-auto">
  {person_card(i['name'], i['role'], i['experience'], img_src(i['photo_base64']))}
  <p class="mt-4 text-center text-sm">{" · ".join(x for x in (social(i['linkedin_url'], i['github_url']), cert) if x)}</p>
  {f'<section class="mt-6 rounded-2xl border border-slate-200 bg-white p-6">{info}</section>' if info else ''}
</div>""")
        site.write(i["path"], f"{i['name']} | Intern | HandMadeProjects", f"{i['name']} — {i['role']} at HandMadeProjects.",
                   body, active="internship/")


def page_team(site: Site, d: dict):
    members = ""
    for m in d["team"]:
        info = "" if blank(m["metadata"]) else str(m["metadata"])
        pic = img_src(m["photo_base64"])
        members += f"""<article id="{slugify(m['name'])}" class="rounded-2xl border border-slate-200 bg-white p-6 flex flex-col sm:flex-row gap-6 scroll-mt-24">
  {f'<img src="{e(pic)}" alt="{e(m["name"])}" loading="lazy" class="h-28 w-28 rounded-full object-cover border-4 border-brand-50 shrink-0">' if pic else ''}
  <div><h2 class="text-xl font-bold text-slate-900">{e(m['name'])}</h2><p class="text-brand-700 font-medium">{e(m['role'])}</p>
  <p class="mt-1 text-sm text-slate-500">{e(m['experience'])}</p><p class="mt-2 text-sm">{social(m['linkedin_url'], m['github_url'])}</p>
  {f'<div class="mt-3 text-sm">{info}</div>' if info else ''}</div>
</article>"""
    body = container(f"""{breadcrumbs([(None, "Team")])}
<h1 class="text-3xl font-extrabold text-slate-900">Our team</h1>
<p class="mt-2 mb-8 text-slate-600">The people behind HandMadeProjects' guides and mentoring.</p>
<div class="grid gap-6 lg:grid-cols-2">{members}</div>""")
    site.write("ourteam/", "Our Team | HandMadeProjects", "Meet the HandMadeProjects team and mentors.", body, active="ourteam/")


def page_gallery(site: Site, d: dict):
    imgs = "".join(
        f'<a href="{e(cdn(h["imglink"]))}" target="_blank" rel="noopener" class="block rounded-xl overflow-hidden border border-slate-200 bg-white"><img src="{e(cdn(h["imglink"]))}" alt="HandMadeProjects highlight {n}" loading="lazy" class="w-full aspect-[16/9] object-cover hover:scale-105 transition"></a>'
        for n, h in enumerate(d["slides"], 1))
    body = container(f"""{breadcrumbs([(None, "Gallery")])}
<h1 class="text-3xl font-extrabold text-slate-900">Gallery</h1>
<p class="mt-2 mb-8 text-slate-600">Highlights from our projects, workshops and sessions.</p>
<div class="grid gap-4 grid-cols-1 sm:grid-cols-2 lg:grid-cols-3">{imgs}</div>""")
    site.write("gallery/", "Gallery | HandMadeProjects", "Photos and highlights from HandMadeProjects.", body, active="gallery/")


def page_static(site: Site, d: dict):
    s = d["settings"]
    stats = site.stats
    about = container(f"""{breadcrumbs([(None, "About")])}
<section class="text-center max-w-3xl mx-auto">
  <h1 class="text-4xl font-extrabold text-slate-900">About HandMadeProjects</h1>
  <p class="mt-4 text-lg text-slate-600">We teach students to build real engineering and school projects themselves — with guides, code and mentoring.</p>
  <dl class="mt-8 grid grid-cols-2 sm:grid-cols-4 gap-4">
    <div class="rounded-2xl bg-white border border-slate-200 p-4"><dt class="text-2xl font-bold text-slate-900">{stats['projects']}</dt><dd class="text-xs text-slate-500">Project guides</dd></div>
    <div class="rounded-2xl bg-white border border-slate-200 p-4"><dt class="text-2xl font-bold text-slate-900">{stats['categories']}</dt><dd class="text-xs text-slate-500">Domains</dd></div>
    <div class="rounded-2xl bg-white border border-slate-200 p-4"><dt class="text-2xl font-bold text-slate-900">{stats['workshops']}</dt><dd class="text-xs text-slate-500">Workshops</dd></div>
    <div class="rounded-2xl bg-white border border-slate-200 p-4"><dt class="text-2xl font-bold text-slate-900">1:1</dt><dd class="text-xs text-slate-500">Mentoring support</dd></div>
  </dl>
</section>
<section class="mt-14 grid lg:grid-cols-2 gap-10 items-center">
  <div>
    <h2 class="text-2xl font-bold text-slate-900">Our story</h2>
    <p class="mt-4 text-slate-600">HandMadeProjects started out building engineering, IoT and software projects for students to submit as their own. We're turning a new leaf: instead of handing over a finished project, we now teach you how to build it yourself — with free step-by-step guides, source code, documentation, and real mentoring.</p>
    <p class="mt-4 text-slate-600">Our goal is to make you a better engineer, not just help you clear a submission deadline. Every guide walks through the "why" as well as the "how," across domains like IoT, AI/ML, web development, blockchain, mechanical and simulation projects — so you leave with a working project and the understanding to build the next one on your own.</p>
  </div>
  <img src="https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&amp;fit=crop&amp;q=75&amp;w=960" alt="Students building a project together" loading="lazy" class="rounded-2xl shadow-lg w-full">
</section>
<section class="mt-14">
  <h2 class="text-2xl font-bold text-slate-900 text-center">What we stand for</h2>
  <div class="mt-8 grid gap-6 md:grid-cols-3">
    <div class="rounded-2xl bg-white border border-slate-200 p-6 text-center"><h3 class="font-semibold text-slate-900">Learning first</h3><p class="mt-2 text-sm text-slate-600">Every guide is written so you understand each step, not just copy-paste a result.</p></div>
    <div class="rounded-2xl bg-white border border-slate-200 p-6 text-center"><h3 class="font-semibold text-slate-900">Real mentoring</h3><p class="mt-2 text-sm text-slate-600">Stuck on a step? Reach out over WhatsApp or Call and get direct, honest help from someone who's built it.</p></div>
    <div class="rounded-2xl bg-white border border-slate-200 p-6 text-center"><h3 class="font-semibold text-slate-900">Open by default</h3><p class="mt-2 text-sm text-slate-600">Guides are free unless marked premium. Premium guides add extra depth and direct mentoring support.</p></div>
  </div>
</section>
<section class="mt-14 rounded-3xl bg-slate-900 text-white p-8 sm:p-12 text-center">
  <h2 class="text-2xl font-bold">Ready to build something real?</h2>
  <p class="mt-3 text-slate-300">Pick a domain, follow a guide, and reach out any time you're stuck. That's it.</p>
  <div class="mt-6 flex flex-wrap justify-center gap-3">
    <a href="@@/contactus/" class="rounded-full bg-white text-slate-900 font-semibold px-6 py-3">Get mentorship</a>
    <a href="@@/productlist/" class="rounded-full border border-white/40 font-semibold px-6 py-3 hover:bg-white/10">Explore guides</a>
    <a href="@@/ourteam/" class="rounded-full border border-white/40 font-semibold px-6 py-3 hover:bg-white/10">Meet the team</a>
  </div>
</section>""")
    site.write("aboutus/", "About Us | HandMadeProjects",
               "HandMadeProjects is a guided-learning platform — free and premium step-by-step guides across engineering, "
               "IoT, AI/ML, web development and blockchain, with 1:1 mentoring.", about, active="aboutus/")

    contact = container(f"""{breadcrumbs([(None, "Contact")])}
<section class="max-w-3xl mx-auto text-center">
  <h1 class="text-4xl font-extrabold text-slate-900">Get in touch</h1>
  <p class="mt-3 text-slate-600">We'd love to hear from you — reach out directly, no forms needed.</p>
</section>
<section class="mt-10 max-w-3xl mx-auto rounded-3xl border border-brand-100 bg-gradient-to-r from-brand-50 to-violet-50 p-8">
  <p class="text-xs font-bold uppercase tracking-wider text-brand-600">Talk to us directly</p>
  <h2 class="mt-1 text-2xl font-bold text-slate-900">Contact us via Call / WhatsApp for any query or for mentoring</h2>
  <p class="mt-3 font-semibold text-slate-700">{PHONE1_DISPLAY}<br>{PHONE2_DISPLAY} <span class="text-xs text-slate-400">(alternate)</span></p>
  <div class="mt-6">{contact_buttons()}</div>
  <p class="mt-6"><a href="mailto:{EMAIL}" class="inline-flex items-center gap-2 text-brand-700 font-semibold hover:underline">{ICON_MAIL}{EMAIL}</a></p>
  <p class="mt-6 text-sm text-slate-600">We operate 100% online — sessions via Google Meet. Free guides for every domain, plus premium guides and 1:1 mentorship when you want extra help.</p>
  <p class="mt-2 text-sm text-slate-500">Office hours: {e(s.get('office_hours'))} · Reply: {e(s.get('reply_time'))}</p>
</section>""")
    site.write("contactus/", "Contact Us | HandMadeProjects", "Contact HandMadeProjects on Call or WhatsApp.", contact, active="contactus/")

    phones = f'<a href="tel:{PHONE1_TEL}" class="text-brand-700 hover:underline">{PHONE1_DISPLAY}</a> / <a href="tel:{PHONE2_TEL}" class="text-brand-700 hover:underline">{PHONE2_DISPLAY}</a>'
    mail = f'<a href="mailto:{EMAIL}" class="text-brand-700 hover:underline">{EMAIL}</a>'

    def legal(path, title, sections):
        secs = "".join(f'<section class="mt-8"><h2 class="text-xl font-bold text-slate-900">{h}</h2><p class="mt-2 text-slate-700 leading-relaxed">{t}</p></section>' for h, t in sections)
        return container(f'{breadcrumbs([(None, title)])}<div class="max-w-3xl mx-auto rounded-2xl border border-slate-200 bg-white p-6 sm:p-10"><h1 class="text-3xl font-extrabold text-slate-900">{title}</h1><p class="mt-1 text-sm text-slate-500">Last updated: 2026</p>{secs}</div>')

    site.write("privacy-policy/", "Privacy Policy | HandMadeProjects", "HandMadeProjects privacy policy.", legal("privacy-policy/", "Privacy Policy", [
        ("What we collect", "HandMadeProjects does not require visitor accounts, logins, or registration to browse the site. This temporary static version of the site does not use analytics or set cookies."),
        ("How we use it", "We do not sell or share personal data with third parties for advertising purposes."),
        ("Contact information you share with us", "If you reach out via Call or WhatsApp using the contact details on this site, any information you choose to share (your name, project requirements, etc.) is used solely to respond to your query and is not shared with third parties."),
        ("Other policies", f'For refunds, delivery, support and the rules of using this site, see our <a href="@@/terms-of-service/" class="text-brand-700 hover:underline">terms of service</a>.'),
        ("Questions", f"For any privacy questions, contact us at {phones} or {mail}."),
    ]), active="")

    site.write("terms-of-service/", "Terms of Service | HandMadeProjects", "HandMadeProjects terms of service.", legal("terms-of-service/", "Terms of Service", [
        ("Using this site", f"HandMadeProjects is a catalog of engineering, IoT, AI, hardware and software project guides for students and makers. Browsing the catalog does not require an account. Orders, custom builds, internships and mentoring are arranged directly via Call or WhatsApp at {phones}."),
        ("Payment policy", "Unless otherwise agreed, project orders follow an advance-plus-handover payment structure: 50% of the project cost in advance, and the remaining 50% on handover. Specific terms for custom builds are confirmed directly with our team before starting work."),
        ("Refunds, delivery and support", " ".join(x for x in (
            f"Refunds: {e(s.get('refund_policy'))}" if s.get("refund_policy") else "",
            f"Delivery time: {e(s.get('delivery_time'))}." if s.get("delivery_time") else "",
            f"Support: {e(s.get('support_days'))} days of WhatsApp support after delivery." if s.get("support_days") else "",
            f"Workshops: {e(s.get('workshop_reschedule'))}" if s.get("workshop_reschedule") else "") if x)),
        ("Content accuracy", "We aim to keep project descriptions, pricing and availability accurate, but details may change without notice. Please confirm current pricing and scope directly with our team before committing to an order."),
        ("Intellectual property", "Project documentation, source code and materials provided as part of an order are for the buyer's personal/academic use unless a different arrangement is agreed in writing."),
        ("Contact", f"Questions about these terms can be directed to {phones} or {mail}."),
    ]), active="")

    site.write("", "Page not found | HandMadeProjects", "Page not found.", container(f"""
<section class="max-w-xl mx-auto text-center py-16">
  <p class="text-6xl font-extrabold text-brand-600">404</p>
  <h1 class="mt-4 text-2xl font-bold text-slate-900">This page isn't here</h1>
  <p class="mt-2 text-slate-600">This is a lighter, temporary version of HandMadeProjects, so some pages from the full site aren't available yet.</p>
  <div class="mt-6 flex flex-wrap justify-center gap-3">
    <a href="@@/" class="rounded-full bg-brand-600 text-white font-semibold px-6 py-3">Go home</a>
    <a href="@@/productlist/" class="rounded-full border border-slate-200 bg-white font-semibold px-6 py-3">Browse projects</a>
  </div>
</section>"""), is_404=True)


def write_extras(site: Site):
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    today = date.today().isoformat()
    urls = "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{today}</lastmod></url>\n" for u in site.urls)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")


def copy_assets(src: Path, workshops: list[dict]):
    img = src / "mainapp" / "static" / "mainapp" / "img"
    dst = OUT / "assets"
    (dst / "workshops").mkdir(parents=True, exist_ok=True)
    for name in ("logo-96.webp", "logo-192.png", "logo-512.png", "favicon.ico", "favicon-32.png"):
        shutil.copy2(img / name, dst / name)
    for w in workshops:
        f = img / "workshops" / f"{w['slug']}-640.webp"
        if f.exists():
            shutil.copy2(f, dst / "workshops" / f.name)
        else:
            print(f"  warning: no thumbnail for workshop {w['slug']}")


def clean():
    for name in GENERATED_DIRS:
        p = OUT / name
        if p.is_dir():
            shutil.rmtree(p)
    for name in GENERATED_FILES:
        p = OUT / name
        if p.exists():
            p.unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", required=True, help="Root of the Django codebase (mydjtest)")
    args = ap.parse_args()
    src = Path(args.src).resolve()
    db = src / "db.sqlite3"
    if not db.exists():
        raise SystemExit(f"Database not found: {db}")

    d = load(db)
    stats = {"projects": len(d["projects"]), "workshops": len(d["workshops"]),
             "categories": len({p["cat"] for p in d["projects"]})}
    clean()
    copy_assets(src, d["workshops"])
    site = Site(d["settings"], stats)

    page_home(site, d)
    page_productlist(site, d)
    for p in d["projects"]:
        same = [r for r in d["projects"] if r["cat"] == p["cat"] and r is not p]
        idx = same.index(next((r for r in same if r["prodid"] > p["prodid"]), same[0])) if same else 0
        related = (same[idx:] + same[:idx])[:4]
        page_project(site, d, p, related)
    page_audience(site, d, "college")
    page_audience(site, d, "school")
    page_workshops(site, d)
    page_shops(site, d)
    page_internships(site, d)
    page_team(site, d)
    page_gallery(site, d)
    page_static(site, d)
    write_extras(site)
    print(f"Built {len(site.urls)} pages + 404.html into {OUT}")
    print(f"  projects={stats['projects']} workshops={stats['workshops']} shops={len(d['shops'])} "
          f"openings={len(d['opportunities'])} interns={len(d['interns'])} team={len(d['team'])} gallery={len(d['slides'])}")


if __name__ == "__main__":
    main()
