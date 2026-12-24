#!/usr/bin/env python3
"""Local helper: renders the senior design poster to photos/2.5d.jpg. The author line carries
everyone's email address, so it is painted over and retyped with names only."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from import_photos import HERE, SRC

PDF = SRC / "pics/AER/KZ:MZ/AER - Battery Management System.pptx.pdf"
WIDTH = 3200
AUTHORS = "Bill Yuan, Gabriel Schoene, Arim Song, Rishi Theegala"
RENDER = """
import AppKit
import PDFKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let page = doc.page(at: 0)!
let size = page.bounds(for: .mediaBox).size
let w = Int(a[3])!, k = CGFloat(w) / size.width, h = Int(size.height * k)
let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                  space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
c.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
c.fill(CGRect(x: 0, y: 0, width: w, height: h))
c.scaleBy(x: k, y: k)
page.draw(with: .mediaBox, to: c)
let png = NSBitmapImageRep(cgImage: c.makeImage()!).representation(using: .png, properties: [:])!
try! png.write(to: URL(fileURLWithPath: a[2]))
withExtendedLifetime(doc) {}
"""

with tempfile.TemporaryDirectory() as d:
    script, out = Path(d) / "render.swift", Path(d) / "poster.png"
    script.write_text(RENDER)
    subprocess.run(["swift", str(script), str(PDF), str(out), str(WIDTH)], check=True)
    im = Image.open(out).convert("RGB")

k = WIDTH / 2000  # the boxes below are in pixels of a 2000-wide render
box = tuple(int(v * k) for v in (205, 75, 1795, 101))
draw = ImageDraw.Draw(im)
draw.rectangle(box, fill=im.getpixel((int(230 * k), int(115 * k))))
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Trebuchet MS.ttf", int(22 * k))
draw.text((int(1000 * k), int(88 * k)), AUTHORS, font=font, fill="white", anchor="mm")
im.save(HERE / "photos" / "2.5d.jpg", quality=86, optimize=True, progressive=True)
print(im.size)
