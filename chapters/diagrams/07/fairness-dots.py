"""100 people in each of two groups, one dot each: a flag means the same in both, but harmless people are not treated alike."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
# name, rearrested & flagged, rearrested & missed, harmless & flagged, harmless & left alone, caption
GROUPS = [("Group A", 30, 20, 20, 30, "20 of 50 harmless people flagged (40%)"),
          ("Group B", 12, 8, 8, 72, "8 of 80 harmless people flagged (10%)")]
fig, ax = plt.subplots(figsize=(12, 4.3))
for g, (name, tp, fn, fp, tn, cap) in enumerate(GROUPS):
    kinds = ["tp"] * tp + ["fp"] * fp + ["fn"] * fn + ["tn"] * tn
    x0 = g * 24
    for i, k in enumerate(kinds):
        x, y = x0 + i // 5, 4 - i % 5
        flagged = k in ("tp", "fp")
        harmless = k in ("fp", "tn")
        col = C.red if k == "fp" else (C.navy if not harmless else C.gray)
        ax.plot(x, y, "o", ms=11, mfc=col if flagged else "white", mec=col, mew=1.8)
    ax.text(x0 - 0.4, 5.2, name, fontsize=17, fontweight="bold", color=C.navy)
    ax.text(x0 - 0.4, -1.35, cap, fontsize=14.5, fontweight="bold", color=C.red)
LEG = [("Flagged, was rearrested", C.navy, True), ("Flagged, harmless", C.red, True),
       ("Not flagged, was rearrested", C.navy, False), ("Not flagged, harmless", C.gray, False)]
for i, (t, col, fill) in enumerate(LEG):
    x = [0, 11.6, 20.6, 33.4][i]
    ax.plot(x, -2.9, "o", ms=11, mfc=col if fill else "white", mec=col, mew=1.8)
    ax.text(x + 0.7, -2.9, t, va="center", fontsize=13, color=C.ink)
ax.set_xlim(-1, 45)
ax.set_ylim(-3.5, 6.2)
ax.axis("off")
save(fig, __file__)
