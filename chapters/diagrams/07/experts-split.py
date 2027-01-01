"""Expert opinion on machine understanding (Mitchell & Krakauer 2023, n = 480; Bourget & Chalmers 2023)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
ROWS = [
    ("Could a text-only model ever understand language?", "480 language researchers, 2022",
     [(51, "Yes", C.green), (49, "No", C.red)]),
    ("Does the Chinese Room understand Chinese?", "Philosophers, 2020",
     [(18, "Yes", C.green), (67, "No", C.red), (15, "Other", C.gray)]),
]
fig, ax = plt.subplots(figsize=(12, 3.5))
for r, (title, who, parts) in enumerate(ROWS):
    y = 2.1 - r * 2.0
    ax.text(0, y + 0.55, title, fontsize=17, fontweight="bold", color=C.navy)
    ax.text(100, y + 0.55, who, fontsize=14, color=C.gray, ha="right")
    x = 0
    for v, name, col in parts:
        ax.barh(y, v, left=x, color=col, height=0.8, edgecolor="white", linewidth=2)
        ax.text(x + v / 2, y, f"{name} {v}%", ha="center", va="center", fontsize=17, fontweight="bold", color="white")
        x += v
ax.set_xlim(0, 100)
ax.set_ylim(-0.4, 3.1)
ax.axis("off")
save(fig, __file__)
