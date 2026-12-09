"""AI summers and winters on a true time axis, with the deck's landmark dates."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
PERIODS = [  # (start, end, label, boom?)
    (1956, 1974, "Early optimism", True),
    (1974, 1980, "First winter", False),
    (1980, 1987, "Expert systems", True),
    (1987, 1993, "Second winter", False),
    (1993, 2026, "Machine learning era", True),
]
MARKS = [(1956, "Dartmouth"), (1997, "Deep Blue"), (2012, "AlexNet"), (2022, "ChatGPT")]

fig, ax = plt.subplots(figsize=(11, 3.3))
for a, b, label, boom in PERIODS:
    col, fill = (C.green, C.green_tint) if boom else (C.red, C.red_tint)
    y, h = (0.06, 0.8) if boom else (-0.86, 0.8)
    ax.add_patch(plt.Rectangle((a + 0.15, y), b - a - 0.3, h, fc=fill, ec=col, lw=1.4))
    mid, years = (a + b) / 2, f"{a}–{b}" if b < 2026 else f"{a}–"
    if b - a >= 15:      # wide enough to hold its own label
        ax.text(a + 1.2, y + h * 0.62, label, ha="left", va="center", fontsize=13, fontweight="bold", color=col)
        ax.text(a + 1.2, y + h * 0.25, years, ha="left", va="center", fontsize=11, color=C.gray)
    else:                # narrow: label sits outside the bar
        ty, va = (y + h + 0.07, "bottom") if boom else (y - 0.07, "top")
        ax.text(mid, ty, f"{label}\n{years}" if not boom else f"{label}\n{years}", ha="center", va=va,
                fontsize=11.5, fontweight="bold", color=col, linespacing=1.15)
for (year, label), level in zip(MARKS, (1.62, 1.62, 1.95, 1.62)):
    ax.plot([year, year], [0, level], color=C.navy, lw=1.1, ls=(0, (2, 2)))
    ax.text(year + 0.5, level, f"{label} {year}", ha="left", va="top", fontsize=11, color=C.navy)
ax.axhline(0, color=C.ink, lw=1.6)
ax.text(1954.6, 0.46, "boom", ha="right", va="center", fontsize=12, fontweight="bold", color=C.green)
ax.text(1954.6, -0.46, "winter", ha="right", va="center", fontsize=12, fontweight="bold", color=C.red)
ax.set_xlim(1948, 2035)
ax.set_ylim(-1.55, 2.0)
ax.axis("off")
save(fig, __file__)
