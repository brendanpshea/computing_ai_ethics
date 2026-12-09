#!/usr/bin/env python3
"""Render slide diagrams: chapters/diagrams/NN/*.dot and *.py -> *.svg beside them.

    python3 scripts/build-diagrams.py            # everything that is out of date
    python3 scripts/build-diagrams.py 07         # one lecture
    python3 scripts/build-diagrams.py --force

The rendered SVGs ARE committed (they are small text files that change only
when a diagram is edited), so a normal slide build needs neither Graphviz nor
matplotlib. Run this only after editing a diagram source.

Graphviz sources are DOT with two conveniences, both applied here:
  * house defaults (font, node/edge style) from chapters/diagrams/_defaults.dot
    are injected after the opening brace, so a diagram states only its content
  * @name colour tokens (@blue, @blue-tint, @ink ...) expand to the palette in
    chapters/diagrams/_style.py -- the same one the CSS theme and matplotlib use

matplotlib sources import _style and end with `save(fig, __file__)`.

Requires: dot (Graphviz), matplotlib, and -- for exact text metrics --
fonttools+brotli, used once to unpack the bundled IBM Plex Sans.
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIAG = os.path.join(ROOT, "chapters", "diagrams")
sys.path.insert(0, DIAG)
import _style  # noqa: E402


def fontconfig_env():
    """Point fontconfig at the bundled Plex so dot measures text correctly."""
    ttf = _style.ensure_ttf()
    env = dict(os.environ)
    if ttf:
        conf = os.path.join(ttf, "fonts.conf")
        with open(conf, "w") as f:
            f.write('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd">'
                    f"<fontconfig><dir>{ttf}</dir><include ignore_missing=\"yes\">/etc/fonts/fonts.conf</include>"
                    f"<cachedir>{ttf}/cache</cachedir></fontconfig>")
        env["FONTCONFIG_FILE"] = conf
    else:
        print("note: fonttools/brotli not installed; text is measured with a fallback font", file=sys.stderr)
    return env


def render_dot(src, out, env):
    text = open(src, encoding="utf-8").read()
    defaults = open(os.path.join(DIAG, "_defaults.dot"), encoding="utf-8").read()
    text = text.replace("{", "{\n" + defaults, 1)
    for name in sorted(_style.PALETTE, key=len, reverse=True):
        text = text.replace("@" + name, _style.PALETTE[name])
    left = re.findall(r"@[a-z][a-z-]*", text)
    if left:
        sys.exit(f"{src}: unknown colour token(s): {sorted(set(left))}")
    r = subprocess.run(["dot", "-Tsvg", "-o", out], input=text, text=True, env=env, capture_output=True)
    if r.returncode or r.stderr.strip():
        sys.stderr.write(r.stderr)
    if r.returncode:
        sys.exit(f"dot failed on {src}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    force = "--force" in sys.argv
    if not shutil.which("dot"):
        sys.exit("Graphviz `dot` not found on PATH")
    env = fontconfig_env()
    n = 0
    for d in sorted(os.listdir(DIAG)):
        dd = os.path.join(DIAG, d)
        if not os.path.isdir(dd) or d.startswith(("_", ".")) or (args and d not in args):
            continue
        for f in sorted(os.listdir(dd)):
            stem, ext = os.path.splitext(f)
            if ext not in (".dot", ".py") or stem.startswith("_"):
                continue
            src, out = os.path.join(dd, f), os.path.join(dd, stem + ".svg")
            deps = [src, os.path.join(DIAG, "_style.py"), os.path.join(DIAG, "_defaults.dot")]
            if not force and os.path.exists(out) and all(os.path.getmtime(out) >= os.path.getmtime(p) for p in deps):
                continue
            if ext == ".dot":
                render_dot(src, out, env)
            else:
                r = subprocess.run([sys.executable, src], env={**env, "PYTHONPATH": DIAG, "MPLBACKEND": "svg"})
                if r.returncode:
                    sys.exit(f"{src} failed")
            print("rendered", os.path.relpath(out, ROOT))
            n += 1
    print(f"{n} diagram(s) rendered")


if __name__ == "__main__":
    main()
