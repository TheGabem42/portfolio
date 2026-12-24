#!/usr/bin/env python3
"""Local helper: crops the old boards and the new safety board out of one photo, outlines and
names each piece in the same color on both, and saves photos/2.1d.jpg (before) and 2.1e.jpg (after)."""
from PIL import Image, ImageDraw, ImageFont
from import_photos import HERE, SRC, load

PHOTO = "AER/AER/SB/IMG_5901.HEIC"
TSSI, LATCH, BSPD, DCDC, POWER, CCM = "#ff6ad5", "#ffda2d", "#ff5b4d", "#3fe0f0", "#ff9d2e", "#b99bff"
INK = "#111111"

# Outlines and label centers are in pixels of the resized crop.
# Crop boxes are in pixels of the photo scaled to 2000 wide.
SHOTS = {
    "2.1d": dict(box=(440, 270, 1170, 1125), width=1460, size=38, pieces=[
        (BSPD, [(62, 48), (430, 58), (362, 1148), (4, 1140)], [("BSPD", 215, 640)]),
        (DCDC, [(455, 272), (895, 284), (895, 745), (466, 745)], [("DC-DC", 675, 510)]),
        (LATCH, [(899, 147), (1390, 147), (1380, 780), (897, 778)], [("Latch", 1140, 250)]),
        (TSSI, [(899, 786), (1326, 788), (1326, 990), (899, 990)], [("TSSI", 1150, 888)]),
        (POWER, [(372, 993), (1326, 995), (1326, 1672), (127, 1672), (127, 1152), (366, 1150)],
         [("Power distribution and sensor connectors", 725, 1330)]),
    ]),
    "2.1e": dict(box=(1325, 300, 1735, 915), width=1230, size=52, pieces=[
        (TSSI, [(30, 140), (850, 80), (858, 196), (640, 208), (560, 214), (420, 226), (420, 270), (34, 280)], [("TSSI", 240, 198)]),
        (LATCH, [(32, 290), (432, 268), (432, 214), (566, 210), (566, 545), (478, 560), (478, 682), (420, 690), (420, 890),
                 (262, 898), (240, 936), (42, 940)], [("Latch", 280, 455)]),
        (BSPD, [(44, 950), (254, 946), (262, 898), (390, 900), (390, 1070), (500, 1180), (520, 1200), (520, 1670), (500, 1800),
                (92, 1808)], [("BSPD", 280, 1120)]),
        (POWER, [(580, 214), (860, 200), (862, 46), (996, 40), (1032, 176), (1160, 222), (1178, 694), (690, 700), (690, 672),
                 (576, 600)], [("Power out", 880, 400)]),
        (DCDC, [(690, 706), (1180, 700), (1186, 1130), (692, 1136)], [("DC-DC", 935, 915)]),
        (POWER, [(548, 1156), (1180, 1134), (1184, 1372), (550, 1386)], [("Power out", 800, 1255)]),
        (CCM, [(492, 672), (668, 672), (672, 1150), (496, 1152)], [("Amp", 582, 800)]),
        (CCM, [(514, 1392), (1168, 1378), (1184, 1812), (516, 1818)], [("CCM helper", 845, 1600)]),
    ]),
}


def font(size):
    return ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", size, index=1)


photo = load(SRC / PHOTO).convert("RGB")
k = photo.width / 2000
for code, s in SHOTS.items():
    im = photo.crop(tuple(int(v * k) for v in s["box"]))
    im = im.resize((s["width"], round(im.height * s["width"] / im.width)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = font(s["size"])
    for color, outline, _ in s["pieces"]:
        ring = outline + outline[:2]
        d.line(ring, fill=INK, width=14, joint="curve")
        d.line(ring, fill=color, width=8, joint="curve")
    for color, _, labels in s["pieces"]:  # labels last, so no outline crosses one
        for text, x, y in labels:
            w, pad = d.textlength(text, font=f), s["size"] * .35
            d.rounded_rectangle((x - w / 2 - pad, y - s["size"] * .72, x + w / 2 + pad, y + s["size"] * .72), 10,
                                fill=color, outline=INK, width=3)
            d.text((x, y), text, font=f, fill=INK, anchor="mm")
    clean = Image.new("RGB", im.size)  # drop all metadata
    clean.paste(im)
    clean.save(HERE / "photos" / f"{code}.jpg", quality=86, optimize=True, progressive=True)
    print(code, clean.size)
