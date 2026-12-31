"""Doomsday Clock settings 1947-2026, minutes to midnight (Bulletin of the Atomic Scientists timeline). Add each new January setting to SET."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
SET = [(1947, 7), (1949, 3), (1953, 2), (1960, 7), (1963, 12), (1968, 7), (1969, 10), (1972, 12), (1974, 9), (1980, 7),
       (1981, 4), (1984, 3), (1988, 6), (1990, 10), (1991, 17), (1995, 14), (1998, 9), (2002, 7), (2007, 5), (2010, 6),
       (2012, 5), (2015, 3), (2017, 2.5), (2018, 2), (2020, 100 / 60), (2023, 1.5), (2025, 89 / 60), (2026, 85 / 60)]
xs, ys = [y for y, _ in SET] + [2027], [m for _, m in SET] + [SET[-1][1]]
fig, ax = plt.subplots(figsize=(12, 4.1))
ax.axhline(0, color=C.ink, lw=2)
ax.fill_between(xs, ys, step="post", color=C.red_tint)
ax.step(xs, ys, where="post", color=C.red, lw=2.6)
ax.text(1946, -0.35, "Midnight", va="top", fontsize=13, fontweight="bold", color=C.ink)
ax.plot([1954.5, 1954.5], [2.3, 10.6], color=C.navy, lw=1.1)
for x, y, t, ha in ((1954.5, 10.8, "1953: 2 minutes\nHydrogen bombs", "center"), (1992.8, 17.5, "1991: 17 minutes\nCold War ends", "center"),
                    (2020, 7.6, "2026: 85 seconds\nClosest ever", "center")):
    ax.text(x, y, t, ha=ha, va="bottom", fontsize=14, fontweight="bold", color=C.navy)
ax.plot([2026.5, 2026.5], [1.8, 7.3], color=C.navy, lw=1.1)
ax.set_xlim(1945, 2028)
ax.set_ylim(-1.6, 21)
ax.set_yticks([0, 5, 10, 15])
ax.set_ylabel("Minutes to midnight", fontsize=14)
ax.set_xticks([1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020])
ax.tick_params(labelsize=13, length=0)
ax.spines["bottom"].set_visible(False)
ax.spines["left"].set_visible(False)
save(fig, __file__)
