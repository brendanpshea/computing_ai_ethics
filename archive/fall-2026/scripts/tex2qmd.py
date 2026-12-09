#!/usr/bin/env python3
"""First-draft conversion of a Beamer lecture (latex/ai_ethics_NN_*.tex) to a
Quarto chapter source (chapters/NN_*.qmd), which renders as both the slide deck and the textbook page.

    python3 scripts/tex2qmd.py latex/ai_ethics_07_ai.tex            # -> stdout
    python3 scripts/tex2qmd.py latex/ai_ethics_07_ai.tex -o chapters/07_ai.qmd

This does the mechanical 90%: frames, lists, columns, the box environments,
tables, citations, inline markup. It deliberately does NOT try to convert:

  * TikZ pictures   -> left as a `TODO diagram` marker (rebuild per
                       chapters/README.md: HTML/CSS, Graphviz, matplotlib, or a
                       generated illustration)
  * image alt text  -> `fig-alt="TODO"`; a human or reviewer must write it
  * density         -> [shrink=N] and [allowframebreaks] become TODO comments;
                       reveal.js has a fixed canvas, so those slides must be
                       trimmed or split (scripts/check-slides.js finds them)

Every TODO it leaves is greppable: `grep -n TODO chapters/NN_*.qmd`.
The output is a draft to edit, not a build product: once a deck is converted
the .qmd is the source and this script is never run on it again.
"""
import argparse
import re
import sys

BOXES = {  # LaTeX environment -> (css class, default title)
    "argumentbox": ("argument", "Argument"),
    "quotebox": ("quote", "Quote"),
    "casestudybox": ("case", "Case Study"),
    "objectionbox": ("objection", "Objection"),
    "probox": ("pro", "Supporting Argument"),
    "conceptbox": ("concept", "Key Concept"),
    "discussionbox": ("discussion", "Discussion"),
    "figurebox": ("profile", "Figure"),
    "block": ("note", ""),
    "alertblock": ("alert", ""),
    "exampleblock": ("example", ""),
}
SYMBOLS = {
    r"\rightarrow": "→", r"\to": "→", r"\leftarrow": "←", r"\neq": "≠",
    r"\therefore": "∴", r"\times": "×", r"\approx": "≈", r"\sim": "~",
    r"\leq": "≤", r"\geq": "≥",
}
DROP_CMDS = (r"\\(?:tiny|scriptsize|footnotesize|small|normalsize|large|Large|"
             r"centering|raggedright|bfseries|itshape|hfill|quad|noindent|"
             r"sectiondivider|fa[A-Z][A-Za-z]*|icon[A-Z][A-Za-z]*)\b ?")


def match_brace(s, i):
    """s[i] == '{' -> index of the matching '}'."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{" and (j == 0 or s[j - 1] != "\\"):
            depth += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return j
    raise ValueError("unbalanced braces near: " + s[i:i + 60])


def sub_cmd(s, name, fn, nargs=1):
    r"""Replace every \name{a}{b}.. with fn(a, b, ..), handling nested braces."""
    pat = re.compile(r"\\" + name + r"(?:\[[^\]]*\])?\s*\{")
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            break
        args, i = [], m.end() - 1
        try:
            for _ in range(nargs):
                j = match_brace(s, i)
                args.append(s[i + 1:j])
                i = j + 1
                if _ < nargs - 1:
                    while s[i] in " \n":
                        i += 1
        except (ValueError, IndexError):
            pos = m.end()
            continue
        out.append(s[pos:m.start()] + fn(*args))
        pos = i
        s = "".join(out) + s[pos:]
        pos = len("".join(out))
        out = [s[:pos]]
    return s


def cite(keys, textual=False):
    ks = [k.strip() for k in keys.split(",")]
    return "; ".join("@" + k for k in ks) if textual else "[" + "; ".join("@" + k for k in ks) + "]"


def inline(s):
    """Inline LaTeX -> Pandoc markdown."""
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = sub_cmd(s, "parencite", lambda k: cite(k))
    s = sub_cmd(s, "textcite", lambda k: cite(k, True))
    s = sub_cmd(s, "citeyear", lambda k: "[-@" + k.strip() + "]")
    for _ in range(4):  # nested emphasis
        s = sub_cmd(s, "textbf", lambda a: "**" + a.strip() + "**" if a.strip() else "")
        s = sub_cmd(s, "(?:emph|textit)", lambda a: "*" + a.strip() + "*")
        s = sub_cmd(s, "texttt", lambda a: "`" + a + "`")
        s = sub_cmd(s, "alert", lambda a: "[" + a + "]{.alert-text}")
        s = sub_cmd(s, "textcolor", lambda c, a: "[" + a + "]{.c-" + c + "}", 2)
        s = sub_cmd(s, "href", lambda u, a: "[" + a + "](" + u + ")", 2)
        s = sub_cmd(s, "url", lambda u: "<" + u + ">")
    s = re.sub(r"\\(?:vspace|hspace)\*?\{[^}]*\}", "", s)
    s = re.sub(DROP_CMDS, "", s)
    for k, v in SYMBOLS.items():  # $\rightarrow$ and bare \rightarrow in math
        s = s.replace("$" + k + "$", v)
    s = s.replace("``", "“").replace("''", "”")
    s = re.sub(r"(?<=\w)---(?=\w)", "—", s).replace("---", "—")
    s = re.sub(r"(?<=\d)--(?=\d)", "–", s)
    s = s.replace("\\ldots", "…").replace("\\dots", "…")
    s = s.replace("\\textbullet", "•").replace("\\pounds", "£").replace("\\texteuro", "€")
    s = s.replace("\\textasciitilde", "~")
    s = re.sub(r"\\([%&#_])", r"\1", s)
    s = re.sub(r"\\ ", " ", s).replace("~", "\u00a0")
    s = re.sub(r"\\\\(\[[^\]]*\])?", "  \n", s)
    # {\small text} style groups: drop the braces once the size command is gone
    s = re.sub(r"(?<![\\\w}\]])\{([^{}$]*)\}(?!\{)", r"\1", s)
    return re.sub(r"[ \t]+", " ", s).strip(" ")


def tabular(lines, spec):
    """tabular body -> pipe table. Column widths follow p{Ncm} when given."""
    body = " ".join(l for l in lines)
    body = re.sub(r"\\(?:toprule|midrule|bottomrule|hline|addlinespace(?:\[[^\]]*\])?)", "", body)
    rows = [r.strip() for r in re.split(r"\\\\(?:\[[^\]]*\])?", body) if r.strip()]
    cells = [[inline(c).replace("|", "\\|").replace("\n", " ") for c in re.split(r"(?<!\\)&", r)] for r in rows]
    if not cells:
        return []
    n = max(len(r) for r in cells)
    widths = [float(w) for w in re.findall(r"p\{([\d.]+)cm\}", spec)]
    if len(widths) != n:
        widths = [max(len(r[i]) if i < len(r) else 3 for r in cells) for i in range(n)]
        widths = [min(max(w, 6), 40) for w in widths]
    total = sum(widths)
    dashes = ["-" * max(3, round(60 * w / total)) for w in widths]
    out = ["| " + " | ".join(cells[0] + [""] * (n - len(cells[0]))) + " |",
           "|" + "|".join(dashes) + "|"]
    for r in cells[1:]:
        out.append("| " + " | ".join(r + [""] * (n - len(r))) + " |")
    return out


def convert(tex, deck_no):
    # \mode<article>{...} blocks are connected prose. They become .prose blocks:
    # body text in the book view, speaker notes in the slide view.
    prose = []
    while True:
        m = re.search(r"\\mode<article>\s*\{", tex)
        if not m:
            break
        j = match_brace(tex, m.end() - 1)
        prose.append(inline(" ".join(tex[m.end():j].split())))
        tex = tex[:m.start()] + f"\n\\PROSE{{{len(prose) - 1}}}\n" + tex[j + 1:]

    def meta(name):
        m = re.search(r"\\" + name + r"(?:\[[^\]]*\])?\{", tex)
        return inline(tex[m.end():match_brace(tex, m.end() - 1)]) if m else ""

    title, subtitle = meta("title"), meta("subtitle")
    bg = re.search(r"\\lecturetitleslide\{([^}]*)\}", tex)
    out = ["---",
           f'title: "{title}"',
           f'subtitle: "{subtitle}"',
           f"lecture: {deck_no}",
           "title-slide-attributes:",
           f"  data-background-image: ../{bg.group(1) if bg else 'images/fractal_%02d.png' % deck_no}",
           "format:",
           "  html: default",
           "  revealjs:",
           f"    output-file: OUTPUT_STEM-slides.html",
           "---", ""]

    lines = tex[tex.index("\\begin{document}"):].split("\n")[1:]
    pending = []    # prose waiting for the next slide heading
    notes = []      # comments waiting for the next slide heading
    in_frame = False
    stack = []      # open list environments: 'itemize' | 'enumerate' | 'description'
    counters = []
    diagram = 0
    i = 0

    def emit(s=""):
        if s == "" and out and out[-1] == "":
            return
        out.append(s)

    def indent():
        return "    " * max(0, len(stack) - 1)

    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        i += 1
        if not line:
            emit()
            continue
        m = re.match(r"\\PROSE\{(\d+)\}", line)
        if m:
            if not any(l.startswith("## ") for l in out):   # chapter lead-in: before the first slide
                emit("::: {.prose}")
                emit(prose[int(m.group(1))])
                emit(":::")
                emit()
            else:
                pending.append(prose[int(m.group(1))])
            continue
        if line.startswith("%"):
            c = line.lstrip("% ").strip()
            if c and not re.fullmatch(r"[=\-~*%\s]*", c) and not re.match(r"(?i)^=*\s*slide \d+", c):
                c = re.sub(r"^=+\s*|\s*=+$", "", c)
                # a comment between frames would open an empty slide; hold it
                (emit if in_frame else notes.append)(f"<!-- {c.replace('--', '—')} -->")
            continue
        if re.match(r"\\(end\{document\}|lecturetitleslide|maketitle|label|setlength|renewcommand|setcounter)", line):
            continue
        m = re.match(r"\\(sub)?section\*?\{(.*)\}\s*$", line)
        if m:
            if not m.group(1):
                emit()
                emit("# " + inline(m.group(2)))
                emit()
            continue
        m = re.match(r"\\begin\{frame\}(\[[^\]]*\])?(?:\{(.*)\})?\s*$", line)
        if m:
            opts, ftitle = m.group(1) or "", inline(m.group(2) or "")
            emit()
            emit("## " + ftitle)
            emit()
            in_frame = True
            for c in notes:
                emit(c)
            notes.clear()
            for para in pending:
                emit("::: {.prose}")
                emit(para)
                emit(":::")
                emit()
            pending.clear()
            sh = re.search(r"shrink=(\d+)", opts)
            if sh and int(sh.group(1)) > 5:
                emit(f"<!-- TODO density: was [shrink={sh.group(1)}] in Beamer — trim or split if check-slides flags it -->")
            if "allowframebreaks" in opts:
                emit("<!-- TODO split: was [allowframebreaks] — break into numbered slides -->")
            continue
        if line.startswith("\\end{frame}"):
            in_frame = False
            stack.clear()
            counters.clear()
            emit()
            continue
        if line.startswith("\\printbibliography"):
            # Quarto appends the reference list itself (a final slide in the
            # deck, a final section in the book): drop the Beamer frame.
            while out and not out[-1].startswith("## "):
                out.pop()
            out.pop()
            continue
        m = re.match(r"\\begin\{tikzpicture\}", line)
        if m:
            start = i
            while "\\end{tikzpicture}" not in lines[i - 1]:
                i += 1
            diagram += 1
            emit(f"<!-- TODO diagram {diagram}: TikZ picture at source line ~{start + 1 + tex[:tex.index(chr(92) + 'begin{document}')].count(chr(10))}"
                 f" ({i - start + 1} lines). Rebuild per chapters/README.md. -->")
            emit(f'![](diagrams/{deck_no:02d}/fig{diagram:02d}.svg){{.diagram fig-alt="TODO"}}')
            continue
        m = re.match(r"\\begin\{tabular\}", line)
        if m:
            spec = line[m.end():]
            buf = []
            rest = spec[match_brace(spec, 0) + 1:] if spec.startswith("{") else ""
            spec = spec[:len(spec) - len(rest)]
            if rest.strip():
                buf.append(rest)
            while "\\end{tabular}" not in lines[i]:
                buf.append(lines[i].strip())
                i += 1
            i += 1
            emit()
            for t in tabular(buf, spec):
                emit(t)
            emit()
            continue
        m = re.match(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", line)
        if m:
            emit(f'![](../{m.group(1)}){{.photo fig-alt="TODO"}}')
            continue
        m = re.match(r"\\caption\*?\{", line)
        if m:
            cap = inline(line[m.end():match_brace(line, m.end() - 1)])
            emit()
            emit(f"[{cap}]{{.credit}}")
            continue
        m = re.match(r"\\discussion(?:question)?\{", line)
        if m:
            full = line
            while True:
                try:
                    j = match_brace(full, m.end() - 1)
                    break
                except ValueError:
                    full += " " + lines[i].strip()
                    i += 1
            emit()
            emit("::: {.box .discussion}")
            emit("### Discussion")
            emit()
            emit(inline(full[m.end():j]))
            emit(":::")
            continue
        m = re.match(r"\\begin\{(\w+)\}(.*)$", line)
        if m:
            env, rest = m.group(1), m.group(2)
            if env in ("itemize", "enumerate", "description"):
                stack.append(env)
                counters.append(0)
                if len(stack) == 1:
                    emit()
            elif env == "columns":
                emit()
                emit(":::: {.columns}")
            elif env == "column":
                w = re.search(r"\{([\d.]+)\\textwidth\}", rest)
                pct = round(float(w.group(1)) * 100) if w else 50
                emit(f'::: {{.column width="{pct}%"}}')
            elif env in BOXES or env in ("argument", "quoteslide"):
                emit()
                if env == "argument":
                    cls, t = "argument", "Argument in Standard Form"
                    stack.append("enumerate")
                    counters.append(0)
                elif env == "quoteslide":
                    a1 = match_brace(rest, 0)
                    a2 = match_brace(rest, a1 + 1)
                    cls, t = "quote", inline(rest[1:a1])
                    rest = "*“" + rest[a1 + 2:a2] + "”*"
                else:
                    cls, t = BOXES[env]
                    tm = re.match(r"\[(.*)\]\s*$", rest) or re.match(r"\{(.*)\}\s*$", rest)
                    if tm:
                        t, rest = inline(tm.group(1)), ""
                emit(f"::: {{.box .{cls}}}")
                if t:
                    emit("### " + t)
                    emit()
                if env == "quoteslide":
                    emit(inline(rest))
            elif env in ("center", "figure", "table", "flushleft"):
                pass
            else:
                emit(f"<!-- TODO unknown environment: {env} -->")
            continue
        m = re.match(r"\\end\{(\w+)\}", line)
        if m:
            env = m.group(1)
            if env in ("itemize", "enumerate", "description"):
                if stack:
                    stack.pop()
                    counters.pop()
                if not stack:
                    emit()
            elif env == "columns":
                emit("::::")
                emit()
            elif env in BOXES or env in ("column", "argument", "quoteslide"):
                if env == "argument" and stack:
                    stack.pop()
                    counters.pop()
                emit(":::")
                emit()
            continue
        m = re.match(r"\\item(?:\[(.*?)\](?=[\s:.,]|$))?[:\s]*(.*)$", line)
        if m and stack:
            label, text = m.group(1), m.group(2)
            # continuation lines belong to this item
            while i < len(lines) and lines[i].strip() and not re.match(r"\s*\\(item|begin|end)\b", lines[i]) \
                    and not lines[i].strip().startswith("%"):
                text += " " + lines[i].strip()
                i += 1
            kind = stack[-1]
            counters[-1] += 1
            if kind == "description":
                emit(f"{indent()}{inline(label or '')}")
                emit(f"{indent()}:   {inline(text)}")
                emit()
            elif label is not None:  # e.g. \item[$\therefore$] conclusion line
                emit(f"{indent()}- [{inline(label)}]{{.therefore}} {inline(text)}")
            elif kind == "enumerate":
                emit(f"{indent()}{counters[-1]}. {inline(text)}")
            else:
                emit(f"{indent()}- {inline(text)}")
            continue
        text = inline(line)
        if text:
            emit(("    " * len(stack)) + text)

    body = "\n".join(out)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tex")
    ap.add_argument("-o", "--output")
    a = ap.parse_args()
    m = re.search(r"ai_ethics_(\d+)_(\w+)\.tex$", a.tex)
    if not m:
        sys.exit("expected latex/ai_ethics_NN_name.tex")
    stem = f"{m.group(1)}_{m.group(2)}"
    qmd = convert(open(a.tex, encoding="utf-8").read(), int(m.group(1))).replace("OUTPUT_STEM", stem)
    if a.output:
        open(a.output, "w", encoding="utf-8").write(qmd)
        todos = qmd.count("TODO")
        print(f"{a.output}: {qmd.count(chr(10) + '## ')} slides, {todos} TODO markers", file=sys.stderr)
    else:
        sys.stdout.write(qmd)


if __name__ == "__main__":
    main()
