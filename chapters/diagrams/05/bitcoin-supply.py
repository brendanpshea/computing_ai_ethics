"""Bitcoin's issuance schedule, computed from the protocol rules.

Rules: the block reward starts at 50 BTC and halves every 210,000 blocks; the
total therefore approaches 21 million. Halvings 1-4 are placed at their actual
dates (2012-11-28, 2016-07-09, 2020-05-11, 2024-04-20); later ones are projected
at one era per 210,000 blocks (about four years at one block per ten minutes).
"""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
BLOCKS_PER_ERA, START_REWARD = 210_000, 50
HALVINGS = [2012.91, 2016.52, 2020.36, 2024.30]      # years (decimal) of halvings 1-4
ERA_YEARS = 3.99                                     # projected length of later eras
while len(HALVINGS) < 8:
    HALVINGS.append(HALVINGS[-1] + ERA_YEARS)
STARTS = [2009.0] + HALVINGS                         # era k begins here

xs, ys = [], []
supply = 0.0
for k, start in enumerate(STARTS):
    end = STARTS[k + 1] if k + 1 < len(STARTS) else start + ERA_YEARS
    xs.append(start); ys.append(supply / 1e6)
    supply += BLOCKS_PER_ERA * START_REWARD / 2 ** k
    xs.append(end); ys.append(supply / 1e6)
cap = 21.0

fig, ax = plt.subplots(figsize=(10, 4.4))
ax.axhline(cap, color=C.red, lw=1.6, ls=(0, (5, 3)))
ax.text(2009.3, cap + 0.45, "21 million cap (the last coin is mined around 2140)", color=C.red, fontsize=12.5, va="bottom")
ax.plot(xs, ys, color=C.gold, lw=3, solid_capstyle="round")
for n, year in enumerate(HALVINGS[:6], start=1):
    total = ys[2 * n]                                   # supply at the moment of halving n
    ax.plot([year, year], [0, total], color=C.navy, lw=1, ls=(0, (2, 2)))
    ax.plot(year, total, "o", color=C.navy, ms=5)
    if n <= 4:
        ax.text(year - 0.35, 0.5, f"Halving {n}, {int(year)}", rotation=90, ha="right", va="bottom", fontsize=11, color=C.navy)
        ax.text(year - 0.35, total + 0.35, f"{total:.2f}M".replace(".00", ""), ha="right", va="bottom", fontsize=11, color=C.navy)
ax.set_xlim(2008, 2048)
ax.set_ylim(0, 23.5)
ax.set_yticks([0, 5, 10, 15, 20, 21])
ax.set_yticklabels(["0", "5", "10", "15", "20", "21"])
ax.set_ylabel("Bitcoin in existence (millions)")
ax.set_xticks([2010, 2020, 2030, 2040])
ax.tick_params(length=3)
ax.text(2047.8, 1.2, "Later halvings projected: 210,000 blocks, about 4 years each", ha="right", fontsize=11, color=C.gray)
save(fig, __file__)
