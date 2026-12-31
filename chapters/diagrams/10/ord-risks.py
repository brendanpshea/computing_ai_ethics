"""Ord (2020), chance of existential catastrophe this century, on a log scale (selected rows)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [("All natural risks", 10000, C.gray), ("Climate change", 1000, C.gray), ("Nuclear war", 1000, C.gray),
        ("Unforeseen (human)", 30, C.gold), ("Engineered pandemics", 30, C.gold), ("Unaligned AI", 10, C.red), ("All risks together", 6, C.navy)]
fig, ax = plt.subplots(figsize=(6.4, 4.3))
for i, (name, n, col) in enumerate(ROWS):
    ax.barh(i, 1 / n - 3e-5, left=3e-5, color=col, height=0.66)
    ax.text(1.25 / n, i, f"1 in {n:,}", va="center", fontsize=15, fontweight="bold", color=col)
    ax.text(2.6e-5, i, name, ha="right", va="center", fontsize=14.5, color=C.ink)
ax.set_xscale("log")
ax.set_xlim(2.8e-5, 1.4)
for t, lab in ((1e-4, ""), (1e-3, ""), (1e-2, ""), (1e-1, "")):
    ax.axvline(t, color=C.rule, lw=1, zorder=0)
ax.text(3e-5, -1.1, "Each grid line is ten times the one before", fontsize=13, color=C.gray)
ax.axis("off")
save(fig, __file__)
