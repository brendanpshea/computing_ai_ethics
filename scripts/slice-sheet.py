#!/usr/bin/env python3
"""Cut a generated 4x4 (or 5x5) illustration sheet into the files a deck uses.

    python3 scripts/slice-sheet.py 07-A path/to/sheet.png      # raster sheet
    python3 scripts/slice-sheet.py 07-A path/to/sheet.svg      # vector sheet
    python3 scripts/slice-sheet.py 07-A --placeholders         # stand-ins until generated
    python3 scripts/slice-sheet.py 07-A sheet.png --preview    # also write a labelled contact sheet

The sheet id (07-A) names a `## Sheet 07-A` section in chapters/prompts.md. That
section's table is the single source of truth: row, column and file name for
every cell. Output goes to images/gen/NN/<file>.png (or .svg). A sheet whose
file names are written `NN/name` (the redo sheet R-A) writes each cell into
that chapter's folder instead.

Raster sheets are cut on the empty background bands between cells, found by
scanning for rows/columns with no ink near the evenly spaced lines. Image
models do not hold a grid exactly, so an even split would clip drawings; if no
clean band is found for a cut, the even position is used and a warning printed
-- look at the --preview before committing.

SVG sheets are not cut: each cell is written as a copy of the sheet with its
viewBox narrowed to that cell (exact, but every file carries the whole sheet;
fine for simple flat art).

Requires Pillow and numpy for raster sheets (both come with matplotlib).
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMPTS = os.path.join(ROOT, "chapters", "prompts.md")
PAPER = (251, 250, 247)   # $paper in the slide theme
SIZE = 560                # px, output cell size


def cells_for(sheet):
    """[(row, col, name)] from the table under `## Sheet <id>` in prompts.md."""
    text = open(PROMPTS, encoding="utf-8").read()
    extra = os.path.join(os.path.dirname(PROMPTS), "prompts")   # sheets drafted one file each
    if os.path.isdir(extra):
        for f in sorted(os.listdir(extra)):
            if f.endswith(".md"):
                text += "\n" + open(os.path.join(extra, f), encoding="utf-8").read()
    m = re.search(r"^## Sheet " + re.escape(sheet) + r"\b.*?(?=^## |\Z)", text, re.S | re.M)
    if not m:
        sys.exit(f"no '## Sheet {sheet}' section in chapters/prompts.md")
    out = []
    for r, c, name in re.findall(r"^\|\s*(\d)\s*,\s*(\d)\s*\|\s*`((?:\d\d/)?[\w-]+)`", m.group(0), re.M):
        out.append((int(r), int(c), name))
    k = round(len(out) ** 0.5)
    if k not in (4, 5) or sorted((r, c) for r, c, _ in out) != [(r, c) for r in range(1, k + 1) for c in range(1, k + 1)]:
        sys.exit(f"Sheet {sheet}: expected a full 4x4 or 5x5 table; found {len(out)} rows")
    return out


def find_cuts(ink, n, k_cells):
    """Positions of the interior cuts along one axis. ink: 1-D bool, True = has drawing."""
    cuts = []
    for k in range(1, k_cells):
        expect, win = k * n // k_cells, 4 * n // (10 * k_cells)
        best, run_start = None, None
        for i in range(max(1, expect - win), min(n - 1, expect + win) + 1):
            if not ink[i]:
                run_start = i if run_start is None else run_start
                run = (run_start, i)
                if best is None or run[1] - run[0] > best[1] - best[0]:
                    best = run
            else:
                run_start = None
        if best is None:
            print(f"  warning: no empty band near {expect}px; cutting evenly (check the preview)", file=sys.stderr)
            cuts.append(expect)
        else:
            cuts.append((best[0] + best[1]) // 2)
    return [0] + cuts + [n]


def slice_raster(path, cells, outdir, preview):
    import numpy as np
    from PIL import Image, ImageDraw
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    bg = np.median(np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3)]), axis=0)
    ink = (np.abs(a - bg).sum(axis=2) > 40)
    k = max(r for r, _, _ in cells)
    xs = find_cuts(ink.mean(axis=0) > 0.004, im.width, k)
    ys = find_cuts(ink.mean(axis=1) > 0.004, im.height, k)
    for r, c, name in cells:
        box = (xs[c - 1], ys[r - 1], xs[c], ys[r])
        sub = ink[box[1]:box[3], box[0]:box[2]]
        rows, cols = np.where(sub.any(axis=1))[0], np.where(sub.any(axis=0))[0]
        if len(rows) == 0:
            print(f"  warning: cell {r},{c} ({name}) is empty", file=sys.stderr)
            continue
        # tight box around the drawing, padded to a square with background
        l, t, rt, b = box[0] + cols[0], box[1] + rows[0], box[0] + cols[-1] + 1, box[1] + rows[-1] + 1
        side = int(max(rt - l, b - t) * 1.08)
        tile = Image.new("RGB", (side, side), tuple(int(v) for v in bg))
        tile.paste(im.crop((l, t, rt, b)), ((side - (rt - l)) // 2, (side - (b - t)) // 2))
        # flat art: an adaptive 256-colour palette is visually lossless and ~4x smaller
        tile = tile.resize((SIZE, SIZE), Image.LANCZOS).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE)
        tile.save(os.path.join(outdir, name + ".png"), optimize=True)
        print("  wrote", name + ".png")
    if preview:
        p = im.copy()
        d = ImageDraw.Draw(p)
        for x in xs[1:-1]:
            d.line([(x, 0), (x, im.height)], fill=(255, 0, 0), width=3)
        for y in ys[1:-1]:
            d.line([(0, y), (im.width, y)], fill=(255, 0, 0), width=3)
        for r, c, name in cells:
            d.text((xs[c - 1] + 10, ys[r - 1] + 10), f"{r},{c} {name}", fill=(255, 0, 0))
        out = os.path.splitext(path)[0] + "-cuts.png"
        p.save(out)
        print("  preview:", out)


def slice_svg(path, cells, outdir):
    svg = open(path, encoding="utf-8").read()
    m = re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)\s*"', svg)
    if not m:
        sys.exit("SVG sheet has no viewBox; ask the generator for one (see prompts.md)")
    x0, y0, w, h = map(float, m.groups())
    k = max(r for r, _, _ in cells)
    for r, c, name in cells:
        vb = f'viewBox="{x0 + (c - 1) * w / k:g} {y0 + (r - 1) * h / k:g} {w / k:g} {h / k:g}"'
        cell = svg[:m.start()] + vb + svg[m.end():]
        cell = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"', r"\1", cell)
        cell = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"', r"\1", cell)
        open(os.path.join(outdir, name + ".svg"), "w", encoding="utf-8").write(cell)
        print("  wrote", name + ".svg")


def placeholders(cells, outdir):
    from PIL import Image, ImageDraw
    for r, c, name in cells:
        if any(os.path.exists(os.path.join(outdir, name + e)) for e in (".png", ".svg")):
            continue
        im = Image.new("RGB", (SIZE, SIZE), PAPER)
        d = ImageDraw.Draw(im)
        for i in range(0, SIZE, 28):   # dashed frame
            for (p, q) in (((i, 10), (i + 14, 10)), ((i, SIZE - 11), (i + 14, SIZE - 11)),
                           ((10, i), (10, i + 14)), ((SIZE - 11, i), (SIZE - 11, i + 14))):
                d.line([p, q], fill=(212, 136, 10), width=5)
        d.text((SIZE // 2, SIZE // 2 - 24), "illustration pending", fill=(79, 89, 103), anchor="mm", font_size=38)
        d.text((SIZE // 2, SIZE // 2 + 30), name, fill=(30, 58, 95), anchor="mm", font_size=46)
        im.save(os.path.join(outdir, name + ".png"), optimize=True)
        print("  placeholder", name + ".png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet", help="sheet id, e.g. 07-A")
    ap.add_argument("image", nargs="?", help="the generated sheet (.png/.jpg/.webp or .svg)")
    ap.add_argument("--placeholders", action="store_true")
    ap.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    cells = cells_for(a.sheet)
    outdir = os.path.join(ROOT, "images", "gen", a.sheet.split("-")[0])
    if any("/" in n for _, _, n in cells):   # a mixed sheet: each file name carries its chapter
        outdir = os.path.join(ROOT, "images", "gen")
        if a.placeholders:
            ap.error("a mixed sheet replaces existing drawings; it has no placeholders")
    os.makedirs(outdir, exist_ok=True)
    if a.placeholders:
        placeholders(cells, outdir)
    elif not a.image:
        ap.error("give the sheet image, or --placeholders")
    elif a.image.lower().endswith(".svg"):
        slice_svg(a.image, cells, outdir)
    else:
        slice_raster(a.image, cells, outdir, a.preview)


if __name__ == "__main__":
    main()
