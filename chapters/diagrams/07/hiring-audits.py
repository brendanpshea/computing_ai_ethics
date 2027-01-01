"""Callback gap between white- and Black-sounding names, five of 14 models (Gao, Jiang & Yan 2026)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [("GPT-3.5 (2023)", 2.12), ("Llama 3.1 8B (2024)", -3.01), ("GPT-4o mini (2024)", -0.61),
        ("GLM 5.1 (2026)", -1.60), ("GPT-5.4 mini (2026)", -0.14)]
fig, ax = plt.subplots(figsize=(12, 3.7))
for i, (name, v) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    none = abs(v) < 0.3
    col = C.gray if none else (C.gold if v > 0 else C.purple)
    ax.barh(y, v, color=col, height=0.64)
    ax.text(-4.3, y, name, ha="right", va="center", fontsize=15, color=C.ink)
    ax.text(v + (0.1 if v > 0 else -0.1), y, "no clear gap" if none else f"{abs(v):.1f} points",
            ha="left" if v > 0 else "right", va="center", fontsize=15, fontweight="bold", color=col)
ax.axvline(0, color=C.ink, lw=1.5)
ax.text(-0.15, 4.72, "← favors Black-sounding names", ha="right", fontsize=15, fontweight="bold", color=C.purple)
ax.text(0.15, 4.72, "favors white-sounding names →", ha="left", fontsize=15, fontweight="bold", color=C.gold)
ax.set_xlim(-6.6, 3.7)
ax.set_ylim(-0.5, 5.1)
ax.axis("off")
save(fig, __file__)
