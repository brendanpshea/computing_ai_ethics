"""US privacy legislation, 1970-1986, on a true year axis (every date is in the deck)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
EVENTS = [  # (year, label, vertical level)
    (1970, "FCRA", 1.0),
    (1973, "FIPPs", 1.0),
    (1974, "Privacy Act", 1.0),
    (1974, "FERPA", 1.0),
    (1978, "FISA", 1.0),
    (1986, "ECPA", 1.0),
]
fig, ax = plt.subplots(figsize=(11, 2.2))
ax.axhline(0, color=C.blue, lw=2.2)
for year, label, level in EVENTS:
    ax.plot([year, year], [0, level - 0.18], color=C.gray, lw=1.1)
    ax.plot(year, 0, "o", color=C.navy, ms=8, zorder=3)
    dx, ha = {"Privacy Act": (-0.15, "right"), "FERPA": (0.15, "left")}.get(label, (0, "center"))
    ax.text(year + dx, level, label, ha=ha, va="bottom", fontsize=14, fontweight="bold", color=C.navy)
    ax.text(year, -0.22, str(year), ha="center", va="top", fontsize=13, color=C.gray)
for y in range(1970, 1987, 2):
    ax.plot([y, y], [0, -0.07], color=C.blue, lw=1)
ax.set_xlim(1968.5, 1987.5)
ax.set_ylim(-0.8, 1.7)
ax.axis("off")
save(fig, __file__)
