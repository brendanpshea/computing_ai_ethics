"""The slide's concentration claim as two stacked bars: addresses versus coins.

Figures are exactly as the slide states them (about 2% of addresses hold about
95% of Bitcoin). No source is given for them in the lecture; the slide's own
caveat (addresses are not people) is repeated under the chart.
"""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(9, 2.6))
ax.barh([1], [2], color=C.red, height=0.5)
ax.barh([1], [98], left=[2], color=C.blue_tint, ec=C.blue, lw=1.2, height=0.5)
ax.barh([0], [95], color=C.red, height=0.5)
ax.barh([0], [5], left=[95], color=C.blue_tint, ec=C.blue, lw=1.2, height=0.5)
ax.text(2.8, 1, "98% of addresses", va="center", fontsize=13, color=C.blue, fontweight="bold")
ax.text(1, 1.42, "2% of addresses", ha="left", va="bottom", fontsize=13, color=C.red, fontweight="bold")
ax.text(47, 0, "95% of all Bitcoin", va="center", ha="center", fontsize=13, color="white", fontweight="bold")
ax.text(97.5, 0.42, "5%", ha="center", va="bottom", fontsize=13, color=C.blue, fontweight="bold")
ax.set_yticks([0, 1]); ax.set_yticklabels(["Bitcoin held", "Addresses"], fontsize=13)
ax.set_xlim(0, 100); ax.set_ylim(-0.5, 1.9)
ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
fig.text(0.02, -0.04, "Figures as stated in the lecture (no source given). Addresses are not people: an exchange address can pool millions of users' funds.",
         fontsize=10.5, color=C.gray, ha="left")
save(fig, __file__)
