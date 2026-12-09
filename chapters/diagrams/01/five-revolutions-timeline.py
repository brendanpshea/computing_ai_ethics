"""The five IT revolutions on a true date axis (3200 BCE to the 1990s).

Dates are the approximate dates in the lecture: ~3200 BCE, ~1440 CE, ~1840s, ~1920s, ~1990s.
The last four crowd into the final tenth of the axis, so their labels fan out below on leaders.
"""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
# (year on the axis, name, date label, colour)
REVS = [
    (-3200, "Writing", "c. 3200 BCE", C.gold),
    (1440, "Printing", "c. 1440 CE", C.blue),
    (1840, "Telegraph", "1840s", C.green),
    (1920, "Radio-TV", "1920s", C.red),
    (1990, "Web", "1990s", C.purple),
]
fig, ax = plt.subplots(figsize=(11, 3.4))
ax.annotate("", xy=(2150, 0), xytext=(-3500, 0), arrowprops=dict(arrowstyle="-|>", color=C.ink, lw=2))
# century-style ticks every 1000 years, with BCE/CE labels
for y in range(-3000, 2001, 1000):
    ax.plot([y, y], [-0.07, 0.07], color=C.gray, lw=1.2)
    lab = f"{-y} BCE" if y < 0 else ("1 CE" if y == 0 else f"{y}")
    ax.text(y, 0.14, lab, ha="center", va="bottom", fontsize=10.5, color=C.gray)
# label positions: first one directly below, the crowded four fanned out
LABEL_X = {-3200: -3200, 1440: -350, 1840: 500, 1920: 1250, 1990: 2000}
for year, name, date, col in REVS:
    ax.plot([year], [0], "o", ms=11, color=col, zorder=5, mec="white", mew=1.5)
    lx = LABEL_X[year]
    ax.plot([year, lx], [0, -0.55], color=col, lw=1.3, zorder=3)
    ax.text(lx, -0.62, name, ha="center", va="top", fontsize=14, fontweight="bold", color=col)
    ax.text(lx, -0.98, date, ha="center", va="top", fontsize=11.5, color=C.gray)
ax.text(2300, 0.55, "true scale: the last four revolutions fit into the final tenth of the line",
        ha="right", va="center", fontsize=10.5, style="italic", color=C.gray)
ax.set_xlim(-3700, 2500)
ax.set_ylim(-1.25, 0.8)
ax.axis("off")
save(fig, __file__)
