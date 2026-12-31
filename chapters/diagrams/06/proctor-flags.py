"""Average flags per exam by skin tone, Respondus Monitor (Yoder-Himes et al. 2022; n = 41, 187, 129)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [("Lighter skin", 1.19, C.gray), ("Medium skin", 1.91, C.gray), ("Darker skin", 6.07, C.red)]
fig, ax = plt.subplots(figsize=(8, 2.7))
for i, (name, v, col) in enumerate(ROWS):
    ax.barh(i, v, color=col, height=0.62)
    ax.text(v + 0.12, i, f"{v:.1f}", va="center", fontsize=17, fontweight="bold", color=col)
    ax.text(-0.12, i, name, va="center", ha="right", fontsize=15, color=C.ink)
ax.text(0, 2.62, "Average number of flags per exam", fontsize=14, color=C.gray)
ax.set_xlim(-1.9, 6.9)
ax.set_ylim(-0.5, 3)
ax.axis("off")
save(fig, __file__)
