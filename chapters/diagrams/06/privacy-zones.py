"""Concentric privacy zones: self at the centre, then intimate, personal and social."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
RINGS = [  # (radius, fill, label, label y)
    (2.5, C.purple_tint, "Social", 2.15),
    (1.8, "#D9C7E6", "Personal", 1.45),
    (1.1, "#B895D2", "Intimate", 0.8),
    (0.5, C.white, "Self", 0.0),
]
fig, ax = plt.subplots(figsize=(4.4, 4.4))
for r, fill, label, y in RINGS:
    ax.add_patch(plt.Circle((0, 0), r, fc=fill, ec=C.purple, lw=1.6))
    ax.text(0, y, label, ha="center", va="center", fontsize=13, fontweight="bold",
            color=C.navy if label != "Intimate" else C.ink)
ax.set_xlim(-2.7, 2.7)
ax.set_ylim(-2.7, 2.7)
ax.set_aspect("equal")
ax.axis("off")
save(fig, __file__)
