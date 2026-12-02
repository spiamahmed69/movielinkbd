#!/usr/bin/env python3
"""Checks for the MovieLinkBD static guide site. Run: python3 check.py
Asserts: every page exists; unique title + meta description + canonical;
no emoji in any generated HTML; no href containing 'download' and no
'Download' button/link text; all internal links resolve; sitemap lists
every page."""
import os
import re
import sys
import xml.etree.ElementTree as ET

OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://movielinkbd-1.netlify.app"

PAGES = ["", "latest/", "movies/", "web-series/", "bangla/", "bangla-dubbed/",
         "bollywood/", "hindi/", "hindi-dubbed/", "south-indian/", "dual-audio/",
         "english/", "anime/", "k-drama/", "action/", "thriller/", "horror/",
         "romance/", "animation/", "live-tv/", "quality-guide/", "hevc-vs-avc/",
         "how-to-find/", "subtitles/", "data-saving/", "official-domains/",
         "name-spellings/", "is-it-safe/", "where-to-watch/", "about/",
         "contact/", "dmca/", "privacy/", "terms/", "developer/"]

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U00002B00-\U00002BFF"
    "\U0000FE0F\U0001F1E6-\U0001F1FF]", re.UNICODE)

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)

files = {}
titles, descs, canonicals = set(), set(), set()
for slug in PAGES:
    rel = "index.html" if slug == "" else slug + "index.html"
    path = os.path.join(OUT, rel)
    check(os.path.isfile(path), f"page exists: /{slug}")
    if not os.path.isfile(path):
        continue
    html = open(path, encoding="utf-8").read()
    files[slug] = html
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    check(bool(m and m.group(1).strip()), f"title present: /{slug}")
    if m:
        check(m.group(1).strip() not in titles, f"title unique: /{slug}")
        titles.add(m.group(1).strip())
    m = re.search(r'<meta name="description" content="([^"]+)"', html)
    check(bool(m and m.group(1).strip()), f"meta description present: /{slug}")
    if m:
        check(m.group(1).strip() not in descs, f"meta description unique: /{slug}")
        descs.add(m.group(1).strip())
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    check(bool(m), f"canonical present: /{slug}")
    if m:
        check(m.group(1) == BASE + "/" + slug, f"canonical correct: /{slug} -> {m.group(1)}")
        check(m.group(1) not in canonicals, f"canonical unique: /{slug}")
        canonicals.add(m.group(1))
    check(not EMOJI_RE.search(html), f"no emoji: /{slug}")
    check("download" not in html.lower(), f"no 'download' wording: /{slug}")
    check(not re.search(r'href="[^"]*download', html, re.I), f"no download href: /{slug}")
    check(">Download<" not in html and "Download " not in html, f"no Download link text: /{slug}")
    # no links to mirror/live-library domains
    for bad in ("movielinkbd.tv", "movielinkbd.one", "movielinkbd.info",
                "movielinkbd.work", "movielinkbd.shop", "movielinkbd.app"):
        check(f'href="https://{bad}' not in html and f'href="http://{bad}' not in html,
              f"no href to {bad}: /{slug}")

# internal links resolve
all_slugs = set(PAGES)
for slug, html in files.items():
    for href in re.findall(r'href="(/[^"]*)"', html):
        target = href.lstrip("/")
        if target.startswith(("http", "#")):
            continue
        target = target.split("#")[0].split("?")[0]
        if target in ("", "favicon.svg"):
            continue
        ok = target in all_slugs or target.rstrip("/") + "/" in all_slugs
        check(ok, f"internal link resolves: /{slug} -> {href}")

# sitemap
smap = os.path.join(OUT, "sitemap.xml")
check(os.path.isfile(smap), "sitemap.xml exists")
if os.path.isfile(smap):
    root = ET.parse(smap).getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    listed = {el.text for el in root.iter(ns + "loc")}
    for slug in PAGES:
        check(BASE + "/" + slug in listed, f"sitemap lists /{slug}")
    check(len(listed) == len(PAGES), f"sitemap count == page count ({len(listed)})")

check(os.path.isfile(os.path.join(OUT, "robots.txt")), "robots.txt exists")

# SEO weighting (home page): title starts with MovieLinkBD, H1 contains
# MovieLinkBD, first paragraph uses the keyword "movielinkbd", and a
# clearly-marked Latest updates section is present for regular refreshes.
home = files.get("", "")
m = re.search(r"<title>(.*?)</title>", home, re.S)
check(bool(m and m.group(1).strip().startswith("MovieLinkBD")),
      "home title starts with MovieLinkBD")
m = re.search(r"<h1>(.*?)</h1>", home, re.S)
check(bool(m and "MovieLinkBD" in re.sub(r"<[^>]+>", "", m.group(1))),
      "home H1 contains MovieLinkBD")
paras = re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", home, re.S)
first_text = re.sub(r"<[^>]+>", "", paras[0]) if paras else ""
check("movielinkbd" in first_text.lower(),
      f"home first paragraph uses keyword 'movielinkbd' ({first_text[:60]}...)")
check("Latest updates" in home and "LATEST-UPDATES" in home,
      "home has clearly-marked Latest updates section")
check("Updated 2 Dec 2026" in home, "home Latest updates section carries a date")

print()
if failures:
    print(f"{len(failures)} FAILURES")
    sys.exit(1)
print(f"ALL CHECKS PASSED ({len(PAGES)} pages)")
