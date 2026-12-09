"""US privacy legislation, 1970-1986, on a true year axis (every date is in the deck)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
EVENTS = [  # (year, label, level, alignment, x offset)
    (1970, "FCRA", 1.0, "center", 0),
    (1973, "FIPPs", 1.0, "right", -0.15),
    (1974, "Privacy Act", 1.0, "left", 0.15),
    (1974, "FERPA", 1.8, "left", 0.15),
    (1978, "FISA", 1.0, "center", 0),
    (1986, "ECPA", 1.0, "center", 0),
]
YEARS = [(1970, "center", 0), (1973, "right", -0.15), (1974, "left", 0.15), (1978, "center", 0), (1986, "center", 0)]
fig, ax = plt.subplots(figsize=(11, 2.7))
ax.axhline(0, color=C.blue, lw=2.2)
for year, label, level, ha, dx in EVENTS:
    ax.plot([year, year], [0, level - 0.12], color=C.gray, lw=1.1)
    ax.plot(year, 0, "o", color=C.navy, ms=8, zorder=3)
    ax.text(year + dx, level, label, ha=ha, va="bottom", fontsize=14, fontweight="bold", color=C.navy)
for year, ha, dx in YEARS:
    ax.text(year + dx, -0.2, str(year), ha=ha, va="top", fontsize=14, color=C.gray)
ax.set_xlim(1968.5, 1987.5)
ax.set_ylim(-0.7, 2.4)
ax.axis("off")
save(fig, __file__)
