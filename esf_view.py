#!/usr/bin/env python3
"""Turns each spreadsheet in files/ into a web page, so the forms open on the site.

Run after changing a form:   python3 esf_view.py     (needs openpyxl)
Charts are not drawn; the download has them.
"""
import colorsys
import posixpath
import re
import zipfile
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

import openpyxl
from openpyxl.styles.colors import COLOR_INDEX
from openpyxl.utils import get_column_letter

import content as C

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "esf"
NS = {"xdr": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
EMU = 9525  # per CSS pixel

slug = lambda name: re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def rels(z, part):
    """Relationship id -> target part, for one part of the workbook."""
    path = f"{posixpath.dirname(part)}/_rels/{posixpath.basename(part)}.rels"
    if path not in z.namelist():
        return {}
    out = {}
    for r in ET.fromstring(z.read(path)):
        t = r.get("Target")
        out[r.get("Id")] = t.lstrip("/") if t.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(part), t))
    return out


def drawings(z):
    """Sheet name -> drawing part."""
    book = rels(z, "xl/workbook.xml")
    out = {}
    for s in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
        part = book[s.get(f"{{{NS['r']}}}id")]
        for target in rels(z, part).values():
            if "/drawings/drawing" in target:
                out[s.get("name")] = target
    return out


def theme_colors(z):
    scheme = ET.fromstring(z.read("xl/theme/theme1.xml")).find(".//a:clrScheme", NS)
    cols = [(c[0].get("lastClr") or c[0].get("val")) for c in scheme]
    cols[0], cols[1], cols[2], cols[3] = cols[1], cols[0], cols[3], cols[2]  # Excel swaps dark and light
    return cols


def color(c, theme):
    if c is None:
        return None
    if c.type == "rgb":
        rgb = c.rgb[-6:] if isinstance(c.rgb, str) else None
    elif c.type == "theme":
        rgb = theme[c.theme]
    else:
        rgb = COLOR_INDEX[c.indexed][-6:] if c.indexed < 64 else None
    if rgb and c.tint:
        h, l, s = colorsys.rgb_to_hls(*(int(rgb[i:i + 2], 16) / 255 for i in (0, 2, 4)))
        l = l * (1 + c.tint) if c.tint < 0 else l + (1 - l) * c.tint
        rgb = "".join(f"{round(v * 255):02x}" for v in colorsys.hls_to_rgb(h, l, s))
    return f"#{rgb}" if rgb else None


def show(cell):
    v = cell.value
    if v is None or (isinstance(v, str) and v.startswith("#N/A")):
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if hasattr(v, "strftime"):
        return v.strftime("%Y-%m-%d")
    if isinstance(v, float):
        return f"{v:.6g}"
    return str(v)


def style(cell, theme):
    css, f, a = [], cell.font, cell.alignment
    if cell.fill.fill_type == "solid" and (bg := color(cell.fill.fgColor, theme)):
        css.append(f"background:{bg}")
    if fg := color(f.color, theme):
        css.append(f"color:{fg}")
    if f.b:
        css.append("font-weight:700")
    if f.i:
        css.append("font-style:italic")
    if f.u:
        css.append("text-decoration:underline")
    if f.sz and f.sz != 11:
        css.append(f"font-size:{f.sz * 4 / 3:.1f}px")
    lines = []
    for side, shadow in (("left", "inset {w}px 0"), ("right", "inset -{w}px 0"), ("top", "inset 0 {w}px"), ("bottom", "inset 0 -{w}px")):
        b = getattr(cell.border, side)
        if b and b.style:
            lines.append(shadow.format(w=2 if b.style in ("medium", "thick", "double") else 1) + " #555")
    if lines:  # shadows, not borders, so rows keep the exact height the pictures are placed by
        css.append("box-shadow:" + ",".join(lines))
    horizontal = {"center": "center", "centerContinuous": "center", "right": "right", "left": "left"}.get(a.horizontal)
    if not horizontal and isinstance(cell.value, (int, float)):
        horizontal = "right"
    if horizontal:
        css.append(f"text-align:{horizontal}")
    css.append("justify-content:safe " + {"top": "flex-start", "center": "center"}.get(a.vertical, "flex-end"))
    return ";".join(css)


def pictures(z, part, xs, ys, year, title):
    """Pictures and text boxes, placed where the spreadsheet anchors them."""
    links, out, count = rels(z, part), "", 0

    def point(mark):
        col, dx, row, dy = (int(mark.find(f"xdr:{n}", NS).text) for n in ("col", "colOff", "row", "rowOff"))
        return xs(col) + dx / EMU, ys(row) + dy / EMU

    for anchor in ET.fromstring(z.read(part)):
        start = anchor.find("xdr:from", NS)
        if start is None:
            continue
        x, y = point(start)
        end, ext = anchor.find("xdr:to", NS), anchor.find("xdr:ext", NS)
        if end is not None:
            x2, y2 = point(end)
            w, h = x2 - x, y2 - y
        else:
            w, h = int(ext.get("cx")) / EMU, int(ext.get("cy")) / EMU
        box = f"left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px"
        pic = anchor.find("xdr:pic", NS)
        if pic is None:
            text = " ".join(t.text or "" for t in anchor.iter(f"{{{NS['a']}}}t"))
            if text:
                out += f'<div class="note" style="{box}">{escape(text)}</div>'
            continue
        media = links[pic.find(".//a:blip", NS).get(f"{{{NS['r']}}}embed")]
        name = f"{year}-{posixpath.basename(media)}"
        (OUT / "media" / name).write_bytes(z.read(media))
        crop = pic.find(".//a:srcRect", NS)
        l, t, r, b = (int(crop.get(k, 0)) / 100000 if crop is not None else 0 for k in "ltrb")
        iw, ih = w / (1 - l - r), h / (1 - t - b)
        count += 1
        out += (f'<a class="shot" id="{Path(name).stem}" style="{box}" href="media/{name}" target="_blank" title="Open full size">'
                f'<img src="media/{name}" loading="lazy" alt="Picture {count} on the {escape(title)} tab" '
                f'style="width:{iw:.0f}px;height:{ih:.0f}px;left:{-l * iw:.0f}px;top:{-t * ih:.0f}px"></a>')
    return out


def sheet(ws, z, drawing, theme, year):
    default_w = ws.sheet_format.defaultColWidth or 8.43
    default_h = ws.sheet_format.defaultRowHeight or 15
    widths = {}
    for d in ws.column_dimensions.values():  # one entry can cover a run of columns
        for i in range(d.min or 0, (d.max or d.min or 0) + 1):
            widths[i] = 0 if d.hidden else int((d.width or default_w) * 7 + 5)
    col_w = lambda i: widths.get(i, int(default_w * 7 + 5))  # i from 1

    def row_h(i):
        d = ws.row_dimensions.get(i)
        if d is not None and d.hidden:
            return 0
        return round(((d.height if d is not None else None) or default_h) * 4 / 3)

    xs = lambda n: sum(col_w(i) for i in range(1, n + 1))
    ys = lambda n: sum(row_h(i) for i in range(1, n + 1))

    spans, covered = {}, set()
    for m in ws.merged_cells.ranges:
        spans[(m.min_row, m.min_col)] = (m.max_row, m.max_col)
        covered |= {(r, c) for r in range(m.min_row, m.max_row + 1) for c in range(m.min_col, m.max_col + 1)} - {(m.min_row, m.min_col)}

    cols = [c for c in range(1, ws.max_column + 1) if col_w(c)]
    rows = ""
    for r in range(1, ws.max_row + 1):
        if not row_h(r):
            continue
        cells = ""
        for c in cols:
            if (r, c) in covered:
                continue
            cell = ws.cell(r, c)
            max_r, max_c = spans.get((r, c), (r, c))
            across = sum(1 for i in range(c, max_c + 1) if col_w(i))
            down = sum(1 for i in range(r, max_r + 1) if row_h(i))
            height = sum(row_h(i) for i in range(r, max_r + 1))
            text = show(cell)
            inner = escape(text)
            link = cell.hyperlink
            if text and link and link.target:
                inner = f'<a href="{escape(link.target)}" target="_blank" rel="noopener">{inner}</a>'
            elif text and link and link.location:
                inner = f'<a href="#{slug(link.location.split("!")[0].strip(chr(39)))}">{inner}</a>'
            # short unwrapped text spills into empty neighbors, as it does in Excel
            spill = text and across == down == 1 and not cell.alignment.wrap_text and "\n" not in text
            cls = ' class="spill"' if spill else ""
            span = (f' colspan="{across}"' if across > 1 else "") + (f' rowspan="{down}"' if down > 1 else "")
            body = f"<span>{inner}</span>" if inner else ""
            cells += f'<td{span}><div{cls} style="height:{height}px;{style(cell, theme)}">{body}</div></td>'
        rows += f'<tr style="height:{row_h(r)}px">{cells}</tr>'

    width = sum(col_w(c) for c in cols)
    colgroup = "".join(f'<col style="width:{col_w(c)}px">' for c in cols)
    over = pictures(z, drawing, xs, ys, year, ws.title) if drawing else ""
    grid = " grid" if ws.sheet_view.showGridLines is not False else ""
    return (f'<section id="{slug(ws.title)}"><h2>{escape(ws.title)}</h2><div class="scroll">'
            f'<div class="sheet{grid}" style="width:{width}px"><table style="width:{width}px"><colgroup>{colgroup}</colgroup>{rows}</table>{over}</div></div></section>')


CSS = """
* { box-sizing: border-box; }
html { scroll-behavior: auto; scroll-padding-top: 110px; }
body { margin: 0; font: 14.7px/1.25 Calibri, Carlito, "Helvetica Neue", Arial, sans-serif; color: #000; background: #e9eef3; }
header { position: sticky; top: 0; z-index: 5; background: #1f4e85; color: #fff; padding: 10px 16px; font-family: Poppins, "Helvetica Neue", Arial, sans-serif; }
header div { display: flex; flex-wrap: wrap; gap: 6px 20px; align-items: baseline; justify-content: space-between; }
header h1 { margin: 0; font-size: 18px; }
header a { color: #fff; }
nav { display: flex; gap: 6px; overflow-x: auto; margin-top: 8px; }
nav a { white-space: nowrap; text-decoration: none; border: 1px solid #ffffff66; border-radius: 4px; padding: 4px 10px; }
nav a:hover { background: #fff; color: #1f4e85; }
section { padding: 16px; }
h2 { margin: 0 0 8px; font: 700 20px/1.3 Manrope, "Helvetica Neue", Arial, sans-serif; color: #1f4e85; }
.scroll { overflow-x: auto; background: #fff; }
.sheet { position: relative; zoom: var(--fit, 1); }
table { table-layout: fixed; border-collapse: separate; border-spacing: 0; }
td { padding: 0; vertical-align: top; }
td div { display: flex; flex-direction: column; overflow: auto; padding: 0 3px; white-space: pre-wrap; overflow-wrap: anywhere; }
td div.spill { overflow: visible; white-space: nowrap; }
td div.spill span { position: relative; z-index: 1; }
.grid td div { outline: 1px solid #e2e2e2; outline-offset: -.5px; }
.shot { position: absolute; z-index: 2; overflow: hidden; scroll-margin-top: 120px; }
.shot img { position: relative; display: block; }
.shot:target { outline: 5px solid #fcc63f; outline-offset: 3px; }
.note { position: absolute; z-index: 2; font-size: 12px; background: #fff; }
"""
# shrink each sheet to the window, but never past half size
FIT = """
const sheets = [...document.querySelectorAll('.sheet')];
const fit = () => sheets.forEach(s => s.style.setProperty('--fit', Math.max(.5, Math.min(1, s.parentElement.clientWidth / parseFloat(s.style.width)))));
fit(); addEventListener('resize', fit);
if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
// Escape closes the viewer
const back = document.querySelector('.back').href;
addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  if (document.referrer.startsWith(back) && history.length > 1) history.back();
  else location.href = back;
});
// tab links swap the address without adding history, so one step back leaves the viewer
document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
  e.preventDefault(); location.replace(a.getAttribute('href'));
}));
"""


def build(name):
    year = re.search(r"20\d\d", name).group(0)
    path = ROOT / "files" / name
    z = zipfile.ZipFile(path)
    theme, drawn = theme_colors(z), drawings(z)
    wb = openpyxl.load_workbook(path, data_only=True)
    tabs = "".join(f'<a href="#{slug(ws.title)}">{escape(ws.title)}</a>' for ws in wb.worksheets)
    body = "".join(sheet(ws, z, drawn.get(ws.title), theme, year) for ws in wb.worksheets)
    (OUT / f"{year}.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{year} Electrical Systems Form | {C.NAME}</title>
<style>{CSS}</style>
</head>
<body>
<header><div><h1>{year} Electrical Systems Form</h1><a class="back" href="../projects/esf.html">Back to ESF page</a></div><nav aria-label="Tabs">{tabs}</nav></header>
<main>{body}</main>
<script>{FIT}</script>
</body>
</html>
""", encoding="utf-8")


(OUT / "media").mkdir(parents=True, exist_ok=True)
for form in C.ESF_FORMS:
    build(form["file"])
    print("built", form["file"])
