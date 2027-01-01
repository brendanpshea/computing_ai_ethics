"""AI support in two health systems: MASAI (Lancet 2026 and earlier reports), Penda Health (Korom et al. 2025)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [("Cancers found", 29, C.green, "29% more"),
        ("Scan-reading work", -44, C.blue, "44% less"),
        None,
        ("Errors in diagnosis", -16, C.blue, "16% fewer"),
        ("Errors in treatment", -13, C.blue, "13% fewer")]
fig, ax = plt.subplots(figsize=(12, 3.5))
for i, row in enumerate(ROWS):
    y = len(ROWS) - i
    if row is None:
        ax.plot([-132, 62], [y, y], color=C.gray, lw=1, alpha=0.5)
        continue
    name, v, col, lab = row
    ax.barh(y, v, color=col, height=0.66)
    ax.text(-58, y, name, ha="right", va="center", fontsize=18, color=C.ink)
    left = v < 0
    ax.text(1.5 if left else v + 1.5, y, lab, ha="left", va="center", fontsize=18, fontweight="bold", color=col)
ax.text(-132, 4.5, "Sweden", fontsize=19, fontweight="bold", color=C.navy, va="center")
ax.text(-132, 1.5, "Kenya", fontsize=19, fontweight="bold", color=C.navy, va="center")
ax.plot([0, 0], [0.5, 5.5], color=C.ink, lw=1.5)
ax.text(0, 5.75, "With AI, compared to without", ha="center", fontsize=16, color=C.gray)
ax.set_xlim(-133, 63)
ax.set_ylim(0.4, 6.1)
ax.axis("off")
save(fig, __file__)
