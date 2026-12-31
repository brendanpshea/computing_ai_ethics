"""COMPAS mistakes by race, Broward County (Angwin et al. 2016; recomputed from ProPublica's data)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
PANELS = [("Not rearrested, but rated higher risk", 45, 23), ("Rearrested, but rated low risk", 28, 48)]
fig, ax = plt.subplots(figsize=(12, 2.7))
for p, (title, b, w) in enumerate(PANELS):
    x0 = 12 + p * 75
    ax.text(x0, 2.05, title, fontsize=15, fontweight="bold", color=C.navy)
    for y, name, v, col in ((1.2, "Black", b, C.purple), (0.2, "White", w, C.gray)):
        ax.barh(y, v, left=x0, color=col, height=0.72)
        ax.text(x0 - 1, y, name, ha="right", va="center", fontsize=14, color=C.ink)
        ax.text(x0 + v + 1, y, f"{v}%", va="center", fontsize=17, fontweight="bold", color=col)
ax.set_xlim(0, 146)
ax.set_ylim(-0.3, 2.6)
ax.axis("off")
save(fig, __file__)
