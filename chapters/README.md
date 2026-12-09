# Chapters: one source, two views

Each chapter is a single Quarto file, `NN_name.qmd`. It renders to

| File | View | For |
|---|---|---|
| `NN_name.html` | **Textbook page**: linear, reflowable, real headings | reading, phones, screen readers, printing |
| `NN_name-slides.html` | **Lecture deck**: reveal.js, 1280 × 720 | teaching |

The textbook view is the slides plus a few extras, not a separate book. What
is on a slide is in the chapter; the chapter adds short connecting prose and a
handful of reading-only elements.

**Status:** Chapter 7 is the pilot. The other eleven still build from `latex/`
and `html/` (see *Migrating a chapter* and *Archiving* below).

## Build

```bash
./scripts/build-chapters.sh        # all chapters
./scripts/build-chapters.sh 07     # one
node scripts/check-slides.js 07    # does every slide fit? (must pass before publishing)
```

Needs [Quarto](https://quarto.org) 1.6 or later; nothing else. Fonts are
bundled (`theme/fonts/`), so a built deck displays correctly offline. One
exception to fix before Chapter 5 is migrated: the deck's math plugin still
fetches MathJax from a CDN, so formulas would not typeset without a network
connection (Chapter 7 has none). Output is gitignored.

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
  `[label]{.pole}` spans, with `[label]{.mark}` for the highlighted position.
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

### Density

reveal.js has a fixed canvas: an overfull slide runs off the bottom. In order
of preference: trim the text; put two boxes side by side in columns; add
`{.smaller}` to the slide heading; add `{.dense}`; split the slide.
A slide that overflows at `.dense` must be split. `check-slides.js` reports
every overflow and how many slides use each tier, so creeping density is visible.

## Figures

Pick the tool by what the figure *is*:

| The figure is… | Use | Where |
|---|---|---|
| a layout: boxes in a row, a comparison, a pipeline, a scale | HTML/CSS components above | in the `.qmd` |
| nodes and edges, where the connections carry the meaning | Graphviz | `diagrams/NN/name.dot` |
| quantities, dates, axes, exact geometry | matplotlib | `diagrams/NN/name.py` |
| a scene or object that sets a mood | generated illustration | `prompts.md` → `../images/gen/NN/` |

`diagram-triage.md` has this decision already made for every TikZ picture in
the old decks.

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

## Migrating a chapter from Beamer

1. `python3 scripts/tex2qmd.py latex/ai_ethics_NN_name.tex -o chapters/NN_name.qmd`
   converts frames, lists, columns, boxes, tables, citations and the
   `\mode<article>` paragraphs (as `.prose`). It leaves `TODO` markers for what
   needs judgement.
2. Replace each `TODO diagram` using `diagram-triage.md`.
3. Write `fig-alt` for every image; add a `[credit]{.credit}` where the Beamer
   caption had one; add the Image Credits slide.
4. Build, run `check-slides.js NN`, and fix every overflow (see *Density*).
   Beamer's `[shrink]` and `[allowframebreaks]` have no equivalent.
5. Add the book extras: a few `.prose` blocks and `.book-only` elements, taken
   from the existing `html/chNN_*.html` reading.
6. Look at every slide once. The checker finds overflow; it does not find ugly.

After step 1 the `.qmd` is the source. The converter is never run on it again.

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
diagram-triage.md    what each old TikZ picture should become
```
