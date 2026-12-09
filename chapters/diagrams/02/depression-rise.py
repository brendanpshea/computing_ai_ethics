"""SCHEMATIC trend: teen depression, 2004-2020, with the smartphone marker at 2012 (Haidt's account).

The source gives no data points, only a flat-then-rising pattern after 2012. The curve is a drawn
shape, not data: no y-axis values are shown.
"""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(8.5, 3.6))
ax.plot([2004, 2008, 2012], [0.24, 0.27, 0.30], color=C.blue, lw=3.2, solid_capstyle="round")
ax.plot([2012, 2014, 2016, 2020], [0.30, 0.44, 0.58, 0.86], color=C.red, lw=3.2, solid_capstyle="round")
ax.plot([2012, 2012], [0, 0.30], color=C.gray, lw=1.2, ls=(0, (3, 3)))
ax.text(2012.4, 0.07, "smartphones become\nthe majority", ha="left", va="bottom", fontsize=13, color=C.gray)
ax.set_xlim(2002.5, 2021.5)
ax.set_ylim(0, 1.0)
ax.set_xticks([2004, 2012, 2020])
ax.set_yticks([])
ax.set_ylabel("Teen depression  →  higher", fontsize=12.5)
ax.text(2002.9, 0.97, "SCHEMATIC: shape only, not plotted from data", fontsize=12.5,
        fontweight="bold", color=C.red, va="top")
ax.spines["left"].set_color(C.gray)
save(fig, __file__)
