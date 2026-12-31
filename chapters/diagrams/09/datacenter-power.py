"""Electricity used by data centers worldwide, TWh (IEA: 2024 and 2025 estimates, 2030 projection)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(6.6, 2.2))
for i, (y, v, t) in enumerate((("2030", 950, "about 950 (projected)"), ("2025", 485, "about 485"), ("2024", 415, "about 415"))):
    proj = y == "2030"
    ax.barh(i, v, color=C.gold_tint if proj else C.gold, edgecolor=C.gold, lw=1.8, ls="--" if proj else "-", height=0.62)
    ax.text(-15, i, y, ha="right", va="center", fontsize=16, fontweight="bold", color=C.navy)
    ax.text(v + 15, i, t, va="center", fontsize=15, fontweight="bold", color=C.gold)
ax.text(0, 2.6, "Data center electricity, terawatt-hours a year", fontsize=14, color=C.gray)
ax.set_xlim(-130, 1500)
ax.set_ylim(-0.5, 3)
ax.axis("off")
save(fig, __file__)
