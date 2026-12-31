"""How long a book stays protected, for an author who writes it at 35 and dies at 75 (terms as listed on the slide)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [("1998", 40, 70, "life + 70"), ("1976", 40, 50, "life + 50"), ("1790", 14, 0, "14, renewable once"), ("1710", 14, 0, "14, renewable once")]
fig, ax = plt.subplots(figsize=(12, 3.5))
for i, (year, a, b, note) in enumerate(reversed(ROWS)):
    y = len(ROWS) - 1 - i
    ax.text(-2, y, year, ha="right", va="center", fontsize=16, fontweight="bold", color=C.navy)
    ax.barh(y, a, color=C.blue, height=0.62)
    if b:
        ax.barh(y, b, left=a, color=C.gold, height=0.62)
        ax.text(a / 2, y, "author alive", ha="center", va="center", fontsize=13, color="white", fontweight="bold")
        ax.text(a + b / 2, y, f"{b} years after death", ha="center", va="center", fontsize=13, color="white", fontweight="bold")
    else:
        ax.barh(y, 14, left=14, color="white", edgecolor=C.blue, lw=1.6, height=0.6)
    end = a + (b or 14)
    ax.text(end + 1.5, y, f"{end} years" if b else "up to 28 years", va="center", fontsize=16, fontweight="bold", color=C.ink)
ax.set_xlim(-10, 128)
ax.set_ylim(-0.5, 3.5)
ax.axis("off")
save(fig, __file__)
