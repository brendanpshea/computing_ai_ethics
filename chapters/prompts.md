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
- **People are filled, not outlined.** White-filled outline figures read as a
  default (bald, broad-shouldered, pale) person; figures filled with navy or
  slate blue, in varied silhouettes, read as nobody in particular. The House
  style paragraph says so from sheet 08 on; sheet R-A redoes the earlier
  drawings where it mattered most.
- Sixteen cells exactly, or twenty-five for a 5 × 5 sheet; the slicer counts the
  table rows. If a deck needs fewer, use the spare cells for
  alternates of the drawings most likely to come out wrong.

---

## Sheet 01-A

Lecture 1, *The History of Information Technology and Ethics*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about the history of information technology: writing, printing, the
telegraph, mass media and the web.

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
1. A flat clay tablet lying at a slight angle, covered in neat rows of small
   wedge-shaped impressions drawn as short navy triangles, with a slim amber
   reed stylus resting across its top edge.
2. Two figures facing each other: on the left a tall bird-headed standing
   figure in amber (an ancient Egyptian-style god) holding out a rolled scroll;
   on the right a seated crowned king in navy with one hand raised, palm out,
   in refusal. Both are faceless, simple shapes.
3. A small round-bottomed glass bottle with a cork stopper, filled with amber
   liquid, with a tiny rolled scroll floating inside the liquid.
4. A tall stone slab with a rounded top covered in horizontal bars, standing
   next to three sacks of grain and a row of short vertical tally strokes; the
   slab is the amber object.
Row 2
5. A wooden screw printing press seen from the front: two upright posts and a
   crossbeam, a thick vertical screw with a long amber handle bar at the top, a
   flat platen below it, and a bed holding a block of small type.
6. A balance scale held level: on the left pan a small plain house, on the
   right pan a single closed book in amber.
7. A single printed page standing upright, covered in horizontal bars of
   text, with a flame rising from its top edge, the flame in amber.
8. A simple wooden gate set in a low fence, a faceless figure standing beside
   it with one palm raised to stop, and behind the gate a tall pile of books
   and loose pamphlets waiting; the gate latch is amber.
Row 3
9. A small hand press at the left throwing a cloud of loose flyers into the
   air toward the right: most flyers are navy outlines, three are brick red.
10. A telegraph key (a lever with a round knob on a small wooden base) with a
    wire leading up to a pole with a crossbar; short and long dashes along the
    wire in amber.
11. A small steamship on simple wave lines, a large coil of cable on its deck
    and a cable trailing from the stern down into the water; the cable is
    amber.
12. A flat rectangular screen mounted on a wall with one large round amber lens
    in its centre like an eye, and a small faceless figure sitting at a desk
    below, looking up at it.
Row 4
13. A single faceless figure seated alone in an armchair in a large empty
    room, facing a tall old-fashioned radio set on a table, with three amber
    curved sound arcs coming out of it.
14. Many small faceless figures scattered across the cell, each standing
    beside a tiny screen with one amber lamp glowing on top, all joined to one
    another by thin navy lines in an irregular mesh.
15. A plain road seen from the front crossing three large identical toll
    barriers with lowered amber arms, with a short queue of small faceless
    figures waiting behind them.
16. A round basket piled with about a dozen smartphones with plain blank
    screens, one of them amber on top, standing beside a small school desk.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about the history of
information technology. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `clay-tablet` | Revolution 1: A Brief History of Writing | A clay tablet marked with rows of wedge-shaped impressions, with a reed stylus resting across its top edge. |
| 1,2 | `theuth-thamus` | The Answer: Socrates, About Writing, c. 370 BCE | A bird-headed god holds out a scroll to a seated king, who raises a hand in refusal. |
| 1,3 | `elixir-bottle` | Quote: Plato's Phaedrus on Writing | A corked bottle of amber liquid with a tiny scroll floating inside it. |
| 1,4 | `stele-and-grain` | Social Consequences of Writing | A tall carved stone slab beside three sacks of grain and a tally of short strokes. |
| 2,1 | `printing-press` | Johannes Gutenberg and the Printing Press | A wooden screw press with a long handle on top, a flat platen, and a bed of type. |
| 2,2 | `book-and-house` | Revolution 2: A Brief History of Printing | A balance with a small house in one pan and a single book in the other, level. |
| 2,3 | `burning-page` | Quote: Martin Luther on Printing | A printed page standing upright with a flame rising from its top edge. |
| 2,4 | `gatekeeper` | The Erasmian Counterargument | A figure standing beside a gate with one palm raised, with a pile of books and pamphlets waiting behind the gate. |
| 3,1 | `pamphlet-flood` | Social Consequences of Printing: The Bad | A small hand press throwing a cloud of loose flyers into the air; most are plain, three are red. |
| 3,2 | `telegraph-key` | The Telegraph: “The Victorian Internet” | A telegraph key on a wooden base, with a wire running up to a pole, short and long dashes along the wire. |
| 3,3 | `cable-ship` | Revolution 3: The Technologies of the Long 19th Century | A steamship on waves with a coil of cable on deck and a cable trailing from its stern into the sea. |
| 3,4 | `telescreen` | George Orwell's Warning | A wall screen with a single large round lens like an eye, and a small figure at a desk beneath it. |
| 4,1 | `lonely-listener` | Hannah Arendt on Mass Society | A single figure seated alone in an armchair in a large empty room, facing a tall radio with sound arcs. |
| 4,2 | `open-web` | Revolution 5: Web 1.0—The Read-Only Web (1990s) | Many small figures, each beside a tiny screen, joined by thin lines into an irregular mesh. |
| 4,3 | `toll-gates` | Web 2.0—The Participatory Web (2000s) | A road crossing three large toll barriers, with small figures queuing behind them. |
| 4,4 | `phone-basket` | You Be the Judge: The Phone Ban | A basket piled with smartphones beside a school desk, with one phone on top. |

## Sheet 02-A

Lecture 2, *Virtue Ethics and Modern Technology*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about virtue ethics, habit and modern technology.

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
1. A hand lifting a smartphone from a table, with a small row of amber tally
   marks (plain vertical bars) floating above the phone.
2. A pair of hands shaping a lump of clay on a potter's wheel into a vase,
   the half-formed vase in amber and a finished vase in navy waiting on a
   shelf behind.
3. A young tree in a plain pot growing tall, its full green crown lit by a
   large amber sun above, a few small amber fruits on the branches.
4. A thick closed rulebook with a bookmark ribbon on the left, and on the
   right a large round compass with an amber needle, side by side on a small
   table.
Row 2
5. A slot machine (one-armed bandit) with three reels showing abstract
   square blocks, its lever pulled down, with an amber smartphone-shaped
   panel where the coin slot would be.
6. A human head in profile whose brain area is an empty outline, with a thin
   amber arrow pointing out of the head toward a filing cabinet drawer
   standing beside it.
7. A small round room seen in cutaway with a single figure at its centre;
   amber curved sound lines radiate from the figure, hit the curved walls
   and bounce back, while two figures outside the wall are shown with their
   backs turned.
8. Two figures at the bottom of a tall flight of steps: the left one climbs
   the steps with effort, the right one rides a smooth amber escalator
   beside the steps and arrives at the top with empty hands.
Row 3
9. Two figures sitting facing each other across a small table, a warm amber
   circle lying between them on the table, their bodies turned fully toward
   each other and two phones lying face down at the table edge.
10. A single figure wearing a plain theatrical mask held up on a stick in
   front of its face, in amber, with a ring of many small identical shadowy
   figures behind it, all pointing at one tiny figure at the centre.
11. A large megaphone with small amber flames coming out of its wide end,
   and a stream of tiny heart and thumb shapes flying toward it.
12. An ornate picture frame in amber showing a tidy cheerful scene, with the
   back of the same frame revealing a cluttered, messy room behind it, drawn
   as if the frame is held up in front of the mess.
Row 4
13. A tall funhouse mirror with a wavy outline reflecting a stretched,
   distorted version of a simple standing figure beside it, the distorted
   reflection in amber.
14. A long wooden fence with many small figures walking around the open end
   of it, one figure standing politely at the closed gate, and one amber
   gate sign shaped as a plain bar.
15. A large smartphone seen from the front with a column of nine small
   toggle switches on its screen, three switched off in amber and six
   switched on in navy.
16. A flock of identical navy sheep all walking in the same direction to the
   left, with one amber sheep walking calmly the other way to the right.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about virtue ethics,
habit and modern technology. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `phone-pickup` | Before We Begin: Take Out Your Phone | A hand picks up a smartphone, with a row of tally marks above it. |
| 1,2 | `habit-clay` | Habituation and Moral Development | Hands shaping clay on a potter's wheel into a vase. |
| 1,3 | `flourishing-tree` | Eudaimonia Defined | A potted tree in full leaf under a bright sun. |
| 1,4 | `rulebook-compass` | The Role of Phronesis (Practical Wisdom) | A closed rulebook beside a compass. |
| 2,1 | `slot-machine` | Premise 2a: The Attention Crisis | A slot machine whose coin slot is a smartphone. |
| 2,2 | `folder-memory` | Premise 2b: Outsourcing Memory and Cognition | A head with an empty brain pointing to a filing cabinet. |
| 2,3 | `echo-chamber` | Premise 2c: Epistemic Bubbles and Echo Chambers | A figure in a round room hearing only its own sound bounce back from the walls. |
| 2,4 | `two-climbers` | Premise 2d: AI and Intellectual Dependency | One figure climbs stairs while another rides an escalator beside them. |
| 3,1 | `face-to-face` | Premise 1: How Moral Virtues Are Cultivated | Two people face each other across a table, phones lying face down. |
| 3,2 | `mask-crowd` | Premise 2b: Online Disinhibition and Cruelty | A masked figure at the head of a crowd pointing at one small figure. |
| 3,3 | `outrage-megaphone` | Premise 2c: Outrage as Business Model | A megaphone breathing flames while small heart and thumb shapes fly toward it. |
| 3,4 | `curated-frame` | Premise 2d: Dishonesty and Performative Identity | A polished picture frame held in front of a messy room. |
| 4,1 | `funhouse-mirror` | Premise 2c: Distorted Self-Understanding | A figure beside a funhouse mirror that reflects a stretched version of them. |
| 4,2 | `border-fence` | Did It Work? Australia as a Natural Experiment | A fence with many figures walking around its open end; one waits at the gate. |
| 4,3 | `phone-switches` | You Be the Judge: Designing a Phone for a 14-Year-Old | A phone screen showing nine toggle switches, three switched off. |
| 4,4 | `herd-sheep` | Objection 2: The Nietzschean Worry | A flock of sheep walking one way and a single sheep going the other way. |

## Sheet 03-A

Lecture 3, *Freedom of Speech in the Digital Age*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about freedom of speech and censorship.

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
1. A flag on a pole, plain horizontal stripes and a plain rectangle in the
   corner with no markings, with a small amber flame licking its lower edge
   and a thin curl of smoke rising.
2. A hand holding out a folded note with a jagged brick-red zigzag drawn
   across it, and a small alarmed figure leaning away at the right edge of
   the drawing.
3. A large round medal on a ribbon hanging from a hook, the medal's face a
   plain amber disc with a star-shaped cut-out; beside it a small simple
   figure at a lectern with one hand raised as if making a claim.
4. Rows of theatre seats seen from behind, filled with small rounded heads,
   a stage curtain at the top; one figure in amber stands up in the middle
   with both arms raised, and a green exit door glows at the side.
Row 2
5. A small house with a sack of grain by its door, and a crowd of simple
   faceless figures gathered outside with raised arms; the one nearest the
   door, in amber, faces the crowd with an open mouth drawn as a small oval.
6. A market stall with a striped awning and three light bulbs standing on
   the counter like goods for sale; the middle bulb is amber and glowing,
   the other two plain navy outline.
7. An old closed book lying on a shelf, covered in a loose cobweb at one
   corner and a thin layer of dust drawn as small dots, with a single amber
   bookmark ribbon hanging out of it.
8. A wooden hand printing press with a large screw and a flat platen, a
   freshly printed sheet (with plain horizontal bars where text would be)
   being lifted off the bed, the sheet drawn in amber.
Row 3
9. A tall radio mast with three short bars, curved broadcast arcs spreading
   from its tip, and below it a row of five small radio sets of which only
   two are lit in amber.
10. Two identical microphones on stands side by side, with a balanced
    pair of scales hanging between them, the scale beam level and one pan
    drawn in amber.
11. A paved town square with a fountain at its centre, entirely enclosed by
    a low iron fence with a gate closed by an amber padlock; a few simple
    figures wait outside the fence.
12. A large megaphone aimed to the right, lifting one speech bubble in amber
    high above a crowd of many small plain navy speech bubbles, with three
    short motion lines under the amber bubble.
Row 4
13. A tiny navy outline speech bubble held by a small figure at the bottom,
    almost covered by a huge amber speech bubble that looms over it from
    above and to the side.
14. A conveyor belt carrying small square cards, with a seated figure at a
    desk at the end of the belt and three bins in front of it: one green,
    one amber and one brick red.
15. A lectern with a microphone and a large amber speech bubble floating
    above it, but no one standing behind the lectern; the bubble contains a
    row of plain horizontal bars.
16. A simple rounded robot with a padlock hanging open from its chest, the
    padlock drawn in amber, and a small key, also amber, hovering beside it
    with two sparkle marks.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about freedom of speech and
censorship. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `flag-burning` | Before We Begin | decorative (caption carries the text) |
| 1,2 | `threatening-note` | Before We Begin | decorative |
| 1,3 | `medal-claim` | Before We Begin | decorative |
| 1,4 | `crowded-theater` | Before We Begin | decorative |
| 2,1 | `corn-dealer-mob` | Mill's Own Limits: The Corn Dealer Example | A crowd of figures gathers outside a small house with a sack of grain by the door; one figure faces them with an open mouth. |
| 2,2 | `market-stall` | Premise 4: The Marketplace of Ideas | A market stall whose goods are three light bulbs; the middle one glows. |
| 2,3 | `dead-dogma-book` | Premise 3: The Problem of "Dead Dogma" | A closed book gathering dust and cobwebs on a shelf, with a bookmark hanging out. |
| 2,4 | `printing-press` | Millian Principles Meet Technology | A hand printing press lifting a freshly printed sheet. |
| 3,1 | `broadcast-mast` | The Broadcast Era: Scarcity and Regulation | A radio mast broadcasting to a row of five radio sets, only two of them lit. |
| 3,2 | `two-microphones` | The End of the Fairness Doctrine (1987) | Two identical microphones with a level pair of scales between them. |
| 3,3 | `private-square` | Free Speech in the Platform Age | A town square with a fountain, enclosed by a fence whose gate is padlocked, with people waiting outside. |
| 3,4 | `megaphone-feed` | The Algorithmic Amplification Problem | A megaphone lifting one speech bubble high above a crowd of many small ones. |
| 4,1 | `drowned-out` | Extending Mill: The Silencing Argument | A small speech bubble almost covered by a huge one looming over it. |
| 4,2 | `moderation-queue` | You Be the Judge: The Trust and Safety Queue | A conveyor belt of cards ending at a desk, with three bins in front of it. |
| 4,3 | `empty-lectern` | New Frontiers: AI-Generated Speech | A lectern with a microphone and a speech bubble floating above it, with no speaker behind it. |
| 4,4 | `open-padlock-robot` | Case Study: Chatbot "Jailbreaking" and Alignment | A robot with an open padlock on its chest and a small key hovering beside it. |

## Sheet 04-A

Lecture 4, *Intellectual Property in the Digital Age*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about intellectual property and copyright.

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
1. A small old paddle-wheel riverboat in navy with one tall funnel and a big
   rear paddle wheel on gentle wavy water, with a long amber ribbon unrolling
   from the funnel to the right and a small amber padlock hanging on the
   ribbon.
2. Two plain candles side by side: the left one tall and lit with an amber
   flame, the right one shorter and tilted toward it, its wick just touching
   the left flame and now burning with its own amber flame, the left flame
   unchanged in size.
3. A sandwich cut in half on a plate, one half in front and one half behind,
   with a single amber light bulb above the plate and a second identical
   amber light bulb beside it, both fully lit.
4. An open hand on the left passing a rolled-up blueprint scroll to an open
   hand on the right, while the right hand passes an amber key back to the
   left hand, the two scrolls and key crossing in the middle of the drawing.
Row 2
5. Three plain everyday objects in a row: a round pill tablet, a zipper with
   a pull tab, and a short escalator of three steps, with a small amber
   brand tag lying on the ground beside them, detached from all three.
6. A green meadow seen from the side with two small trees, and a wooden fence
   being built around it from the left and right edges; a small figure
   hammers the last post at the centre, leaving a narrowing gap in which the
   amber meadow-gate stands.
7. A single sheet of paper on the left feeding into a simple boxy copying
   machine, with a tall stack of identical sheets fanning out of the machine
   on the right, the top sheet of the stack in amber.
8. Six small laptops arranged in a ring, each joined to its neighbours and to
   two opposite laptops by thin lines, with one amber musical note travelling
   along a line between two of the laptops.
Row 3
9. A round optical disc with a large closed padlock fastened through its
   centre hole, the padlock in amber, with a small screwdriver lying across
   the bottom, unused.
10. A simple farm tractor seen from the side in navy and green with a large
    amber padlock clamped over the engine hood, and a wrench leaning against
    the front wheel.
11. A small humpbacked stone bridge with a heavy round hunched figure under
    the arch holding out a large empty sack in amber, while a small cart
    waits on the left side of the bridge.
12. A glass display case on a table containing a single large pill capsule in
    amber, with a padlock on the case, and a human hand reaching through the
    bars of a small gap at the side without being able to touch it.
Row 4
13. A tall hourglass made of many small brick-red boxes pouring from the wide
    upper chamber through a very narrow amber waist into a few boxes in the
    wide lower chamber.
14. A flatbed scanner with its lid raised and an open book lying on the glass,
    an amber light bar passing under the book, and on the right a neat stack
    of identical bound books, with a separate loose heap of crooked unbound
    books in a sack on the far left.
15. A simple rounded robot standing at an easel holding a paintbrush with an
    empty canvas on the easel, and a human hand hovering at the edge of the
    drawing holding a pencil, an amber outline of an empty picture frame
    floating between the two.
16. A round workbench seen from slightly above with four faceless figures
    seated around it, passing a single amber cog from one to the next, and
    a plain open padlock in green hanging on the edge of the bench.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about intellectual property
and copyright. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `steamboat` | The Answer: 2024, and Your Whole Life Plus Seventy Years | A small paddle-wheel riverboat with a long ribbon unrolling from its funnel and a padlock hanging on the ribbon. |
| 1,2 | `candle` | Jefferson's Taper | A lit candle lights a second candle; the first flame is no smaller. |
| 1,3 | `sandwich-and-idea` | What is Intellectual Property? | A sandwich cut in half beside two identical glowing light bulbs. |
| 1,4 | `patent-bargain` | Patents in Depth | One hand passes a blueprint scroll to another hand while receiving a key in return. |
| 2,1 | `genericide` | Trademarks and Trade Secrets | A pill tablet, a zipper and an escalator, with a brand tag lying detached beside them. |
| 2,2 | `enclosure` | The Social Contract of IP | A fence is built around an open meadow, leaving a narrowing gap. |
| 2,3 | `copy-machine` | How Digital Technology Changed Everything | One sheet of paper goes into a copying machine and a tall stack of identical sheets comes out. |
| 2,4 | `peer-to-peer` | Case Study: Napster and the P2P Revolution | Six laptops linked in a ring, with a musical note travelling along one of the links. |
| 3,1 | `digital-lock` | The DMCA and Digital Locks | An optical disc fastened with a large padlock, an unused screwdriver beside it. |
| 3,2 | `locked-tractor` | Case Study: Right to Repair Movement | A tractor with a padlock clamped over its hood and a wrench leaning against the wheel. |
| 3,3 | `patent-troll` | Case Study: Patent Trolls and Strategic Litigation | A hunched figure under a stone bridge holds out a sack while a small cart waits. |
| 3,4 | `pill-in-case` | Case Study: Pharmaceutical Patents and Access to Medicine | A pill capsule in a locked glass case, a hand reaching toward it through a gap. |
| 4,1 | `chokepoint` | Cory Doctorow: Chokepoint Capitalism | An hourglass whose narrow waist lets only a few boxes pass from the wide top to the bottom. |
| 4,2 | `book-scanner` | You Be the Judge: The Authors v. the Model | A scanner with an open book on the glass, a neat stack of books beside it and a sack of loose books apart. |
| 4,3 | `robot-easel` | AI-Generated Content: Who Owns It? | A robot at an easel with an empty canvas, a human hand with a pencil at the edge, an empty frame between them. |
| 4,4 | `shared-workbench` | The Open Source Movement | Four figures around a workbench pass a single cog from hand to hand. |

## Sheet 05-A

Lecture 5, *The Political Philosophy of Cryptocurrency*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about the political philosophy of cryptocurrency.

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
1. A large round stone disc with a round hole in its middle lying on the sea
   floor, amber, with a few small fish and wavy water lines around it and a
   tiny boat drawn on the surface far above.
2. Two faceless figures facing each other, each holding out one object and
   each turning the other's offer away: the left one holds a fish, the right
   one holds a loaf of bread, and a small amber arrow curls between them.
3. A bank building with columns and a closed door, with a line of five
   identical faceless figures waiting in front of it; the door is amber.
4. A ring of five faceless figures seen from above, each holding an identical
   open ledger book made of rows of horizontal bars, with an amber highlight
   on the same row in every book.
Row 2
5. A tall rack of boxy computer units with small round fan circles on their
   fronts, with a large amber lightning bolt hovering above the middle unit.
6. A folded newspaper drawn as a rectangle of horizontal bars and one small
   square block where a picture would be, with a single amber coin resting
   on top of it.
7. A faceless figure in a hooded cloak with an empty outlined circle where
   the head should be, a small amber padlock hanging at its chest.
8. A wheelbarrow piled high with plain rectangular banknotes (each a
   rectangle with a circle in the middle), the notes amber, standing beside
   a single small white loaf of bread.
Row 3
9. A bank card, a rectangle with a small square chip and a stripe, frozen
   inside a block of pale blue ice and fastened with an amber padlock.
10. A bank building drawn small on a far hill at the end of a long winding
    road, and in the foreground a faceless figure holding a smartphone with
    an amber signal symbol of curved bars above it.
11. A roller-coaster track with a steep climb and a steep drop and a single
    amber coin riding the cars at the top of the drop, with two motion lines.
12. A tall curved power-station cooling tower with soft round clouds of steam
    rising from the top, and a large amber coin rising out of the steam.
Row 4
13. A cut-open onion showing five clearly separated concentric layers in
    navy and blue, with a small amber coin at its core.
14. Three identical judges' podiums in a row seen from the front, the middle
    one raised higher than the other two, with a single amber gavel resting
    on the middle podium.
15. A large soap bubble with a thin navy outline containing an amber tulip,
    with small short lines around the bubble's top showing that it is about
    to burst.
16. A coin spiralling down the inside of a funnel, with a second brick-red
    coin tumbling after it near the rim, and the lowest turn of the spiral in
    amber.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about the political
philosophy of cryptocurrency. Use only flat filled paths and strokes: no
embedded raster images, no filters, no gradients, no `<text>` elements." Keep
the rest of the prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `sunken-stone` | Before We Begin: Is This Money? | A large round stone disc with a hole in its centre lying on the sea floor, with a small boat on the surface far above it. |
| 1,2 | `barter-mismatch` | Ancient Money: The Lydian Electrum Coin | A fish-holder and a bread-holder each turning down the other's offer. |
| 1,3 | `bank-run` | How Traditional Banking Works | A line of faceless figures waiting outside the closed door of a bank building. |
| 1,4 | `shared-ledgers` | How Blockchain Works (Simplified) | A ring of faceless figures, each holding an identical open ledger book with the same rows of bars. |
| 2,1 | `mining-rig` | Alternate for Proof of Work vs. Proof of Stake (not placed: the table fills the slide) | A rack of boxy computer units with a lightning bolt above it, glowing in the middle. |
| 2,2 | `genesis-newspaper` | Alternate for Bitcoin: The Original Cryptocurrency (not placed: the slide is full) | A folded newspaper made of horizontal bars, with a single amber coin resting on top of it. |
| 2,3 | `hooded-figure` | Case Study: Satoshi Nakamoto and the Cypherpunk Vision | A faceless figure in a hooded cloak with an empty outlined circle where the head should be. |
| 2,4 | `wheelbarrow-of-cash` | Argument 1: Sound Money and Inflation Protection | A wheelbarrow piled high with banknotes beside a single small loaf of bread. |
| 3,1 | `frozen-card` | Argument 2: Financial Freedom and Privacy | A bank card encased in a block of ice and fastened with a padlock. |
| 3,2 | `distant-bank` | Argument 3: Financial Inclusion (Banking the Unbanked) | A bank building on a far hill at the end of a long winding road, with a figure in the foreground holding a smartphone. |
| 3,3 | `roller-coaster` | Critique: The Deflation Problem | A roller-coaster track with a single amber coin riding the cars at the top of a steep drop. |
| 3,4 | `cooling-tower` | The Environmental Critique | A tall power-station cooling tower with an amber coin rising out of its steam. |
| 4,1 | `onion-layers` | Case Study: Silk Road and Ross Ulbricht | A cut-open onion with many layers and a small amber coin at its core. |
| 4,2 | `three-benches` | You Be the Judge: Ulbricht's Sentence | Three identical podiums in a row, the middle one raised higher and holding an amber gavel. |
| 4,3 | `tulip-bubble` | Argument 4: The "Greater Fool" Theory | An amber tulip floating inside a large soap bubble that is just about to burst. |
| 4,4 | `death-spiral` | Case Study: Terra/Luna and Do Kwon | A coin spiralling downward inside a funnel, with a second coin tumbling after it. |

## Sheet 06-A

Lecture 6, *Privacy in the Information Age*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about privacy and surveillance.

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
1. A smartphone showing a vertical list of five rounded toggle switches, three of them switched on and drawn in amber, the other two plain navy outline.
2. A small house whose walls are drawn as clear glass outlines, with a simple faceless figure sitting inside at a table in plain view and a single amber lamp on the table.
3. A tripod camera with a very long lens standing on a strip of pavement at the left, its lens pointing across the gap at a tall apartment window on the right, where a faceless figure is silhouetted; the window glows amber.
4. A pair of balance scales: on the left pan a tiny wrapped sweet in amber, on the right pan a large navy padlock, and the sweet side hangs lower, as if heavier.
Row 2
5. A jigsaw puzzle almost complete in the outline of a standing human silhouette, with three loose pieces nearby, one of them in amber, each piece plain with no markings.
6. A speech bubble made of horizontal bars, its lower edge frosted with small pale-blue icicles and one amber snowflake-like six-armed star above it.
7. A trail of footprints crossing the picture from left to right, the right half already rubbed away by a large amber pencil eraser lying on its side at the end of the trail.
8. A file folder in amber passed from one simple open hand to another along a row of three small shopfront shapes with awnings, each hand reaching out of a shop, with the first shop smaller than the last.
Row 3
9. A small faceless standing figure with thin amber strings running up from its head, shoulders and hands to a large open navy hand above, the figure's limbs lifted by the strings.
10. A classic candlestick-style desk telephone in navy, with an extra amber wire clipped to its cord running off to a small separate earphone lying at the edge of the drawing.
11. A smartphone lying flat and untouched, with no hand near it, and a small amber beetle-shaped bug sitting on the screen with a few thin lines running from the bug into the phone.
12. A simple street grid seen from above with one block highlighted by an amber circle, a small patrol car beside it, and a curved arrow looping from the car back to the circle and round again.
Row 4
13. A scatter of small blank round head-and-shoulder outlines floating from the left into a wide funnel-shaped net at the right, the net's mouth in amber, holding a growing heap of the same outlines.
14. A faceless figure seated at a desk at the foot of four tall closed doors in a row, the second door drawn in amber and the others navy.
15. A pair of old-fashioned beam scales with the beam exactly level, one pan filled green and the other filled mid blue, with an amber pivot at the centre.
16. An office desk with an open laptop whose screen is made of horizontal bars, a round webcam on top with an amber lens, and a large stopwatch beside it.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about privacy
and surveillance. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `phone-permissions` | Before We Begin: Open Your Settings | A smartphone showing a list of five toggle switches, three switched on and highlighted in amber. |
| 1,2 | `glass-house` | The “Nothing to Hide” Argument | A small house whose walls are clear glass outlines, with a faceless figure seated at a table inside in plain view and an amber lamp on the table. |
| 1,3 | `telephoto-window` | Skeptical Views: Is Privacy a Distinct Right? | A camera on a tripod with a long lens, standing on a pavement and aimed across the street at a lit apartment window where a figure is silhouetted. |
| 1,4 | `candy-vs-lock` | The Privacy Paradox | Balance scales with a tiny wrapped sweet on one pan and a large padlock on the other; the sweet side hangs lower. |
| 2,1 | `aggregation-puzzle` | The “Nothing to Hide” Argument (Standard Form) | A jigsaw puzzle almost complete in the outline of a standing human silhouette, with three loose pieces nearby, one of them amber. |
| 2,2 | `chilling-speech` | The Chilling Effects Argument (Standard Form) | A speech bubble made of horizontal bars with a frosted lower edge hung with small icicles, and an amber snowflake-like star above it. |
| 2,3 | `erasure-trail` | Case Study: The “Right to Be Forgotten” | A trail of footprints crossing the picture, the right half already rubbed away by a large amber pencil eraser lying at the end of the trail. |
| 2,4 | `data-broker-chain` | The Current Landscape (2020s) | A file folder in amber passed from hand to hand along a row of three small shopfronts, none of them labelled. |
| 3,1 | `puppet-strings` | The Attention Economy and Surveillance Capitalism | A small faceless figure whose head, shoulders and hands are lifted by thin amber strings running up to a large open navy hand above. |
| 3,2 | `old-telephone-tap` | Pre-Digital Privacy Concerns | A candlestick-style desk telephone with an extra amber wire clipped to its cord, leading to a separate earphone. |
| 3,3 | `spyware-phone` | Case Study: The Pegasus Spyware Scandal | A smartphone lying untouched with a small amber beetle-shaped bug on its screen and thin lines running from the bug into the phone. |
| 3,4 | `hotspot-loop` | Predictive Policing | A street grid seen from above with one block circled in amber, a small patrol car beside it and a curved arrow looping from the car back to the circle. |
| 4,1 | `face-scrape` | Case Study: Clearview AI | Small blank round head-and-shoulder outlines drifting from the left into a wide funnel-shaped net with an amber mouth, which holds a growing heap of the same outlines. |
| 4,2 | `four-doors` | You Be the Judge: The Attorney General's Options | A faceless figure seated at a desk facing four tall closed doors in a row, the second door amber and the others navy. |
| 4,3 | `balance-scales` | The Core Tension | Old-fashioned beam scales held exactly level, one pan filled green and the other mid blue, with an amber pivot at the centre. |
| 4,4 | `desk-webcam` | Workplace and Consumer Surveillance | An office desk with an open laptop, a round webcam with an amber lens on top of it, and a large stopwatch beside it. |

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

## Sheet 08-A

Lecture 8, *AI and the Future of Human Labor*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px). The driver the generator put in the lorry cab was painted out by hand.

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about work and automation.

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
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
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
1. A plain envelope with its flap open and a heavy amber key sliding out of
   it, resting on a small round table beside a closed front door.
2. A lottery-style ticket drawn as a rectangle with a perforated edge and a
   row of plain square blocks, with a single amber star in one corner and
   a small pile of amber coins beside it.
3. A looping arrow drawn as a closed circle, with a cooking pot at the top of
   the circle and a stack of dirty plates at the bottom, the arrow passing
   through both and returning to the start.
4. A sturdy wooden chair standing on a low plinth beside a small hourglass
   that has run out: the chair is amber, the hourglass is navy outline.
Row 2
5. A figure in a cap leaning forward at a conveyor belt where an amber bolt is
   being tightened with a large spanner, a small gear wheel visible behind the
   figure's back. The figure has a long ponytail under the cap.
6. A figure seated at a small desk behind a tall stack of identical sheets of
   paper, one hand holding an amber stamp raised above the top sheet. The
   figure is broad and round-shouldered with short curly hair.
7. A road toll booth seen from the front with its barrier arm raised and an
   amber post-mounted sensor on the roof; the booth window is empty.
8. A large lorry seen from the side with an amber cab, a clear empty
   driver's seat visible through the cab window, and an arrow on the road
   ahead of it.
Row 3
9. A forearm wearing a wide wristband with a round dial, the dial's amber
   hand pointing at the top, a thin line running from the wristband to a
   small box with a single blinking light.
10. A figure standing beside a conveyor belt holding one finger over a large
    green button, while a boxy machine on the belt has an amber lamp lit, and
    the figure's hands are otherwise empty. The figure is slight, with
    shoulder-length hair.
11. A figure riding a bicycle along a gentle hill, the front wheel replaced by
    a large amber gear wheel, with two small speed lines behind. The rider has
    long hair streaming back.
12. Two figures sharing one drawing table: one human, one a small rounded
    robot, both leaning over the same sheet where an amber line is being drawn
    together. The human has a bun of hair on top of the head.
Row 4
13. A tidy office desk seen from the front with an in-tray stacked high, a
    small meeting table beside it, and three identical doors on the wall
    behind, the middle door picked out in amber.
14. Three floating lounge chairs hovering just above the ground, each with a
    round figure sunk in the cushions holding a cup, with a small boxy tracked
    robot below, an amber light on its head. The three figures differ: one
    with long hair, one with a beard, one with a high bun.
15. A traditional paintbrush crossed with an old box camera, the camera's
    lens in amber, both resting on a small artist's easel.
16. A single framed landscape painting in amber, with a tall stack of
    identical faded copies of the same painting stacked behind it and
    sliding off to the right.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about work and automation. Use only flat filled paths and strokes: no embedded
raster images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.


| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `inheritance-key` | Before We Begin | A key sliding out of an opened envelope beside a front door. |
| 1,2 | `lottery-ticket` | Beyond Money: The Non-Monetary Value of Work | A ticket with a pile of coins beside it. |
| 1,3 | `labor-cycle` | Why This Distinction Matters | A circular arrow passing through a cooking pot and a stack of dirty plates. |
| 1,4 | `durable-chair` | Work Broadly Construed: Including Artistic Creation | A sturdy chair beside an hourglass whose sand has run out. |
| 2,1 | `assembly-line` | Historical Anxiety: Technology Replacing Work with Labor | A worker bent over a conveyor belt tightening a bolt, with a gear behind. |
| 2,2 | `stamp-pile` | The Problem of "Bullshit Jobs" | A figure at a desk behind a tall pile of identical forms, holding a stamp above the top one. |
| 2,3 | `toll-booth` | Scenario 1: Job Replacement | An empty toll booth with its barrier raised. |
| 2,4 | `driverless-truck` | Replacement: Ethical Analysis | A lorry with an empty driver's seat. |
| 3,1 | `wristband` | Deskilling: A Deeper Worry | A wide wristband with a dial, connected by a line to a small box. |
| 3,2 | `human-in-the-loop` | Scenario 2: Deskilling | A figure holding one finger over a button beside a machine that has already decided. |
| 3,3 | `bicycle-for-the-mind` | Scenario 3: Augmentation | A figure on a bicycle whose front wheel is a large gear. |
| 3,4 | `pair-drawing` | The Augmentation Dream | A human and a small robot drawing together at one table. |
| 4,1 | `claims-desk` | You Be the Judge: The Automation Memo | A desk with a full in-tray in front of three identical doors, one highlighted. |
| 4,2 | `hover-chairs` | Media Example: WALL-E | Three floating lounge chairs with sunk-in figures and a small robot below. |
| 4,3 | `brush-and-camera` | Arguments That AI Art Can Be "Real" Work | A paintbrush crossed with an old box camera on an easel. |
| 4,4 | `style-copies` | The Stakes for Human Artists | A framed painting with a tall stack of identical faded copies sliding away behind it. |

## Sheet 09-A

Lecture 9, *AI and Its Environmental and Social Impact*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about the environmental and social impact of artificial intelligence.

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
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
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
1. A simple faceless figure seen from behind, one arm raised, pointing up at a
   fluffy cloud outline; the cloud is filled amber and the figure is filled
   navy and everything else is navy outline on the off-white background. The
   figure has shoulder-length hair.
2. A plain windowless rectangular building with a flat roof, a short fence
   in front drawn as a simple lattice, a small amber door, a tall power
   pylon beside it, and two small rooftop cooling units with wavy vapour
   lines rising.
3. A row of five identical small speech bubbles made of horizontal bars,
   each letting a single drop fall into a wide shallow basin below; the
   water line in the basin is a bold amber band.
4. A squat cooling tower with soft puffs of vapour rising from its top, fed
   by a thin pipe from the left that ends in one large amber water drop.
Row 2
5. On the left, one large bonfire with a tall flame in amber; on the right,
   a long row of many small identical candles stretching away toward the
   right edge, each with a tiny navy flame.
6. A line of identical small cars on a road, getting smaller toward the
   right, as if a long queue; the first, nearest car is amber and the rest
   are navy outline.
7. A balance scale, level, with a small server rack standing in the left pan
   and a small amber flame beside a small green tree in the right pan.
8. A tall roadside billboard whose face shows only a large plain green leaf
   on an off-white panel, with a factory chimney behind it and a plume of
   smoke rising from the chimney, the smoke plume drawn in amber.
Row 3
9. A queue of five faceless figures standing in line in front of a counter
   with a small amber ticket window; the counter has only two open slots, and
   the last figure in the line is drawn in brick red. The five differ in
   height and build: one tall and thin, one short and round, one with long
   hair, one with a head covering, one leaning on a walking stick.
10. A table with a single large amber coin in the middle; on its left a boxy
    scanning machine with a round opening, on its right two simple figures in
    long coats standing side by side. One is tall with a ponytail, the other
    shorter and stocky with short hair.
11. A large round sieve held at an angle above a gap: most of the small
    circles and figures pass through the mesh and fall, while a handful of
    brick-red figures are caught on top of it; the sieve rim is amber.
12. A faceless figure standing in a field of crop rows, holding up a
    smartphone that shows a simple sun-and-raincloud picture, with the sun in
    amber. The figure wears a wide-brimmed hat.
Row 4
13. A small house on the left with a long cable running from its roof across
    a wide river to a single tall tower on the far bank; the cable is amber.
14. A conveyor belt carrying speech bubbles of many different shapes and
    sizes into a boxy machine on the right; one large round bubble in amber
    is going in neatly, while several small odd-shaped bubbles have fallen
    off the belt onto the ground.
15. A faceless figure standing where a path divides into four, each branch
    leading to a different small object in the distance (a house, a sprouting
    plant, a book, a cross-shaped medical sign), the figure holding a small
    amber compass. The figure has a long braid down its back.
16. A tall measuring pole with a sliding crossbar drawn in amber, which a
    hand is pushing upward; a row of identical small faceless figures of
    different heights stands beside the pole, and the figures now under the
    bar are filled navy while those above it are only outlined.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about the
environmental and social impact of artificial intelligence. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `cloud-pointing` | Before We Begin: Point at the Cloud | A figure from behind points up at a cloud. |
| 1,2 | `data-center-building` | Against the Myth of Immaterial Intelligence | A windowless building with a fence, a power pylon and rooftop cooling units. |
| 1,3 | `query-drops` | Why Collective Harms Are Hard to See | A row of speech bubbles each dropping a drop into a basin whose water line is highlighted. |
| 1,4 | `cooling-tower` | AI's Environmental Footprint | A cooling tower breathing out vapour, fed by a pipe ending in a water drop. |
| 2,1 | `bonfire-and-candles` | Training vs. Inference | One large bonfire beside a long row of small candles. |
| 2,2 | `rebound-cars` | The Rebound Problem | A long queue of identical small cars on a road. |
| 2,3 | `balance-scale` | Thought Question: When Is "AI for Climate" Ethically Justified? | A level balance scale with a server rack in one pan and a flame and a tree in the other. |
| 2,4 | `green-billboard` | A Climate Case for Skepticism | A billboard showing a green leaf, with a smoking chimney behind it. |
| 3,1 | `triage-queue` | Case Study: Scarcity and Triage | A line of figures waiting at a counter with only two open slots. |
| 3,2 | `hospital-choice` | You Be the Judge: The Hospital Board | One coin on a table between a scanning machine and two figures in long coats. |
| 3,3 | `sieve-screening` | Why Bureaucratic AI Often Targets the Vulnerable | A sieve letting most figures fall through while a few red ones are caught on top. |
| 3,4 | `farmer-phone` | The Optimistic Case: AI for Development | A figure in a crop field holds up a phone showing a sun and a raincloud. |
| 4,1 | `tethered-house` | The Structural Critique | A small house tied by a long cable across a river to a distant tower. |
| 4,2 | `language-gap` | What "AI for Development" Often Leaves Out | A conveyor belt feeding one large round speech bubble into a machine while small odd-shaped bubbles fall off. |
| 4,3 | `crossroads` | From Poverty Reduction to Capability Expansion | A figure with a compass where a path divides into four. |
| 4,4 | `moving-line` | Current Poverty and Inequality Statistics | A hand pushing a measuring pole's crossbar upward past a row of figures. |

## Sheet 10-A

Lecture 10, *AI and the End of the World*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px). The ring came out with four figures, not five; the slide's alt text says four.

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about existential risk, autonomous weapons and the debate over whether
artificial intelligence could end the world.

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
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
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
1. A small sheet of paper folded in half and standing slightly open on a
   desk like a tent, with a pencil lying beside it and a single amber dot on
   the folded edge.
2. A staircase of five steps rising to the right, each step holding a simple
   rounded robot slightly taller than the one before, the tallest in amber;
   a small curved arrow on each step points up to the next robot.
3. A tall thin vertical ladder at the left with an amber lantern at its top,
   and beside it a signpost with five arrows pointing in five different
   directions, each arrow in a different palette colour.
4. A small simple robot standing on a charging pad, one arm hugging a plug to
   its chest and the other arm stacking battery cells beside it, with an amber
   lightning bolt on the plug.
Row 2
5. A crowned figure reaching out one hand to touch an apple, the apple and the
   fingertips turning solid amber with two small sparkle marks. The figure has
   long hair under the crown.
6. A hand mirror held up by a human hand; in the mirror the reflection is a
   simple rounded robot silhouette in amber, while the hand itself is navy.
7. A parrot perched on a branch in navy and green, with a stack of three
   closed books beside it and a row of plain horizontal bars coming out of
   its beak like a ribbon of speech, the last bar amber.
8. A balance scale: on the left pan a single tiny amber dot, on the right pan
   a very large crowd of many small identical navy figures dwarfing it, the
   scale tipped neither way, hanging in perfect balance.
Row 3
9. An open human hand held flat above a small quadcopter drone, with a
   dashed amber circle drawn around the two of them, suggesting a loop that
   the hand is inside.
10. A small quadcopter drone seen from above and slightly to the side, flying
    over low hills, with a dashed amber arc sweeping out from beneath it as a
    search pattern, and no people or buildings in the drawing.
11. Five identical plain chairs arranged in a ring, each with a faceless
    seated figure in a different palette colour, every figure pointing one arm
    at the next figure's chair, the arrows going round the ring, and an amber
    empty chair at the centre. The five differ in build and hair: tall, short,
    broad, slight, one with long hair and one with a bun.
12. A ball-and-stick molecule model of navy and blue spheres on rods, above a
    large round dial; the dial's pointer, in amber, has been swung from a
    green zone on its left to a brick-red zone on its right.
Row 4
13. A conveyor belt carrying short strands of a double helix from the left
    into an archway-shaped scanner; the strands leaving on the right are navy,
    and one amber strand is held back by a brick-red bar at the exit.
14. A long road winding away toward a distant horizon, with many tiny
    identical navy figures walking along it, a small amber figure at the very
    front, and a pale rising sun at the horizon.
15. A single figure standing at a fork in a path; both branches are marked
    with a brick-red warning triangle, one branch leading to a small amber
    hospital-cross shape and the other to a small amber leaf, the figure
    unable to decide. The figure has short curly hair and uses a walking
    stick.
16. Four tall glass jars side by side holding different amounts of amber
    coins, one nearly empty, one half full, one nearly full and one full,
    with a single loose coin hovering above the half-full jar.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about existential
risk, autonomous weapons and the debate over whether artificial
intelligence could end the world. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `folded-note` | Before We Begin: Write Down Two Numbers | A sheet of paper folded in half and standing open like a tent, with a pencil beside it. |
| 1,2 | `intelligence-ladder` | The Superintelligence Argument | A staircase of five robots, each taller than the last, with arrows leading up the steps. |
| 1,3 | `goal-signposts` | Two Foundational Theses | A tall ladder topped with a lantern beside a signpost whose arrows point in five directions. |
| 1,4 | `guarded-plug` | Two Foundational Theses | A small robot hugging its power plug while stacking battery cells. |
| 2,1 | `king-midas` | Stuart Russell: The King Midas Problem | A crowned figure touches an apple, which turns to gold. |
| 2,2 | `mirror-robot` | Vallor: The AI Mirror | A hand holds up a mirror in which the reflection is a robot. |
| 2,3 | `parrot` | Stochastic Parrots and the Distraction Argument | A parrot on a branch beside a stack of books, with a ribbon of bars coming from its beak. |
| 2,4 | `tiny-odds-huge-stakes` | The Expected Value Argument and Pascal's Mugging | A balance scale with one tiny dot on one pan and a vast crowd of small figures on the other, in balance. |
| 3,1 | `hand-in-the-loop` | What Are Lethal Autonomous Weapons Systems (LAWS)? | An open hand held above a small drone, both inside a dashed circle. |
| 3,2 | `loitering-drone` | Case Study: The Kargu-2 in Libya (2020) | A small drone flying over hills, sweeping a dashed arc beneath it as a search pattern. |
| 3,3 | `responsibility-ring` | You Be the Judge: Who Is Responsible? | Four figures seated in a ring, each pointing at the next, around an empty chair. |
| 3,4 | `molecule-dial` | Case Study: The Nerve Agent Experiment (2022) | A molecule model above a dial whose pointer has swung from the green zone to the red. |
| 4,1 | `synthesis-screen` | Governance Responses to AI Biosecurity Risk | DNA strands on a conveyor pass through a scanner arch; one strand is held back by a red bar. |
| 4,2 | `long-road` | What Is Longtermism? | A road winding toward a distant sunrise, with many tiny walkers and one figure at the front. |
| 4,3 | `fork-both-warned` | Sunstein: The Precautionary Principle Is Incoherent | A figure at a fork in the path, with a warning triangle on each branch. |
| 4,4 | `four-jars` | Final Discussion: The $1 Billion Question | Four glass jars holding different amounts of coins, with one loose coin above the half-full jar. |

## Sheet 11-A

Lecture 11, *Robot Rights and the Moral Status of AI*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about robot rights and the moral status of artificial minds.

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
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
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
1. A figure seated alone at a desk late at night in front of a laptop, a small
   crescent moon in the window behind, with a speech bubble made of horizontal
   bars rising from the screen and one bar in amber. The figure has long hair
   tied back.
2. Four concentric rings drawn as a target, the innermost ring holding one
   small figure, each outer ring holding more small figures, the outermost
   ring dashed and holding a small amber round robot standing just outside the
   last solid ring. The small figures vary in height and build, some with long
   hair, one using a wheelchair.
3. A round robot vacuum cleaner stopped on a floor with a small amber flower
   laid beside it and a figure standing next to it with bowed head. The figure
   is elderly and stooped, with a bun of hair.
4. A bat hanging upside down on a branch with three curved amber sound arcs
   radiating from its mouth towards the right.
Row 2
5. Two side-by-side scenes sharing one red apple: on the left a figure looks
   at the apple and a thought bubble above them holds an amber swirl; on the
   right a simple robot looks at the same apple and its thought bubble is
   empty and outlined only. The figure has shoulder-length hair.
6. A simple figure walking out through an open doorway on the right, one hand
   on the door, leaving behind on a laboratory table a small amber humanoid
   figure that sits up and reaches an arm towards the door. The figure has a
   long ponytail.
7. A hand-held meter with a round dial and an amber needle, two thin wires
   running from it to small sensor clips, and a large open eye drawn above
   the dial.
8. A closed room seen in cutaway from the front: a figure sits inside at a
   desk with a large open book, a slip of paper covered in abstract square
   glyphs comes in through a slot on the left wall, and another slip goes out
   through a slot on the right wall; the slip going out is amber. The figure
   has short curly hair.
Row 3
9. A small round companion robot with a friendly simple face on a phone-like
   screen, one half of its face covered by a plain navy shutter sliding in
   from the right, and a small amber heart shape beside it with a crack
   running through it.
10. A parrot perched on a branch beside a large speech bubble made of
    horizontal bars, with one amber bar, the bars all the same length and
    perfectly regular as if repeated mechanically.
11. A long judges' bench seen from the front with three identical high-backed
    chairs behind it and a single amber gavel resting on the bench, with one
    empty chair drawn in outline at the far right.
12. A balance scale: on the left pan a large amber figure sitting heavily so
    that the pan is low, on the right pan a small pile of plain coins so that
    the pan is high.
Row 4
13. A figure on the left gently stroking a dog, and a figure on the right
    gently stroking a small rounded robot of the same size as the dog, the
    robot's body amber. The left figure is tall with long hair; the right
    figure is shorter and broad with short hair.
14. A small tracked bomb-disposal robot with a gripper arm, an amber ribbon
    medal hanging from its arm, and a small bouquet of flowers resting in
    front of its tracks.
15. A round navigation compass with an amber needle drifting between two
    shapes, surrounded by a few soft cloud shapes in white and mid blue that
    obscure the dial markings, with the compass still held steady in an open
    hand reaching up from the bottom.
16. A round wall thermostat with two simple dots drawn on it as eyes and a
    small amber heart drawn above, as if a person has playfully given it a
    face.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about robot rights and the
moral status of artificial minds. Use only flat filled paths and strokes: no
embedded raster images, no filters, no gradients, no `<text>` elements." Keep
the rest of the prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `late-night-chat` | Before We Begin: It Said It Was Afraid | A figure alone at a laptop at night, a speech bubble rising from the screen. |
| 1,2 | `widening-circle` | The Moral Circle | Concentric rings with more figures in each outer ring, and a robot standing just outside the last solid ring. |
| 1,3 | `roomba-mourning` | Gunkel's Relational Approach | A robot vacuum cleaner on the floor with a flower beside it and a figure with bowed head. |
| 1,4 | `echolocating-bat` | Nagel's Bat | A bat hanging upside down, sound arcs radiating from its mouth. |
| 2,1 | `seeing-red` | The Hard Problem of Consciousness | A person and a robot look at the same red apple; the person's thought bubble holds a glowing swirl, the robot's is empty. |
| 2,2 | `abandoned-creation` | Synthesis: What We Should Do | A figure leaves through a doorway while the small figure it made sits up on a table and reaches after it. |
| 2,3 | `empathy-meter` | Philip K. Dick: Do Androids Dream of Electric Sheep? | A hand-held meter with a dial, two sensor clips and a large open eye. |
| 2,4 | `chinese-room` | Searle's Chinese Room | A person in a closed room consults a large book; a slip of symbols enters through one slot and another leaves through a second slot. |
| 3,1 | `muted-companion` | AI Companions: The Relational View's Hardest Test | A small companion robot with half its face covered by a navy shutter, and a cracked heart beside it. |
| 3,2 | `parrot-speech` | The Case for Skepticism about Current AI (2) | A parrot beside a speech bubble of perfectly regular bars. |
| 3,3 | `three-benches` | You Be the Judge: The LaMDA Hearing | A judges' bench with a gavel and three high-backed chairs, one of them empty and drawn in outline. |
| 3,4 | `uneven-scales` | Two Types of Error: The Moral Asymmetry | A balance scale weighed down on one side by a large figure, with a small pile of coins on the other. |
| 4,1 | `animal-and-robot` | Darling's "New Breed" Approach | One person strokes a dog and another strokes a small robot of the same size. |
| 4,2 | `bomb-disposal-robot` | alternate: Darling's "New Breed" Approach | A tracked robot with a medal on its arm and flowers in front of it. |
| 4,3 | `compass-in-fog` | Synthesis: What We Can Say | A compass held in an open hand, its needle drifting, partly hidden by cloud shapes. |
| 4,4 | `thermostat-face` | alternate: Gunkel's Relational Approach (the thermostat objection) | A wall thermostat with two dots for eyes and a small heart above it. |

## Sheet 12-A

Lecture 12, *Games and the Meaning of Life*.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px).

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about games, play and the meaning of life.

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
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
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

THE SIXTEEN DRAWINGS, left to right, top row first. Every object is
generic: no drawing shows any existing game, character, logo, brand or
screen. Boards, pieces, controllers and arcade shapes are plain and invented.

Row 1
1. A single large round push-button in amber, standing alone on a short navy
   pedestal, with a few short radiating lines around it to suggest it is
   waiting to be pressed.
2. A pair of dice and a small stone board with two rows of shallow round
   hollows, the board in mid blue and one die in amber, resting on a flat
   ground line.
3. A wide thin circle drawn on the ground in amber, seen at a slight angle:
   inside it a simple figure holds a ball; outside it, a few navy paving lines
   and a small kerb mark show an ordinary street. The figure is a child with
   two short pigtails.
4. A small putting green seen from the side: a flag in a hole at the right,
   a ball on a tee at the far left, a golf club leaning in the middle; a
   short dashed straight amber line runs directly from the ball to the hole,
   and the club is drawn in navy.
Row 2
5. A generic game controller drawn in navy at the centre, with four small
   symbols arranged around it: a trophy cup, a pair of dice, a theatre mask
   made of two plain curves, and a spiral. The controller is amber.
6. A smartphone lying on a bedside table next to a small sleeping figure
   under a blanket; on the phone screen a tower of plain amber coin circles
   grows taller bar by bar.
7. A stern seated row of three figures behind a long raised desk, a stack of
   thin booklets on the desk, the top booklet amber and held up by one of the
   figures; all faces blank. The three differ: one tall with a bun, one broad
   with short hair, one slight with long hair.
8. A closed wooden treasure-style crate with a plain amber latch and a few
   small sparkle marks above its lid, with three plain circles (coins) on the
   ground in front of it.
Row 3
9. A generic fruit-machine-style slot machine seen from the front: a tall
   body in navy, a window with three reels showing abstract shapes (circle,
   square, triangle), and a side lever in amber.
10. Three identical lecterns in a row on a low stage: a plain gamepad lies on
    the left one, a pair of small figures stands behind the middle one, and an
    amber rolled scroll lies on the right one. The pair differ: one tall with
    long hair, one shorter and stocky.
11. A lawn seen from above with a single worn path in amber looping across it
    from one edge to the other, and a few navy footprints along the path, all
    stepping in the same places.
12. Two simple figures at a kitchen counter divided by a low partition: one
    hands a pot in amber across the partition to the other, who reaches out to
    take it; plain steam lines rise from the pot. One is tall and thin with a
    ponytail, the other short and round with cropped hair.
Row 4
13. A tangled ribbon in mid blue on the left and, on the right, the same
    ribbon folded into a compact helix shape, with its end loop in amber and
    a small curved arrow between the two.
14. A thin green grasshopper with a small curved stringed instrument leaning
    back on a rock in the sun, and beside it a line of three ants in navy
    carrying grain seeds, the largest seed amber.
15. A figure reclining in a hammock between two trees, a small rounded robot
    placing a plate of food on a table beside it, and a chessboard with a few
    pieces on the table; the chessboard is amber. The figure has long hair
    hanging over the side of the hammock.
16. A running track seen from the side with a simple runner about to jump a
    low hurdle; a large amber hand comes down from the top edge of the drawing
    and places one more hurdle on the track ahead. The runner has a ponytail.
```

**SVG variant.** Replace the first sentence with: "Output a single SVG file,
with `viewBox="0 0 1600 1600"`, containing a 4 × 4 grid of sixteen separate
small spot illustrations (each cell exactly 400 × 400 units), for use as
individual pictures on university lecture slides about games, play and the
meaning of life. Use only flat filled paths and strokes: no embedded raster
images, no filters, no gradients, no `<text>` elements." Keep the rest of the
prompt unchanged.

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `the-button` | Before We Begin: The Button | A single round button on a pedestal, waiting to be pressed. |
| 1,2 | `dice-and-board` | Play as a Human Universal | A pair of dice beside a stone board with rows of shallow hollows. |
| 1,3 | `magic-circle` | Features of Play | A circle drawn on the ground with a figure holding a ball inside it and an ordinary street outside. |
| 1,4 | `golf-shortcut` | The Golf Example | A ball on a tee, a club, and a hole with a flag; a short straight line runs from ball to hole. |
| 2,1 | `four-kinds-of-play` | Caillois: Four Types of Games | A game controller surrounded by a trophy, dice, a theatre mask and a spiral. |
| 2,2 | `idle-game` | Discussion: Is This a Game? | A phone on a bedside table showing a growing stack of coins while its owner sleeps. |
| 2,3 | `comic-hearing` | How a Panic Unfolds | Three figures behind a long desk, one holding up a thin booklet. |
| 2,4 | `loot-crate` | Predatory Design: Loot Boxes | A closed crate with sparkles above its lid and three coins on the ground in front. |
| 3,1 | `slot-machine` | You Be the Judge: Is a Loot Box a Slot Machine? | A slot machine with three reels and a side lever. |
| 3,2 | `three-lecterns` | You Be the Judge: The Three Benches | Three lecterns in a row, holding a gamepad, two small figures, and a scroll. |
| 3,3 | `worn-path` | Aristotle's Habituation and the Magic Circle | A lawn seen from above with one path worn into it by footsteps in the same places. |
| 3,4 | `coop-kitchen` | Cooperative Games as Virtue Laboratories | Two figures at a counter divided by a partition, one passing a steaming pot to the other. |
| 4,1 | `folding-ribbon` | Position 1: The Grasshopper Was Right | A tangled ribbon beside the same ribbon folded into a compact helix. |
| 4,2 | `grasshopper-and-ants` | The Grasshopper's Story | A grasshopper with a small stringed instrument resting in the sun beside a line of ants carrying seeds. |
| 4,3 | `utopia-hammock` | The Utopian Paradox | A figure in a hammock while a small robot sets out food beside a chessboard. |
| 4,4 | `extra-hurdle` | Life Is a Game: The Hollow Obstacle Problem | A runner about to jump a hurdle while a large hand places another hurdle on the track. |
## Sheet R-A

Redo sheet: sixteen drawings from chapters 1–7 whose people came out as
white-filled outline figures, redrawn with the filled, varied figures the
house style now asks for (chapters 8–12 use that wording from the start).
Each file name carries its chapter, so one cut replaces the old files in
place: `python3 scripts/slice-sheet.py R-A sheet.png --preview`. The slides
and their alt text do not change.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px). These sixteen replaced the earlier versions.

```text
Create one square image containing a 4 × 4 grid of sixteen separate small
spot illustrations, for use as individual pictures on university lecture
slides about the ethics of computing and artificial intelligence.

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
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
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
1. Two faceless figures facing each other, each holding out one object and
   each turning the other's offer away: the left one holds a fish, the right
   one holds a loaf of bread, and a small amber arrow curls between them.
2. A bank building drawn small on a far hill at the end of a long winding
   road, and in the foreground a faceless figure holding a smartphone with an
   amber signal symbol of curved bars above it.
3. Three identical judges' podiums in a row seen from the front, the middle
   one raised higher than the other two, with a single amber gavel resting on
   the middle podium, and no people in the drawing.
4. A round workbench seen from slightly above with four faceless figures
   seated around it, passing a single amber cog from one to the next, and a
   plain open padlock in green hanging on the edge of the bench.
Row 2
5. A single faceless figure seated alone in an armchair in a large empty room,
   facing a tall old-fashioned radio set on a table, with three amber curved
   sound arcs coming out of it.
6. Two figures sitting facing each other across a small table, a warm amber
   circle lying between them on the table, their bodies turned fully toward
   each other and two phones lying face down at the table edge.
7. A tall funhouse mirror with a wavy outline reflecting a stretched,
   distorted version of a simple standing figure beside it, the distorted
   reflection in amber.
8. A single figure wearing a plain theatrical mask held up on a stick in front
   of its face, in amber, with a ring of many small identical shadowy figures
   behind it, all pointing at one tiny figure at the centre.
Row 3
9. A small round room seen in cutaway with a single figure at its centre;
   amber curved sound lines radiate from the figure, hit the curved walls and
   bounce back, while two figures outside the wall are shown with their backs
   turned.
10. A small house with a sack of grain by its door, and a crowd of simple
    faceless figures gathered outside with raised arms; the one nearest the
    door, in amber, faces the crowd with an open mouth drawn as a small oval.
11. A tiny navy outline speech bubble held by a small figure at the bottom,
    almost covered by a huge amber speech bubble that looms over it from above
    and to the side.
12. A large round medal on a ribbon hanging from a hook, the medal's face a
    plain amber disc with a star-shaped cut-out; beside it a small simple
    figure at a lectern with one hand raised as if making a claim.
Row 4
13. A small house whose walls are drawn as clear glass outlines, with a simple
    faceless figure sitting inside at a table in plain view and a single amber
    lamp on the table.
14. A small faceless standing figure with thin amber strings running up from
    its head, shoulders and hands to a large open navy hand above, the
    figure's limbs lifted by the strings.
15. A faceless figure seated at a desk at the foot of four tall closed doors
    in a row, the second door drawn in amber and the others navy.
16. Two identical standing human silhouettes side by side: the left one has a
    glowing amber circle in its head, the right one has an empty outlined
    circle in the same place.
```

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `05/barter-mismatch` | Ch. 5: Ancient Money: The Lydian Electrum Coin | A fish-holder and a bread-holder each turning down the other's offer. |
| 1,2 | `05/distant-bank` | Ch. 5: Argument 3: Financial Inclusion (Banking the Unbanked) | A bank building on a far hill at the end of a long winding road, with a figure in the foreground holding a smartphone. |
| 1,3 | `05/three-benches` | Ch. 5: You Be the Judge: Ulbricht's Sentence | Three identical podiums in a row, the middle one raised higher and holding an amber gavel. |
| 1,4 | `04/shared-workbench` | Ch. 4: The Open Source Movement | Four figures around a workbench pass a single cog from hand to hand. |
| 2,1 | `01/lonely-listener` | Ch. 1: Hannah Arendt on Mass Society | A single figure seated alone in an armchair in a large empty room, facing a tall radio with sound arcs. |
| 2,2 | `02/face-to-face` | Ch. 2: Premise 1: How Moral Virtues Are Cultivated | Two people face each other across a table, phones lying face down. |
| 2,3 | `02/funhouse-mirror` | Ch. 2: Premise 2c: Distorted Self-Understanding | A figure beside a funhouse mirror that reflects a stretched version of them. |
| 2,4 | `02/mask-crowd` | Ch. 2: Premise 2b: Online Disinhibition and Cruelty | A masked figure at the head of a crowd pointing at one small figure. |
| 3,1 | `02/echo-chamber` | Ch. 2: Premise 2c: Epistemic Bubbles and Echo Chambers | A figure in a round room hearing only its own sound bounce back from the walls. |
| 3,2 | `03/corn-dealer-mob` | Ch. 3: Mill's Own Limits: The Corn Dealer Example | A crowd of figures gathers outside a small house with a sack of grain by the door; one figure faces them with an open mouth. |
| 3,3 | `03/drowned-out` | Ch. 3: Extending Mill: The Silencing Argument | A small speech bubble almost covered by a huge one looming over it. |
| 3,4 | `03/medal-claim` | Ch. 3: Before We Begin | decorative |
| 4,1 | `06/glass-house` | Ch. 6: The “Nothing to Hide” Argument | A small house whose walls are clear glass outlines, with a faceless figure seated at a table inside in plain view and an amber lamp on the table. |
| 4,2 | `06/puppet-strings` | Ch. 6: The Attention Economy and Surveillance Capitalism | A small faceless figure whose head, shoulders and hands are lifted by thin amber strings running up to a large open navy hand above. |
| 4,3 | `06/four-doors` | Ch. 6: You Be the Judge: The Attorney General's Options | A faceless figure seated at a desk facing four tall closed doors in a row, the second door amber and the others navy. |
| 4,4 | `07/zombie-twins` | Ch. 7: David Chalmers and Consciousness | Two identical figures; one has a light glowing in its head, the other does not. |

---

## Sheet S27-A

Spring 2027 sheet: **twenty-five** drawings, a 5 × 5 grid, for slides in
chapters 3 and 5–12 that had room for a picture and none. Most are on slides
written in December 2026. Ask for the largest output available (at least
2500 px: each cell is one twenty-fifth of the sheet). Each file name carries
its chapter: `python3 scripts/slice-sheet.py S27-A sheet.png --preview`.
**Generated with:** Google Gemini, December 2026 (raster sheet, 2000 px). In
`08/missing-rung` the three lowest rungs were then removed by hand.

All are on their slides except `10/loop-robots`, a spare kept for the
additions planned to Lecture 10. The alt text below describes the drawings as
they came out, which differs in places from what the prompt asked for.

```text
Create one square image containing a 5 × 5 grid of twenty-five separate small
spot illustrations, for use as individual pictures on university lecture
slides about the ethics of computing and artificial intelligence.

HOUSE STYLE (identical for all twenty-five): flat editorial vector illustration,
in the manner of a modern textbook or a broadsheet newspaper explainer.
Simple geometric shapes with clean, even outlines of medium weight in deep
navy. Flat fills only: no gradients, no shading, no texture, no drop shadows,
no 3D rendering, no photorealism. A strict limited palette: deep navy
#1E3A5F, warm amber #D4880A, mid blue #1A4A7A, muted green #2E7D32, brick red
#B93226, and white, on a warm off-white background #FBFAF7. Amber is the
accent: use it for the single most important object in each drawing. People,
where they appear, are simple, friendly, faceless or near-faceless figures
with no specific ethnicity, age or gender, never resembling any real person.
Fill every human figure with solid navy or slate blue, never white or any
skin tone, unless its description gives it another colour. Where a drawing
has more than one figure, vary the silhouettes (different builds, heights and
hair shapes) unless the description asks for identical figures. Follow each
drawing's own note about a figure's build or hair.
Robots are simple rounded shapes, neither cute mascots nor menacing. Each
drawing is one clear idea that reads instantly at thumbnail size, centred in
its cell, with generous empty margin around it.

FORMAT: the whole image has one continuous flat off-white background,
#FBFAF7, with no frames, panels, borders, boxes, dividing lines or grid lines
drawn anywhere. The twenty-five drawings sit in five evenly spaced rows of five,
all the same size, each occupying about two thirds of the width of its cell,
so that a wide band of empty background separates every drawing from its
neighbours and from the edges of the image. No drawing touches or overlaps
another. ABSOLUTELY NO TEXT: no words, letters, numbers, labels, captions,
signatures, watermarks, or writing-like marks anywhere, including on screens,
books, signs and paper inside the drawings. Where a drawing needs to suggest
writing, use plain horizontal bars or abstract square glyph-like blocks.

THE TWENTY-FIVE DRAWINGS, left to right, top row first:

Row 1
1. Three figures of different builds standing in front of one large closed
   vault door seen from the front: the left one, in brick red, holds a
   crowbar; the middle one, in green, holds a clipboard; the right one, in
   navy, holds up a glowing amber lantern.
2. A small camera with a solar panel on a tall roadside pole, with a flat
   amber cone of view falling on a simple navy car driving past; the car has a
   completely blank white licence plate.
3. A student in navy with short curly hair sitting at a desk and writing on a
   laptop, seen from the side; a phone on a small stand at the desk's edge
   points at the desk, and two flat amber cones of view, one from the laptop
   and one from the phone, meet on the student.
4. A tall wall of closed navy filing drawers with one single drawer in amber
   hanging open, and a student in slate blue with a backpack standing in front
   of it, pointing at the open drawer with one hand and holding a sealed
   envelope in the other.
5. Two identical small rounded robots side by side: the left one walks out
   through a wide open garden gate; the right one stands still behind an
   identical closed gate with a large amber padlock.
Row 2
6. Two sheets of paper that are exactly identical, each with the same plain
   horizontal bars and the same blank round portrait outline; a simple robot
   arm lifts the left sheet up toward a high shelf and an amber arrow pushes
   the right sheet down toward a low shelf.
7. A single high counter with an amber bell on top. A tall figure in navy
   reaches the bell easily; beside it a figure in slate blue seated in a
   wheelchair reaches up and cannot reach the bell. Both are the same distance
   from the counter.
8. Two round archery targets on stands side by side: an amber arrow sits
   exactly in the centre of the left target, whose centre is drawn as a plain
   gold coin; the right target, whose centre is drawn as a simple green heart,
   has no arrow in it.
9. A line of four varied figures in navy and slate blue holding folders,
   waiting at a waist-high turnstile; a small rounded robot beside the
   turnstile holds up one flat amber palm to stop the first person, and an
   empty office chair stands beyond the turnstile.
10. A judge in a navy robe, seen from behind, sitting at a bench and looking
   at a large round dial with an amber needle and no numbers; a small cluster
   of simple houses stands to the left of the dial and a different small
   cluster of apartment blocks to the right.
Row 3
11. A tall navy ladder leaning against a wall with its three lowest rungs
   missing, leaving a wide gap; a small figure in slate blue with a ponytail
   stands at its foot and reaches up toward the lowest remaining rung, which
   is amber and too high.
12. A figure in navy with a bun holding out a ring of several navy keys to a
   small rounded robot with one open hand, while holding one large amber key
   behind their own back.
13. A small rounded robot standing alone in a wooden courtroom dock, and
   beside it a figure in navy with a briefcase tiptoeing away toward the edge;
   a single amber spotlight shape on the floor falls on the tiptoeing figure
   and not on the robot.
14. A small rounded robot at a desk holding up an open letter that has plain
   horizontal bars on it; on the back of the letter, hidden from the robot but
   visible to us, an amber fishhook hangs on a line that leads up and out of
   the drawing.
15. A small rounded robot behind a shop counter cheerfully handing out a
   stream of amber coins to three varied figures in line, each carrying an
   already bulging sack; a manager in slate blue sleeps in a chair at the far
   side.
Row 4
16. A tall radio tower with curved signal arcs, and in front of it a single
   large amber studio microphone on a stand with one figure on each side of
   it, the left one in navy leaning back and the right one in slate blue with
   long hair stepping up to speak.
17. A tall tower of stacked coins with a cut-away side showing that it is
   empty inside; at the back, a navy hand reaches in and takes out the last
   amber coin while the tower begins to lean.
18. A conveyor belt carrying a rapid row of identical papers under an amber
   automatic stamp; beside it a single figure in slate blue, an older person
   with a cane, stands with one hand raised, waiting to speak to an empty
   service window.
19. Two identical large control levers side by side on a plain navy panel: a
   human hand in slate blue firmly holds the left lever; the right lever, in
   amber, is tilted forward with no hand on it.
20. A rope bridge over a deep gap, with fog hiding its far end; a figure in
   navy with a backpack holds the rope post and carefully tests the first
   plank, drawn in amber, with one foot.
Row 5
21. A teenager in slate blue with messy hair lying on their stomach on a bed,
   smiling at a phone propped on the pillow; the phone shows a simple rounded
   robot face in amber, and a crescent moon hangs in a small window.
22. A small rounded robot with a large amber speech bubble that is empty
   except for a simple heart shape; a tube runs from the back of the robot
   down into a tall pile of navy books behind it.
23. A figure in navy sitting on the floor holding a game controller whose
   amber cable winds once loosely around them; beside them an untouched plate
   of food and, in a doorway, a friend in slate blue waiting with a ball under
   one arm.
24. Two figures side by side, the left one in green kneeling in a field and
   watering a small real plant, the right one in navy sitting cross-legged and
   watering an identical plant shown on a handheld game screen; both plants
   carry one identical amber flower.
25. Three identical small round drones in a row at the same height: a figure
   in navy holds the first by a string; a figure in slate blue stands back and
   watches the second with folded arms; the third, in amber, flies alone above
   an empty stool.
```

| Cell | File | Slide | Alt text used on the slide |
|---|---|---|---|
| 1,1 | `06/three-hackers` | Ch. 6: Three Hackers, One Skill | Three figures at one locked door: one with a crowbar, one with a clipboard, one holding up a lantern. |
| 1,2 | `06/plate-camera` | Ch. 6: Cameras That Read Your Plate | A camera on a roadside pole pointed at a passing car. |
| 1,3 | `06/two-camera-exam` | Ch. 6: Watching You Take the Exam | A student writes at a laptop while a phone on a stand points its camera at them. |
| 1,4 | `06/open-side-door` | Ch. 6: You Be the Judge: The Student Who Found the Hole | A student with a sealed envelope stands beside a wall of filing drawers, one of them open. |
| 1,5 | `07/two-front-runners` | Ch. 7: Two Changes Worth Naming | Two identical robots: one walks through an open gate, the other stands behind a locked one. |
| 2,1 | `07/same-resume` | Ch. 7: Same Résumé, Different Name | Two identical résumés: a robot claw lifts one up, and an arrow pushes the other down. |
| 2,2 | `07/fence-boxes` | Ch. 7: What Makes a Decision Discriminatory? | Two people reach for a bell on a high counter: one standing, one in a wheelchair who cannot quite reach it. |
| 2,3 | `07/wrong-target` | Ch. 7: Health Care: The Wrong Target | An arrow in the center of the wrong target, with the right target untouched. |
| 2,4 | `07/hiring-gate` | Ch. 7: Hiring: Mobley v. Workday | A line of applicants at a turnstile run by a robot, which turns one away. |
| 2,5 | `07/county-scale` | Ch. 7: You Be the Judge: The County’s Risk Tool | A judge at a bench looks at a dial that sits between two neighborhoods. |
| 3,1 | `08/missing-rung` | Ch. 8: The Missing First Rung | A child reaches up toward a ladder whose lowest rungs are missing. |
| 3,2 | `08/handing-keys` | Ch. 8: What May You Hand Over? | A person holds out a ring of keys to a robot, keeping one key back. |
| 3,3 | `08/empty-dock` | Ch. 8: Who Answers in Court? | A small robot in a courtroom dock while a person in a suit tiptoes away. |
| 3,4 | `08/poisoned-letter` | Ch. 8: Agents Can Be Tricked | A robot reads a letter that hangs from a fishhook. |
| 3,5 | `08/refund-agent` | Ch. 8: You Be the Judge: The Refund Agent | A robot at a counter hands out coins to a line of people with full sacks while a manager leans back in a chair. |
| 4,1 | `03/radio-reply` | Ch. 3: Case Study: Red Lion v. FCC (1969) | Two people share one microphone in front of a radio tower. |
| 4,2 | `05/hollow-tower` | Ch. 5: Case Study: The FTX Collapse | A shiny tower of coins that is hollow inside, with a hand taking coins from the back. |
| 4,3 | `09/service-window` | Ch. 9: Efficiency vs. Legitimacy | Papers pass quickly under a stamp on a conveyor belt; beside it an older person with a cane waves at an empty service window. |
| 4,4 | `10/human-hand-lever` | Ch. 10: Scharre: Army of None | A hand on a lever, with a second identical lever that nobody is holding. |
| 4,5 | `10/bridge-check` | Ch. 10: The Precautionary Principle | A person tests the first plank of a rope bridge with one foot. |
| 5,1 | `11/phone-companion` | Ch. 11: Companions: Not a Fringe Phenomenon | A teenager in bed at night, face lit by a phone showing a small robot. |
| 5,2 | `11/mirror-voice` | Ch. 11: Case Study: The LaMDA Affair (2022) | A robot speaks a heart; a tube connects it to a tall pile of books. |
| 5,3 | `12/tangled-controller` | Ch. 12: Gaming Disorder: When Gaming Becomes a Problem | A figure absorbed in a game, wrapped in the controller cable, while a meal goes uneaten and a friend waits at the door. |
| 5,4 | `12/farm-and-game` | Ch. 12: Final Discussion: A Life of Games? | Two people beside matching potted flowers: one waters a plant, the other plays a handheld game. |
| 5,5 | `10/loop-robots` | Ch. 10: Spare: a human in, on and out of the loop (Lecture 10) | Three identical drones: one held by a person on a string, one watched by a person, one with no person. |
