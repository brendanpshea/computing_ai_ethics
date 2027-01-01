"""Rise in problems solved per hour with an AI helper (Brynjolfsson, Li & Raymond 2023)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [("New and low-skilled workers", 34, C.green, "34% more"),
        ("All workers, on average", 14, C.blue, "14% more"),
        ("Experienced, highly skilled", 0.5, C.gray, "little change")]
fig, ax = plt.subplots(figsize=(12, 2.7))
for i, (name, v, col, lab) in enumerate(ROWS):
    y = 2 - i
    ax.barh(y, v, color=col, height=0.62)
    ax.text(-0.8, y, name, ha="right", va="center", fontsize=17, color=C.ink)
    ax.text(v + 0.7, y, lab, ha="left", va="center", fontsize=17, fontweight="bold", color=col)
ax.axvline(0, color=C.ink, lw=1.5)
ax.text(0.7, 2.62, "Problems solved per hour, with AI", ha="left", fontsize=15, color=C.gray)
ax.set_xlim(-20, 42)
ax.set_ylim(-0.5, 2.95)
ax.axis("off")
save(fig, __file__)
