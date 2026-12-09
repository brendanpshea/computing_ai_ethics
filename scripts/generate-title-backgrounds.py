#!/usr/bin/env python3
"""Generate one code-drawn title-slide background per chapter.

Output: chapters/theme/titles/NN.svg (NN = 01..12), 1920x1080, no text.

Idea
----
Each chapter gets its own generative motif that echoes its topic, while all
twelve share one family look: a solid deep-navy base, hairline strokes and
small marks in low-contrast navy/blue tints, and amber used very sparingly.
The title slide puts a dark translucent card over roughly the middle
78% x 45% of the slide, so every motif is built to be quiet in the centre
(marks there are dimmed to ~35%) and carry its interest toward the edges.

Determinism: every motif uses random.Random(chapter_number) and nothing else
random, no timestamps, so re-running gives byte-identical files.

Usage
-----
    python3 scripts/generate-title-backgrounds.py        # all twelve
    python3 scripts/generate-title-backgrounds.py 07     # one (also: 7 7 12)

Adding or changing a motif
--------------------------
A motif is one small function `motif_NN(c, rng)` that draws onto a Canvas `c`
using `c.stroke(d, x, y, ...)` / `c.fill(d, x, y, ...)`, where `d` is SVG path
data and (x, y) is a representative point used to dim marks inside the
centre card. Draw with the shared constants (TINT, AMBER, SW) so the set stays
a family, then register the function in MOTIFS. Marks sharing colour, opacity
and width are merged into a single <path>, which keeps files small.
"""
import math
import os
import random
import sys

W, H = 1920, 1080
BG = "#14263F"                       # deep navy base (a shade under palette navy #1E3A5F)
TINT = ("#2C4C75", "#3A6190", "#4C7BAA")   # low-contrast blue tints, dark -> light
AMBER = "#D4880A"                    # palette amber, used sparingly
SW = 1.4                             # house stroke weight

# Central card area (fractions of the slide) that is dimmed.
CX0, CX1 = W * 0.11, W * 0.89
CY0, CY1 = H * 0.275, H * 0.725
CENTRE_DIM = 0.35

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "chapters", "theme", "titles")


def n(v):
    """Compact number formatting."""
    s = "%.1f" % v
    return s[:-2] if s.endswith(".0") else s


def pts(points, close=False):
    d = "M" + "L".join("%s %s" % (n(x), n(y)) for x, y in points)
    return d + ("Z" if close else "")


def circle_d(cx, cy, r):
    return "M%s %sa%s %s 0 1 0 %s 0a%s %s 0 1 0 -%s 0" % (
        n(cx - r), n(cy), n(r), n(r), n(2 * r), n(r), n(r), n(2 * r))


def rect_d(x, y, w, h):
    return "M%s %sh%sv%sh-%sz" % (n(x), n(y), n(w), n(h), n(w))


def line_d(x1, y1, x2, y2):
    return "M%s %sL%s %s" % (n(x1), n(y1), n(x2), n(y2))


class Canvas:
    """Collects path data, merging marks that share colour/opacity/width."""

    def __init__(self):
        self.layers = {}

    @staticmethod
    def _dim(x, y):
        return CENTRE_DIM if (CX0 < x < CX1 and CY0 < y < CY1) else 1.0

    def _add(self, kind, d, x, y, color, op, w):
        key = (kind, color, round(op * self._dim(x, y), 2), w)
        self.layers.setdefault(key, []).append(d)

    def stroke(self, d, x, y, color=TINT[1], op=0.6, w=SW):
        self._add("s", d, x, y, color, op, w)

    def fill(self, d, x, y, color=TINT[1], op=0.6):
        self._add("f", d, x, y, color, op, 0)

    def svg(self):
        out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
               'width="%d" height="%d">' % (W, H, W, H),
               '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)]
        for (kind, color, op, w), ds in self.layers.items():
            if op <= 0:
                continue
            if kind == "s":
                attrs = ('fill="none" stroke="%s" stroke-width="%s" '
                         'stroke-linecap="round" stroke-linejoin="round"' % (color, n(w)))
            else:
                attrs = 'fill="%s"' % color
            out.append('<path %s opacity="%s" d="%s"/>' % (attrs, ("%.2f" % op).rstrip("0").rstrip("."), "".join(ds)))
        out.append("</svg>")
        return "\n".join(out) + "\n"


# --------------------------------------------------------------------------
# 01 History of IT: Rule 110 growing down the canvas, like lines of print.
def motif_01(c, rng):
    cs = 16
    cols, rows = W // cs + 1, H // cs + 1
    row = [1 if rng.random() < 0.15 else 0 for _ in range(cols)]
    rule = 110
    for r in range(rows):
        x = 0
        while x < cols:
            if row[x]:
                x2 = x
                while x2 < cols and row[x2]:
                    x2 += 1
                length = x2 - x
                px, py = x * cs, r * cs
                amber = length == 1 and rng.random() < 0.012
                c.fill(rect_d(px + 1, py + 1, length * cs - 2, cs - 2), px, py,
                       AMBER if amber else TINT[0 if (r // 4) % 2 else 1],
                       0.6 if amber else 0.33)
                x = x2
            else:
                x += 1
        row = [(rule >> (row[(i - 1) % cols] * 4 + row[i] * 2 + row[(i + 1) % cols])) & 1
               for i in range(cols)]


# 02 Virtue ethics: golden-angle phyllotaxis and a golden (log) spiral: growth by habit.
def motif_02(c, rng):
    ga = math.pi * (3 - math.sqrt(5))
    ox, oy = 1600, 900
    for i in range(1, 1100):
        r = 24 * math.sqrt(i)
        x, y = ox + r * math.cos(i * ga), oy + r * math.sin(i * ga)
        if not (-20 < x < W + 20 and -20 < y < H + 20):
            continue
        amber = i % 55 == 0
        c.fill(circle_d(x, y, 1.8 + 4.5 * i / 1100), x, y,
               AMBER if amber else TINT[1 + (i % 2)], 0.75 if amber else 0.7)
    phi = (1 + math.sqrt(5)) / 2
    sx, sy = 260, 200
    for arm in range(3):
        ps = []
        for k in range(0, 520):
            th = k * 0.02
            r = 3.0 * phi ** (2 * th / math.pi)
            if r > 1300:
                break
            a = th + arm * 2 * math.pi / 3
            ps.append((sx + r * math.cos(a), sy + r * math.sin(a)))
        c.stroke(pts(ps), sx + 400, sy + 400, TINT[2], 0.7, 1.6)
    for k in range(1, 9):
        r = 20 * phi ** k
        c.stroke(circle_d(sx, sy, r), sx + r, sy + r, TINT[1], 0.6)


# 03 Free speech: interference rings from many voices.
def motif_03(c, rng):
    sources = [(120, 140), (560, -60), (1080, 40), (1620, -40), (1840, 330),
               (1790, 900), (1240, 1130), (700, 1060), (160, 960), (70, 560)]
    for i, (sx, sy) in enumerate(sources):
        step = 30 + 4 * (i % 3)
        for k in range(1, int(1000 / step)):
            r = k * step
            c.stroke(circle_d(sx, sy, r), sx + r * 0.7, sy + r * 0.7,
                     AMBER if i == 4 else TINT[i % 3], 0.5 if i == 4 else 0.45, 1.2)


# 04 Intellectual property: one glyph copied again and again, mutating.
def motif_04(c, rng):
    t = 64
    cols, rows = W // t + 1, H // t + 1
    for gy in range(rows):
        for gx in range(cols):
            cx, cy = gx * t + t / 2, gy * t + t / 2
            dist = (gx / cols + gy / rows) / 2          # copies of copies drift further
            p = 0.04 + 0.7 * dist
            # square outline
            ang = (rng.uniform(-0.35, 0.35) if rng.random() < p else 0)
            hs = 19 * (1 + (rng.uniform(-0.25, 0.2) if rng.random() < p else 0))
            sq = [(cx + math.cos(ang + a) * hs * math.sqrt(2), cy + math.sin(ang + a) * hs * math.sqrt(2))
                  for a in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4)]
            if rng.random() > p * 0.25:
                c.stroke(pts(sq, True), cx, cy, TINT[1], 0.55)
            # diagonal
            d1 = rng.choice((-1, 1)) if rng.random() < p * 0.6 else 1
            if rng.random() > p * 0.3:
                c.stroke(line_d(cx - 19 * d1, cy - 19, cx + 19 * d1, cy + 19), cx, cy, TINT[0], 0.7)
            # dot
            dx = rng.uniform(-9, 9) if rng.random() < p else 0
            dy = rng.uniform(-9, 9) if rng.random() < p else 0
            if rng.random() > p * 0.2:
                mutant = abs(dx) + abs(dy) > 12 and rng.random() < 0.5
                c.fill(circle_d(cx + 8 + dx, cy - 8 + dy, 3.6), cx, cy,
                       AMBER if mutant else TINT[2], 0.8 if mutant else 0.6)


# 05 Cryptography and digital money: a chain of blocks, each holding a hash grid.
def motif_05(c, rng):
    bw, bh = 150, 96
    cols, rows = 9, 5
    px, py = 204, 216
    x0, y0 = 60, 90
    pos = []
    for r in range(rows):
        order = range(cols) if r % 2 == 0 else range(cols - 1, -1, -1)
        for col in order:
            pos.append((x0 + col * px, y0 + r * py))
    for i, (x, y) in enumerate(pos):
        hot = i % 9 == 4
        c.stroke(rect_d(x, y, bw, bh), x + bw / 2, y + bh / 2, AMBER if hot else TINT[2], 0.7 if hot else 0.55)
        c.stroke(line_d(x, y + 22, x + bw, y + 22), x + bw / 2, y + bh / 2, TINT[0], 0.8)
        for gy in range(4):
            for gx in range(8):
                if rng.random() < 0.5:
                    c.fill(rect_d(x + 12 + gx * 15, y + 30 + gy * 15, 11, 11), x + bw / 2, y + bh / 2,
                           TINT[1], 0.6)
        if i + 1 < len(pos):
            nx, ny = pos[i + 1]
            if ny == y:
                if nx > x:
                    c.stroke(line_d(x + bw, y + bh / 2, nx, ny + bh / 2), x, y, TINT[2], 0.55)
                else:
                    c.stroke(line_d(x, y + bh / 2, nx + bw, ny + bh / 2), x, y, TINT[2], 0.55)
            else:
                c.stroke(line_d(x + bw / 2, y + bh, nx + bw / 2, ny), x, y, TINT[2], 0.55)


# 06 Privacy: a panopticon, ringed cells around a watchtower, a few watched.
def motif_06(c, rng):
    ox, oy = 1480, 960
    watched = []
    for k in range(10):
        r0, r1 = 250 + k * 105, 250 + (k + 1) * 105
        mid = (r0 + r1) / 2
        cells = max(8, int(2 * math.pi * mid / 140))
        off = rng.random() * 6
        c.stroke(circle_d(ox, oy, r0), ox - r0 * 0.7, oy - r0 * 0.7, TINT[2], 0.5)
        for j in range(cells):
            a = off + j * 2 * math.pi / cells
            x1, y1 = ox + r0 * math.cos(a), oy + r0 * math.sin(a)
            x2, y2 = ox + r1 * math.cos(a), oy + r1 * math.sin(a)
            if -60 < (x1 + x2) / 2 < W + 60 and -60 < (y1 + y2) / 2 < H + 60:
                c.stroke(line_d(x1, y1, x2, y2), x1, y1, TINT[0], 0.9)
                if rng.random() < 0.03:
                    a2 = a + math.pi / cells
                    watched.append((ox + mid * math.cos(a2), oy + mid * math.sin(a2), r0, r1, a, a + 2 * math.pi / cells))
    c.stroke(circle_d(ox, oy, 250 + 10 * 105), ox - 700, oy - 700, TINT[2], 0.5)
    c.fill(circle_d(ox, oy, 38), ox, oy, AMBER, 0.8)
    for (x, y, r0, r1, a0, a1) in watched:
        if 0 < x < W and 0 < y < H:
            p = [(ox + r0 * math.cos(a0), oy + r0 * math.sin(a0)), (ox + r1 * math.cos(a0), oy + r1 * math.sin(a0)),
                 (ox + r1 * math.cos(a1), oy + r1 * math.sin(a1)), (ox + r0 * math.cos(a1), oy + r0 * math.sin(a1))]
            c.fill(pts(p, True), x, y, AMBER, 0.3)
            c.stroke(line_d(ox, oy, x, y), x, y, AMBER, 0.25, 1)


# 07 AI: a layered neural-network lattice with one highlighted activation path.
def motif_07(c, rng):
    counts = [4, 6, 8, 9, 10, 9, 8, 6, 5, 4]
    layers = []
    for i, k in enumerate(counts):
        x = 90 + i * 193.5
        layers.append([(x, (j + 0.5) * H / k + rng.uniform(-12, 12)) for j in range(k)])
    for a, b in zip(layers, layers[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                if rng.random() < 0.55:
                    c.stroke(line_d(x1, y1, x2, y2), (x1 + x2) / 2, (y1 + y2) / 2, TINT[0], 0.9, 1)
    path = [rng.choice(l) for l in layers]
    c.stroke(pts(path), 0, 0, AMBER, 0.75, 1.6)
    for l in layers:
        for (x, y) in l:
            c.fill(circle_d(x, y, 6.5), x, y, TINT[2], 0.65)
    for (x, y) in path:
        c.fill(circle_d(x, y, 7.5), x, y, AMBER, 0.85)


# 08 Work and automation: interlocking gears in chains along the edges.
def gear_d(cx, cy, teeth, m, phase):
    r = teeth * m / 2
    rr, ro = r - 0.45 * m, r + 0.45 * m
    pa = 2 * math.pi / teeth
    ps = []
    for k in range(teeth):
        f = phase + k * pa
        for da, rad in ((-0.30, rr), (-0.15, ro), (0.15, ro), (0.30, rr)):
            ps.append((cx + rad * math.cos(f + da * pa), cy + rad * math.sin(f + da * pa)))
    return pts(ps, True)


def motif_08(c, rng):
    m = 11
    chains = [((95, 100), 80, 22, 12), ((1830, 990), -100, 22, 12), ((420, 1000), -8, 22, 7), ((1500, 70), 175, 22, 6)]
    for ci, ((x, y), heading, jit, count) in enumerate(chains):
        t_prev = rng.choice((14, 18, 22, 26))
        phase, first = 0.0, True
        for gi in range(count):
            t = t_prev if first else rng.choice((14, 18, 22, 26))
            r = t * m / 2
            if not first:
                th = math.radians(heading + rng.uniform(-jit, jit))
                rp = t_prev * m / 2
                x, y = x + (rp + r) * math.cos(th), y + (rp + r) * math.sin(th)
                u = t_prev * (th - phase)
                phase = th + math.pi - (math.pi - u) / t
            amber = (ci + gi) % 7 == 3
            c.stroke(gear_d(x, y, t, m, phase), x, y, AMBER if amber else TINT[2], 0.7 if amber else 0.6)
            c.stroke(circle_d(x, y, r * 0.55), x, y, TINT[0], 0.9)
            c.fill(circle_d(x, y, 5), x, y, TINT[2], 0.6)
            t_prev, first = t, False


# 09 Social impact: a scale-free (Barabasi-Albert) network, hubs and spokes.
def motif_09(c, rng):
    N = 150
    edges, deg, targets = [], [0] * N, [0, 1]
    edges.append((0, 1))
    deg[0] = deg[1] = 1
    for v in range(2, N):
        chosen = set()
        while len(chosen) < (2 if v > 4 else 1):
            chosen.add(rng.choice(targets))
        for u in chosen:
            edges.append((v, u))
            deg[u] += 1
            deg[v] += 1
            targets += [u, v]
    pos = [[rng.uniform(0, W), rng.uniform(0, H)] for _ in range(N)]
    k = 80.0
    for it in range(300):
        temp = 30 * (1 - it / 300) + 1
        fx, fy = [0.0] * N, [0.0] * N
        for i in range(N):
            for j in range(i + 1, N):
                dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]
                d2 = dx * dx + dy * dy + 1.0
                f = k * k / d2
                fx[i] += dx * f; fy[i] += dy * f
                fx[j] -= dx * f; fy[j] -= dy * f
        for a, b in edges:
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            d = math.sqrt(dx * dx + dy * dy) + 1.0
            f = d / k
            fx[a] -= dx * f; fy[a] -= dy * f
            fx[b] += dx * f; fy[b] += dy * f
        for i in range(N):
            x, y = pos[i]
            dx, dy = x - W / 2, y - H / 2        # push nodes out of the card area
            e = math.sqrt((dx / (W * 0.46)) ** 2 + (dy / (H * 0.34)) ** 2) + 0.01
            g = 1500 * (1.1 - e) if e < 1.1 else 150 * (1.1 - e)   # settle on a ring round the card
            dist = math.sqrt(dx * dx + dy * dy) + 0.01
            fx[i] += dx / dist * g
            fy[i] += dy / dist * g
            d = math.sqrt(fx[i] ** 2 + fy[i] ** 2) + 0.01
            s = min(d, temp) / d
            pos[i][0] = min(W - 20, max(20, x + fx[i] * s))
            pos[i][1] = min(H - 20, max(20, y + fy[i] * s))
    hubs = sorted(range(N), key=lambda i: -deg[i])[:4]
    for a, b in edges:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        c.stroke(line_d(x1, y1, x2, y2), (x1 + x2) / 2, (y1 + y2) / 2, TINT[1], 0.5, 1.2)
    for i in range(N):
        x, y = pos[i]
        r = 3.5 + 3.2 * math.sqrt(deg[i])
        c.fill(circle_d(x, y, r), x, y, AMBER if i in hubs else TINT[2], 0.8 if i in hubs else 0.6)


# 10 Existential risk: a tree of possible futures that thins out to the right.
def motif_10(c, rng):
    step = 96
    for _attempt in range(50):               # retry until a few futures survive
        segs, survivors = [], []
        tips = [(-10.0, 540.0 + 90 * i, 0) for i in (-2, -1, 0, 1, 2)]
        while tips:
            nxt = []
            for (x, y, depth) in tips:
                frac = (x + 10) / (W + 20)
                x2 = x + step
                # fan away from the centre line so branches reach the top/bottom edges
                drift = (y - 540) * 0.10 + rng.uniform(-110, 110)
                y2 = min(1060, max(20, y + drift))
                segs.append((x, y, x2, y2))
                if x2 >= W:
                    survivors.append((x2, y2))
                    continue
                if rng.random() < 0.28:
                    nxt.append((x2, y2, depth + 1))
                    nxt.append((x2, y2, depth + 1))
                elif depth < 2 or rng.random() < 1 - 0.55 * frac:
                    nxt.append((x2, y2, depth + 1))
                else:
                    segs.append(("end", x2, y2))
            if len(nxt) > 70:
                nxt = rng.sample(nxt, 70)
            tips = nxt
        if len(survivors) >= 3:
            break
    best = max(survivors, key=lambda p: -abs(p[1] - 540)) if survivors else None
    for s in segs:
        if s[0] == "end":
            _, x, y = s
            c.stroke(line_d(x, y - 8, x, y + 8), x, y, TINT[2], 0.85, 1.6)
            continue
        x, y, x2, y2 = s
        mx = (x + x2) / 2
        d = "M%s %sC%s %s %s %s %s %s" % (n(x), n(y), n(mx), n(y), n(mx), n(y2), n(x2), n(y2))
        c.stroke(d, mx, (y + y2) / 2, TINT[2], 0.75, 1.6)
        c.fill(circle_d(x, y, 3), x, y, TINT[2], 0.8)
    for (x, y) in survivors:
        c.fill(circle_d(x, y, 4), x, y, AMBER if (x, y) == best else TINT[2], 0.85)


# 11 Robot rights: two contour families of nearly the same field.
def motif_11(c, rng):
    bumps = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(140, 300), rng.choice((-1, 1)) * rng.uniform(0.7, 1.2))
             for _ in range(18)]
    bumps += [(260, 240, 330, 1.2), (1700, 860, 360, -1.2), (1700, 200, 300, 1.0), (240, 880, 300, -1.0)]

    def field(x, y):
        return sum(a * math.exp(-((x - bx) ** 2 + (y - by) ** 2) / (2 * s * s)) for bx, by, s, a in bumps)

    def f1(x, y):
        return field(x, y)

    def f2(x, y):
        return field(x + 22 * math.sin(y / 140.0), y + 22 * math.cos(x / 170.0)) + 0.03

    cs = 20
    gx, gy = W // cs + 1, H // cs + 1
    levels = [-1.4 + 0.14 * i for i in range(21)]
    for fi, (fn, color, op, w) in enumerate(((f1, TINT[1], 0.7, SW), (f2, TINT[2], 0.65, 1.0))):
        grid = [[fn(i * cs, j * cs) for i in range(gx)] for j in range(gy)]
        for li, lv in enumerate(levels):
            col = AMBER if (fi == 1 and li == 12) else color
            o = 0.7 if col == AMBER else op
            for j in range(gy - 1):
                for i in range(gx - 1):
                    v = (grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i])
                    idx = sum((1 << k) for k in range(4) if v[k] > lv)
                    if idx in (0, 15):
                        continue
                    px = (i * cs, (i + 1) * cs, (i + 1) * cs, i * cs)
                    py = (j * cs, j * cs, (j + 1) * cs, (j + 1) * cs)
                    cross = []
                    for k in range(4):
                        k2 = (k + 1) % 4
                        if (v[k] > lv) != (v[k2] > lv):
                            t = (lv - v[k]) / (v[k2] - v[k])
                            cross.append((px[k] + (px[k2] - px[k]) * t, py[k] + (py[k2] - py[k]) * t))
                    d = ""
                    for q in range(0, len(cross) - 1, 2):
                        (ax, ay), (bx2, by2) = cross[q], cross[q + 1]
                        d += "M%d %dL%d %d" % (round(ax), round(ay), round(bx2), round(by2))
                    if d:
                        c.stroke(d, i * cs, j * cs, col, o, w)


# 12 Games: a Game of Life board after 60 generations.
def motif_12(c, rng):
    cs = 20
    gx, gy = W // cs, H // cs
    live = {(i, j) for i in range(gx) for j in range(gy) if rng.random() < 0.3}
    prev = live
    for _ in range(60):
        prev = live
        cnt = {}
        for (i, j) in live:
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di or dj:
                        k = ((i + di) % gx, (j + dj) % gy)
                        cnt[k] = cnt.get(k, 0) + 1
        live = {k for k, v in cnt.items() if v == 3 or (v == 2 and k in live)}
    for (i, j) in sorted(live):
        x, y = i * cs, j * cs
        changed = (i, j) not in prev
        amber = changed and rng.random() < 0.25
        c.fill(rect_d(x + 3, y + 3, 14, 14), x, y, AMBER if amber else TINT[1 + (i + j) % 2],
               0.8 if amber else 0.6)
    for i in range(0, gx + 1, 4):                # faint board lines
        c.stroke(line_d(i * cs, 0, i * cs, H), i * cs, 20, TINT[0], 0.5, 1)
    for j in range(0, gy + 1, 4):
        c.stroke(line_d(0, j * cs, W, j * cs), 20, j * cs, TINT[0], 0.5, 1)


MOTIFS = {1: motif_01, 2: motif_02, 3: motif_03, 4: motif_04, 5: motif_05, 6: motif_06,
          7: motif_07, 8: motif_08, 9: motif_09, 10: motif_10, 11: motif_11, 12: motif_12}


def generate(num):
    c = Canvas()
    MOTIFS[num](c, random.Random(num))
    return c.svg()


def main(argv):
    nums = [int(a) for a in argv] if argv else sorted(MOTIFS)
    bad = [x for x in nums if x not in MOTIFS]
    if bad:
        sys.exit("unknown chapter(s): %s (valid: 1-12)" % bad)
    os.makedirs(OUT_DIR, exist_ok=True)
    for num in nums:
        path = os.path.join(OUT_DIR, "%02d.svg" % num)
        svg = generate(num)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        print("%s  %d KB" % (os.path.relpath(path), round(len(svg.encode()) / 1024)))


if __name__ == "__main__":
    main(sys.argv[1:])
