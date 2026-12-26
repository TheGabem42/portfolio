#!/usr/bin/env python3
"""Local helper: the labeled pictures on the flight controller and navigation pages.

    python3 annotate_fc.py            photos only
    python3 annotate_fc.py --board    also re-render the input module's two sides from KiCad
    python3 annotate_fc.py --nav      only the navigation breakout page
"""
import re, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw
from annotate_hvb import S, BLUE, WHITE, arrow, box, font, layer, merge, rounded, save, stroke
from import_photos import SRC, load

CAD = SRC.parent / "VM/001 Electrical/FC input module/FC input module.kicad_pcb"
LIB = Path.home() / "Library/CloudStorage/OneDrive-VirtusMaritime (12-21-26 20:35)/Virtus Maritime-VM Dev - Documents/001 External Design/Virtus PCB components Lib/appdata"
CLI = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"


def tag(d, center, text, size=34):
    """A blue label with white lettering."""
    f = font(size)
    w, h = d.textlength(text, font=f) / S + 36, size + 26
    x, y = center
    box(d, (x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    d.text((x * S, y * S), text, font=f, fill=WHITE, anchor="mm")


def photo(src, crop, width, code, arrows=(), outlines=(), tags=(), big=1.0):
    """Positions are pixels in the finished picture."""
    im = load(SRC / src)
    if crop:
        im = im.crop(crop)
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).convert("RGBA")
    over, d = layer(im.size)
    for loop in outlines:
        stroke(d, rounded(loop), width=8, closed=True)
    for start, tip in arrows:
        arrow(d, start, tip, width=round(7 * big), halo=round(4 * big), head=(34 * big, 16 * big))
    for center, text, *size in tags:
        tag(d, center, text, *(size or [round(34 * big)]))
    merge(im, over)
    save(im, code)


# ------------------------------------------------------------------ input module, both sides
# outlines of each function, in board mm (from the footprint positions in the KiCad file)
FRONT = [("Bulkheads", [(103.5, 45.3), (150.5, 45.3), (150.5, 94.6), (127.5, 94.6), (127.5, 70.3), (103.5, 70.3)], "top", 125),
         ("CAN isolator", [(156.5, 45.3), (177.6, 45.3), (177.6, 70.3), (156.5, 70.3)], "bottom", 167),
         ("Isolated RS-232", [(179.6, 45.3), (199.8, 45.3), (199.8, 79), (179.6, 79)], "top", 190)]
BACK = [("Power input", [(78.2, 43), (105.8, 43), (105.8, 69), (124.2, 69), (124.2, 95.4), (78.2, 95.4)], "top", 92),
        ("Bulkheads", [(107, 59), (146, 59), (146, 81), (126.2, 81), (126.2, 68.3), (107, 68.3)], "top", 133),
        ("CAN isolator", [(151.6, 45.6), (178.3, 45.6), (178.3, 94.8), (151.6, 94.8)], "top", 165),
        ("Isolated RS-232", [(179.6, 61.5), (199.7, 61.5), (199.7, 87.6), (179.6, 87.6)], "bottom", 189)]
EDGE = (77.97, 42.37, 199.45, 96.03)  # board outline, mm
MARGIN = 100


def render(pcb, side, out, spin=0):
    subprocess.run([CLI, "pcb", "render", "-D", f"MYCO_PARTS_DIR={LIB}", "-w", "2400", "-h", "1300", "--side", side, "--quality", "high",
                    "--background", "transparent", "--zoom", "0.86", "--rotate", f"0,0,{spin}", "-o", str(out), str(pcb)], check=True, capture_output=True)
    return Image.open(out).convert("RGBA")


def module_side(side, regions, code, turned=False):
    """turned: the board is shown rotated 180 degrees, to put its logo the right way up."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        full = render(CAD, side, tmp / "full.png")
        full.putalpha(full.getchannel("A").point(lambda v: v if v > 210 else 0))  # a flat view needs no floor shadow
        bare = tmp / "bare.kicad_pcb"  # no parts: its silhouette is the board outline, which fixes the mm scale
        bare.write_text(re.sub(r'\n\t\t\(model "[^"]*".*?\n\t\t\)', "", CAD.read_text(), flags=re.S))
        l, t, r, b = render(bare, side, tmp / "bare.png").getchannel("A").point(lambda v: 255 if v > 200 else 0).getbbox()
    scale = (r - l) / (EDGE[2] - EDGE[0])
    fl, ft, fr, fb = full.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    frame = (min(fl, l) - MARGIN, min(ft, t) - MARGIN, max(fr, r) + MARGIN, max(fb, b) + MARGIN)  # room for labels
    under = Image.new("RGBA", full.size, (0, 0, 0, 0))  # dark behind the board, so drill holes do not show the page
    ImageDraw.Draw(under).rectangle((l + 3, t + 3, r - 3, b - 3), fill=(22, 38, 28, 255))
    under.alpha_composite(full)
    im = under.crop(frame)
    if turned:
        im = im.rotate(180)
    mirrored = side == "bottom"  # seen from underneath, left and right swap

    def px(x, y):
        dx = (EDGE[2] - x) if mirrored else (x - EDGE[0])
        at = (l - frame[0] + dx * scale, t - frame[1] + (y - EDGE[1]) * scale)
        return (im.width - at[0], im.height - at[1]) if turned else at

    over, d = layer(im.size)
    for name, loop, where, at in regions:
        stroke(d, rounded([px(*p) for p in loop], r=14), width=7, closed=True)
    for name, loop, where, at in regions:
        if turned:
            where = "bottom" if where == "top" else "top"
        x = px(at, 0)[0]
        ys = [px(*p)[1] for p in loop]
        edge = min(ys) if where == "top" else max(ys)
        y = MARGIN * .42 if where == "top" else im.height - MARGIN * .42
        stroke(d, [(x, y), (x, edge)], width=6, halo=3)
        tag(d, (x, y), name, 36)
    merge(im, over)
    im.thumbnail((1400, 1400), Image.LANCZOS)
    save(im, code, "webp")


# ------------------------------------------------------------------ bulkhead board, both sides
BULKHEADS = SRC.parent / "VM/001 Electrical/Flight Controller Bulkheads/Flight Controller Bulkheads.kicad_pcb"
SPIN = {"top": 90, "bottom": 90}  # the board is tall; lay it on its side


def bulkhead_side(side, code):
    with tempfile.TemporaryDirectory() as tmp:
        im = render(BULKHEADS, side, Path(tmp) / "full.png", SPIN[side])
    im.putalpha(im.getchannel("A").point(lambda v: v if v > 210 else 0))
    l, t, r, b = im.getchannel("A").getbbox()
    im = im.crop((l - 20, t - 20, r + 20, b + 20))
    im.thumbnail((1200, 1200), Image.LANCZOS)
    save(im, code, "webp")


# ------------------------------------------------------------------ navigation breakout
NAV = SRC.parent / "VM/001 Electrical/INS Breakout"
PX = 10  # pixels per mm, the same for both versions so they compare at true size
NAV_FRAME = (1260, 940)
# version: (KiCad backup or None for the current file, board width in mm, code, x of the board's left edge, [(label, label center, arrow tip)])
# positions are pixels in the finished picture
NAV_BOARDS = [
    ("INS Breakout-backups/INS Breakout-2026-10-01_111425.zip", 78.5, "4.9c", 450, [
        ("RS-232", (130, 300), (297, 300)), ("No power connector", (200, 470), (442, 470)), ("Ethernet", (130, 640), (325, 640)),
        ("24 terminals", (865, 100), (865, 212))]),
    (None, 52.02, "4.9f", 485, [
        ("RS-232", (150, 210), (320, 210)), ("Power", (150, 470), (320, 470)), ("Ethernet", (150, 755), (355, 755)),
        ("12 terminals", (815, 895), (815, 788))]),
]


def nav_board(spec):
    backup, wide, code, left, notes = spec
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        pcb = NAV / "INS Breakout.kicad_pcb"
        if backup:
            with zipfile.ZipFile(NAV / backup) as z:
                (tmp / "v1.kicad_pcb").write_bytes(z.read("INS Breakout.kicad_pcb"))
            pcb = tmp / "v1.kicad_pcb"
        full = render(pcb, "top", tmp / "full.png")
        full.putalpha(full.getchannel("A").point(lambda v: v if v > 210 else 0))
        bare = tmp / "bare.kicad_pcb"
        bare.write_text(re.sub(r'\n\t\t\(model "[^"]*".*?\n\t\t\)', "", pcb.read_text(), flags=re.S))
        l, t, r, b = render(bare, "top", tmp / "bare.png").getchannel("A").point(lambda v: 255 if v > 200 else 0).getbbox()
    k = PX * wide / (r - l)
    full = full.resize((round(full.width * k), round(full.height * k)), Image.LANCZOS)
    im = Image.new("RGBA", NAV_FRAME, (0, 0, 0, 0))
    im.paste(full, (left - round(l * k), NAV_FRAME[1] // 2 - round((t + b) / 2 * k)))
    over, d = layer(im.size)
    for text, at, tip in notes:
        arrow(d, at, tip, width=7, halo=4, head=(32, 15))
    for text, at, tip in notes:
        tag(d, at, text, 36)
    merge(im, over)
    save(im, code, "webp")


def nav():
    # version 1 opened up, with the power connector that was added by hand
    photo("Virtus/INS/IMG_7478.HEIC", (224, 560, 2688, 3248), 1200, "4.9d", big=1.15,
          arrows=[((420, 165), (728, 145))], tags=[((275, 175), "Added by hand: power", 38)])
    photo("Virtus/INS/16 INS Breakout Box V2 installed (photo).jpeg", None, 1080, "4.9b",  # the file name says V2, the box is version 1
          arrows=[((620, 60), (795, 152)), ((290, 590), (437, 494))], tags=[((600, 60), "Navigation sensor", 28), ((275, 600), "Version 1", 28)], big=.8)
    im = load(SRC / "pics/VM/INS breakout built.tiff").rotate(165, expand=True, resample=Image.BICUBIC)  # lettering the right way up
    save(im.crop(NAV_BENCH).convert("RGBA"), "4.9e")
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(nav_board, NAV_BOARDS))


NAV_BENCH = (500, 235, 1290, 1775)


if __name__ == "__main__":
    if "--nav" in sys.argv:
        nav()
        sys.exit()
    # the flight controller box as it was: where wires are spliced, and the external DC-DC converter
    photo("Virtus/FC/IMG_7528.HEIC", None, 1200, "4.12c", big=1.4,
          arrows=[((168, 1085), (322, 758)), ((262, 1085), (369, 892)), ((845, 1145), (948, 1012)),
                  ((95, 372), (40, 582))],
          tags=[((215, 1130), "Splices"), ((820, 1190), "Splice"), ((245, 330), "External DC-DC")])
    # the converter it replaced, on a screw-terminal adapter
    photo("pics/VM/old RS232 to TTL.jpeg", (620, 100, 2487, 1700), 1400, "4.12d",
          outlines=[[(537, 850), (855, 850), (855, 1140), (537, 1140)], [(698, 144), (948, 144), (948, 222), (698, 222)]],
          arrows=[((1000, 1020), (864, 1000)), ((1045, 190), (958, 184))],
          tags=[((1170, 1020), "Screw terminals", 40), ((1190, 195), "Dupont connectors", 40)])
    # the enclosure the CAN isolator board removed
    photo("pics/VM/INS breakout, CAN isolator.png", None, 1312, "4.10c",
          outlines=[[(204, 154), (603, 98), (657, 127), (660, 387), (251, 431), (208, 395)]],
          tags=[((470, 55), "Old CAN isolator box: 213 × 118 × 54 mm", 30)],
          arrows=[((430, 80), (415, 122))])
    if "--board" in sys.argv:
        module_side("top", FRONT, "4.7c")
        module_side("bottom", BACK, "4.7d", turned=True)
        bulkhead_side("top", "4.8d")
        bulkhead_side("bottom", "4.8e")
