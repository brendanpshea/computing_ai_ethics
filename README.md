# Computing and AI Ethics

**Brendan Shea, PhD — Rochester Community and Technical College**

A complete, open-access textbook on the philosophical, social, and ethical dimensions of information technology and artificial intelligence. First taught at RCTC in Spring 2026.

**[Read the textbook online](https://brendanpshea.github.io/computing_ai_ethics/)**

No prior background in philosophy or computer science is required.

---

## The book

Every chapter comes as a web chapter, a slide deck, and an auto-graded quiz. The chapter and its slides are two views of one source file. The links below go to the **published site**, because that is where the built files live — see [Repository layout](#repository-layout).

| # | Chapter | Chapter | Slides | Quiz |
|---|---|---|---|---|
| 1 | The History of IT Ethics | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/01_history.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/01_history-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_01.html) |
| 2 | Virtue Ethics and Modern Technology | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/02_virtues.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/02_virtues-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_02.html) |
| 3 | Free Speech in the Digital Age | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/03_free_speech.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/03_free_speech-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_03.html) |
| 4 | Intellectual Property | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/04_intellectual_property.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/04_intellectual_property-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_04.html) |
| 5 | Cryptography, Security, and Digital Money | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/05_crypto.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/05_crypto-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_05.html) |
| 6 | Privacy in the Information Age | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/06_privacy.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/06_privacy-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_06.html) |
| 7 | Introduction to Artificial Intelligence | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/07_ai.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/07_ai-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_07.html) |
| 8 | Work, Automation, and Economic Justice | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/08_work.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/08_work-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_08.html) |
| 9 | Technology and Social Impact | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/09_impact.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/09_impact-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_09.html) |
| 10 | Existential Risk and AI Safety | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/10_doomsday.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/10_doomsday-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_10.html) |
| 11 | Robot Rights and Moral Status | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/11_robot_rights.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/11_robot_rights-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_11.html) |
| 12 | Games, Play, and the Meaning of Life | [Read](https://brendanpshea.github.io/computing_ai_ethics/chapters/12_games.html) | [Slides](https://brendanpshea.github.io/computing_ai_ethics/chapters/12_games-slides.html) | [Quiz](https://brendanpshea.github.io/computing_ai_ethics/html/quiz_12.html) |

**Chapters** follow the lectures closely: the slide content plus short connecting prose, key-thinker profiles and a few extra cases. **Slides** are reveal.js decks that run in any browser (`S` for speaker notes, `E` then print for a PDF). **Quizzes** are auto-graded in the browser — 20 questions per chapter, mixing multiple choice, select-all-that-apply, and matching; progress is saved locally.

The current syllabus is [Spring 2027](syllabi/ai_ethics_syllabus_sp27.md); every term's syllabus is in [`syllabi/`](syllabi/). A glossary is in [`docs/`](docs/).

The **Fall 2026 edition** (Beamer slides in LaTeX, longer HTML readings, Word downloads, and their build tooling) is kept in [`archive/fall-2026/`](archive/fall-2026/).

---

## Repository layout

```
chapters/   One .qmd per chapter (the source for both views), theme, diagrams,
            illustration prompts; see chapters/README.md for the authoring guide
html/       Quizzes and their CSS/JS; quiz banks in quiz-data/
images/     Figures and portraits (public domain or openly licensed);
            generated spot illustrations in images/gen/
syllabi/    One syllabus per term (Markdown source and built HTML)
docs/       Glossary; fact-check notes in docs/fact-check/
scripts/    Build and check tooling
refs.bib    One bibliography for every chapter
index.html  Landing page for the published site
archive/    Previous editions, kept for reference; not built or published
```

**`main` is source-only.** The rendered chapters and slide decks are deliberately *not* committed — they are build output that changes on every edit. A GitHub Actions workflow renders them and publishes the site on every push to `main`.

The practical consequence: **chapter and slide links only work on the published site**, not when browsing this repository on GitHub. Run a build if you want them locally.

---

## Building

Needs [Quarto](https://quarto.org) 1.6 or later; nothing else, because diagrams are committed as SVG and fonts are bundled.

```bash
./scripts/build-chapters.sh          # all 12 chapters, both views
./scripts/build-chapters.sh 04       # just chapter 4
```

On Windows, run `quarto render` inside `chapters\`.

**Checking the slides** before publishing (needs Node with Playwright):

```bash
node scripts/check-slides.js 04      # does every slide fit? are any images missing?
```

It finds overflow and missing images. It says nothing about prose or facts; **quotations still have to be verified by hand.**

Editing a diagram needs Python with matplotlib, and Graphviz: `python3 scripts/build-diagrams.py 04`. Everything about writing chapters is in [`chapters/README.md`](chapters/README.md).

**Publishing** is automatic: every push to `main` runs [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml), which renders the chapters, assembles the site with `scripts/assemble-site.sh`, and deploys it to GitHub Pages (Settings → Pages → Source = GitHub Actions). To redeploy without a change, use *Run workflow* on the Actions tab. To preview exactly what will be published:

```bash
./scripts/build-chapters.sh && ./scripts/assemble-site.sh _site
python3 -m http.server -d _site 8000
```

---

## Authorship and tools

The lectures were written by Brendan Shea and are the primary authored material. For this edition each chapter and its slide deck are built from one source file, converted from the original LaTeX slides and extended with assistance from large language models — primarily [Claude (Anthropic)](https://claude.ai). Diagrams are drawn in code; the spot illustrations are AI-generated from the prompts in [`chapters/prompts.md`](chapters/prompts.md) and credited at the end of each deck. All content is reviewed and edited by the author.

A note for anyone adapting these materials: LLM-assisted drafting is unusually good at producing *plausible* citations and quotations. A July 2026 accuracy pass found several quotations that had been attributed to real thinkers but could not be traced to anything they wrote, along with ideas credited to the wrong person. If you reuse this material, treat direct quotations as unverified until you have checked them against the source. The reasoning is spelled out in [`archive/fall-2026/docs/CHAPTER_GUIDELINES.md`](archive/fall-2026/docs/CHAPTER_GUIDELINES.md) §5.7.

---

## License

All materials are released under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): free to use, share, and adapt for non-commercial purposes with attribution to Brendan Shea, PhD.

Instructors adopting these materials are welcome to reach out: [brendanpshea@gmail.com](mailto:brendanpshea@gmail.com)
