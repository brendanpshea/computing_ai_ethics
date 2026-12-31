"""Under-16s before and after the Australian ban, percent (eSafety compliance update, July 2026)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
fig, ax = plt.subplots(figsize=(8, 2.1))
for p, (title, b, a) in enumerate((("Using social media", 85.9, 81.5), ("With their own account", 52, 42))):
    x0 = 18 + p * 140
    ax.text(x0, 2.05, title, fontsize=15, fontweight="bold", color=C.navy)
    for y, name, v, col in ((1.2, "Before", b, C.gray), (0.2, "After", a, C.blue)):
        ax.barh(y, 100, left=x0, color=C.rule, height=0.7, alpha=0.5)
        ax.barh(y, v, left=x0, color=col, height=0.7)
        ax.text(x0 - 1.5, y, name, ha="right", va="center", fontsize=14, color=C.ink)
        ax.text(x0 + v - 2, y, f"{v:g}%", ha="right", va="center", fontsize=16, fontweight="bold", color="white")
ax.set_xlim(0, 260)
ax.set_ylim(-0.3, 2.7)
ax.axis("off")
save(fig, __file__)
