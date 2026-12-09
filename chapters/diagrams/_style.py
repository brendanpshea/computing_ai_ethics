"""Shared palette and matplotlib house style for slide diagrams.

One palette, three consumers: the CSS theme (chapters/theme/components.scss
repeats these values), Graphviz (@token substitution in build-diagrams.py),
and matplotlib (import below). Change a colour in all three places.
"""
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), "theme", "fonts")

BASE = {
    "navy": "#1E3A5F", "amber": "#D4880A", "blue": "#1A4A7A", "green": "#2E7D32",
    "red": "#B93226", "gold": "#9A6408", "gray": "#4F5967", "purple": "#6A3093",
    "ink": "#1B2430", "paper": "#FBFAF7", "rule": "#D9DDE3", "white": "#FFFFFF",
}


def tint(hex_, amount=0.14):
    """Mix a colour toward white: the pale fill that goes with a strong outline."""
    r, g, b = (int(hex_[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % tuple(round(255 - (255 - c) * amount) for c in (r, g, b))


PALETTE = dict(BASE)
for _k in ("navy", "amber", "blue", "green", "red", "gold", "gray", "purple"):
    PALETTE[_k + "-tint"] = tint(BASE[_k])
C = type("C", (), {k.replace("-", "_"): v for k, v in PALETTE.items()})


def ensure_ttf():
    """Unpack the bundled woff2 fonts to TTF (cached, gitignored). None if unavailable."""
    cache = os.path.join(FONTS, ".ttf")
    try:
        from fontTools.ttLib import TTFont
        os.makedirs(cache, exist_ok=True)
        for w in glob.glob(os.path.join(FONTS, "*.woff2")):
            t = os.path.join(cache, os.path.basename(w)[:-6] + ".ttf")
            if not os.path.exists(t):
                f = TTFont(w)
                f.flavor = None
                f.save(t)
        return cache
    except Exception:
        return None


def setup():
    """Apply the house rcParams. Call once at the top of a diagram script."""
    import matplotlib as mpl
    from matplotlib import font_manager
    ttf = ensure_ttf()
    family = "DejaVu Sans"
    if ttf:
        for t in glob.glob(os.path.join(ttf, "*.ttf")):
            font_manager.fontManager.addfont(t)
        family = "IBM Plex Sans"
    mpl.rcParams.update({
        "font.family": family, "font.size": 13,
        "svg.fonttype": "none",          # real <text>: inlined SVG picks up the page font
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": BASE["gray"], "axes.labelcolor": BASE["ink"],
        "xtick.color": BASE["gray"], "ytick.color": BASE["gray"],
        "text.color": BASE["ink"], "figure.facecolor": "none", "axes.facecolor": "none",
        "savefig.transparent": True, "svg.hashsalt": "ethics",
    })


def save(fig, script_path):
    """Write <script>.svg next to the script, deterministically."""
    out = os.path.splitext(script_path)[0] + ".svg"
    fig.savefig(out, format="svg", bbox_inches="tight", pad_inches=0.05, metadata={"Date": None})
