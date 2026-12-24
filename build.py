#!/usr/bin/env python3
"""Builds the site from content.py.   Run:  python3 build.py

To replace a placeholder, save the photo as photos/<code>.jpg (or .png / .webp),
for example photos/2.1a.jpg, and build again.
"""
import struct
import hashlib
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
stamp = lambda name: f"{name}?v={hashlib.md5((ROOT / name).read_bytes()).hexdigest()[:8]}"
mm = lambda x: str(int(x + .5))  # 20.5 shows as 21
UNITS = re.compile(r"(?<=\d) (?=(?:V|Vpp|A|Ah|W|kW|kWh|Nm|kg|mm|m|s|kHz|MB|years?|weeks?|days?)(?![A-Za-z]))")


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
    html = f"""<!doctype html>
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
<link rel="stylesheet" href="{up}{stamp("style.css")}">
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
<script src="{up}{stamp("site.js")}" defer></script>
</body>
</html>
"""
    # a non-breaking space keeps each number on the same line as its unit
    out.write_text(UNITS.sub("\u00a0", html), encoding="utf-8")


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


FIGURES = {"burnin": burnin_figure}


def evo_table(where):
    head = "".join(f'<th scope="col">{g} ({when})<span>{nick}</span></th>' for g, when, nick in C.EVO_GENS)
    rows = ""
    for kind, title, *rest in C.EVO_TABLE:
        if kind == "all":
            cells = f'<td class="all" colspan="3">{rest[0]}</td>'
        elif kind == "photo":
            shape, shots_in_row = rest
            cells = ""
            for (gen, *_), shot in zip(C.EVO_GENS, shots_in_row):
                if isinstance(shot, str):
                    cells += f'<td class="say" data-gen="{gen}">{shot}</td>'
                elif shot:
                    code, d = shot
                    cells += f'<td data-gen="{gen}"><figure>{pic(code, d, where, "../")}<figcaption>{d}</figcaption></figure></td>'
                else:
                    cells += '<td class="none"></td>'
            kind = f"photo {shape}"
        else:
            cells = "".join(f'<td data-gen="{gen}">{body_html(v)}</td>' if v else '<td class="none"></td>'
                            for (gen, *_), v in zip(C.EVO_GENS, rest[0]))
        rows += f'<tr class="{kind}"><th scope="row">{title}</th>{cells}</tr>'
    return (f'<div class="evo"><h2>What changed</h2><table><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table></div>')


def debrief_slide(where):
    code, d = C.DEBRIEF_SLIDE
    img = pic(code, d, where, "../")
    team, caption = C.DEBRIEF_TEAM_PIC
    if img.startswith("<img"):  # open full size, the slide is mostly text
        img = f'<a href="../photos/{code}.jpg">{img}</a>'
    return (f'<div id="socal"><h2>SoCal Shootout 2024</h2>'
            f'<figure class="slide">{img}<figcaption>{d}. Select it to see it full size.</figcaption></figure>'
            f'<div class="results"><h3>Competition results</h3><p>{C.SOCAL_OUTCOME}</p></div>'
            f'<figure class="team">{pic(team, caption, where, "../")}<figcaption>{caption}</figcaption></figure></div>')


def bms_poster(where):
    code, d = "2.5d", "The poster we presented for senior design"
    img = full_size(pic(code, d, where, "../"), code)
    return f'<div><h2>Our poster</h2><figure class="slide">{img}<figcaption>{d}. Select it to see it full size.</figcaption></figure></div>'


def michigan(where):
    def figure(shot, cls):
        code, d = shot
        return f'<figure class="{cls}">{full_size(pic(code, d, where, "../"), code)}<figcaption>{d}</figcaption></figure>'

    issues = ""
    for title, *par, shot in C.MICHIGAN_ISSUES:
        rows = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in zip(("Problem", "Action", "Result"), par))
        issues += f'<div class="par"><h3>{title}</h3><dl>{rows}</dl>{figure(shot, "shot-of") if shot else ""}</div>'
    return (f'<section id="michigan"><h2>FSAE Michigan 2026</h2><div>{issues}<div class="results"><h3>Competition results</h3><p>{C.MICHIGAN_OUTCOME}</p></div>'
            f'{figure(C.MICHIGAN_PIC, "team")}</div></section>')


def esf_forms(where):
    out = ""
    for f in C.ESF_FORMS:
        size = (ROOT / "files" / f["file"]).stat().st_size / 1e6
        view = f'../esf/{f["year"]}.html'
        points = "".join(f"<li>{x}</li>" for x in f["points"])
        tabs = "".join(f'<a href="{view}#{t}">{label}</a>' for label, t in f["tabs"])
        out += (f'<section class="form"><h2>{f["title"]}</h2><ul>{points}</ul>'
                f'<p class="actions"><a class="go" href="{view}">Open in browser</a>'
                f'<a href="../files/{f["file"]}" download>Download Excel ({size:.1f} MB)</a></p>'
                f'<p class="tabs-jump"><span>Jump to</span>{tabs}</p></section>')
    return f'<div class="forms">{out}</div>'


def esf_schematics(where):
    figs = []
    for name, title, tab in C.ESF_SCHEMATICS:
        src = next((ROOT / "esf" / "media").glob(f"{name}.png"))
        w, h = struct.unpack(">II", src.read_bytes()[16:24])
        figs.append(f'<figure style="flex:{w / h:.3f} 1 0"><a href="../esf/{name[:4]}.html#{name}">'
                    f'<img src="../esf/media/{src.name}" width="{w}" height="{h}" loading="lazy" alt="{title} schematic">'
                    f'<b>{title}</b><span>{name[:4]} form, {tab} tab</span></a></figure>')
    # two to a row; widths follow each drawing's shape, so a pair is the same height with no dead space
    rows = "".join(f'<div>{"".join(figs[i:i + 2])}</div>' for i in range(0, len(figs), 2))
    return f'<div class="schems"><h2>Schematics I drew</h2>{rows}</div>'


def full_size(img, code):
    """Wrap a photo in a link to its file, so small labels can be read."""
    if not img.startswith("<img"):
        return img
    src = img.split('src="', 1)[1].split('"', 1)[0]
    return f'<a href="{src}">{img}</a>'


def hvb_fixes(where):
    code, d = C.HVB_BEFORE
    img = full_size(pic(code, d, where, "../", "natural"), code)
    items = "".join(f"<li><b>{problem}</b> {fix}</li>" for problem, fix, *_ in C.HVB_FIXES)
    return (f'<div class="fixes"><h2>What was wrong, and how we fixed it</h2><figure>{img}<figcaption>{C.HVB_NOTE}</figcaption></figure>'
            f'<ol>{items}</ol></div>')


def hvb_boards(where):
    figs, keys = "", ""
    for x in C.HVB_BOARDS:
        img = full_size(pic(x["code"], x["desc"], where, "../", "natural board"), x["code"])
        figs += f'<figure><figcaption>{x["label"]}</figcaption>{img}</figure>'
        items = "".join(f"<li>{text.replace(chr(10), ' ')}</li>" for text, *_ in x["notes"])
        keys += f'<div><h3>{x["label"]}</h3><ul>{items}</ul></div>'
    # column widths follow each picture's width in mm, so both boards show at the same scale
    cols = " ".join(f'{x["pad"][0] + x["size"][0] + x["pad"][1]:g}fr' for x in C.HVB_BOARDS)
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in C.HVB_COMPARE)
    return (f'<div class="boardswap"><h2>The board, before and after</h2><div class="pair" style="--cols: {cols}">{figs}</div>'
            f'<div class="keys">{keys}</div>'
            f'<table><thead><tr><td></td><th scope="col">Before</th><th scope="col">After</th></tr></thead><tbody>{rows}</tbody></table></div>')


def hvb_mods(where):
    m = C.HVB_MODS
    img = full_size(pic(m["code"], m["desc"], where, "../", "natural"), m["code"])
    return f'<section class="mods"><h2>The rework at Michigan</h2><div><p>{m["text"]}</p><figure>{img}</figure></div></section>'


def sb_timeline(where):
    """One line per circuit, left to right. Stage names appear once, along the top."""
    xs = [104 + 92 * i for i in range(len(C.SB_STAGES))]
    end, mid = xs[-1], 98
    hand = (xs[C.SB_MINE - 1] + xs[C.SB_MINE]) / 2  # where the latch changed hands
    text = lambda x, y, t, cls="", anchor="middle": f'<text class="{cls}" x="{x:.0f}" y="{y}" text-anchor="{anchor}">{t}</text>'
    svg = "".join(text(x, 16, a) + text(x, 31, b) for x, (a, b) in zip(xs, C.SB_STAGES))
    for i, name in enumerate(C.SB_LANES):
        y, latch = 66 + 32 * i, i == 1
        bend = "" if latch else f" C{end + 36} {y} {end + 20} {mid} {end + 56} {mid}"
        svg += text(0, y + 4, name, "strong", "start")
        svg += f'<path class="team" d="M58 {y} H{end}{bend or f" H{end + 56}"}"/>'
        if latch:
            svg += f'<path class="me" d="M58 {y} H{hand:.0f}"/>' + text(hand, y - 10, "handed off", "q")
        for k, x in enumerate(xs):
            if k != C.SB_REDESIGN or latch:
                cls = "me" if latch and k < C.SB_MINE else "team"
                svg += f'<circle class="{cls}" cx="{x}" cy="{y}" r="6"/>'
    (a, a2), (b, b2) = C.SB_ENDS
    wall, board = end + 56, end + 186
    svg += (f'<rect class="wall" x="{wall}" y="74" width="108" height="48" rx="6"/>'
            + text(wall + 54, 95, a, "strong") + text(wall + 54, 112, a2, "q")
            + f'<path class="next" d="M{wall + 108} {mid} H{board}"/>'
            + f'<rect class="done" x="{board}" y="74" width="136" height="48" rx="6"/>'
            + text(board + 68, 95, b, "strong") + text(board + 68, 112, b2, "q"))
    alt = ("BSPD, latch and TSSI each went from schematic to testing on the car. I did the latch schematic and bench test, "
           "then handed it off, and it was redesigned. The boards did not fit, so they became one board in a week.")
    return (f'<div class="sbline"><h2>From three circuits to one board</h2>'
            '<p class="legend"><span class="me"></span>Me <span class="team"></span>Other team members</p>'
            f'<figure class="draw"><svg viewBox="0 0 {board + 138} 140" role="img" aria-label="{alt}">{svg}</svg></figure></div>')


def sb_swap(where):
    figs = "".join(f'<figure><figcaption>{label}</figcaption><a href="../photos/{code}.jpg">{pic(code, d, where, "../", "natural")}</a></figure>'
                   for code, label, _, d in C.SB_SHOTS)
    cols = " ".join(f"{wide}fr" for _, _, wide, _ in C.SB_SHOTS)
    return (f'<div class="boardswap sbswap"><h2>Before and after</h2><div class="pair" style="--cols: {cols}">{figs}</div>'
            '<p class="note">The same color marks the same job on both sides.</p></div>')


def sb_wires(where):
    figs = "".join(f'<figure><figcaption>{label}</figcaption><a href="../photos/{code}.jpg">{pic(code, d, where, "../", "natural")}</a></figure>'
                   for code, label, _, d in C.SB_WIRES)
    cols = " ".join(f"{ratio}fr" for _, _, ratio, _ in C.SB_WIRES)
    return (f'<div class="boardswap sbswap sbwires"><div class="pair" style="--cols: {cols}">{figs}</div>'
            f'<p class="say">{C.SB_WIRES_NOTE}</p></div>')


def sb_ccm(where):
    """The CCM helper: what it added, and why its ground is separate."""
    wire = lambda d, cls="": f'<path class="w {cls}" d="{d}"/>'
    box = lambda x, w, name: f'<rect x="{x}" y="14" width="{w}" height="232" rx="6"/><text class="strong" x="{x + w / 2}" y="34" text-anchor="middle">{name}</text>'
    svg = (box(4, 92, "Sensors") + box(196, 250, "Safety board") + box(590, 106, "CCM")
           + wire("M446 62 H590") + '<text x="518" y="54" text-anchor="middle">power</text>'
           + wire("M96 106 H300") + '<rect class="part" x="300" y="98" width="44" height="16"/>' + wire("M344 106 H590")
           + wire("M250 106 v22") + wire("M236 128 H264") + wire("M236 137 H264") + wire("M250 137 v29")
           + wire("M96 166 H612", "quiet") + wire("M446 218 H612", "load") + wire("M612 166 v52")
           + "".join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x, y in ((250, 106), (250, 166), (612, 218)))
           + '<text x="322" y="90" text-anchor="middle">sensor signal + filter</text>'
           + '<text class="q" x="322" y="186" text-anchor="middle">local ground: signal current only</text>'
           + '<text class="l" x="518" y="238" text-anchor="middle">power return: pump current</text>')
    items = "".join(f"<li>{x}</li>" for x in C.SB_CCM)
    return (f'<section class="ccm"><h2>CCM helper</h2><div><ul>{items}</ul><figure class="draw">'
            f'<svg viewBox="0 0 700 250" role="img" aria-label="Sensor signals use a local ground to the CCM, separate from the return that carries pump current">{svg}</svg>'
            '<figcaption>One sensor line shown. The two returns only meet at the CCM.</figcaption></figure></div></section>')


BLOCKS = {"@bms_poster": bms_poster, "@sb_timeline": sb_timeline, "@sb_swap": sb_swap, "@sb_wires": sb_wires, "@sb_ccm": sb_ccm, "@hvb_fixes": hvb_fixes, "@hvb_boards": hvb_boards, "@hvb_mods": hvb_mods, "@table": evo_table, "@slide": debrief_slide, "@michigan": michigan,
          "@forms": esf_forms, "@schematics": esf_schematics}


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


def first_pic(p, up="", cls=""):
    return pic(p["code"] + "a", p["pics"][0], f'projects/{p["slug"]}.html', up, cls)


def project_pages():
    for ch, c in C.CHAPTERS.items():
        ps = order(ch)
        for i, p in enumerate(ps):
            path = f'projects/{p["slug"]}.html'
            # a table page carries its facts in the table; they still show on the chapter tile
            jump = p.get("jump", {})
            facts = "" if p.get("table") else "".join(
                f'<div class="jump"><dt>{a}</dt><dd><a href="#{jump[a]}">{b}</a></dd></div>' if a in jump
                else f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
            secs = [BLOCKS[h](path) if h in BLOCKS else f"<section><h2>{h}</h2><div>{body_html(b)}</div></section>" for h, b in p["sections"]]
            if p.get("figure"):
                secs.insert(1, FIGURES[p["figure"]]())  # after "Why"
            rest = "".join(pic(f'{p["code"]}{"abcdefgh"[k]}', d, path, "../") for k, d in enumerate(p["pics"]) if k)
            nxt = (f'<a href="{ps[i + 1]["slug"]}.html">Next: {ps[i + 1]["title"]}</a>' if i + 1 < len(ps) else "")
            # a compact page is for getting somewhere fast: no large picture in the header
            compact = p.get("compact")
            page(path, f'{p["title"]} | {C.NAME}', re.sub("<[^>]+>", "", p["lede"]), f"""<article>
<div class="band{" slim" if compact else ""}"><div class="wrap"><div><a class="back" href="../index.html#{ch}">Back to {c["title"]}</a><h1>{p["title"]}</h1><p class="intro">{p["lede"]}</p></div>
{"" if compact else first_pic(p, "../", p.get("header_class") or ("natural" if p.get("natural") else ""))}</div></div>
<div class="wrap">{f'<dl class="facts">{facts}</dl>' if facts else ""}
<div class="story">{"".join(secs)}{f'<div class="gallery">{rest}</div>' if rest else ""}</div></div>
</article>
<div class="next"><div class="wrap"><a href="../index.html#{ch}">Back to {c["title"]}</a>{nxt}</div></div>""", f"project {ch}")


# ------------------------------------------------------------------ opening page
def tile(slug, wide=False):
    p = BY[slug]
    text = f'<h4>{p["title"]}</h4><p>{p.get("card", p["lede"])}</p>'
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

    fsae = chapter("fsae", block("Projects", tiles(["ampeater-evo", "safety-board", "high-voltage-board", "competition-debriefs", "custom-bms", "esf"]))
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
                             "Sixteen KiCad layouts between September and November 2026, ~380 components in total.")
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
