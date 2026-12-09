"""A small fully connected network: input, two hidden layers, output."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
LAYERS = [(4, C.blue, C.blue_tint, "Input"), (5, C.purple, C.purple_tint, None),
          (5, C.purple, C.purple_tint, None), (2, C.green, C.green_tint, "Output")]
pos = [[(x * 2.0, (n - 1) / 2 - i) for i in range(n)] for x, (n, *_rest) in enumerate(LAYERS)]

fig, ax = plt.subplots(figsize=(6.2, 4.4))
for a, b in zip(pos, pos[1:]):
    for (x1, y1) in a:
        for (x2, y2) in b:
            ax.plot([x1, x2], [y1, y2], color=C.gray, lw=0.7, alpha=0.45, zorder=1)
for pts, (_n, edge, fill, _label) in zip(pos, LAYERS):
    for x, y in pts:
        ax.add_patch(plt.Circle((x, y), 0.27, fc=fill, ec=edge, lw=1.8, zorder=2))
ax.text(0, -2.75, "Input", ha="center", fontsize=13, fontweight="bold", color=C.blue)
ax.text(3, -2.75, "Hidden layers", ha="center", fontsize=13, fontweight="bold", color=C.purple)
ax.text(6, -2.75, "Output", ha="center", fontsize=13, fontweight="bold", color=C.green)
ax.annotate("", xy=(6.2, 2.65), xytext=(-0.2, 2.65), arrowprops=dict(arrowstyle="->", color=C.gray, lw=1.3))
ax.text(3, 2.75, "data flows forward; errors flow back to adjust the weights", ha="center", va="bottom", fontsize=10.5, color=C.gray)
ax.set_xlim(-0.6, 6.6)
ax.set_ylim(-3.0, 3.1)
ax.set_aspect("equal")
ax.axis("off")
save(fig, __file__)
