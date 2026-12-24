#!/usr/bin/env python3
"""Local helper: draws the labels, dimensions and outlines for the high-voltage board page
from the HVB_* data in content.py, and saves them in photos/."""
import math
from PIL import Image, ImageDraw, ImageFont
import content as C
from import_photos import HERE, SRC, load

BLUE, WHITE = (31, 78, 133, 255), (255, 255, 255, 255)  # the site's Formula SAE blue
S = 2  # everything is drawn at twice the size, then scaled down, for smooth edges

PHOTO = "pics/AER/KZ:MZ/HVB/KZ HVE.HEIC"
NEW_PHOTO = "pics/AER/KZ:MZ/HVB/MZ HVE.heic"
CROP = (668 / 1800, 1480 / 1800)  # top and bottom: the enclosure only, no bystanders
WIDTH, LABEL = 2400, 620
PX_MM = 10.4  # board pictures


def font(size, bold=True):
    return ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", size * S, index=1 if bold else 0)


def layer(size):
    im = Image.new("RGBA", (size[0] * S, size[1] * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def merge(base, over):
    base.alpha_composite(over.resize(base.size, Image.LANCZOS))


def stroke(d, points, width=7, halo=4, closed=False):
    """A blue line with a white edge, so it reads on dark and light backgrounds."""
    pts = [(x * S, y * S) for x, y in points]
    for color, w in ((WHITE, width + 2 * halo), (BLUE, width)):
        if closed:  # stamp dots along a dense curve: thick polylines leave ticks at every joint
            for x, y in pts:
                d.ellipse((x - w * S / 2, y - w * S / 2, x + w * S / 2, y + w * S / 2), fill=color)
            continue
        d.line(pts, fill=color, width=w * S, joint="curve")
        if not closed:
            for x, y in (pts[0], pts[-1]):
                d.ellipse((x - w * S / 2, y - w * S / 2, x + w * S / 2, y + w * S / 2), fill=color)


def smooth(points, steps=120):
    """Closed Catmull-Rom curve through the points."""
    out, n = [], len(points)
    for i in range(n):
        p0, p1, p2, p3 = (points[(i + k - 1) % n] for k in range(4))
        for j in range(steps):
            t = j / steps
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3)
                             for a, b, c, e in zip(p0, p1, p2, p3)))
    return out


def rounded(corners, r=18):
    """The closed outline through the corners, with each corner rounded, as points about 1 px apart."""
    def toward(a, b, dist):
        length = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
        return (a[0] + (b[0] - a[0]) * dist / length, a[1] + (b[1] - a[1]) * dist / length)

    def line(a, b):
        n = max(int(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5), 1)
        return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]

    n, out = len(corners), []
    for i, v in enumerate(corners):
        before, after = corners[i - 1], corners[(i + 1) % n]
        a, b = toward(v, before, r), toward(v, after, r)
        out += [tuple((1 - t) ** 2 * p + 2 * (1 - t) * t * q + t * t * w for p, q, w in zip(a, v, b))
                for t in (j / 40 for j in range(40))]
        out += line(b, toward(after, v, r))
    return out


def box(d, xy, radius=10):
    d.rounded_rectangle([v * S for v in xy], radius * S, fill=BLUE, outline=WHITE, width=3 * S)


def arrow(d, start, tip, width=7, halo=4, head=(40, 18)):
    """A line ending in a pointed head, so the part it points at stays visible."""
    (sx, sy), (tx, ty) = start, tip
    length = ((tx - sx) ** 2 + (ty - sy) ** 2) ** 0.5
    ux, uy = (tx - sx) / length, (ty - sy) / length
    bx, by = tx - ux * head[0], ty - uy * head[0]
    pts = [(tx, ty), (bx - uy * head[1], by + ux * head[1]), (bx + uy * head[1], by - ux * head[1])]
    tri = [(x * S, y * S) for x, y in pts]
    shaft = [(sx * S, sy * S), ((bx + ux * 4) * S, (by + uy * 4) * S)]
    d.line(shaft, fill=WHITE, width=(width + 2 * halo) * S)
    d.line(tri + tri[:2], fill=WHITE, width=2 * halo * S, joint="curve")
    d.line(shaft, fill=BLUE, width=width * S)
    d.polygon(tri, fill=BLUE)


def wrap(d, text, f, width):
    lines = [""]
    for word in text.split():
        trial = f"{lines[-1]} {word}".strip()
        if d.textlength(trial, font=f) <= width * S:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


def save(im, code, ext="jpg"):
    out = HERE / "photos" / f"{code}.{ext}"
    if ext == "jpg":
        clean = Image.new("RGB", im.size)  # drop all metadata
        clean.paste(im.convert("RGB"))
        clean.save(out, quality=86, optimize=True, progressive=True)
    else:
        im.save(out, quality=90, method=6)
    print(out.name, im.size)


def labeled_photo(photo, crop, fixes, code):
    im = load(SRC / photo)
    im = im.crop((0, int(crop[0] * im.height), im.width, int(crop[1] * im.height)))
    im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS).convert("RGBA")
    over, d = layer(im.size)
    bold, plain, num = font(36), font(32, False), font(34)
    boxes = []
    for n, (problem, fix, targets, (x, y, *width)) in enumerate(fixes, 1):
        w = width[0] if width else LABEL
        head, body = wrap(d, problem, bold, w - 100), wrap(d, fix, plain, w - 100)
        h = 36 + 44 * len(head) + 40 * len(body)
        boxes.append((n, targets, (x, y, x + w, y + h), head, body))
    for _, targets, (l, t, r, b), *_ in boxes:  # arrows first, so labels sit on top of them
        for tx, ty, *sx in targets:
            start = (sx[0] if sx else min(max(tx, l + 30), r - 30), min(max(ty, t), b))
            arrow(d, start, (tx, ty), head=(44, 20))
    for n, _, (l, t, r, b), head, body in boxes:
        box(d, (l, t, r, b), 12)
        d.ellipse([(l + 16) * S, (t + 18) * S, (l + 66) * S, (t + 68) * S], fill=WHITE)
        d.text(((l + 41) * S, (t + 43) * S), str(n), font=num, fill=BLUE, anchor="mm")
        y = t + 18
        for line in head:
            d.text(((l + 82) * S, y * S), line, font=bold, fill=WHITE)
            y += 44
        for line in body:
            d.text(((l + 82) * S, (y + 2) * S), line, font=plain, fill=WHITE)
            y += 40
    merge(im, over)
    save(im, code)


def board(b):
    (w, h), (left, right) = b["size"], b["pad"]
    top, bottom = 17, 13
    px = lambda x, y: (round((x + left) * PX_MM), round((y + top) * PX_MM))
    im = Image.new("RGBA", px(w + right, h + bottom), (255, 255, 255, 0))
    render = Image.open(SRC / b["src"]).convert("RGBA")
    x0, y0 = px(0, 0)
    x1, y1 = px(w, h)
    im.alpha_composite(render.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    over, d = layer(im.size)

    def dimension(a, z, text, upright):
        ends = [(a[0] - 16, a[1]), (a[0] + 16, a[1])] if upright else [(a[0], a[1] - 16), (a[0], a[1] + 16)]
        shift = (z[0] - a[0], z[1] - a[1])
        for pts in ([a, z], ends, [(x + shift[0], y + shift[1]) for x, y in ends]):
            d.line([(x * S, y * S) for x, y in pts], fill=BLUE, width=5 * S)
        f = font(48)
        tag = Image.new("RGBA", (int(d.textlength(text, font=f)) + 36 * S, 66 * S), WHITE)
        ImageDraw.Draw(tag).text((tag.width / 2, tag.height / 2), text, font=f, fill=BLUE, anchor="mm")
        if upright:
            tag = tag.rotate(90, expand=True)
        over.alpha_composite(tag, (int((a[0] + z[0]) / 2 * S - tag.width / 2), int((a[1] + z[1]) / 2 * S - tag.height / 2)))

    dimension(px(0, h + 7), px(w, h + 7), f"{w:.0f} mm", False)
    edge = -7 if b["height_side"] == "left" else w + 7
    dimension(px(edge, 0), px(edge, h), f"{h:.0f} mm", True)

    for loop in b["loops"]:
        stroke(d, rounded([px(*p) for p in loop]), width=8, closed=True)

    for (cx, cy), rx, ry in b.get("circles", []):
        squircle = lambda v: math.copysign(abs(v) ** (2 / 3), v)  # a slightly squared oval, so it clears the lettering
        ring = [px(cx + rx * squircle(math.cos(i / 1500 * math.tau)), cy + ry * squircle(math.sin(i / 1500 * math.tau))) for i in range(1500)]
        stroke(d, ring, width=8, closed=True)

    f = font(46)
    boxes = []
    for text, center, tips in b["notes"]:
        cx, cy = px(*center)
        lines = text.split("\n")
        bw = max(d.textlength(line, font=f) / S for line in lines) + 36
        bh = 54 * len(lines) + 22
        cx = min(max(cx, bw / 2 + 2), im.width - bw / 2 - 2)
        boxes.append((lines, cx, cy, bw, bh, tips))
    for _, cx, cy, bw, _, tips in boxes:  # arrows first, so no arrow crosses over a label
        for tip in tips:
            ax, ay = px(*tip)
            arrow(d, (min(max(ax, cx - bw / 2 + 24), cx + bw / 2 - 24), cy), (ax, ay))  # leave from the near end
    for lines, cx, cy, bw, bh, _ in boxes:
        box(d, (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2))
        for i, line in enumerate(lines):
            d.text((cx * S, (cy - bh / 2 + 38 + 54 * i) * S), line, font=f, fill=WHITE, anchor="mm")
    merge(im, over)
    save(im, b["code"], "webp")


def mods():
    m = C.HVB_MODS
    l, t, r, btm = m["crop"]
    k = 1400 / (r - l)
    im = load(SRC / m["photo"]).crop(m["crop"]).resize((1400, round((btm - t) * k)), Image.LANCZOS).convert("RGBA")
    ox, oy, s = m["template"]
    over, d = layer(im.size)
    for loop in m["loops"]:
        pts = [((ox + x / s - l) * k, (oy + y / s - t) * k) for x, y in loop]
        stroke(d, smooth(pts), width=9, halo=5, closed=True)
    merge(im, over)
    save(im, m["code"])


if __name__ == "__main__":
    labeled_photo(PHOTO, CROP, C.HVB_FIXES, C.HVB_BEFORE[0])
    labeled_photo(NEW_PHOTO, (0, 1), C.HVB_NEW_FIXES, C.HVB_AFTER[0])
    for b in C.HVB_BOARDS:
        board(b)
    mods()
