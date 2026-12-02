#!/usr/bin/env python3
"""MovieLinkBD — informational guide website generator.
Static multi-page site: one build.py writes every page + sitemap.xml +
robots.txt. Run: python3 build.py

HONESTY / SAFETY (strict): informational guide ONLY. This site does not
host media files and offers no media files. No buttons or links for
getting files, no links to any live library or mirror. The official
domains page NAMES the domains as plain text only. "Where to watch"
links go only to the six licensed platforms (Chorki, Hoichoi, Toffee,
Netflix, Prime Video, JioHotstar). No fake reviews and no invented
ratings: the only ratings shown are the six from the guide's latest
list (Breeder 7.1, Crash S02 8.6, Classroom of the Elite S04 8.4,
Trinity 5.5, Gopal Bhar 4, The Sisters Brothers 6.8). The
"17,000+ titles / 25 languages / 23 genres" figures are presented as
listed in the guide, not as independently verified facts. No emoji
anywhere — inline SVG icons only. Language: English.
Base URL: https://movielinkbd-1.netlify.app/
"""
import os
import json
import re
from datetime import date

BASE = "https://movielinkbd-1.netlify.app"
BUILD_DATE = date.today().isoformat()
OUT = os.path.dirname(os.path.abspath(__file__))
SITE_NAME = "MovieLinkBD"
AUTHOR = "SP Siam Ahmed"
AUTHOR_URL = "https://sp-siam-ahmed.netlify.app/"
CONTACT_EMAIL = "contact@movielinkbd.com"

# ------------------------------------------------------------- data ----
# The 10 latest titles from the reference guide (2 Dec 2026).
# type, title, year, detail, rating (None = no rating in the guide)
TITLES = [
    ("Movie", "Breeder", "2026", "Movie", 7.1),
    ("Series", "Achanak 37 Saal Baad", "2002", "S01 [Ep 56-197]", None),
    ("Series", "Raat Abhi Baaki Hain", "2026", "S01 [Ep 01-07 ORG Hindi Completed]", None),
    ("Series", "Crash", "2026", "S02 [Ep 01-06 Added]", 8.6),
    ("Anime", "Classroom of the Elite", "2026", "S04 [Ep 01 Added]", 8.4),
    ("Series", "The Substitute", "2026", "S01 [Ep 01-04 Added]", None),
    ("Series", "Trinity", "2026", "S01 [Ep 01-07 ORG Hindi Completed]", 5.5),
    ("Series", "Gopal Bhar", "2026", "S13 [Ep 1221-1338 Added]", 4.0),
    ("Movie", "The Sisters Brothers", "2018", "Movie", 6.8),
    ("Anime", "Classroom of the Elite", "2026", "S04 [Ep 01-16 Completed]", 8.4),
]

PLATFORMS = [
    ("Chorki", "https://www.chorki.com", "Bangladeshi originals, films and series."),
    ("Hoichoi", "https://www.hoichoi.tv", "Bengali films and web originals."),
    ("Toffee", "https://toffee.com.bd", "Live TV, sports and shows in Bangladesh."),
    ("Netflix", "https://www.netflix.com", "Global originals and international catalogue."),
    ("Prime Video", "https://www.primevideo.com", "Indian originals, day-one releases and dual-audio titles."),
    ("JioHotstar", "https://www.hotstar.com", "Bollywood, Hollywood, live sports and more."),
]

OFFICIAL_DOMAINS = ["movielinkbd.com", "movielinkbd.one", "movielinkbd.tv",
                    "movielinkbd.app", "movielinkbd.info", "movielinkbd.work",
                    "movielinkbd.shop"]

QUALITY_ROWS = [
    ("480p", "Compact size — good for mobile data and small screens."),
    ("720p", "Balanced HD for most phones and laptops."),
    ("1080p", "Full HD for large screens and smart TVs."),
    ("HEVC / x265", "High-efficiency compression — HD quality at a smaller size."),
    ("Dual Audio", "Two language tracks in one file (for example Hindi + English) — switch in the player."),
    ("WEB-DL / BluRay", "Source labels describing where a copy originated and its typical quality."),
]

# ------------------------------------------------------------- icons ---
def ico(name, cls="w-5 h-5"):
    paths = {
        "film": '<rect x="2" y="2" width="20" height="20" rx="2.18"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/>',
        "tv": '<rect x="2" y="7" width="20" height="15" rx="2"/><polyline points="17 2 12 7 7 2"/>',
        "play": '<polygon points="6 3 20 12 6 21 6 3"/>',
        "search": '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
        "star": '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
        "clapper": '<path d="M20.2 6L3 11l-.9-2.4c-.3-1.1.3-2.2 1.3-2.5l13.5-4c1.1-.3 2.2.3 2.5 1.3Z"/><path d="m6.2 5.3 3.1 3.9M12.4 3.4l3.1 3.9"/><path d="M3 11h18v8c0 1.1-.9 2-2 2H5c-1.1 0-2-.9-2-2Z"/>',
        "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
        "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
        "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
        "check": '<polyline points="20 6 9 17 4 12"/>',
        "info": '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
        "list": '<line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/>',
        "link": '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
        "home": '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    }
    return ('<svg class="' + cls + '" fill="none" stroke="currentColor" viewBox="0 0 24 24" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            + paths.get(name, paths["film"]) + '</svg>')

# ------------------------------------------------------------- css -----
CSS = """
:root{--bg:#0b0b10;--bg2:#14141c;--card:#1a1a24;--line:#2a2a38;--text:#f2f0ea;--muted:#a8a5b5;--accent:#f5a623;--accent2:#e5484d;--accent-ink:#1a1200}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:Inter,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
img,svg{max-width:100%}
.wrap{max-width:1100px;margin:0 auto;padding:0 1rem}
header.site{position:sticky;top:0;z-index:50;background:rgba(11,11,16,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.topbar{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:.8rem 0}
.logo{display:flex;align-items:center;gap:.6rem;color:var(--text);font-weight:800;font-size:1.35rem;letter-spacing:.02em}
.logo:hover{text-decoration:none}
.logo .mark{width:38px;height:38px;border-radius:10px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;color:#fff}
.logo small{display:block;font-size:.68rem;font-weight:600;color:var(--muted);letter-spacing:.14em;text-transform:uppercase}
nav.main{border-top:1px solid var(--line);overflow-x:auto;scrollbar-width:none}
nav.main::-webkit-scrollbar{display:none}
nav.main .wrap{display:flex;gap:.25rem;padding:.45rem 1rem}
nav.main a{white-space:nowrap;padding:.45rem .7rem;border-radius:.6rem;font-size:.88rem;font-weight:600;color:var(--muted)}
nav.main a:hover{color:var(--text);background:#22222e;text-decoration:none}
nav.main a.active{color:var(--accent);background:#262017}
.hero{background:radial-gradient(900px 320px at 20% -10%,rgba(245,166,35,.22),transparent),radial-gradient(700px 300px at 85% 0%,rgba(229,72,77,.18),transparent),linear-gradient(180deg,#17141f,#0b0b10);padding:3.2rem 0 2.6rem;border-bottom:1px solid var(--line)}
.hero h1{font-size:clamp(2rem,5.5vw,3.2rem);line-height:1.12;margin:.4rem 0 .6rem}
.hero h1 span{color:var(--accent)}
.hero p.lead{color:var(--muted);font-size:1.08rem;max-width:46rem;margin:0 0 1.2rem}
.badge{display:inline-flex;align-items:center;gap:.4rem;background:#1e2a1e;border:1px solid #2f4a2f;color:#8fd694;font-size:.82rem;font-weight:600;padding:.3rem .7rem;border-radius:999px}
.btn{display:inline-flex;align-items:center;gap:.5rem;background:var(--accent);color:var(--accent-ink);font-weight:700;padding:.75rem 1.25rem;border-radius:.8rem;border:0;cursor:pointer}
.btn:hover{text-decoration:none;filter:brightness(1.08)}
.btn.ghost{background:transparent;color:var(--text);border:1px solid var(--line)}
main{padding:2rem 0 3rem}
h2{font-size:1.55rem;margin:2rem 0 .7rem}
h3{font-size:1.15rem;margin:1.4rem 0 .4rem}
p{margin:.5rem 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:1rem;padding:1.25rem 1.4rem;margin-bottom:1.2rem}
.grid{display:grid;gap:1rem}
@media(min-width:640px){.grid.c2{grid-template-columns:repeat(2,1fr)}.grid.c3{grid-template-columns:repeat(3,1fr)}}
.cat-card{display:block;background:var(--card);border:1px solid var(--line);border-radius:1rem;padding:1.1rem;color:var(--text)}
.cat-card:hover{border-color:var(--accent);text-decoration:none}
.cat-card h3{margin:.5rem 0 .2rem;display:flex;align-items:center;gap:.5rem}
.cat-card p{color:var(--muted);font-size:.93rem;margin:0}
.cat-card .ic{color:var(--accent)}
.title-card{background:var(--card);border:1px solid var(--line);border-radius:1rem;padding:1rem 1.1rem}
.title-card h3{margin:.2rem 0}
.title-card .meta{color:var(--muted);font-size:.88rem}
.rating{display:inline-flex;align-items:center;gap:.25rem;color:var(--accent);font-weight:700}
.rating svg{fill:var(--accent);stroke:var(--accent)}
.tag{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:#26222e;border:1px solid var(--line);color:#cfc9dd;padding:.15rem .5rem;border-radius:999px;margin-right:.35rem}
table{width:100%;border-collapse:collapse;font-size:.95rem}
th,td{text-align:left;padding:.65rem .7rem;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-size:.82rem;text-transform:uppercase;letter-spacing:.05em}
.tablewrap{overflow-x:auto}
.note{background:#1d1a12;border:1px solid #4a3a17;border-radius:.9rem;padding:1rem 1.2rem;margin:1.2rem 0;color:#e8d9a8}
.note strong{color:var(--accent)}
.searchbox{width:100%;max-width:560px;padding:.85rem 1rem;border-radius:.8rem;border:1px solid var(--line);background:var(--bg2);color:var(--text);font-size:1rem}
.searchbox:focus{outline:2px solid var(--accent);border-color:var(--accent)}
.faq details{background:var(--card);border:1px solid var(--line);border-radius:.9rem;padding:1rem 1.2rem;margin-bottom:.7rem}
.faq summary{font-weight:700;cursor:pointer}
.faq p{color:var(--muted)}
footer.site{border-top:1px solid var(--line);background:#0e0e14;padding:2.2rem 0 1.6rem;color:var(--muted);font-size:.92rem}
footer.site h3{color:var(--text);font-size:.95rem;margin:0 0 .6rem}
footer.site ul{list-style:none;margin:0;padding:0}
footer.site li{margin:.28rem 0}
footer.site a{color:var(--muted)}
footer.site a:hover{color:var(--accent)}
.footgrid{display:grid;gap:1.6rem;margin-bottom:1.6rem}
@media(min-width:700px){.footgrid{grid-template-columns:1.4fr 1fr 1fr 1fr}}
.stats{display:flex;gap:1rem;flex-wrap:wrap;margin:1.2rem 0}
.stat{background:var(--card);border:1px solid var(--line);border-radius:1rem;padding:.9rem 1.2rem;min-width:140px}
.stat b{display:block;font-size:1.5rem;color:var(--accent)}
.stat span{color:var(--muted);font-size:.85rem}
.breadcrumb{color:var(--muted);font-size:.85rem;margin-bottom:.6rem}
.breadcrumb a{color:var(--muted)}
.skip{position:absolute;left:-9999px}
.skip:focus{position:static;background:var(--accent);color:#000;padding:.5rem}
"""

SEARCH_JS = """
<script>
document.addEventListener('DOMContentLoaded',function(){
  var box=document.getElementById('title-search');
  if(!box) return;
  var items=Array.prototype.slice.call(document.querySelectorAll('[data-title]'));
  var empty=document.getElementById('no-results');
  box.addEventListener('input',function(){
    var q=box.value.trim().toLowerCase(), shown=0;
    items.forEach(function(el){
      var hit=!q || el.getAttribute('data-title').toLowerCase().indexOf(q)>-1;
      el.style.display=hit?'':'none'; if(hit) shown++;
    });
    if(empty) empty.style.display=shown?'none':'block';
  });
});
</script>
"""

# ---------------------------------------------------------- helpers ----
def title_card(t):
    typ, name, year, detail, rating = t
    stars = (f'<span class="rating">{ico("star","w-4 h-4")} {rating:.1f}</span>'
             if rating is not None else "")
    return (f'<article class="title-card" data-title="{name} {typ} {year} {detail}">'
            f'<span class="tag">{typ}</span><span class="tag">{year}</span> {stars}'
            f'<h3>{name}</h3><p class="meta">{detail} ({year})</p></article>')

def title_grid(titles, empty_note=None):
    if not titles:
        return ('<p>New titles are added to the guide regularly — '
                'check the <a href="/latest/">Latest page</a> for the newest listings.</p>')
    cards = "".join(title_card(t) for t in titles)
    return f'<div class="grid c2">{cards}</div>'

def cat_intro(text):
    return f'<p class="lead" style="color:var(--muted);font-size:1.05rem">{text}</p>'

def legal_pointer():
    return ('<div class="note"><strong>Watch legally:</strong> many titles are also '
            'available on licensed streaming services. See the '
            '<a href="/where-to-watch/">Where to Watch</a> page for the services '
            'that carry Bangladeshi, Indian and international films and series.</div>')

def platform_cards():
    out = ""
    for name, url, desc in PLATFORMS:
        out += (f'<div class="card"><h3>{name}</h3><p>{desc}</p>'
                f'<p><a href="{url}" target="_blank" rel="noopener noreferrer">{url.replace("https://www.", "")} '
                f'{ico("link","w-4 h-4")}</a></p></div>')
    return f'<div class="grid c2">{out}</div>'

def quality_table():
    rows = "".join(f"<tr><td><strong>{q}</strong></td><td>{d}</td></tr>" for q, d in QUALITY_ROWS)
    return (f'<div class="tablewrap"><table><thead><tr><th>Label</th>'
            f'<th>What it usually means</th></tr></thead><tbody>{rows}</tbody></table></div>')

def faq_block(faqs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    return f'<div class="faq">{items}</div>'

# ------------------------------------------------------------- shell ---
NAV = [
    ("", "Home"), ("latest/", "Latest"), ("movies/", "Movies"),
    ("web-series/", "Web Series"), ("bangla/", "Bangla"),
    ("bollywood/", "Bollywood"), ("south-indian/", "South Indian"),
    ("dual-audio/", "Dual Audio"), ("anime/", "Anime"),
    ("k-drama/", "K-Drama"), ("action/", "Action"),
    ("quality-guide/", "Quality Guide"), ("where-to-watch/", "Where to Watch"),
    ("about/", "About"),
]

FOOT_COLS = [
    ("Browse", [("Latest", "latest/"), ("Movies", "movies/"), ("Web Series", "web-series/"),
                ("Bangla", "bangla/"), ("Bangla Dubbed", "bangla-dubbed/"),
                ("Bollywood", "bollywood/"), ("Hindi", "hindi/"), ("Hindi Dubbed", "hindi-dubbed/"),
                ("South Indian", "south-indian/"), ("Dual Audio", "dual-audio/"),
                ("English", "english/"), ("Anime", "anime/"), ("K-Drama", "k-drama/")]),
    ("Genres & More", [("Action", "action/"), ("Thriller", "thriller/"), ("Horror", "horror/"),
                       ("Romance", "romance/"), ("Animation", "animation/"),
                       ("Live TV", "live-tv/"), ("Quality Guide", "quality-guide/"),
                       ("HEVC vs AVC", "hevc-vs-avc/"), ("How to Find a Title", "how-to-find/"),
                       ("Subtitles", "subtitles/"), ("Data Saving", "data-saving/")]),
    ("About the Guide", [("Official Domains", "official-domains/"), ("Name & Spellings", "name-spellings/"),
                         ("Is It Safe?", "is-it-safe/"), ("Where to Watch", "where-to-watch/"),
                         ("About", "about/"), ("Contact", "contact/"), ("DMCA", "dmca/"),
                         ("Privacy", "privacy/"), ("Terms", "terms/"), ("Developer", "developer/")]),
]

def json_ld(page, faqs=None):
    url = BASE + "/" + page["slug"]
    graph = [
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/",
         "name": SITE_NAME,
         "description": "MovieLinkBD is an informational guide to movies and web series — Bangla, Hindi, Dual Audio, South Indian and more — with quality and language explainers and pointers to licensed streaming services.",
         "publisher": {"@type": "Person", "name": AUTHOR, "url": AUTHOR_URL},
         "inLanguage": "en"},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url,
         "name": page["title"], "description": page["desc"],
         "isPartOf": {"@id": BASE + "/#website"}, "inLanguage": "en",
         "datePublished": "2026-12-02", "dateModified": BUILD_DATE,
         "author": {"@type": "Person", "name": AUTHOR, "url": AUTHOR_URL}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
             {"@type": "ListItem", "position": 2, "name": page["crumb"], "item": url}]},
    ]
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq",
                      "mainEntity": [{"@type": "Question", "name": q,
                                      "acceptedAnswer": {"@type": "Answer", "text": a}}
                                     for q, a in faqs]})
    return ('<script type="application/ld+json">\n' +
            json.dumps({"@context": "https://schema.org", "@graph": graph},
                       indent=2, ensure_ascii=False) + '\n</script>')

def head(page, faqs=None):
    url = BASE + "/" + page["slug"]
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page["title"]}</title>
<meta name="description" content="{page["desc"]}">
<meta name="author" content="{AUTHOR}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{page["title"]}">
<meta property="og:description" content="{page["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{page["title"]}">
<meta name="twitter:description" content="{page["desc"]}">
<meta name="theme-color" content="#0b0b10">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
{json_ld(page, faqs)}
</head>
'''

def header(active):
    links = "".join(
        f'<a href="/{href}" class="{"active" if href == active else ""}">{label}</a>'
        for href, label in NAV)
    return f'''<body>
<a class="skip" href="#main-content">Skip to main content</a>
<header class="site">
<div class="wrap topbar">
<a class="logo" href="/"><span class="mark">{ico("clapper","w-5 h-5")}</span><span>MovieLinkBD<small>House of Movies &amp; Web Series</small></span></a>
<span class="badge">{ico("shield","w-4 h-4")} Editor-verified guide</span>
</div>
<nav class="main" aria-label="Main navigation"><div class="wrap">{links}</div></nav>
</header>
'''

def footer():
    cols = ""
    for title, links in FOOT_COLS:
        items = "".join(f'<li><a href="/{h}">{l}</a></li>' for l, h in links)
        cols += f'<div><h3>{title}</h3><ul>{items}</ul></div>'
    return f'''<footer class="site">
<div class="wrap">
<div class="footgrid">
<div><h3>MovieLinkBD</h3><p>An informational guide to movies and web series — Bangla, Hindi, Dual Audio, South Indian and more. This guide explains quality labels, languages and where to watch legally. It does not host media files.</p></div>
{cols}
</div>
<p>&copy; 2026 MovieLinkBD — Official guide. This page does not host media files.</p>
<p>Developed by <a href="{AUTHOR_URL}" target="_blank" rel="noopener noreferrer">{AUTHOR}</a> &middot; <a href="/developer/">Developer</a> &middot; Project by Nlith Agency</p>
</div>
</footer>
</body>
</html>
'''

def hero(title, lead, badge_text="Editor-verified guide &middot; Updated 2 Dec 2026"):
    return (f'<section class="hero"><div class="wrap">'
            f'<span class="badge">{ico("check","w-4 h-4")} {badge_text}</span>'
            f'<h1>{title}</h1><p class="lead">{lead}</p></div></section>')

def page(page, body, faqs=None, extra_js=""):
    html = head(page, faqs) + header(page["slug"]) + body + footer() + extra_js
    return html

def main_open(crumb):
    return (f'<main id="main-content"><div class="wrap">'
            f'<p class="breadcrumb"><a href="/">Home</a> &rsaquo; {crumb}</p>')

def close_main():
    return '</div></main>\n'

# ------------------------------------------------------------- pages ---
# Each entry: slug ("" = home), title, description, crumb, body builder
def home_body():
    cats = [
        ("latest/", "Latest", "film", "The newest movies and web series added to the guide."),
        ("movies/", "Latest Movies", "clapper", "New and trending releases across Bangla, Hindi and major dubbed catalogues."),
        ("bangla/", "Bangla & Dhallywood", "globe", "Bangla films and web series, plus Bangla-dubbed titles."),
        ("bollywood/", "Bollywood & Hindi", "film", "Hindi film releases, classics and star-led titles."),
        ("south-indian/", "South Indian (Hindi Dubbed)", "play", "Tamil, Telugu, Malayalam and Kannada films with Hindi audio or dual-language tracks."),
        ("web-series/", "Web Series & OTT", "tv", "Season- and episode-based shows and OTT originals."),
        ("dual-audio/", "Dual Audio & More", "search", "Dual-audio and multi-language titles, Anime, K/J/C Drama and Live TV."),
        ("quality-guide/", "Quality Guide", "info", "What 480p, 720p, 1080p, HEVC and Dual Audio mean."),
    ]
    cards = "".join(
        f'<a class="cat-card" href="/{h}"><span class="ic">{ico(i,"w-6 h-6")}</span><h3>{t}</h3><p>{d}</p></a>'
        for h, t, i, d in cats)
    faqs = HOME_FAQS
    body = (hero('MovieLinkBD — House of <span>Movies</span> &amp; Web Series',
                 'The movielinkbd guide to the latest movies and web series — Bangla, Hindi, Dual Audio, South Indian and more — how the quality labels work, and how to reach licensed streaming services safely.')
            + main_open("Home")
            + '<!-- LATEST-UPDATES: refresh this section regularly with new titles. Keep the date current and list only titles from the guide listing. -->'
            + '<section aria-label="Latest updates"><h2>Latest updates</h2>'
            '<p><strong>Updated 2 Dec 2026.</strong> This section is refreshed regularly as new titles are added to the guide.</p>'
            '<ul><li><strong>Crash (2026) S02</strong> — Episodes 01–06 added.</li>'
            '<li><strong>Classroom of the Elite (2026) S04</strong> — Episodes 01–16 completed; Episode 01 listing also added.</li>'
            '<li><strong>Raat Abhi Baaki Hain (2026) S01</strong> — Episodes 01–07, original Hindi, completed.</li>'
            '<li><strong>Trinity (2026) S01</strong> — Episodes 01–07, original Hindi, completed.</li>'
            '<li><strong>The Substitute (2026) S01</strong> — Episodes 01–04 added.</li>'
            '<li><strong>Gopal Bhar (2026) S13</strong> — Episodes 1221–1338 added.</li>'
            '<li><strong>Breeder (2026)</strong> and <strong>The Sisters Brothers (2018)</strong> — new movie listings.</li></ul>'
            '<p>See the full list on the <a href="/latest/">Latest page</a>.</p></section>'
            + '<div class="stats">'
            '<div class="stat"><b>17,000+</b><span>Titles, as listed in the guide</span></div>'
            '<div class="stat"><b>25</b><span>Languages, as listed in the guide</span></div>'
            '<div class="stat"><b>23</b><span>Genres, as listed in the guide</span></div></div>'
            + '<h2>Search the latest titles</h2>'
            + '<p><input id="title-search" class="searchbox" type="search" placeholder="Search a title, for example Crash or Breeder…" aria-label="Search titles"></p>'
            + title_grid(TITLES)
            + '<p id="no-results" style="display:none">No titles on this page match your search. Try the <a href="/latest/">Latest page</a> or <a href="/how-to-find/">How to Find a Title</a>.</p>'
            + '<h2>Browse categories</h2><div class="grid c2">' + cards + '</div>'
            + '<h2>What is MovieLinkBD?</h2>'
            '<p>People search for MovieLinkBD — also spelled Movie Link BD, MovieLink, Movilink or Move Link BD — when they want one clear place to find new films and shows: Bangla cinema, Hindi releases, South Indian titles with Hindi audio, English films, animation, and OTT web series. Quality labels like 480p, 720p, 1080p or HEVC often appear in those searches too.</p>'
            '<p>This guide maps those intents to clear categories, explains the jargon, and points to licensed services where you can watch. It is updated for 2026 and refreshed regularly.</p>'
            '<h2>Why use this guide?</h2><div class="grid c3">'
            '<div class="card"><h3>One clear map</h3><p>Bangla, Hindi, dubbed, dual-audio, series and Live TV — organised so you jump straight to what you actually watch.</p></div>'
            '<div class="card"><h3>Jargon, demystified</h3><p>What 480p vs 1080p means, when HEVC shows up, and how dual-audio tracks work.</p></div>'
            '<div class="card"><h3>Kept current</h3><p>The catalogue listing is updated every day and this guide is refreshed for 2026.</p></div></div>'
            + '<h2>Quality &amp; language at a glance</h2>' + quality_table()
            + '<p><a class="btn" href="/quality-guide/">Read the full quality guide ' + ico("arrow" if False else "play", "w-4 h-4") + '</a></p>'
            + '<h2>Frequently asked questions</h2>' + faq_block(faqs)
            + '<div class="note"><strong>Copyright notice:</strong> MovieLinkBD.com is an informational brand and guide page about movies, web series and where to watch. Films, web series and TV shows may be protected by copyright, and users are responsible for complying with the laws of their own country. We respect intellectual-property rights and act on valid notices — see our <a href="/dmca/">DMCA &amp; Copyright Policy</a>. This page does not host media files.</div>'
            + close_main())
    return body, faqs

HOME_FAQS = [
    ("What is MovieLinkBD?",
     "MovieLinkBD — also searched as Movie Link BD, MovieLink or Movilink — is a movies and web-series brand for Bangladeshi audiences. This site is the official guide; it explains categories, quality labels and where to watch legally."),
    ("Is MovieLinkBD free?",
     "Yes — MovieLinkBD is free to browse. No account or subscription is required to read this guide."),
    ("What can I watch on MovieLinkBD?",
     "The latest movies and web series in Bangla, Hindi, Dual Audio, English, South Indian, Anime and K/J/C Drama, sorted by language, genre, year and quality — plus a guide to 24/7 Live TV through licensed services."),
    ("Which is the official MovieLinkBD website?",
     "The official address is movielinkbd.com. Any other site using the name or logo — including look-alike spellings — is not affiliated with this guide."),
    ("How can I tell a fake MovieLinkBD copy?",
     "Check the address bar reads movielinkbd.com. Copy sites use slightly different spellings or extensions to borrow the name and logo, but they are not run by this team."),
    ("Is MovieLinkBD safe to use?",
     "The official MovieLinkBD domains are the safe way to reach the brand. Always start from an official domain or this guide rather than an unknown look-alike site, and keep your device protected as you would on any free content site."),
    ("What do 480p, 720p, 1080p and HEVC mean?",
     "480p is compact for mobile, 720p is standard HD, 1080p is full HD for big screens, and HEVC keeps HD quality at a smaller file size. See the Quality Guide for the full table."),
    ("How do I reach the current MovieLinkBD site?",
     "Start from the official address, movielinkbd.com. See the Official Domains page for the full list of official domains."),
]

def cat_body(slug, heading, intro, titles, extra=""):
    return (hero(heading, intro)
            + main_open(heading)
            + cat_intro(intro)
            + title_grid(titles)
            + (extra or "")
            + legal_pointer()
            + close_main())

def simple_body(slug, heading, lead, sections):
    body = hero(heading, lead) + main_open(heading)
    for h, html in sections:
        body += f'<h2>{h}</h2>{html}'
    body += close_main()
    return body

MOVIES = [t for t in TITLES if t[0] == "Movie"]
SERIES = [t for t in TITLES if t[0] == "Series"]
ANIME = [t for t in TITLES if t[0] == "Anime"]

PAGES = []
def add(slug, title, desc, crumb, body, faqs=None, extra_js=""):
    PAGES.append({"slug": slug, "title": title, "desc": desc, "crumb": crumb,
                  "body": body, "faqs": faqs, "extra_js": extra_js})

home_b, home_f = home_body()
add("", "MovieLinkBD — House of Movies & Web Series | Official Guide 2026",
    "MovieLinkBD official guide 2026: latest movies and web series in Bangla, Hindi, Dual Audio and South Indian, quality labels explained, and where to watch legally.",
    "Home", home_b, home_f, SEARCH_JS)

add("latest/", "Latest Movies & Web Series on MovieLinkBD (2026) | MovieLinkBD",
    "The newest movies and web series listed in the MovieLinkBD guide — Breeder, Crash S02, Classroom of the Elite S04, Trinity, Gopal Bhar and more.",
    "Latest", cat_body("latest/", "Latest on MovieLinkBD",
    "The newest movies and web series added to the guide — updated every day.",
    TITLES, '<p>Listings show the type, year and episode range exactly as listed in the guide. Ratings shown are the ones printed in the guide listing.</p>'))

add("movies/", "Latest Movies — Bangla, Hindi, English & More | MovieLinkBD",
    "New and trending movie releases across Bangla, Hindi and major dubbed catalogues, sorted by year and quality, in the MovieLinkBD guide.",
    "Movies", cat_body("movies/", "Latest Movies",
    "New and trending releases across Bangla, Hindi and major dubbed catalogues, sorted by year and quality.",
    MOVIES))

add("web-series/", "Web Series & OTT Shows | MovieLinkBD",
    "Season- and episode-based web series and OTT originals in the MovieLinkBD guide, with episode ranges and ratings as listed.",
    "Web Series", cat_body("web-series/", "Web Series & OTT",
    "Season- and episode-based shows, OTT originals and ongoing series you can follow, episode by episode.",
    SERIES))

add("bangla/", "Bangla Movies & Dhallywood | MovieLinkBD",
    "Bangla films and web series, plus Bangla-dubbed titles — the core of the MovieLinkBD library, explained in the official guide.",
    "Bangla", cat_body("bangla/", "Bangla & Dhallywood",
    "Bangla films and web series, plus Bangla-dubbed titles — the core of the MovieLinkBD library.",
    [t for t in TITLES if "Gopal" in t[1]],
    '<p>Bangla cinema and long-running Bangla series sit at the heart of this guide. New Bangla titles are added to the guide regularly — check the <a href="/latest/">Latest page</a> for the newest listings.</p>'))

add("bangla-dubbed/", "Bangla Dubbed Movies & Series | MovieLinkBD",
    "Bangla-dubbed movies and series in the MovieLinkBD guide — what Bangla dubbing means and which titles carry a Bangla audio track.",
    "Bangla Dubbed", cat_body("bangla-dubbed/", "Bangla Dubbed",
    "Titles with a Bangla audio track — foreign films and series dubbed into Bangla so you can watch in your own language.",
    [],
    '<p>Bangla-dubbed listings carry the same quality labels as the rest of the guide — 480p, 720p, 1080p and HEVC. See the <a href="/quality-guide/">Quality Guide</a> for what each label means.</p>'))

add("bollywood/", "Bollywood Movies | MovieLinkBD",
    "Hindi film releases, classics and star-led Bollywood titles in the MovieLinkBD guide.",
    "Bollywood", cat_body("bollywood/", "Bollywood & Hindi",
    "Hindi film releases, classics and star-led titles, plus Hindi-dubbed regional cinema.",
    [t for t in TITLES if "Raat" in t[1] or "Trinity" in t[1]]))

add("hindi/", "Hindi Movies & Web Series | MovieLinkBD",
    "Hindi movies and web series in the MovieLinkBD guide — original Hindi titles and Hindi-language series.",
    "Hindi", cat_body("hindi/", "Hindi",
    "Original Hindi films and series — the Hindi-language core of the library.",
    [t for t in TITLES if "Raat" in t[1] or "Trinity" in t[1] or "Achanak" in t[1]]))

add("hindi-dubbed/", "Hindi Dubbed Movies — South Indian & More | MovieLinkBD",
    "Hindi-dubbed movies in the MovieLinkBD guide — South Indian and other regional films with a Hindi audio track.",
    "Hindi Dubbed", cat_body("hindi-dubbed/", "Hindi Dubbed",
    "Regional films — Tamil, Telugu, Malayalam and Kannada — with a Hindi audio track, plus other Hindi-dubbed titles.",
    []))

add("south-indian/", "South Indian Movies (Hindi Dubbed) | MovieLinkBD",
    "Tamil, Telugu, Malayalam and Kannada films with Hindi audio or dual-language tracks in the MovieLinkBD guide.",
    "South Indian", cat_body("south-indian/", "South Indian (Hindi Dubbed)",
    "Tamil, Telugu, Malayalam and Kannada films with Hindi audio or dual-language tracks.",
    []))

add("dual-audio/", "Dual Audio Movies & Series | MovieLinkBD",
    "Dual-audio and multi-language titles in the MovieLinkBD guide — how dual-audio tracks work and how to switch languages in the player.",
    "Dual Audio", cat_body("dual-audio/", "Dual Audio & More",
    "Dual-audio and multi-language titles, Anime, K/J/C Drama and Live TV — two language tracks in one file, switchable in the player.",
    [t for t in TITLES if "Crash" in t[1]],
    '<p>A dual-audio title carries two language tracks — for example Hindi + English. Switch tracks in your player\'s audio settings. See the <a href="/quality-guide/">Quality Guide</a> for more.</p>'))

add("english/", "English Movies & Series | MovieLinkBD",
    "English-language movies and series in the MovieLinkBD guide, including Hollywood titles and English originals.",
    "English", cat_body("english/", "English",
    "English films and series — Hollywood releases and English-language originals, often also available with dual audio.",
    [t for t in TITLES if "Sisters Brothers" in t[1] or "Breeder" in t[1]]))

add("anime/", "Anime Series & Movies | MovieLinkBD",
    "Anime series and movies in the MovieLinkBD guide — including Classroom of the Elite Season 4.",
    "Anime", cat_body("anime/", "Anime",
    "Anime series and films — season-by-season listings with episode ranges as listed in the guide.",
    ANIME))

add("k-drama/", "K-Drama & Asian Drama | MovieLinkBD",
    "Korean, Japanese and Chinese drama in the MovieLinkBD guide — K-Drama, J-Drama and C-Drama listings and where to watch them legally.",
    "K-Drama", cat_body("k-drama/", "K-Drama",
    "Korean, Japanese and Chinese drama — K-Drama, J-Drama and C-Drama, with subtitles explained on the Subtitles page.",
    []))

add("action/", "Action Movies & Series | MovieLinkBD",
    "Action movies and series in the MovieLinkBD guide — high-energy titles across Bangla, Hindi, South Indian and English catalogues.",
    "Action", cat_body("action/", "Action",
    "High-energy action — chases, fights and spectacle across Bangla, Hindi, South Indian and English catalogues.",
    [t for t in TITLES if "Crash" in t[1]]))

add("thriller/", "Thriller Movies & Series | MovieLinkBD",
    "Thriller movies and series in the MovieLinkBD guide — suspense, crime and mystery titles.",
    "Thriller", cat_body("thriller/", "Thriller",
    "Suspense, crime and mystery — thrillers that keep you guessing to the last scene.",
    [t for t in TITLES if "Raat" in t[1] or "Trinity" in t[1]]))

add("horror/", "Horror Movies & Series | MovieLinkBD",
    "Horror movies and series in the MovieLinkBD guide — supernatural, folk horror and thriller-horror titles.",
    "Horror", cat_body("horror/", "Horror",
    "Supernatural scares, folk horror and dark thrillers — for viewers who like the lights off.",
    []))

add("romance/", "Romance Movies & Series | MovieLinkBD",
    "Romance movies and series in the MovieLinkBD guide — love stories across Bangla, Hindi and Korean drama.",
    "Romance", cat_body("romance/", "Romance",
    "Love stories across Bangla, Hindi and Korean drama — from light romance to sweeping epics.",
    [t for t in TITLES if "Substitute" in t[1]]))

add("animation/", "Animation Movies & Series | MovieLinkBD",
    "Animated movies and series in the MovieLinkBD guide — family animation, anime and animated originals.",
    "Animation", cat_body("animation/", "Animation",
    "Family animation, anime and animated originals — for all ages.",
    ANIME + [t for t in TITLES if "Gopal" in t[1]]))

add("live-tv/", "Live TV Guide — Legal Live TV in Bangladesh | MovieLinkBD",
    "A guide to legal 24/7 Live TV in Bangladesh through licensed services such as Toffee — no streams are hosted on this site.",
    "Live TV", simple_body("live-tv/", "Live TV", "A guide to 24/7 Live TV through licensed services in Bangladesh.",
    [("How live TV works here",
      "<p>This guide does not host or link to live streams. Live TV in Bangladesh is available through licensed apps and services — the best-known is Toffee, which carries live TV channels, sports and shows. Open the service's own app or website and watch there.</p>"),
     ("Licensed live TV services",
      "<p><a href=\"https://toffee.com.bd\" target=\"_blank\" rel=\"noopener noreferrer\">Toffee</a> — live TV, sports and shows in Bangladesh. Check its channel list inside the app for the channels you want.</p><p>Other licensed services on the <a href=\"/where-to-watch/\">Where to Watch</a> page also carry live or linear channels from time to time.</p>"),
     ("What you need",
      "<p>A stable mobile-data or Wi-Fi connection, the service's app (or its website in a browser), and an account where the service asks for one. Live TV uses more data than a single episode — see the <a href=\"/data-saving/\">Data Saving</a> page for tips.</p>")]))

add("quality-guide/", "Quality Guide — 480p, 720p, 1080p, HEVC & Dual Audio | MovieLinkBD",
    "What 480p, 720p, 1080p, HEVC, Dual Audio, WEB-DL and BluRay mean — the MovieLinkBD quality and language guide.",
    "Quality Guide", simple_body("quality-guide/", "Quality Guide", "File-sharing culture invented a shorthand for resolution and audio. Here is what those labels usually mean.",
    [("Quality labels", quality_table()),
     ("Choosing a quality",
      "<p><strong>480p</strong> — compact size, good for mobile data and small screens. <strong>720p</strong> — balanced HD for most phones and laptops. <strong>1080p</strong> — full HD for large screens and smart TVs. <strong>HEVC / x265</strong> — high-efficiency compression, HD quality at a smaller size; some older players may not support it, so check the <a href=\"/hevc-vs-avc/\">HEVC vs AVC</a> page.</p>"),
     ("Audio and source labels",
      "<p><strong>Dual Audio</strong> — two language tracks in one file (for example Hindi + English); switch in the player. <strong>WEB-DL / BluRay</strong> — source labels describing where a copy originated and its typical quality. Bangla and Hindi are the most common audio tracks; South Indian films often ship with a Hindi dub or dual audio. Filter by language and quality from the category pages.</p>")]))

add("hevc-vs-avc/", "HEVC vs AVC — Which Video Codec to Choose | MovieLinkBD",
    "HEVC (x265) vs AVC (x264): file size, quality and device support compared, in plain language — the MovieLinkBD guide.",
    "HEVC vs AVC", simple_body("hevc-vs-avc/", "HEVC vs AVC", "HEVC and AVC are two ways of compressing video. Both can look great — they differ in size and in which devices play them smoothly.",
    [("What AVC (x264) is",
      "<p>AVC, also called H.264 or x264, is the older, near-universal codec. Almost every phone, laptop, TV and browser plays it without trouble. Files are larger than HEVC at the same quality.</p>"),
     ("What HEVC (x265) is",
      "<p>HEVC, also called H.265 or x265, is the newer, high-efficiency codec. It keeps HD quality at a noticeably smaller size — useful on limited data or storage. Newer phones and smart TVs support it; some older devices and players do not, and may stutter or refuse to play.</p>"),
     ("Which to pick",
      "<div class=\"tablewrap\"><table><thead><tr><th>Situation</th><th>Pick</th></tr></thead><tbody><tr><td>Older phone or TV, or unsure about support</td><td>AVC (x264)</td></tr><tr><td>Modern phone or TV, saving data or storage</td><td>HEVC (x265)</td></tr><tr><td>Playing in a browser on a laptop</td><td>Either — most modern browsers handle both</td></tr></tbody></table></div>"),
     ("If a file will not play",
      "<p>Try a different player app, or look for the same title labelled AVC instead of HEVC. Updating your player or device software also helps.</p>")]))

add("how-to-find/", "How to Find a Title on MovieLinkBD | MovieLinkBD",
    "How to find a movie or web series in the MovieLinkBD guide: pick a category, search the exact title, choose a quality, then watch on a licensed service.",
    "How to Find", simple_body("how-to-find/", "How to Find a Title", "Four steps from a title in your head to something playing on your screen.",
    [("Step 1 — Pick a category",
      "<p>Start by language (Bangla, Hindi, Dual Audio) or section (Movies, Web Series, Live TV). The <a href=\"/\">home page</a> lists every category.</p>"),
     ("Step 2 — Search the exact title",
      "<p>Use the search box on the home page for a specific film or show. Spelling matters — try the common alternate spellings on the <a href=\"/name-spellings/\">Name &amp; Spellings</a> page if your first search finds nothing.</p>"),
     ("Step 3 — Choose quality",
      "<p>720p or 1080p for TVs, 480p or HEVC to save data. The <a href=\"/quality-guide/\">Quality Guide</a> explains every label.</p>"),
     ("Step 4 — Watch on a licensed service",
      "<p>Check the <a href=\"/where-to-watch/\">Where to Watch</a> page — many titles are also available on licensed streaming apps such as Chorki, Hoichoi, Netflix or Prime Video.</p>")]))

add("subtitles/", "Subtitles Guide — How Subtitles Work | MovieLinkBD",
    "A plain-language guide to subtitles: what they are, how to turn them on, and which subtitle options to expect for Bangla, Hindi and English titles.",
    "Subtitles", simple_body("subtitles/", "Subtitles", "Subtitles let you follow a title in a language you do not speak — or catch every line when the audio is quiet.",
    [("What subtitles are",
      "<p>Subtitles are text shown on screen, timed to the dialogue. They can translate a foreign-language title, or repeat the original dialogue for viewers who prefer reading along.</p>"),
     ("Turning subtitles on",
      "<p>In most players and streaming apps, look for the speech-bubble or “CC” icon while a title is playing, then pick your language. On licensed apps the subtitle language is usually listed on the title page before you press play.</p>"),
     ("What to expect by language",
      "<p>Bangla and Hindi titles on licensed services often carry English subtitles. English and Korean titles commonly carry Bangla or English subtitle options depending on the service. If a title has no subtitle option listed, the service does not offer one for that title.</p>")]))

add("data-saving/", "Data Saving Guide — Watch More, Use Less Data | MovieLinkBD",
    "Practical data-saving tips for watching movies and series on mobile data in Bangladesh: lower quality, HEVC, Wi-Fi and offline viewing on licensed apps.",
    "Data Saving", simple_body("data-saving/", "Data Saving", "Video is the hungriest thing on a mobile data plan. A few choices can cut usage sharply without ruining the picture.",
    [("Pick a lower quality",
      "<p>480p uses far less data than 1080p and still looks fine on a phone screen. 720p is the middle ground for most phones and laptops. See the <a href=\"/quality-guide/\">Quality Guide</a>.</p>"),
     ("Prefer HEVC where your device supports it",
      "<p>HEVC (x265) keeps HD quality at a smaller size than AVC. Check the <a href=\"/hevc-vs-avc/\">HEVC vs AVC</a> page before relying on it.</p>"),
     ("Use Wi-Fi and offline viewing",
      "<p>Watch on Wi-Fi when you can. Several licensed apps let you save a title for offline viewing over Wi-Fi and watch it later without data — look for the offline or save option inside the app.</p>"),
     ("Mind live TV",
      "<p>Live TV streams continuously, so an hour of live TV can use more data than an hour of a saved episode at the same quality. Lower the quality inside the live TV app if you are on mobile data.</p>")]))

add("official-domains/", "Official MovieLinkBD Domains | MovieLinkBD",
    "The official MovieLinkBD domains, listed as text: movielinkbd.com, .one, .tv, .app, .info, .work and .shop. Any other address using the name is not official.",
    "Official Domains", simple_body("official-domains/", "Official Domains", "The official set of MovieLinkBD domains. Any other address using the MovieLinkBD name is not run by this team.",
    [("Official domains",
      "<p>The official domains are:</p><ul>" + "".join(f"<li><strong>{d}</strong></li>" for d in OFFICIAL_DOMAINS) + "</ul><p>They are listed here as text so you can check an address against them. The official address for this guide is movielinkbd.com.</p>"),
     ("How to spot a copy",
      "<p>Copy sites use slightly different spellings or extensions to borrow the name and logo. Always check the address bar reads one of the domains above — and for this guide, movielinkbd.com. See also <a href=\"/is-it-safe/\">Is It Safe?</a> and <a href=\"/name-spellings/\">Name &amp; Spellings</a>.</p>")]))

add("name-spellings/", "MovieLinkBD Name & Spellings | MovieLinkBD",
    "MovieLinkBD is also searched as Movie Link BD, MovieLink, Movilink or Move Link BD. This page lists the common spellings and the typing slips to watch for.",
    "Name & Spellings", simple_body("name-spellings/", "Name & Spellings", "One brand, many spellings. Here is how people write it — and which versions are just typos.",
    [("Common spellings",
      "<p>MovieLinkBD, Movie Link BD, MovieLink, Movilink and Move Link BD all refer to the same brand in search. This guide uses <strong>MovieLinkBD</strong>.</p>"),
     ("Typing slips",
      "<p>Addresses such as movielinkbd.xom or movielinkbd.l are typing slips for movielinkbd.com. Some look-alike domains deliberately register common misspellings, so check the address bar reads movielinkbd.com.</p>"),
     ("Not official",
      "<p>movielinkbd.net is not operated by this team. It copies the MovieLinkBD name, layout and description text, but it is not affiliated with us. See the <a href=\"/official-domains/\">Official Domains</a> page for the full official list.</p>")]))

add("is-it-safe/", "Is MovieLinkBD Safe? | MovieLinkBD",
    "Is MovieLinkBD safe to use? The official domains are the safe way to reach the brand — start from movielinkbd.com and avoid look-alike sites.",
    "Is It Safe?", simple_body("is-it-safe/", "Is It Safe?", "The official MovieLinkBD domains are the safe way to reach the brand.",
    [("Stay on official domains",
      "<p>Always start from an official domain or this guide rather than an unknown look-alike site. Check the address bar reads movielinkbd.com, and compare any other address against the <a href=\"/official-domains/\">Official Domains</a> list.</p>"),
     ("General safety",
      "<p>Keep your device protected as you would on any free content site: keep your browser and system updated, do not enter passwords or payment details on a site you reached from an unknown link, and be wary of pop-ups asking you to install anything.</p>"),
     ("No account needed",
      "<p>This guide is free to browse. No account or subscription is required, and this guide never asks for your password or payment details.</p>")]))

add("where-to-watch/", "Where to Watch — Licensed Streaming Services | MovieLinkBD",
    "Where to watch movies and series legally: Chorki, Hoichoi, Toffee, Netflix, Prime Video and JioHotstar — what each service is best for.",
    "Where to Watch", simple_body("where-to-watch/", "Where to Watch", "Many titles are also available on licensed streaming apps — useful to know alongside this guide.",
    [("Licensed services", platform_cards()),
     ("A note on names and trademarks",
      "<p>All names and trademarks shown are the property of their respective owners. MovieLinkBD is an independent guide and is not affiliated with, endorsed by, or partnered with any of these services.</p>")]))

add("about/", "About MovieLinkBD | MovieLinkBD",
    "About MovieLinkBD: an informational guide to movies and web series for Bangladeshi audiences — what it is, what it is not, and how it is kept current.",
    "About", simple_body("about/", "About MovieLinkBD", "MovieLinkBD is an informational brand and guide page about movies, web series and where to watch.",
    [("What this guide is",
      "<p>A practical 2026 guide to the latest movies and web series — Bangla, Hindi, Dual Audio, South Indian and more — how the quality labels work, and how to reach licensed streaming services safely. The catalogue listing is updated every day and this guide is refreshed for 2026.</p>"),
     ("What this guide is not",
      "<p>This guide does not host media files. It is not affiliated with, endorsed by, or partnered with any streaming service named here. Films, web series and TV shows may be protected by copyright, and users are responsible for complying with the laws of their own country.</p>"),
     ("Editorial note",
      "<p>By MovieLinkBD Editorial. Updated 2 Dec 2026. Figures such as “17,000+ titles, 25 languages, 23 genres” are shown as listed in the guide, not as independently verified facts.</p>")]))

add("contact/", "Contact MovieLinkBD | MovieLinkBD",
    "Contact MovieLinkBD: reach the editorial team by email at contact@movielinkbd.com. This guide has no account system and no form backend.",
    "Contact", simple_body("contact/", "Contact", "Questions about this guide, a correction, or a copyright notice? Email the editorial team.",
    [("Email",
      f"<p>Editorial contact: <strong>{CONTACT_EMAIL}</strong></p><p>Please include the page address and the exact text you are writing about so we can find it quickly.</p>"),
     ("Copyright notices",
      "<p>For copyright or DMCA notices, see the <a href=\"/dmca/\">DMCA &amp; Copyright Policy</a> page for what to include. We act on valid notices.</p>"),
     ("A note on replies",
      "<p>This guide has no account system and no form backend — email is the only contact route, and replies come from the editorial team, not an automated system.</p>")]))

add("dmca/", "DMCA & Copyright Policy | MovieLinkBD",
    "MovieLinkBD DMCA and copyright policy: this guide hosts no media files, respects intellectual-property rights, and acts on valid takedown notices.",
    "DMCA", simple_body("dmca/", "DMCA & Copyright Policy", "We respect intellectual-property rights and act on valid notices. This guide hosts no media files.",
    [("No hosted media",
      "<p>MovieLinkBD.com is an informational brand and guide page about movies, web series and where to watch. This site does not host, store or serve any films, web series, TV shows or other media files. It lists titles, categories and quality labels only, and points readers to licensed streaming services.</p>"),
     ("Copyright notice",
      "<p>Films, web series and TV shows may be protected by copyright, and users are responsible for complying with the laws of their own country.</p>"),
     ("How to send a valid notice",
      f"<p>If you are a rights holder (or their authorised agent) and believe content on this guide infringes your rights, send a notice to <strong>{CONTACT_EMAIL}</strong> with: (1) identification of the copyrighted work; (2) the exact page address (URL) of the material you object to; (3) your contact details; (4) a statement that you have a good-faith belief the use is not authorised; (5) a statement, under penalty of perjury, that the information is accurate and that you are authorised to act; (6) your physical or electronic signature.</p>"),
     ("What happens next",
      "<p>We review valid notices promptly and remove or amend the identified guide content where appropriate. Notices that do not identify a specific page or work cannot be acted on.</p>"),
     ("Counter-notices",
      "<p>If you believe guide content was removed in error, you may send a counter-notice to the same address with the same level of detail, including your consent to the jurisdiction of the courts where you are located.</p>")]))

add("privacy/", "Privacy Policy | MovieLinkBD",
    "MovieLinkBD privacy policy: this guide collects no accounts, no passwords and no payment details, and uses no tracking beyond basic anonymous visit counts.",
    "Privacy", simple_body("privacy/", "Privacy Policy", "This guide is free to read and asks for nothing from you. This policy explains what little data is involved.",
    [("What we collect",
      "<p>Nothing you type into this guide is sent to a server: the home-page search filters the on-page title list inside your own browser. We keep no accounts, passwords or payment details, because this guide has no account system and no payment system.</p>"),
     ("Email contact",
      f"<p>If you email us at {CONTACT_EMAIL}, we receive your email address and message, and we use them only to reply to you. We do not sell or share contact emails.</p>"),
     ("Third-party links",
      "<p>This guide links to licensed streaming services (Chorki, Hoichoi, Toffee, Netflix, Prime Video, JioHotstar). Those services have their own privacy policies; this policy does not cover them.</p>"),
     ("Changes",
      "<p>If this policy changes, the updated version will be posted on this page with a new date.</p>")]))

add("terms/", "Terms of Use | MovieLinkBD",
    "MovieLinkBD terms of use: this is an informational guide only, it hosts no media, and users are responsible for complying with the laws of their own country.",
    "Terms", simple_body("terms/", "Terms of Use", "By using this guide you agree to these terms. They are short, and they are the whole deal.",
    [("An informational guide",
      "<p>MovieLinkBD is an informational guide to movies, web series and where to watch. It does not host media files and does not provide access to media files.</p>"),
     ("Accuracy",
      "<p>Guide listings, ratings and figures are shown as listed in the guide at the time of writing. Titles, availability and details change; always check the licensed service itself for the current position.</p>"),
     ("Copyright and the law",
      "<p>Films, web series and TV shows may be protected by copyright. You are responsible for complying with the laws of your own country. See the <a href=\"/dmca/\">DMCA &amp; Copyright Policy</a>.</p>"),
     ("No warranties",
      "<p>This guide is provided “as is”, without warranties of any kind. We are not liable for decisions you make based on guide listings.</p>")]))

add("developer/", "Developer — SP Siam Ahmed | MovieLinkBD",
    "MovieLinkBD was developed by SP Siam Ahmed, Full Stack Web Developer and CEO of Nlith Agency, Bangladesh.",
    "Developer", simple_body("developer/", "Developer", "This guide was built by SP Siam Ahmed.",
    [("SP Siam Ahmed",
      "<p><strong>SP Siam Ahmed</strong> — Full Stack Web Developer, CEO of Nlith Agency, Bangladesh. He builds multi-page, search-friendly websites and web apps for Bangladeshi audiences.</p>"),
     ("Project by Nlith Agency",
      "<p>MovieLinkBD is a project by Nlith Agency. See more of the developer's work on the <a href=\"https://sp-siam-ahmed.netlify.app/\" target=\"_blank\" rel=\"noopener noreferrer\">SP Siam Ahmed portfolio</a>.</p>")]))

# ------------------------------------------------------------- build ---
def write_file(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def main():
    count = 0
    for p in PAGES:
        html = page(p, p["body"], p.get("faqs"), p.get("extra_js", ""))
        rel = "index.html" if p["slug"] == "" else p["slug"] + "index.html"
        write_file(rel, html)
        count += 1
    # sitemap
    urls = "".join(
        f"  <url><loc>{BASE}/{p['slug']}</loc><lastmod>{BUILD_DATE}</lastmod>"
        f"<changefreq>weekly</changefreq><priority>{'1.0' if p['slug']=='' else '0.8'}</priority></url>\n"
        for p in PAGES)
    write_file("sitemap.xml",
               '<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    write_file("robots.txt",
               f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write_file("favicon.svg",
               '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b0b10"/><text x="32" y="44" font-size="34" text-anchor="middle" fill="#f5a623" font-family="sans-serif" font-weight="bold">M</text></svg>\n')
    print(f"Built {count} pages + sitemap.xml + robots.txt + favicon.svg -> {OUT}")

if __name__ == "__main__":
    main()
