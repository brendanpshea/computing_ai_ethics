"""The expanding moral circle: four stages from the slide, with AI outside as an open question."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
from matplotlib.patches import Ellipse
fig, ax = plt.subplots(figsize=(11.5, 5))
R = [("Animals?", "late 20th century", 8.4, 4.7, C.green_tint, C.green), ("Women, enslaved and\ncolonized peoples", "19th–20th century", 6.5, 3.55, C.gold_tint, C.gold),
     ("All rational humans", "Enlightenment", 4.6, 2.4, C.blue_tint, C.blue), ("Adult male citizens", "ancient Athens", 2.75, 1.2, C.navy, C.navy)]
for i, (t, when, w, h, fill, edge) in enumerate(R):
    ax.add_patch(Ellipse((0, h), 2 * w, 2 * h, fc=fill, ec=edge, lw=2, ls="--" if t.endswith("?") else "-"))
    if i == 3:
        ax.text(0, h, f"{t}\n{when}", ha="center", va="center", fontsize=13.5, fontweight="bold", color="white")
    else:
        inner = R[i + 1][3] * 2
        ax.text(0, (inner + 2 * h) / 2, f"{t}\n{when}", ha="center", va="center", fontsize=13.5, fontweight="bold", color=edge, linespacing=1.05)
ax.text(11.2, 5.4, "AI?", ha="center", va="center", fontsize=30, fontweight="bold", color=C.purple)
ax.annotate("", xy=(8.4, 4.9), xytext=(10.3, 5.3), arrowprops=dict(arrowstyle="->", color=C.purple, lw=2.2, ls="--"))
ax.set_xlim(-8.6, 12.4)
ax.set_ylim(-0.1, 9.5)
ax.axis("off")
save(fig, __file__)
