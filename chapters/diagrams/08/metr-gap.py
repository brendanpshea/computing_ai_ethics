"""What developers believed AI did to their speed, and what was measured (Becker et al. 2025, METR)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(10, 2.5))
ax.axvline(0, color=C.ink, lw=1.6)
ax.barh(1, 20, color=C.green, height=0.66)
ax.barh(0, -19, color=C.red, height=0.66)
ax.text(21, 1, "20% faster", va="center", fontsize=17, fontweight="bold", color=C.green)
ax.text(-20, 0, "19% slower", va="center", ha="right", fontsize=17, fontweight="bold", color=C.red)
ax.text(-1.2, 1, "What they believed", va="center", ha="right", fontsize=15, color=C.ink)
ax.text(1.2, 0, "What was measured", va="center", ha="left", fontsize=15, color=C.ink)
ax.set_xlim(-38, 38)
ax.set_ylim(-0.6, 1.6)
ax.axis("off")
save(fig, __file__)
