"""A model trained on move lists turns out to contain a board (Li et al. 2023). Position after f5 d6 c3 d3 c4."""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(12, 3.5))
def panel(x, w, face, edge):
    ax.add_patch(FancyBboxPatch((x, 0.35), w, 2.5, boxstyle="round,pad=0,rounding_size=0.12", fc=face, ec=edge, lw=2))
panel(0, 3, C.blue_tint, C.blue)
ax.text(1.5, 2.05, "f5  d6  c3\nd3  c4  …", ha="center", va="center", fontsize=23, fontweight="bold", color=C.navy, linespacing=1.4)
ax.text(1.5, 0.75, "All it ever sees", ha="center", fontsize=17, color=C.ink)
panel(4.2, 3, C.gold_tint, C.gold)
ax.text(5.7, 2.0, "Language\nmodel", ha="center", va="center", fontsize=21, fontweight="bold", color=C.navy)
ax.text(5.7, 0.75, "Guesses next move", ha="center", fontsize=17, color=C.ink)
x0, y0, q = 8.45, 0.3, 0.325
BLACK, WHITE = "c3 c4 d4 e4 e5 f5".split(), "d3 d5 d6".split()
ax.add_patch(Rectangle((x0, y0), 8 * q, 8 * q, fc=C.green_tint, ec=C.green, lw=2))
for k in range(1, 8):
    ax.plot([x0 + k * q] * 2, [y0, y0 + 8 * q], color=C.green, lw=0.8)
    ax.plot([x0, x0 + 8 * q], [y0 + k * q] * 2, color=C.green, lw=0.8)
for cells, col in ((BLACK, C.ink), (WHITE, "white")):
    for c in cells:
        ax.add_patch(Circle((x0 + ("abcdefgh".index(c[0]) + 0.5) * q, y0 + (8 - int(c[1]) + 0.5) * q), 0.13, fc=col, ec=C.ink, lw=1.2))
ax.text(11.25, 1.6, "Found\ninside\nthe model", fontsize=17, fontweight="bold", color=C.green, va="center")
for a, b in ((3.1, 4.1), (7.3, 8.35)):
    ax.add_patch(FancyArrowPatch((a, 1.6), (b, 1.6), arrowstyle="-|>", mutation_scale=22, lw=2.5, color=C.navy))
ax.set_xlim(-0.05, 13)
ax.set_ylim(0.2, 3)
ax.set_aspect("equal")
ax.axis("off")
save(fig, __file__)
