# Chapters: one source, two views

Each chapter is a single Quarto file, `NN_name.qmd`. It renders to

| File | View | For |
|---|---|---|
| `NN_name.html` | **Textbook page**: linear, reflowable, real headings | reading, phones, screen readers, printing |
| `NN_name-slides.html` | **Lecture deck**: reveal.js, 1280 × 720 | teaching |

The textbook view is the slides plus a few extras, not a separate book. What
is on a slide is in the chapter; the chapter adds short connecting prose and a
handful of reading-only elements.

**Status:** all twelve chapters are built this way. The Fall 2026 LaTeX decks and
hand-written readings they were converted from are in `archive/fall-2026/`.

## Build

```bash
./scripts/build-chapters.sh        # all chapters
./scripts/build-chapters.sh 07     # one
node scripts/check-slides.js 07    # does every slide fit? (must pass before publishing)
```

Needs [Quarto](https://quarto.org) 1.6 or later; nothing else. Fonts are
bundled (`theme/fonts/`), so a built deck displays correctly offline. No
chapter uses typeset math (exponents are written `10^14^`); if one ever needs
it, MathJax would load from a CDN and should be vendored first. Output is gitignored.

Open `NN_name-slides.html` in a browser. Useful keys: `S` speaker view (shows
the prose as notes), `O` overview, `F` fullscreen, `E` then print for a PDF
handout.

## Writing a chapter

```markdown
# Part title                      a navy divider slide; a part heading in the book

## Slide title                    one slide; one book subsection

Slide content: paragraphs, lists, tables, boxes, diagrams.
```

### Three markers decide what goes where

| Marker | Deck | Book |
|---|---|---|
| *(none)* | on the slide | in the chapter |
| `::: {.prose}` | speaker notes for that slide | body text |
| `::: {.book-only}` | omitted | shown |
| `::: {.slide-only}` | shown | omitted |

Use `.prose` sparingly: a sentence or three where the bullets alone would not
make sense to someone who missed the lecture. Use `.book-only` for a case
study or thinker profile that has no slide. `.slide-only` is rare (a "hands
up" instruction).

### Boxes

```markdown
::: {.box .objection}
### Searle's Argument Against Strong AI

1. A computer program manipulates symbols according to syntactic rules.
:::
```

The first `###` line is the box title. Kinds, with the colour meaning used in
every format this course ships:

| Kind | Colour | Use |
|---|---|---|
| `argument` `concept` `note` | blue | arguments in standard form, definitions, neutral asides |
| `pro` `example` | green | supporting arguments, worked examples |
| `objection` `alert` | red | objections, warnings, key tensions |
| `case` | gold | case studies |
| `discussion` | gold outline | the audience's turn; never for content |
| `quote` | gray | quotations |
| `profile` | purple | a person |

### Other components

- **Columns:** `:::: {.columns}` containing `::: {.column width="48%"}` blocks.
- **Steps** (a linear process): `::: {.steps}` around a numbered list whose
  items start with a bold name. Add `.across` for a horizontal row.
- **Tiles** (a numbered grid of picture cards): `::: {.tiles}` around images,
  one per paragraph; the caption is the card text.
- **Tape** (cells with a read/write head): see the Turing machine in `07_ai.qmd`.
- **Spectrum** (positions along a scale): `::: {.spectrum}` around a line of
  `[label]{.pole}` spans, with `[label]{.here}` for the highlighted position.
- **Cards** (a row of equal cells): `::: {.cards}` containing `::: {.card}`
  blocks; `.cards.two` / `.four` change the column count, and `.card.green`,
  `.red`, `.gold`, `.purple`, `.gray` the colour.
- **Illustration in the corner:** `![](path){.illus fig-alt="…"}` before the
  text that should wrap around it.
- **Photo with credit:** `![](../images/x.jpg){.photo fig-alt="…"}` then
  `[Credit line]{.credit}`.
- **Citations:** `[@key]` or `@key`, resolved against `../refs.bib`. Keep them
  out of slide titles. The reference list is appended automatically.

All of these are defined in `theme/components.scss`, which both views load.

### Revealing a slide step by step

Add `.build` to a slide heading and the deck reveals it one click at a time:

```markdown
## The Chinese Room Argument (Standard Form) {.build}
```

The first block shows at once. Each later block (paragraph, box, table,
diagram) arrives on its own click; a top-level list arrives item by item; side
by side columns arrive one at a time. A box always arrives whole, and a
discussion box at the bottom therefore comes last, after the material it asks
about. The book view ignores `.build`, and a printed or PDF deck shows every
slide fully built.

Use it where the order of ideas matters: an argument, then the reply; a claim,
then the question about it. Leave it off reference slides (tables of terms,
profiles, Key Concepts) that students should see whole. For finer control,
Quarto's own `::: {.incremental}` and `. . .` pauses still work.

### Click to reveal

Put an answer, a result or a surprise behind a bar the reader opens:

```markdown
::: {.answer}
### What did the researchers find?

White-associated names were preferred in 85% of tests.
:::
```

It opens with a click, with the keyboard, or by advancing the slide, and it
works on the chapter page too. It always prints open. Use it when students
should commit to a guess first; never hide something they need in order to
follow the slide.

### Leaving a section out of the deck

`## Title {.book-only}` keeps a whole section on the chapter page and drops it
from the slides.

### Density

reveal.js has a fixed canvas: an overfull slide runs off the bottom. In order
of preference: trim the text; put two boxes side by side in columns; add
`{.smaller}` to the slide heading; add `{.dense}`; split the slide.
The opposite also exists: add `{.roomy}` to a slide with little on it, to enlarge
its text, tables and cards so that it fills the screen.
A slide that overflows at `.dense` must be split. `check-slides.js` reports
every overflow and how many slides use each tier, so creeping density is visible.

## Terminology

Write "artificial intelligence" and "AI" throughout. U.S. federal sources began
relabelling AI as "super intelligence (SI)" in late 2026 (the FDA's device list
is now headed "Super Intelligence-Enabled Medical Devices"); the course does not
adopt that usage. Cite such pages under their established titles, and keep
"superintelligence" for its ordinary meaning, as in chapter 10.

## Figures

Pick the tool by what the figure *is*:

| The figure is… | Use | Where |
|---|---|---|
| a layout: boxes in a row, a comparison, a pipeline, a scale | HTML/CSS components above | in the `.qmd` |
| nodes and edges, where the connections carry the meaning | Graphviz | `diagrams/NN/name.dot` |
| quantities, dates, axes, exact geometry | matplotlib | `diagrams/NN/name.py` |
| a scene or object that sets a mood | generated illustration | `prompts.md` → `../images/gen/NN/` |

**Graphviz and matplotlib.** Write only the content; house style (font,
palette, line weights) comes from `diagrams/_defaults.dot` and
`diagrams/_style.py`. Colours are tokens (`@blue`, `@green-tint`; `C.blue` in
Python). Render with `python3 scripts/build-diagrams.py`, and **commit the
`.svg`** next to its source: SVGs are small text files, and committing them
means an ordinary build needs neither tool. Place with

```markdown
![](diagrams/07/agent-loop.svg){.diagram width="80%" fig-alt="A loop between two boxes…"}
```

The SVG is inlined into the page, so its text uses the page font and stays
selectable. `fig-alt` is required and should say what the diagram *shows*, not
that it is a diagram.

**Generated illustrations.** See `prompts.md` for the full prompts, the
workflow and the rules. In short: they are decorative, contain no text, never
depict a real person, come from 4 × 4 sheets cut by `scripts/slice-sheet.py`,
and are credited on each chapter's Image Credits slide. Mark an image whose
sheet has not been generated yet with `.pending`; `check-slides.js` counts them.

## Files

```
NN_name.qmd          chapter source
_quarto.yml          shared settings for both views
theme/               ethics.scss (deck), book.scss (book), components.scss (both),
                     title-slide.html, fonts/
filters/views.lua    the .prose / .book-only / .slide-only logic, box titles, SVG inlining
diagrams/NN/         diagram sources and their rendered SVGs
diagrams/_style.py   palette and matplotlib style;  _defaults.dot  Graphviz style
prompts.md           illustration prompts and the sheet-to-file tables
```
