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


def shape(path):
    """Width over height of a png, jpg or webp, so the page can hold its place while it loads."""
    b = path.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", b[16:24])
    elif b[12:16] == b"VP8X":
        w, h = (int.from_bytes(b[i:i + 3], "little") + 1 for i in (24, 27))
    elif b[12:16] == b"VP8 ":
        w, h = (x & 0x3FFF for x in struct.unpack("<HH", b[26:30]))
    elif b[12:16] == b"VP8L":
        n = int.from_bytes(b[21:25], "little")
        w, h = (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    else:
        i = 2
        while b[i + 1] not in (0xC0, 0xC1, 0xC2):  # walk the JPEG segments to the frame header
            i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
        h, w = struct.unpack(">HH", b[i + 5:i + 9])
    return w / h


def pic(code, desc, where, up="", cls=""):
    """A photo if photos/<code> exists, otherwise a labeled placeholder."""
    if shots.setdefault(code, (desc, where))[0] != desc:
        raise SystemExit(f"photo code {code} is used for two different photos")
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (ROOT / "photos" / f"{code}.{ext}").exists():
            held = f' style="--ar: {shape(ROOT / "photos" / f"{code}.{ext}"):.4f}"' if "natural" in cls else ""
            cut = " cut" if code.startswith("4.") and ext == "webp" and "cut" not in cls else ""  # Virtus renders are transparent
            return f'<img class="pic {cls}{cut}"{held} src="{up}photos/{code}.{ext}" alt="{escape(desc)}"{"" if code.startswith("1") and len(code) == 2 else ' loading="lazy"'}>'
    return (f'<div class="pic ph {cls}" role="img" aria-label="Photo placeholder {code}: {escape(desc)}">'
            f"<b>pic {code}</b><span>{escape(desc)}</span></div>")


def body_html(part):
    return part if isinstance(part, str) else "<ul>" + "".join(f"<li>{x}</li>" for x in part) + "</ul>"


def section(head, body, where, level=2):
    """A heading beside its answer. "# Title" is a full-width heading with its own sections under it."""
    if head == "@step":
        return step(body, where)
    if head == "@group":
        return group(body, where)
    if head == "@timeline":
        return timeline(body)
    if head in BLOCKS:
        return BLOCKS[head](where)
    if head.startswith("# "):
        inner = "".join(section(h, b, where, level + 1) for h, b in body)
        return f'<div class="part"><h{level}>{head[2:]}</h{level}>{inner}</div>'
    return f"<section><h{level}>{head}</h{level}><div>{body_html(body)}</div></section>"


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
def board_gestalt():
    """All the boards in one picture, lumped by where they are used. Each one opens its page."""
    by_n = {x["n"]: x for x in C.BOARDS}
    panels = ""
    for i, (title, note, tiles_) in enumerate(C.BOARD_GROUPS):
        cards = ""
        pages_ = set()
        for n, name, label, line in tiles_:
            x = by_n[n]
            slug, spot = C.BOARD_HOME.get(n, (x.get("slug"), ""))
            pages_.add(slug)
            cards += (f'<li><a href="projects/{slug}.html{"#" + spot if spot else ""}"><i><img src="{stamp(f"photos/boards/{name}.webp")}" width="520" height="390" loading="lazy" alt=""></i>'
                      f'<b>{label}</b><span>{line or x["purpose"]}</span></a></li>')
        panels += (f'<div class="lump{" main" if i == 0 else ""}{" one" if len(pages_) == 1 else ""}" role="group" aria-labelledby="lump{i}"><h4 id="lump{i}">{title}</h4>'
                   f'<p>{note}</p><ul>{cards}</ul></div>')
    return f'<div class="lumps">{panels}</div>'


def step(s, where):
    """One stage of a project: what it was, its render, and pictures of it."""
    def figure(shot, cls, caption=True):
        code, d = shot
        img = pic(code, d, where, "../", cls)
        if caption:
            return f'<figure>{full_size(img, code)}<figcaption>{d}</figcaption></figure>'
        return f"<figure>{img}</figure>"

    renders, photos = s.get("renders", []), s.get("photos", [])
    pair = "".join(figure(p, "natural") for p in s.get("compare", []))  # two pictures side by side
    pair = f'<div class="compare">{pair}</div>' if pair else ""
    spec = ""
    if "n" in s:
        x = next(x for x in C.BOARDS if x["n"] == s["n"])
        spec = f'<p class="spec">{mm(x["size"][0][0])} × {mm(x["size"][0][1])} mm · {x["layers"]} layers · {x["parts"]} components</p>'
    when = f'<p class="when">{s["when"]}</p>' if "when" in s else ""
    callout = f'<p class="callout"><b>{s["callout"][0]}</b> {s["callout"][1]}</p>' if "callout" in s else ""
    level = s.get("level", 2)
    say = f'<div class="say">{when}<h{level}>{s["title"]}</h{level}>{body_html(s["text"])}{spec}{callout}</div>'
    art, kind = "", "plain"
    if renders:
        kind = "row" if len(renders) > 2 else "split"
        art = '<div class="art">' + "".join(figure(r, "natural cut", len(renders) > 1) for r in renders) + "</div>"
    shots_ = "".join(figure(p, "natural") for p in photos)
    if shots_:
        h = f' style="--h: {s["h"]}px"' if "h" in s else ""
        shots_ = f'<div class="shots"{h}>{shots_}</div>'
        if s.get("side"):
            kind = "split"
    return f'<div class="step {kind}" id="{s["id"]}">{say}{art}{pair}{shots_}</div>'


def group(s, where):
    """Several steps that are one story, under a shared heading."""
    head = f'<header><p class="when">{s["when"]}</p><h2>{s["title"]}</h2></header>'
    return f'<div class="part group" id="{s["id"]}">{head}{"".join(step(x, where) for x in s["steps"])}</div>'


def timeline(stops):
    items = "".join(f'<li><span>{when}</span><a href="#{to}">{name}<img src="../{stamp(f"photos/boards/{pic_}.webp")}" width="520" height="390" alt=""></a></li>'
                    for when, name, to, pic_ in stops)
    return f'<ol class="timeline">{items}</ol>'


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


def esf_schematic(name, title, tab):
    src = next((ROOT / "esf" / "media").glob(f"{name}.png"))
    w, h = struct.unpack(">II", src.read_bytes()[16:24])
    return (f'<figure style="flex:{w / h:.3f} 1 0"><a href="../esf/{name[:4]}.html#{name}">'
            f'<img src="../esf/media/{src.name}" width="{w}" height="{h}" loading="lazy" alt="{title} schematic, {name[:4]}">'
            f'<b>{title}</b><span>{name[:4]} form, {tab} tab</span></a></figure>')


def esf_schematics(where):
    out = ""
    for heading, pictures in C.ESF_SCHEMATICS:
        figs = [esf_schematic(*p) for p in pictures]
        # the first is full width; after it two to a row, widths following each drawing's shape so a pair is the same height
        rows = [figs[:1]] + [figs[i:i + 2] for i in range(1, len(figs), 2)]
        out += f'<div class="schems"><h2>{heading}</h2>' + "".join(f'<div>{"".join(r)}</div>' for r in rows) + "</div>"
    return out


def full_size(img, code):
    """Wrap a photo in a link to its file, so small labels can be read."""
    if not img.startswith("<img"):
        return img
    src = img.split('src="', 1)[1].split('"', 1)[0]
    return f'<a href="{src}">{img}</a>'


def hvb_photo(title, shot, fixes, note, where):
    code, d = shot
    img = full_size(pic(code, d, where, "../", "natural"), code)
    items = "".join(f"<li><b>{problem}</b> {fix}</li>" for problem, fix, *_ in fixes)
    foot = f"<figcaption>{note}</figcaption>" if note else ""
    return f'<div class="fixes"><h2>{title}</h2><figure>{img}{foot}</figure><ol>{items}</ol></div>'


def hvb_fixes(where):
    return hvb_photo("KZ Battery pack internals", C.HVB_BEFORE, C.HVB_FIXES, C.HVB_NOTE, where)


def hvb_after(where):
    return hvb_photo("MZ Battery pack internals", C.HVB_AFTER, C.HVB_NEW_FIXES, "", where)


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


def sb_swap(where):
    figs = "".join(f'<figure><figcaption>{label}</figcaption><a href="../photos/{code}.jpg">{pic(code, d, where, "../", "natural")}</a></figure>'
                   for code, label, _, d in C.SB_SHOTS)
    cols = " ".join(f"{wide}fr" for _, _, wide, _ in C.SB_SHOTS)
    return (f'<div class="boardswap sbswap"><div class="pair" style="--cols: {cols}">{figs}</div>'
            '<p class="note">The same color marks the same job on both sides.</p></div>')


def sb_wires(where):
    figs = "".join(f'<figure><figcaption>{label}</figcaption><a href="../photos/{code}.jpg">{pic(code, d, where, "../", "natural")}</a></figure>'
                   for code, label, _, d in C.SB_WIRES)
    cols = " ".join(f"{ratio}fr" for _, _, ratio, _ in C.SB_WIRES)
    return (f'<div class="boardswap sbswap sbwires"><div class="pair" style="--cols: {cols}">{figs}</div>'
            f'<p class="say">{C.SB_WIRES_NOTE}</p></div>')


def sb_ccm(where):
    """The same wiring twice: sensors sharing the pump return, then with their own ground."""
    text = lambda x, y, t, cls="": f'<text class="{cls}" x="{x}" y="{y}" text-anchor="middle">{t}</text>'
    wire = lambda d, cls="": f'<path class="w {cls}" d="{d}"/>'
    box = lambda x, w, name: f'<rect x="{x}" y="8" width="{w}" height="264" rx="6"/>' + text(x + w / 2, 30, name, "strong")
    figs = ""
    for fixed, title, alt in (
            (False, "The problem: shared return", "Sensors share the return that carries pump current, so the CCM reads the signal minus the voltage drop along that wire"),
            (True, "The fix: local ground", "Sensors have their own ground wire to the CCM, so the drop on the pump return is no longer in the signal")):
        end = 338 if fixed else 318  # where the power return starts, at the CCM
        svg = (box(2, 80, "Sensor") + box(122, 140, "Safety board") + box(318, 100, "CCM")
               + wire("M262 62 H318") + text(290, 54, "power")
               + wire("M82 112 H318") + text(192, 104, "sensor signal")
               + wire("M82 170 H338 v44" if fixed else "M82 170 H192 v44", "quiet" if fixed else "")
               + wire(f"M{end} 214 H308", "load") + wire("M272 214 H192", "load")
               + '<rect class="part" x="272" y="206" width="36" height="16"/>'
               + '<path class="arrow" d="M224 214 l14 -9 v18 z"/>'
               + f'<circle cx="{338 if fixed else 192}" cy="214" r="5"/>'
               + text(290, 196, "drop") + text(192, 240, "board ground", "soft")
               + text(250, 263, "pump current on the return", "l")
               + (text(192, 162, "local ground", "q") + text(368, 134, "reads the") + text(368, 151, "true signal", "q") if fixed
                  else text(368, 134, "reads signal") + text(368, 151, "minus drop", "l")))
        figs += (f'<figure><figcaption>{title}</figcaption>'
                 f'<svg viewBox="0 0 420 280" role="img" aria-label="{alt}">{svg}</svg></figure>')
    return (f'<div class="ccm"><div class="ccmpair">{figs}</div>'
            '<p class="note">"Drop" is pump current times the resistance of the return wire. One sensor shown.</p></div>')


def sb_board(where):
    figs = "".join(f'<figure><figcaption>{label}</figcaption><a href="../photos/{code}.{"webp" if code == "2.1c" else "jpg"}">{pic(code, d, where, "../", "natural")}</a></figure>'
                   for code, label, d in C.SB_BOARD)
    return f'<div class="gallery sbboard">{figs}</div>'


def sb_latch(where):
    img = pic("2.1i", "Slide showing the breadboard latch, the soldered prototype and its wiring diagram", where, "../", "natural")
    return f'<figure class="slide"><a href="../photos/2.1i.jpg">{img}</a><figcaption>{C.SB_LATCH_NOTE}</figcaption></figure>'


def labeled_render(code, desc, notes, where, heading=""):
    """A render with labels drawn on it. On a small screen the labels repeat as a list underneath."""
    img = full_size(pic(code, desc, where, "../", "natural cut"), code)
    items = "".join(f"<li>{text.replace(chr(10), ' ')}</li>" for text, *_ in notes)
    top = f"<figcaption>{heading}</figcaption>" if heading else ""
    return f"<figure>{top}{img}<ul>{items}</ul></figure>"


def shore_who(where):
    others = "".join(f"<h3>{who}</h3>{body_html(what)}" for who, what in C.SHORE_OTHERS)
    return (f'<div class="who"><h2>Who did what</h2><div><div class="mine"><h3>My work</h3>{body_html(C.SHORE_MINE)}</div>'
            f"<div>{others}</div></div></div>")


def shore_board(where):
    figs = "".join(labeled_render(code, d, notes, where, side) for code, _, side, d, notes, _ in C.SHORE_BOARD)
    return f'<div class="renders"><h2>The board</h2>{figs}</div>'


def shore_box(where):
    code, _, d, notes, _ = C.SHORE_EXPLODED
    return (f'<div class="renders boxed">{labeled_render(code, d, notes, where)}'
            f'<div><h2>Printing the box</h2><p>{C.SHORE_PRINTING}</p>{body_html(C.SHORE_BOX_POINTS)}'
            f'<p class="note">{C.SHORE_RENDER_NOTE}</p></div></div>')


def tc_blocks(where):
    """How the trickle charger fits together: one charger board feeding a balance board and adapter per battery."""
    board = lambda name, title, text: (f'<div class="node"><img src="../{stamp(f"photos/boards/{name}.webp")}" width="520" height="390" alt="">'
                                       f"<b>{title}</b><span>{text}</span></div>")
    box = lambda title, text: f'<div class="node box"><b>{title}</b><span>{text}</span></div>'
    wire = lambda label: f'<div class="wire"><span>{label}</span></div>'

    def branch(n, cls=""):
        return (f'<div class="branch {cls}">{wire("25.2 V")}{board("bms", f"Balance board {n}", "Balances and protects the cells; ideal diode blocks backfeed")}'
                f'{wire("cell taps B0 to B6")}{board("adapter", "Magnetic adapter", "Snaps the battery onto the lead")}'
                f'{wire("balance lead")}{box(f"6S battery {n}", "Drone battery")}</div>')

    return ('<div class="blocks"><h2>How it works</h2><div class="flow">'
            f'<div class="source">{box("Power supply", "18 to 32 V")}{wire("")}{board("charger", "Charger board", "One DC-DC converter: constant current, then constant voltage")}</div>'
            f'<div class="branches">{branch(1)}{branch(2, "more")}</div></div>'
            '<p class="note">The dashed row shows the stacking: each extra battery adds a balance board and adapter in parallel, not another DC-DC converter. Batteries in parallel share the charger\'s 2 A.</p></div>')


BLOCKS = {"@tc_blocks": tc_blocks, "@shore_who": shore_who, "@shore_board": shore_board,"@shore_box": shore_box, "@bms_poster": bms_poster,"@sb_swap": sb_swap, "@sb_wires": sb_wires, "@sb_ccm": sb_ccm, "@sb_board": sb_board, "@sb_latch": sb_latch, "@hvb_after": hvb_after, "@hvb_fixes": hvb_fixes, "@hvb_boards": hvb_boards, "@hvb_mods": hvb_mods, "@table": evo_table, "@slide": debrief_slide, "@michigan": michigan,
          "@forms": esf_forms, "@schematics": esf_schematics}


# ------------------------------------------------------------- project pages
def boards_as_projects():
    out = []
    by_n = {x["n"]: x for x in C.BOARDS}
    for b in (by_n[n] for n in dict.fromkeys(t[0] for *_, tiles_ in C.BOARD_GROUPS for t in tiles_)):  # "Next" walks the panels
        if b["n"] in C.BOARD_HOME:  # shown on a project page instead
            continue
        sizes = b["size"]
        dims = f"{mm(sizes[0][0])} × {mm(sizes[0][1])} mm" if len(sizes) == 1 else " / ".join(mm(w) for w, _ in sizes) + f" × {mm(sizes[0][1])} mm"
        sections = [("Design", b["bullets"])] + ([b["extra"]] if b["extra"] else [])
        out.append(dict(slug=b["slug"], chapter="virtus", code=f'4.{b["n"]}', title=b["title"], lede=b["lede"],
                        facts=b["facts"] + [("Size", dims), ("Layers", str(b["layers"])), ("Components", b["parts"])],
                        pics=b["pics"], sections=sections, header_class="natural cut", captions=True))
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
    code, desc = p.get("cover") or (p["code"] + "a", p["pics"][0])
    return pic(code, desc, f'projects/{p["slug"]}.html', up, cls)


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
            secs = [section(h, b, path) for h, b in p["sections"]]
            if p.get("figure"):
                secs.insert(1, FIGURES[p["figure"]]())  # after "Why"
            shots_ = [(f'{p["code"]}{"abcdefgh"[k]}', d) for k, d in enumerate(p["pics"]) if k]
            if p.get("captions"):  # nothing cropped: one height, each as wide as its own shape
                rest = "".join(f'<figure>{full_size(pic(code, d, path, "../", "natural"), code)}<figcaption>{d}</figcaption></figure>' for code, d in shots_)
            else:
                rest = "".join(pic(code, d, path, "../") for code, d in shots_)
            nxt = (f'<a href="{ps[i + 1]["slug"]}.html">Next: {ps[i + 1]["title"]}</a>' if i + 1 < len(ps) else "")
            # a compact page is for getting somewhere fast: no large picture in the header
            compact = p.get("compact")
            page(path, f'{p["title"]} | {C.NAME}', re.sub("<[^>]+>", "", p["lede"]), f"""<article>
<div class="band{" slim" if compact else ""}"><div class="wrap"><div><a class="back" href="../index.html#{ch}">Back to {c["title"]}</a><h1>{p["title"]}</h1><p class="intro">{p["lede"]}</p></div>
{"" if compact else first_pic(p, "../", p.get("header_class") or ("natural" if p.get("natural") else ""))}</div></div>
<div class="wrap">{f'<dl class="facts">{facts}</dl>' if facts else ""}
<div class="story">{"".join(secs)}{f'<div class="{"shots" if p.get("captions") else "gallery"}">{rest}</div>' if rest else ""}</div></div>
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
                     + block("Circuit boards", board_gestalt(),
                             "Fifteen KiCad layouts between September and November 2026, ~370 components in total. Select a board to open it.")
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
