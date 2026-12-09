"""SCHEMATIC trend: self-reported empathy among US college students, 1979-2009 (Konrath et al.).

The source gives no data points, only the claim of a decline that is steeper after 2000.
The curve below is therefore a drawn shape, not data: no y-axis values are shown.
"""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(8.5, 3.6))
xs = [1979, 1990, 2000, 2009]
ys = [0.86, 0.78, 0.62, 0.40]            # arbitrary schematic heights, never labelled
ax.plot(xs, ys, color=C.red, lw=3.2, solid_capstyle="round")
ax.plot([2000, 2000], [0, 0.62], color=C.gray, lw=1.2, ls=(0, (3, 3)))
ax.text(1999.3, 0.12, "steeper decline\nafter 2000", ha="right", va="bottom", fontsize=13, color=C.gray)
ax.set_xlim(1976, 2012)
ax.set_ylim(0, 1.0)
ax.set_xticks([1979, 1990, 2000, 2009])
ax.set_yticks([])
ax.set_ylabel("Self-reported empathy  →  higher", fontsize=12.5)
ax.text(1976.6, 0.97, "SCHEMATIC: shape only, not plotted from data", fontsize=12.5,
        fontweight="bold", color=C.red, va="top")
ax.spines["left"].set_color(C.gray)
ax.annotate("", xy=(0, 1.0), xytext=(0, 0), xycoords="axes fraction", arrowprops=dict(arrowstyle="-"))
save(fig, __file__)
