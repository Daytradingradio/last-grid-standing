#!/usr/bin/env python3
"""Builds the Last Grid Standing static site.

Each page body lives in src/<name>.html. Its first three lines are:
  title: Page Title
  desc: Meta description
  nav: nav-key
Run:  python3 build.py   -> writes <name>.html files at the repo root.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"

TOWER = ('<svg viewBox="-52 -22 104 244" aria-hidden="true"><g fill="none" stroke="currentColor" '
         'stroke-width="9" stroke-linejoin="round" stroke-linecap="round"><path d="M-32 220 L-8 0 L8 0 L32 220 '
         'M-48 40 L48 40 M-36 80 L36 80 M-8 0 L0 -18 L8 0 M-28 180 L24 130 M28 180 L-24 130 M-22 130 L18 85 '
         'M22 130 L-18 85 M-16 80 L12 40 M16 80 L-12 40"/></g></svg>')

def ico(d):
    return ('<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>')

ICONS = {
    "mic": ico('<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/>'),
    "pack": ico('<path d="M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><rect x="4" y="6" width="16" height="16" rx="3"/><path d="M8 13h8v5H8zM12 13v-2"/>'),
    "flame": ico('<path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-5 3-7 0 2 1 3 2 3 0-3 0-5 1-8z"/>'),
    "fish": ico('<path d="M2 12c3-5 9-6 14-3l4-3v12l-4-3c-5 3-11 2-14-3z"/><circle cx="8" cy="11" r="1"/>'),
    "leaf": ico('<path d="M4 20C4 10 10 4 20 4c0 10-6 16-16 16zM4 20l9-9"/>'),
    "shield": ico('<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M9 12l2 2 4-4"/>'),
    "bolt": ico('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
    "drop": ico('<path d="M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z"/>'),
    "cross": ico('<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M12 7v10M7 12h10"/>'),
    "radio": ico('<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M7 8l10-5M7 15h4M16 14.5a1.5 1.5 0 1 0 0 .01"/>'),
    "compass": ico('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'),
    "home": ico('<path d="M3 11l9-8 9 8M5 9v12h14V9"/><rect x="10" y="14" width="4" height="7"/>'),
    "sun": ico('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
    "food": ico('<path d="M4 10h16v3a8 8 0 0 1-16 0zM8 6c0-2 2-2 2-4M12 6c0-2 2-2 2-4"/>'),
    "target": ico('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'),
    "check": ico('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 9l2 2 4-4M8 15h8"/>'),
    "users": ico('<circle cx="9" cy="8" r="3.5"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M16 4a3.5 3.5 0 0 1 0 7M18 15c2.5.5 4 2.5 4 6"/>'),
    "spotify": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm4.6 14.4a.6.6 0 0 1-.9.2c-2.4-1.5-5.4-1.8-9-1a.6.6 0 1 1-.3-1.2c3.9-.9 7.2-.5 9.9 1.1.3.2.4.6.3.9zm1.2-2.7a.8.8 0 0 1-1.1.3c-2.7-1.7-6.9-2.2-10.1-1.2a.8.8 0 0 1-.5-1.5c3.7-1.1 8.3-.6 11.4 1.3.4.2.5.7.3 1.1zm.1-2.8C14.7 9 9.4 8.8 6.3 9.7a.9.9 0 1 1-.5-1.8c3.6-1.1 9.4-.9 13.1 1.3a.9.9 0 0 1-1 1.7z"/></svg>',
    "apple": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="9.5" r="2.5"/><path d="M12 13v8M6.3 16.5a8 8 0 1 1 11.4 0"/></svg>',
}

NAV = [
    ("index", "Home"), ("start-here", "Start Here"), ("episodes", "Episodes"), ("gear", "Gear"),
    ("skills", "Skills"), ("hunt-fish", "Hunt &amp; Fish"), ("wild-plants", "Wild Plants"),
    ("home-defense", "Home Defense"), ("scenarios", "What Next"), ("tools", "Tools"), ("team", "Team"),
]

def page(name, title, desc, navkey, body):
    links = "".join(
        f'<li><a href="{k}.html"{" aria-current=page" if k == navkey else ""}>{label}</a></li>'
        for k, label in NAV)
    full_title = "Last Grid Standing — Everything You Need When Everything Fails" if name == "index" \
        else f"{title} | Last Grid Standing"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#4B5320">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&amp;family=Black+Ops+One&amp;family=Inter:wght@400;500;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=10">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="hazard" aria-hidden="true"></div>
<header class="site-header">
<div class="head-top">
<a class="brand" href="index.html"><span style="color:#E8701A">{TOWER}</span><span><b>LAST GRID STANDING</b><small>PREPARE. DEFEND. ENDURE.</small></span></a>
<div class="head-gauge"><div class="threat-gauge-mini"></div></div>
</div>
<nav class="nav" aria-label="Main">
<button class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button>
<ul id="menu">{links}</ul>
</nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="foot-grid">
<div>
<a class="brand" href="index.html"><span style="color:#E8701A">{TOWER}</span><span><b>LAST GRID STANDING</b><small>A WEEKLY SURVIVAL PODCAST</small></span></a>
<p style="margin-top:16px;color:#C9C4B0;max-width:340px">Everything you need when everything fails. Grid-down preparedness, self-reliance and the skills to see it through.</p>
</div>
<div><h4>Learn</h4><ul><li><a href="start-here.html">Start Here</a></li><li><a href="skills.html">Skills</a></li><li><a href="hunt-fish.html">Hunt &amp; Fish</a></li><li><a href="wild-plants.html">Wild Plants</a></li><li><a href="scenarios.html">What Next Scenarios</a></li></ul></div>
<div><h4>Prepare</h4><ul><li><a href="gear.html">Gear &amp; Checklists</a></li><li><a href="home-defense.html">Home Defense</a></li><li><a href="tools.html">Readiness Tools</a></li></ul></div>
<div><h4>The Show</h4><ul><li><a href="episodes.html">Episodes</a></li><li><a href="team.html">Meet the Team</a></li><li><a href="sponsors.html">Sponsor the Show</a></li><li><a href="about.html">About</a></li></ul></div>
</div>
<p class="fine">© <span data-year>2026</span> Last Grid Standing. Information on this site is for general education only — it is not medical, legal or professional advice. Know and follow your local, state and federal laws on firearms, hunting, fishing, trapping and foraging.</p>
</div>
</footer>
<script src="assets/main.js?v=6"></script>
<script src="https://daytradingradio.com/threat-gauge/mini.js" defer></script>
</body>
</html>
"""

GEARLINKS = [
    (r"squeeze (or straw )?filter|filter bottle|straw filter", "squeeze-water-filter"),
    (r"gravity filter|water filter", "gravity-water-filter"),
    (r"purification tablets|chlorine dioxide tablets|\btablets\b", "water-purification-tablets"),
    (r"55-gallon|water barrel", "water-storage-barrel"),
    (r"bathtub (water )?bladder|tub water bladder", "bathtub-water-bladder"),
    (r"water jugs|food-grade water jugs|jugs", "water-storage-jugs"),
    (r"camp stove", "camp-stove"),
    (r"sleeping bag", "cold-weather-sleeping-bag"),
    (r"indoor-safe (propane )?heater|indoor-rated heat", "indoor-safe-propane-heater"),
    (r"carbon[- ]monoxide detector|\bCO detector", "co-detector"),
    (r"headlamp", "headlamp"),
    (r"lantern", "led-lantern"),
    (r"power station", "portable-power-station"),
    (r"generator", "dual-fuel-generator"),
    (r"weather radio", "noaa-weather-radio"),
    (r"\bFRS\b|\bGMRS\b|walkie", "two-way-radios"),
    (r"tourniquet", "tourniquet"),
    (r"trauma kit|first-aid kit|first aid kit", "trauma-first-aid-kit"),
    (r"fixed-blade knife", "fixed-blade-knife"),
    (r"multitool", "multitool"),
    (r"ferro rod", "ferro-rod"),
    (r"\bcompass\b", "compass"),
    (r"freeze-dried|long-term emergency food", "emergency-food-kit"),
    (r"document (pouch|bag)|waterproof pouch", "fireproof-document-bag"),
    (r"backpack", "go-bag-backpack"),
    (r"quick-access safe|gun safe", "quick-access-gun-safe"),
    (r"pepper spray", "pepper-spray"),
    (r"binoculars", "hunting-binoculars"),
    (r"spinning (rod|combo)|rod and reel", "spinning-rod-combo"),
    (r"cage trap", "trapping-starter-kit"),
]

SHORT = {"squeeze-water-filter":"Squeeze filter","gravity-water-filter":"Water filter","water-purification-tablets":"Tablets",
 "water-storage-barrel":"Water barrel","bathtub-water-bladder":"Tub bladder","water-storage-jugs":"Water jugs","camp-stove":"Camp stove",
 "cold-weather-sleeping-bag":"Sleeping bag","indoor-safe-propane-heater":"Heater","co-detector":"CO detector","headlamp":"Headlamp",
 "led-lantern":"Lantern","portable-power-station":"Power station","dual-fuel-generator":"Generator","noaa-weather-radio":"Weather radio",
 "two-way-radios":"Radios","tourniquet":"Tourniquet","trauma-first-aid-kit":"First-aid kit","fixed-blade-knife":"Knife","multitool":"Multitool",
 "ferro-rod":"Ferro rod","compass":"Compass","emergency-food-kit":"Emergency food","fireproof-document-bag":"Document bag","go-bag-backpack":"Backpack","quick-access-gun-safe":"Gun safe","pepper-spray":"Pepper spray","hunting-binoculars":"Binoculars","spinning-rod-combo":"Rod & reel","trapping-starter-kit":"Trapping kit","fishing-tackle-kit":"Tackle kit"}

def add_gear_links(name, body):
    """Puts a small 'Guide' button next to every mention of a gear item in list items and card titles."""
    if name.startswith("gear-") or name in ("index", "tools"):
        return body
    def link(m):
        inner = m.group(2)
        if 'class="gl"' in inner:
            return m.group(0)
        plain = re.sub(r"<[^>]+>", "", inner)
        added, btns = set(), ""
        for pat, slug in GEARLINKS:
            if slug not in added and re.search(pat, plain, re.I):
                added.add(slug); btns += f' <a class="gl" href="gear-{slug}.html">{SHORT.get(slug, "Gear")} guide →</a>'
                if len(added) == 2: break
        return f"{m.group(1)}{inner}{btns}{m.group(3)}"
    body = re.sub(r"(<li>)(.*?)(</li>)", link, body, flags=re.S)
    body = re.sub(r"(<h3>)([^<]*)(</h3>)", link, body)
    return body

def build():
    count = 0
    for f in sorted(SRC.glob("*.html")):
        text = f.read_text(encoding="utf-8")
        meta, body = {}, []
        lines = text.splitlines()
        for i, line in enumerate(lines[:3]):
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        body = "\n".join(lines[3:])
        body = re.sub(r"\{\{icon:(\w+)\}\}", lambda m: ICONS[m.group(1)], body)
        body = body.replace("{{tower}}", TOWER)
        part = SRC / "_gear-guides-grid.part"
        if "{{gear-guides}}" in body and part.exists():
            body = body.replace("{{gear-guides}}", re.sub(r"\{\{icon:(\w+)\}\}", lambda m: ICONS[m.group(1)], part.read_text()))
        body = add_gear_links(f.stem, body)
        (ROOT / f"{f.stem}.html").write_text(
            page(f.stem, meta["title"], meta["desc"], meta["nav"], body), encoding="utf-8")
        count += 1
    print(f"built {count} pages")

if __name__ == "__main__":
    build()
