#!/usr/bin/env python3
"""Local helper: trims the Shore Power renders, draws the labels in content.py (SHORE_*) on them,
and saves them in photos/."""
from PIL import Image, ImageDraw
import content as C
from annotate_hvb import S, WHITE, arrow, box, font, layer, merge, save
from import_photos import SRC


def render(src):
    im = Image.open(SRC / src).convert("RGBA")
    solid = im.getchannel("A").point(lambda a: 255 if a > 8 else 0)
    return im, solid.getbbox()


def hero(code, src):
    """The box alone, centered on 16:10 so the header and the Field AI tile never crop it."""
    im, bbox = render(src)
    im = im.crop(bbox)
    height = round(im.height * 1.04)
    width = max(round(height * 1.6), im.width)
    out = Image.new("RGBA", (width, round(width / 1.6)), (255, 255, 255, 0))
    out.paste(im, ((out.width - im.width) // 2, (out.height - im.height) // 2))
    save(out.resize((1600, 1000), Image.LANCZOS), code, "webp")


def labeled(code, src, notes, size):
    """Labels are placed in the original render's pixels; the canvas grows to hold any that fall outside it."""
    im, (l, t, r, b) = render(src)
    measure = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    f = font(size)
    boxes = []
    for text, (cx, cy), tip in notes:
        lines = text.split("\n")
        w = max(measure.textlength(line, font=f) / S for line in lines) + size
        h = size * 1.25 * len(lines) + size * .55
        boxes.append((lines, cx, cy, w, h, tip))
    pad = 16
    l = round(min([l] + [cx - w / 2 for _, cx, _, w, _, _ in boxes]) - pad)
    t = round(min([t] + [cy - h / 2 for _, _, cy, _, h, _ in boxes]) - pad)
    r = round(max([r] + [cx + w / 2 for _, cx, _, w, _, _ in boxes]) + pad)
    b = round(max([b] + [cy + h / 2 for _, _, cy, _, h, _ in boxes]) + pad)
    out = Image.new("RGBA", (r - l, b - t), (255, 255, 255, 0))
    out.paste(im, (-l, -t))
    over, d = layer(out.size)
    k = size / 40  # arrows scale with the lettering
    for _, cx, cy, w, _, (tx, ty) in boxes:  # arrows first, so no arrow crosses over a label
        start = min(max(tx, cx - w / 2 + size * .6), cx + w / 2 - size * .6)
        arrow(d, (start - l, cy - t), (tx - l, ty - t), width=round(7 * k), halo=round(4 * k), head=(40 * k, 17 * k))
    for lines, cx, cy, w, h, _ in boxes:
        box(d, (cx - l - w / 2, cy - t - h / 2, cx - l + w / 2, cy - t + h / 2))
        for i, line in enumerate(lines):
            y = cy - t + size * 1.25 * (i - (len(lines) - 1) / 2)
            d.text(((cx - l) * S, y * S), line, font=f, fill=WHITE, anchor="mm")
    merge(out, over)
    save(out, code, "webp")


if __name__ == "__main__":
    hero("3.1a", C.SHORE_HERO)
    for code, src, _, _, notes, size in C.SHORE_BOARD:
        labeled(code, src, notes, size)
    code, src, _, notes, size = C.SHORE_EXPLODED
    labeled(code, src, notes, size)
