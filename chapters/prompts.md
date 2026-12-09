# Illustration prompts

Full, copy-and-paste prompts for the generated spot illustrations used in the
slide decks. Each prompt produces one **sheet**: a 4 × 4 grid of sixteen
drawings in a single shared style, which `scripts/slice-sheet.py` cuts into
sixteen files under `images/gen/NN/`.

Why sheets: sixteen drawings from one generation share line weight, palette
and character design, which sixteen separate generations never quite do.

## Workflow

1. Paste a sheet's prompt (the whole fenced block) into the image generator.
   Ask for the largest square output available (2048 px or more is best: each
   cell is one sixteenth of the sheet).
2. Check the result against the cell table: sixteen drawings, in order, none
   touching, **no lettering anywhere**. Regenerate if a cell is wrong; it is
   quicker than repairing one.
3. Save the sheet outside the repository and cut it:

   ```bash
   python3 scripts/slice-sheet.py 07-A ~/Downloads/sheet-07-A.png --preview
   ```

   Look at the `-cuts.png` preview it writes: the red lines should fall in the
   empty bands between drawings.
4. Commit the sixteen files in `images/gen/07/`. They replace the dashed
   placeholders, and the slides pick them up with no other change. Sheets
   themselves are not committed.
5. Fill in the generator and date in the sheet's **Generated with** line below.
   The deck's Image Credits slide points here.

Until a sheet has been generated, `python3 scripts/slice-sheet.py 07-A --placeholders`
writes labelled stand-ins so the deck still builds and lays out correctly.

**Vector option.** Generators that can emit SVG give crisper, smaller files
for this flat style. Use the sheet's *SVG variant* line in place of the raster
format paragraph, save the result as `.svg`, and run the same command on it;
the slicer writes one `.svg` per cell.

## Rules for writing a new sheet

- **Illustrations carry no information.** Nothing a student needs may exist
  only in a picture, and no picture contains words: labels, captions and
  numbers go in the slide's HTML, where a screen reader can reach them.
- **Never a real, identifiable person.** Thinkers get their real
  public-domain portraits (see `images/`), not a generated likeness.
- Repeat the **House style** paragraph and the **Format** paragraph verbatim in
  every sheet's prompt, so a sheet generated next year still matches.
- Give every cell a file name, the slide it is for, and the alt text the slide
  uses, in the table. The slicer reads rows, columns and file names from it.
- Sixteen cells exactly. If a deck needs fewer, use the spare cells for
  alternates of the drawings most likely to come out wrong.

---

## Sheet 07-A

Lecture 7, *Introduction to Artificial Intelligence*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about artificial intelligence.

HOUSE STYLE (identical for all sixteen): flat editorial vector illustration,
in the manner of a modern textbook or a broadsheet newspaper explainer.
Simple geometric shapes with clean, even outlines of medium weight in deep
navy. Flat fills only: no gradients, no shading, no texture, no drop shadows,
no 3D rendering, no photorealism. A strict limited palette: deep navy
#1E3A5F, warm amber #D4880A, mid blue #1A4A7A, muted green #2E7D32, brick red
#B93226, and white, on a warm off-white background #FBFAF7. Amber is the
accent: use it for the single most important object in each drawing. People,
where they appear, are simple, friendly, faceless or near-faceless figures
with no specific ethnicity, age or gender, never resembling any real person.
Robots are simple rounded shapes, neither cute mascots nor menacing. Each
drawing is one clear idea that reads instantly at thumbnail size, centred in
its cell, with generous empty margin around it.

FORMAT: the whole image has one continuous flat off-white background,
#FBFAF7, with no frames, panels, borders, boxes, dividing lines or grid lines
drawn anywhere. The sixteen drawings sit in four evenly spaced rows of four,
all the same size, each occupying about two thirds of the width of its cell,
so that a wide band of empty background separates every drawing from its
neighbours and from the edges of the image. No drawing touches or overlaps
another. ABSOLUTELY NO TEXT: no words, letters, numbers, labels, captions,
signatures, watermarks, or writing-like marks anywhere, including on screens,
books, signs and paper inside the drawings. Where a drawing needs to suggest
writing, use plain horizontal bars or abstract square glyph-like blocks.

THE SIXTEEN DRAWINGS, left to right, top row first:

Row 1
1. A single chess knight piece in navy standing on a small section of
   chessboard, with a small amber circuit-like node pattern on the knight's
   base suggesting it is a machine.
2. An open envelope with a funnel above it: several small envelopes fall into
   the funnel, plain white ones pass through into the open envelope and two
   brick-red ones are deflected off to the side.
3. A round wall thermostat with a simple dial and an amber pointer, with a
   small clock face overlapping its lower right edge.
4. A smartphone showing a chat bubble made of horizontal bars, with one final
   bar drawn in amber and dashed, as if being suggested by the phone.
Row 2
5. Two speech bubbles facing each other: the left one plain navy outline with
   horizontal bars, the right one filled amber with a small four-pointed
   spark inside it.
6. A vertical stack of three video thumbnails (rectangles with a triangular
   play symbol), the top one highlighted in amber, with a curved arrow
   leading from it down to the next.

7. A football-style goal on small wheels rolling away to the right, with a
   ball on the ground left behind where the goal used to be and two motion
   lines behind the goal.
8. An ancient Greek-style mechanical figure: a simple human statue shape in
   amber with visible gears at the shoulder and knee joints, standing on a
   low stone plinth.
Row 3
9. A closed room seen in cutaway from the front: a figure sits inside at a
   desk with a large open book, a slip of paper covered in abstract square
   glyphs comes in through a slot on the left wall, and another slip goes out
   through a slot on the right wall.
10. A crowned figure reaching out one hand to touch an apple, the apple and
    the fingertips turning solid amber with two small sparkle marks.
11. A warehouse aisle seen from the front: two tall shelving racks with
    boxes, a low flat wheeled robot carrying a box between them, and an amber
    guide line painted on the floor that the robot follows.
12. Two identical standing human silhouettes side by side: the left one has a
    glowing amber circle in its head, the right one has an empty outlined
    circle in the same place.

Row 4
13. A long judges' bench seen from the front with four identical high-backed
    chairs behind it and a single amber gavel resting on the bench.
14. A kitchen dishwasher with its door open showing a rack of plates, with a
    pocket calculator leaning against its side, its buttons drawn as plain
    squares.
15. A simple rounded robot standing calmly with one open hand extended,
    offering a large amber power switch to a human hand reaching in from the
    right edge of the drawing.
16. A square tunnel made of video thumbnail rectangles receding into the
    distance in a spiral, with a small figure standing at its mouth looking
    in.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about artificial
intelligence. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `chess-engine` | Before We Begin | decorative (caption carries the text) |
| 1,2 | `spam-filter` | Before We Begin | decorative |
| 1,3 | `thermostat` | Before We Begin | decorative |
| 1,4 | `autocomplete` | Before We Begin | decorative |
| 2,1 | `chatbot` | Before We Begin | decorative |
| 2,2 | `video-feed` | Before We Begin | decorative |
| 2,3 | `moving-goalposts` | The Answer: All of Them, and Then None of Them | A goal on wheels rolling away from a ball left behind. |
| 2,4 | `automaton` | Prehistory: Dreams of Artificial Minds | A statue-like mechanical figure with gears at its joints. |
| 3,1 | `chinese-room` | Enter John Searle: The Chinese Room | A person in a closed room consults a large book; a slip of symbols enters through one slot and another leaves through a second slot. |
| 3,2 | `king-midas` | Russell's Critique: The Standard Model Problem | A crowned figure touches an apple, which turns to gold. |
| 3,3 | `warehouse-robot` | Floridi: Enveloping | A wheeled robot follows a painted line between warehouse shelves. |
| 3,4 | `zombie-twins` | David Chalmers and Consciousness | Two identical figures; one has a light glowing in its head, the other does not. |
| 4,1 | `four-benches` | You Be the Judge | A judges' bench with four chairs and a gavel. |
| 4,2 | `dishwasher` | Floridi: Agency Without Intelligence | A dishwasher with a pocket calculator leaning against it. |
| 4,3 | `off-switch` | Russell's Solution: Human Compatible AI | A robot calmly hands a person its own power switch. |
| 4,4 | `rabbit-hole` | Recommendation Systems | A figure at the mouth of a tunnel of video thumbnails spiralling away. |
