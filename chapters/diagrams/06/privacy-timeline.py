"""US privacy law against the technology it was chasing, 1970-2026 (dates are in the deck)."""
import matplotlib.pyplot as plt
from _style import C, setup, save

setup()
LAW = [(1970, "Credit\nreporting", 1), (1974, "Privacy\nAct", 2.05), (1978, "FISA\ncourt", 1), (1986, "Email\n(ECPA)", 1),
       (1998, "Children\n(COPPA)", 1), (2001, "PATRIOT\nAct", 2.05), (2018, "GDPR\n(Europe)", 1), (2026, "Location\n(Chatrie)", 2.05)]
TECH = [(1991, "World Wide\nWeb", 1), (2004, "Facebook", 1), (2007, "iPhone", 2.05),
        (2013, "Snowden\nleaks", 1), (2020, "Clearview\nexposed", 2.05)]
fig, ax = plt.subplots(figsize=(12, 4.2))
ax.axhline(0, color=C.navy, lw=2.4)
for items, sign, col in ((LAW, 1, C.blue), (TECH, -1, C.gold)):
    for y, t, lv in items:
        ax.plot([y, y], [0, sign * (lv - 0.1)], color=col, lw=1.1)
        ax.plot(y, 0, "o", color=col, ms=8, zorder=3)
        ax.text(y, sign * lv, f"{t}\n{y}" if sign > 0 else f"{y}\n{t}", ha="center", va="bottom" if sign > 0 else "top",
                fontsize=12.5, fontweight="bold", color=col, linespacing=1.05)
ax.text(1964.6, 0.75, "Law", fontsize=15, fontweight="bold", color=C.blue, va="center")
ax.text(1964.6, -0.75, "Technology", fontsize=15, fontweight="bold", color=C.gold, va="center")
ax.set_xlim(1964, 2029)
ax.set_ylim(-3.1, 3.2)
ax.axis("off")
save(fig, __file__)
