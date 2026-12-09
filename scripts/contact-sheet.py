#!/usr/bin/env python3
"""Tile the per-slide PNGs from `check-slides.js NN --shots DIR` into review sheets.

    node scripts/check-slides.js 07 --shots /tmp/shots
    python3 scripts/contact-sheet.py /tmp/shots 07      # -> /tmp/shots/sheet-07-1.png, -2.png ...

Twelve slides per sheet (3 x 4), each at half size, so a whole deck can be
looked over in five or six images.
"""
import glob
import sys
from PIL import Image

d, n = sys.argv[1], sys.argv[2]
shots = sorted(glob.glob(f"{d}/{n}-[0-9][0-9]*.png"))
W, H = 640, 360
for k in range(0, len(shots), 12):
    part = shots[k:k + 12]
    im = Image.new("RGB", (3 * W, ((len(part) + 2) // 3) * H), "white")
    for j, f in enumerate(part):
        im.paste(Image.open(f).resize((W, H), Image.LANCZOS), ((j % 3) * W, (j // 3) * H))
    out = f"{d}/sheet-{n}-{k // 12 + 1}.png"
    im.save(out)
    print(out, f"(slides {k + 1}-{k + len(part)})")
