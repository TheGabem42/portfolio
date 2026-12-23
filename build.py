#!/usr/bin/env python3
"""Builds the site from content.py.   Run:  python3 build.py

To replace a placeholder, save the photo as photos/<code>.jpg (or .png / .webp),
for example photos/2.1a.jpg, and build again.
"""
import json
import re
from html import escape
from pathlib import Path

import content as C

ROOT = Path(__file__).resolve().parent
FONT = "https://fonts.googleapis.com/css2?family=Manrope:wght@500;700&family=Poppins:wght@400;600&display=swap"
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='4' "
        "fill='%2314202b'/%3E%3Ctext x='16' y='21.5' font-family='Arial' font-weight='700' font-size='15' fill='white' "
        "text-anchor='middle'%3EGS%3C/text%3E%3C/svg%3E")
shots = {}
mm = lambda x: str(int(x + .5))  # 20.5 shows as 21


def pic(code, desc, where, up="", cls=""):
    """A photo if photos/<code> exists, otherwise a labeled placeholder."""
    if shots.setdefault(code, (desc, where))[0] != desc:
        raise SystemExit(f"photo code {code} is used for two different photos")
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (ROOT / "photos" / f"{code}.{ext}").exists():
            return f'<img class="pic {cls}" src="{up}photos/{code}.{ext}" alt="{escape(desc)}"{"" if code.startswith("1") and len(code) == 2 else ' loading="lazy"'}>'
    return (f'<div class="pic ph {cls}" role="img" aria-label="Photo placeholder {code}: {escape(desc)}">'
            f"<b>pic {code}</b><span>{escape(desc)}</span></div>")


def body_html(part):
    return part if isinstance(part, str) else "<ul>" + "".join(f"<li>{x}</li>" for x in part) + "</ul>"


def page(path, title, desc, main, cls=""):
    up = "../" * path.count("/")
    nav = "".join(f'<a class="{k}" href="{up}index.html#{k}">{c["nav"]}</a>' for k, c in C.CHAPTERS.items())
    tools = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in C.TOOLS)
    out = ROOT / path
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT.replace('&', '&amp;')}">
<link rel="stylesheet" href="{up}style.css">
</head>
<body class="{cls}">
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap"><a class="brand" href="{up}index.html">{C.NAME}</a><nav aria-label="Chapters">{nav}</nav><a class="btn" href="mailto:{C.EMAIL}">Contact</a></div></div>
<main id="main">
{main}
</main>
<footer class="foot"><div class="wrap">
<div><h2>{C.NAME}</h2><p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p><p>{C.EDUCATION}</p></div>
<dl>{tools}</dl>
</div></footer>
<script src="{up}site.js" defer></script>
</body>
</html>
""", encoding="utf-8")


# ------------------------------------------------------------------ drawings
def scale_boards():
    """Every Virtus board outline at one scale, in mm."""
    b = {x["n"]: x for x in C.BOARDS}
    place = [  # board number, which size, x, y
        (3, 2, 0, 0), (3, 1, 296.6, 0), (6, 0, 522.9, 0), (4, 0, 604.2, 0),
        (3, 0, 0, 106.8), (9, 0, 164, 106.8), (8, 0, 235, 106.8), (7, 0, 283, 106.8), (1, 0, 423.6, 106.8), (2, 0, 517.7, 106.8), (13, 0, 589.9, 106.8),
        (10, 0, 283, 175), (11, 0, 330, 175), (12, 0, 374, 175), (14, 0, 423.6, 175), (5, 0, 451, 175),
    ]
    out = ""
    for n, i, x, y in place:
        w, h = b[n]["size"][i]
        fs = min(11, h * .95)
        name = b[n]["title"] + (f", {(4, 6, 8)[i]} outputs" if n == 3 else "")
        out += (f'<a href="projects/{b[n]["slug"]}.html" data-n="{n}" class="l{b[n]["layers"]}" aria-label="{escape(name)}"><title>{escape(name)}</title>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.2"/>'
                f'<text x="{x + w / 2:.1f}" y="{y + h / 2:.1f}" style="font-size:{fs:.1f}px">{n}</text></a>')
    return (f'<figure class="scale-fig"><div class="scale"><svg viewBox="-1 -1 642.2 205.6" role="group" aria-label="Outlines of all 16 board layouts at the same scale">{out}</svg></div>'
            '<figcaption>All 16 layouts at the same scale. The longest is 287 mm, the shortest 21 mm. '
            '<span class="key"></span>2 layers <span class="key k4"></span>4 layers. Select a board to open its page.</figcaption></figure>')


def safety_figure():
    """Old boards against the new one, in mm at one scale."""
    old = [("Power distribution", 200, 112, 0, 0), ("Fault latch", 81, 100, 208, 0), ("Brake check", 70, 88, 0, 120),
           ("DC-DC", 75, 75, 78, 120), ("Lights", 40, 40, 161, 120)]
    r = ""
    for name, w, h, x, y in old:
        r += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="var(--panel)" stroke="var(--quiet)" stroke-width=".8"/>'
              f'<text x="{x + 6}" y="{y + 14}" style="font-size:9px">{name}</text>')
    r += ('<rect x="330" y="0" width="154" height="94" rx="2" fill="var(--accent)"/>'
          '<text x="337" y="16" style="font-size:10px;fill:#fff;font-weight:650">New safety board</text>')
    return (f'<figure class="draw"><svg viewBox="-1 -1 486 210" role="img" aria-label="Five old boards drawn to scale beside the single board that replaced them">{r}</svg>'
            "<figcaption>The five boards on the left became the one on the right. All drawn at the same scale.</figcaption></figure>")


def burnin_figure():
    """One cycle of the burn-in test: commanded actuator travel and relay states."""
    x0, sx, w = 110, 84, 8
    rows = ["Steering", "Bucket", "Throttle", "Relay 1", "Relay 2"]
    r = ""
    for t in range(w + 1):
        x = x0 + t * sx
        r += f'<line x1="{x}" x2="{x}" y1="10" y2="300" stroke="var(--line)"/><text x="{x}" y="320" text-anchor="middle">{t} s</text>'
    for i, name in enumerate(rows):
        top = 18 + i * 58
        yy = lambda pct: top + 40 * (1 - pct / 100)
        r += f'<text class="strong" x="0" y="{top + 25}">{name}</text>'
        if i < 3:
            s = i * 2
            pts = [(0, 50), (s, 50), (s + .4, 10), (s + 1.2, 90), (s + 1.6, 50), (w, 50)]
        else:
            s = 6 + (i - 3)
            pts = [(0, 0), (s, 0), (s, 100), (s + .5, 100), (s + .5, 0), (w, 0)]
        d = " ".join(f"{x0 + t * sx:.0f},{yy(p):.1f}" for t, p in pts)
        r += f'<polyline points="{d}" fill="none" stroke="var(--accent)" stroke-width="2.5" stroke-linejoin="round"/>'
    return (f'<figure class="draw"><svg viewBox="0 0 800 326" role="img" aria-label="Timing chart of one burn-in cycle">{r}</svg>'
            "<figcaption>Commands over one cycle. Each actuator goes to 10%, 90%, then back to 50% of its travel. "
            "Each relay then switches on and off for half a second.</figcaption></figure>")


FIGURES = {"safety": safety_figure, "burnin": burnin_figure}


def gen_row(shots_in_row, shape, where, up=""):
    figs = "".join(f"<figure>{pic(code, d, where, up)}<figcaption><b>{gen}</b>{d}</figcaption></figure>"
                   for gen, code, d in shots_in_row)
    return f'<div class="gens {shape} n{len(shots_in_row)}">{figs}</div>'


def evo_compare(where):
    return "".join(f'<div class="compare"><h2>{title}</h2>{gen_row(row, shape, where, "../")}</div>'
                   for title, shape, row in C.EVO_COMPARE)


def evo_specs(where):
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in C.EVO_SPECS)
    return ('<div class="compare"><h2>What changed</h2><div class="specs"><table>'
            '<thead><tr><td></td><th scope="col">Gen 0<span>as found, 2023</span></th><th scope="col">Gen 1<span>2023 to 2024</span></th>'
            f'<th scope="col">Gen 2<span>fall 2024</span></th></tr></thead><tbody>{rows}</tbody></table></div>'
            f"<p>{C.EVO_SAME}</p></div>")


BLOCKS = {"@specs": evo_specs, "@compare": evo_compare}


# ------------------------------------------------------------- project pages
def boards_as_projects():
    out = []
    for b in C.BOARDS:
        sizes = b["size"]
        dims = f"{mm(sizes[0][0])} × {mm(sizes[0][1])} mm" if len(sizes) == 1 else " / ".join(mm(w) for w, _ in sizes) + f" × {mm(sizes[0][1])} mm"
        sections = [("Design", b["bullets"])] + ([b["extra"]] if b["extra"] else [])
        out.append(dict(slug=b["slug"], chapter="virtus", code=f'4.{b["n"]}', title=b["title"], lede=b["lede"],
                        facts=b["facts"] + [("Size", dims), ("Layers", str(b["layers"])), ("Components", b["parts"])],
                        pics=b["pics"], sections=sections))
    return out


ALL = C.PROJECTS + boards_as_projects()
BY = {p["slug"]: p for p in ALL}


def order(chapter):
    ps = [p for p in ALL if p["chapter"] == chapter]
    if chapter == "virtus":  # same order as the chapter: box, boards, then making and testing
        lead = [p for p in ps if p["code"] == "4.15"]
        rest = [p for p in ps if p["code"] in ("4.16", "4.17")]
        return lead + [p for p in ps if p not in lead + rest] + rest
    return ps


def first_pic(p, up=""):
    return pic(p["code"] + "a", p["pics"][0], f'projects/{p["slug"]}.html', up)


def project_pages():
    for ch, c in C.CHAPTERS.items():
        ps = order(ch)
        for i, p in enumerate(ps):
            path = f'projects/{p["slug"]}.html'
            facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
            secs = [BLOCKS[h](path) if h in BLOCKS else f"<section><h2>{h}</h2><div>{body_html(b)}</div></section>" for h, b in p["sections"]]
            if p.get("figure"):
                secs.insert(1, FIGURES[p["figure"]]())  # after "Why"
            rest = "".join(pic(f'{p["code"]}{"abcdefgh"[k]}', d, path, "../") for k, d in enumerate(p["pics"]) if k)
            nxt = (f'<a href="{ps[i + 1]["slug"]}.html">Next: {ps[i + 1]["title"]}</a>' if i + 1 < len(ps) else "")
            page(path, f'{p["title"]} | {C.NAME}', re.sub("<[^>]+>", "", p["lede"]), f"""<article>
<div class="band"><div class="wrap"><div><a class="back" href="../index.html#{ch}">Back to {c["title"]}</a><h1>{p["title"]}</h1><p class="intro">{p["lede"]}</p></div>
{first_pic(p, "../")}</div></div>
<div class="wrap">{f'<dl class="facts">{facts}</dl>' if facts else ""}
<div class="story">{"".join(secs)}{f'<div class="gallery">{rest}</div>' if rest else ""}</div></div>
</article>
<div class="next"><div class="wrap"><a href="../index.html#{ch}">Back to {c["title"]}</a>{nxt}</div></div>""", f"project {ch}")


# ------------------------------------------------------------------ opening page
def tile(slug, wide=False):
    p = BY[slug]
    text = f'<h4>{p["title"]}</h4><p>{p["lede"]}</p>'
    if wide:
        text += '<dl class="brief">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"]) + "</dl>"
    return f'<a class="tile{" wide" if wide else ""}" href="projects/{slug}.html">{first_pic(p)}{"<div>" + text + "</div>" if wide else text}</a>'


def tiles(slugs, cls=""):
    return f'<div class="tiles {cls}">' + "".join(map(tile, slugs)) + "</div>"


def defs(items):
    return '<div class="defs">' + "".join(f"<div><h4>{a}</h4><p>{b}</p></div>" for a, b in items) + "</div>"


def block(title, html, lead=""):
    return f'<section class="block"><h3>{title}</h3>{f"<p class=lead>{lead}</p>" if lead else ""}{html}</section>'


def chapter(ch, html):
    c = C.CHAPTERS[ch]
    return f"""<section class="chapter {ch}" id="{ch}" aria-labelledby="{ch}-h">
<div class="band"><div class="wrap"><div><h2 id="{ch}-h">{c["title"]}</h2><p class="role">{c["role"]}{"<br>" + c["when"] if c["when"] else ""}</p><p class="intro">{c["intro"]}</p></div>
{pic(*c["pic"], "index.html")}</div></div>
<div class="wrap">{html}</div></section>"""


def board_table():
    b = {x["n"]: x for x in C.BOARDS}
    out = ('<table class="boards"><thead><tr><th class="num" scope="col">No.</th><th scope="col">Board</th><th scope="col">What it does</th>'
           '<th class="r" scope="col">Layers</th><th class="r" scope="col">Size</th></tr></thead>')
    for group, ns in C.BOARD_GROUPS:
        out += f'<tbody><tr><th colspan="5" scope="rowgroup">{group}</th></tr>'
        for n in ns:
            x = b[n]
            size = f'{mm(x["size"][0][0])} × {mm(x["size"][0][1])} mm' if len(x["size"]) == 1 else "3 sizes"
            out += (f'<tr class="b" data-n="{n}"><td class="num">{n}</td><th scope="row"><a href="projects/{x["slug"]}.html">{x["title"]}</a></th>'
                    f'<td>{x["purpose"]}</td><td class="r">{x["layers"]}</td><td class="r">{size}</td></tr>')
        out += "</tbody>"
    return out + "</table>"


def home():
    cards = "".join(
        f'<a class="card {k}" href="#{k}"><div class="shot">{pic(*c["card_pic"], "index.html")}<p class="sum">{c["hover"]}</p></div>'
        f'<div class="name"><h2>{c["card_title"]}</h2><p>{c["card_sub"]}<br>{c["dates"]}</p></div></a>'
        for k, c in C.CHAPTERS.items())
    opening = f"""<section class="open">
<div class="hello wrap"><div><h1>{C.HELLO}</h1><p>{C.INTRO}</p></div>{pic(*C.PORTRAIT, "index.html", cls="portrait")}</div>
<div class="tray"><div class="wrap cards">{cards}</div></div></section>"""

    timeline = '<ol class="time">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in C.FSAE_TIMELINE) + "</ol>"
    team = '<div class="gallery">' + pic("2b", "The electrical team standing on the campus steps", "index.html") + pic("2c", "The electrical team having fun on the campus steps", "index.html") + "</div>"
    fsae = chapter("fsae", block("Three seasons", timeline)
                   + block("The team", team)
                   + block("Ampeater Evo, 2023 to 2024", tile("ampeater-evo", True) + gen_row(C.EVO_PACKS, "r43", "index.html"),
                           "Our first electric car, rebuilt twice. The photos below follow its battery through three generations.")
                   + block("Projects", tiles(["safety-board", "high-voltage-board", "fsae-michigan", "custom-bms"]))
                   + block("Also on the team", defs(C.FSAE_ALSO)))

    proto = C.FIELD_PROTOTYPE
    field = chapter("field", block("Design", tile("shore-power", True))
                    + block("Testing and validation", tiles(["gps", "lidar-noise", "robot-shutdowns"]),
                            "Two of these started with a theory about the cause that the measurements did not support.")
                    + block("Rapid prototyping", f'<div class="wide">{pic(*proto["pic"], "index.html")}<div><h4>{proto["title"]}</h4><p>{proto["text"]}</p></div></div>')
                    + block("Repair", tile("board-repair", True))
                    + block("Production and field support", f'<div class="split">{defs(C.FIELD_ALSO)}{pic(*C.FIELD_ALSO_PIC, "index.html")}</div>'))

    virtus = chapter("virtus", block("Actuation", tile("actuator-control-box", True))
                     + block("Circuit boards", scale_boards() + board_table(),
                             "Sixteen KiCad layouts between September and November 2026, about 380 components in total.")
                     + block("Manufacturing and test", tiles(["sheet-metal-enclosures", "burn-in-tool"], "two"))
                     + block("Assembly and validation", f'<div class="split">{defs(C.VIRTUS_MAKING)}{pic(*C.VIRTUS_MAKING_PIC, "index.html")}</div>')
                     + block("Parts library and inventory", f'<div class="split"><p>{C.VIRTUS_INVENTORY}</p>{pic(*C.VIRTUS_INVENTORY_PIC, "index.html")}</div>'))

    pev = chapter("pev", block("Builds", tile("scooter-battery", True)))

    page("index.html", f"{C.NAME} | Electrical engineer", C.TAGLINE, opening + fsae + field + virtus + pev, "home")


def photo_list():
    """Local checklist (not published). photo-sources.json suggests files you already have."""
    src = ROOT / "photo-sources.json"
    have = json.loads(src.read_text()) if src.exists() else {}
    unknown = set(have) - set(shots)
    if unknown:
        print("note: photo-sources.json has codes no longer used:", sorted(unknown))
    key = lambda c: [int(x) for x in re.findall(r"\d+", c)] + [c[-1]] if "." in c else [int(c[0]), 0, c[-1]]
    def status(c):
        if any((ROOT / "photos" / f"{c}.{e}").exists() for e in ("jpg", "jpeg", "png", "webp")):
            return "in place"
        return have.get(c, "**need to take**")
    rows = "".join(f"| {c} | {shots[c][0]} | {status(c)} | {shots[c][1]} |\n" for c in sorted(shots, key=key))
    (ROOT / "PHOTO-LIST.md").write_text(
        "# Photo list\n\nSave a photo as `photos/<code>.jpg`, then run `python3 build.py`.\n"
        "Files are suggestions from the Portfolio folder. Get approval from Virtus before publishing any 1d or 4.x photo.\n\n"
        "| Code | What it should show | File you may already have | Page |\n|---|---|---|---|\n" + rows, encoding="utf-8")


for old in (ROOT / "projects").glob("*.html"):
    if old.stem not in BY:
        old.unlink()
project_pages()
home()
photo_list()
print(f"{len(ALL)} project pages, {len(shots)} photo placeholders")
