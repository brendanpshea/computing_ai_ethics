# Fall 2026 edition (archived)

The course as taught in Fall 2026, before it moved to one Quarto source per
chapter (`chapters/` at the repository root). Kept for reference; nothing here
is built or published any more, and paths inside these files still assume
their old locations at the repository root.

```
latex/     Beamer lecture decks and the shared preamble
html/      Hand-written chapter readings, their template, cite.js and stylesheet
docx/      Word exports of the readings
docs/      BUILD.md, CHAPTER_GUIDELINES.md, LECTURE_STRUCTURE.md for this edition
scripts/   LaTeX, Word and fractal build tooling; tex2qmd.py (the one-time
           Beamer-to-Quarto converter)
images/    Fractal title backgrounds
vscode/    LaTeX Workshop settings (was .vscode/)
build.ps1, package.json, reference.docx, fall_2026_todos.md
```

To rebuild this edition exactly, check out the last commit before the move
(tag `fall-2026`, if it has been created) rather than building from here.
