# TikZ diagram triage for the Quarto/reveal.js migration

45 `tikzpicture` environments across decks 01-06 and 08-10 (deck 07 skipped, already handled; decks 11 and 12 contain none). Bins: html / graphviz / matplotlib / illustration / drop.

## Deck 01 - History (`ai_ethics_01_history.tex`, 9)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 109 | What is Information Technology? | Five-revolution timeline: Writing, Printing, Telegraph, Radio-TV, Web | matplotlib | Plot on a true-scale date axis (3200 BCE to 1990s) so the acceleration is visible; original spacing is even. |
| 2 | 194 | Revolution 1: A Brief History of Writing | Oral culture to written culture, with memory captions | html | Two stacked cards with a labelled arrow; frame is already crowded (30 lines). |
| 3 | 286 | Socrates and Plato's Worries About Writing | Theuth presents writing, Thamus judges it | html | Two role cards (Inventor/Optimist, Judge/Skeptic) beside a "Writing" card; frame uses shrink=8 and is overcrowded. |
| 4 | 367 | The Pattern Emerges | Five-stage cycle: promise, adoption, consequences, reflection, control, repeat | graphviz | Proper circular layout; the original is a broken-looking U with a long dashed return. |
| 5 | 438 | Johannes Gutenberg and the Printing Press | Crude drawing of a screw printing press | illustration | Generate a woodcut-style press illustration; caption in HTML; frame is crowded (33 lines). |
| 6 | 504 | Luther vs. Erasmus: Revolution vs. Reform | Radical-to-gradual scale with Luther and Erasmus marked | html | CSS spectrum bar with labelled ends and two markers; frame is overcrowded (41 lines). |
| 7 | 790 | Mill vs. Marx: Liberal vs. Radical Visions | Two boxes (Mill, Marx) joined by a double arrow | html | Side-by-side comparison cards with a "same technology, different analyses" banner. |
| 8 | 884 | Revolution 4: The Rise of Radio and Television | One broadcaster sending to ten passive listeners | graphviz | Hub-and-spoke one-to-many; could pair with a many-to-many graph for contrast with Web 2.0. |
| 9 | 1076 | Web 2.0---The Participatory Web (2000s) | Web 1.0 to Web 2.0 to Platform Era with communication models | html | Three-step pipeline with captions (few-to-many, many-to-many, many-through-few). |

## Deck 02 - Virtues (`ai_ethics_02_virtues.tex`, 9)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 146 | Aristotle's Ethical Framework: The Big Picture | Function (Reason) to Excellence (Virtue) to Flourishing (Eudaimonia) | html | Three-step pipeline of boxes. |
| 2 | 192 | The Nature of Virtue (Arete) | Cowardice, Courage, Recklessness along a line (vice, mean, vice) | html | CSS spectrum with three labelled zones; frame is crowded (28 lines). |
| 3 | 260 | The Role of Phronesis (Practical Wisdom) | Four-step chain: perceive, deliberate, judge, act | html | Linear step pipeline; frame is crowded (28 lines). |
| 4 | 291 | Habituation and Moral Development | Actions, habits, character, back to actions (feedback loop) | graphviz | Render as a true cycle; "Actions" is duplicated in the original and should merge into one node. |
| 5 | 614 | Synthesis: Intellectual Virtue Undermined | Four evidence boxes all feed into one conclusion | graphviz | Merge structure (4 into 1); keep the conclusion as a highlighted node. |
| 6 | 722 | Premise 2a: The Empathy Decline | Schematic line chart of empathy falling 1979 to 2009 | matplotlib | No numeric values in source; needs a real data source (Konrath et al. 2011) or an honest "schematic" label. |
| 7 | 771 | Premise 2c: Outrage as Business Model | Outrage, engagement, algorithm boost, more outrage (loop) | graphviz | Cycle layout; nearly identical to #4 and #9, so use one shared style/template. |
| 8 | 880 | Premise 2a: The Mental Health Crisis | Schematic depression curve 2004 to 2020, with smartphone marker at 2012 | matplotlib | No numeric values in source; needs a real dataset (e.g. Twenge) cited or labelled schematic. |
| 9 | 950 | Premise 2c: Distorted Self-Understanding | Behavior, algorithm, content, behavior (feedback loop) | graphviz | Cycle layout; frame uses shrink=8 and is overcrowded. |

## Deck 03 - Free Speech (`ai_ethics_03_free_speech.tex`, 6)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 203 | Unpacking the Harm Principle | Self-regarding vs other-regarding action circles with a gray zone | html | Two cards (protected / may be restricted) with a dashed "gray zone" connector; not a true Venn. |
| 2 | 336 | Premise 4: The Marketplace of Ideas | Ideas A, B, C feed debate, which yields the best idea | graphviz | Merge-then-flow; left-to-right layout. |
| 3 | 393 | Threats to Free Speech: An Overview | Four threats all converge on "Your Speech" | graphviz | Four-into-one merge; could be a radial layout. |
| 4 | 535 | The Limits of Free Speech | Scale from no speech to all speech with a movable line | html | CSS bar with restricted/protected zones and a dashed "The Line?" marker. |
| 5 | 800 | The Platform Dilemma | Regulate vs don't regulate, each leading to a problem | html | Two-column comparison with a conclusion banner; frame uses shrink=8 and is overcrowded. |
| 6 | 957 | The Algorithmic Amplification Problem | Content moderation (binary) vs algorithmic curation (spectrum) | html | Two-card comparison; frame is crowded (28 lines). |

## Deck 04 - Intellectual Property (`ai_ethics_04_intellectual_property.tex`, 2)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 100 | What is Intellectual Property? | Physical vs intellectual property with rivalry and excludability traits | html | Better as a 2x2 matrix (rivalrous x excludable) than two boxes. |
| 2 | 378 | The Social Contract of IP | Creator, limited monopoly, then public domain over time | html | Three-step pipeline with a "time" label on the last arrow. |

## Deck 05 - Crypto (`ai_ethics_05_crypto.tex`, 6)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 126 | The Three Functions of Money | Triangle of exchange, store, account with tension labels on edges | graphviz | Triangle with labelled edges (edge labels carry the meaning); frame is crowded (35 lines). |
| 2 | 206 | How Blockchain Works (Simplified) | Four linked blocks with hash and previous-hash fields | html | Styled card row with real text and "Prev" pointers; frame is crowded (37 lines). |
| 3 | 432 | Bitcoin's Fixed Supply Schedule | Supply curve approaching 21M cap with halving markers | matplotlib | Source curve is a fake exponential; rebuild from the real halving schedule (step function; halvings 2012, 2016, 2020, 2024); frame is overcrowded (40 lines). |
| 4 | 551 | Argument 5: Decentralization as a Democratic Value | Hub-and-spoke network, single point of failure | graphviz | Star graph; shares a frame with #5 so build both as a pair for side-by-side contrast. |
| 5 | 564 | Argument 5: Decentralization as a Democratic Value | Fully meshed 8-node network, no single point of failure | graphviz | Complete graph K8 (28 edges, a hand-written loop); same frame as #4; frame is overcrowded (38 lines). |
| 6 | 691 | Critique: Is Cryptocurrency Actually Decentralized? | Pie showing 2% of addresses hold 95% of BTC | matplotlib | Single-stat chart; figures need a cited source (on-chain analysis, date stamp); use a bar or waffle chart rather than a pie. |

## Deck 06 - Privacy (`ai_ethics_06_privacy.tex`, 5)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 168 | Why Privacy Matters---Intrinsic Arguments | Concentric privacy zones: self, intimate, personal, social | html | Nested CSS circles with real text; frame is crowded (30 lines). |
| 2 | 391 | The Computer Revolution (1970s--1980s) | Privacy-law timeline: FCRA 1970 through ECPA 1986 | matplotlib | The tick positions are uneven and not to scale, so plot true years (1970, 1973, 1974 x2, 1978, 1986). |
| 3 | 597 | Surveillance and Regime Type | Totalitarian-to-liberal scale with four surveillance postures | html | CSS spectrum with labelled ends and coloured markers. |
| 4 | 843 | The Core Tension | Balance scale: Security vs Liberty | illustration | Generate a scales icon or illustration; labels go in HTML beside it. |
| 5 | 1115 | Privacy in the Balance---Key Tensions | Four paired tensions (individual/collective, present/future, etc.) | html | Four-row two-column grid with double-arrows between pairs. |

## Deck 08 - Work (`ai_ethics_08_work.tex`, 3)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 96 | Arendt's Distinction: Labor vs. Work vs. Action | Nested ellipses: labor inside work inside action | html | Nested CSS shapes with real text; frame is overcrowded (34 lines). |
| 2 | 349 | Three Ethical Perspectives on Work | Three columns: utilitarianism, deontology, virtue ethics with concepts | html | Three-column card grid, no edges. |
| 3 | 488 | Three Scenarios for AI and Work | AI deployment branching into replacement, deskilling, augmentation | graphviz | Simple two-level tree; could be html but keep as tree for consistency. |

## Deck 09 - Impact (`ai_ethics_09_impact.tex`, 4)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 105 | A Systems View of AI | Five-stage AI supply chain, mining to e-waste, with captions | html | Pipeline row of five cards; the original is 13 cm wide and likely overflows. |
| 2 | 253 | Who Gets the Benefits and Who Bears the Burdens? | AI infrastructure serves users, burdens communities and supply chains | graphviz | Hub with demand feedback loop to users; four nodes, so keep it compact. |
| 3 | 687 | A Governance Triangle | Efficiency, fairness, accountability triangle with AI at centre | graphviz | Triangle with a centre node; the edges are unlabeled so add trade-off labels. |
| 4 | 817 | A Global Value-Flow Diagram | Extraction, compute, value capture with concentration captions | html | Three-step pipeline with captions; near duplicate of #1, so share a component. |

## Deck 10 - Doomsday (`ai_ethics_10_doomsday.tex`, 1)

| # | Line | Frame title | What it shows | Bin | Note |
|---|------|-------------|---------------|-----|------|
| 1 | 780 | Comparing Approaches to AI Risk | Table: longtermist vs present-focused justice across five rows | html | This is a table, so use a real HTML table with a "tension" marker; frame is overcrowded (42 lines). |

## Totals

| Deck | html | graphviz | matplotlib | illustration | drop | Total |
|------|-----:|---------:|-----------:|-------------:|-----:|------:|
| 01 History | 5 | 2 | 1 | 1 | 0 | 9 |
| 02 Virtues | 3 | 4 | 2 | 0 | 0 | 9 |
| 03 Free Speech | 4 | 2 | 0 | 0 | 0 | 6 |
| 04 IP | 2 | 0 | 0 | 0 | 0 | 2 |
| 05 Crypto | 1 | 3 | 2 | 0 | 0 | 6 |
| 06 Privacy | 3 | 0 | 1 | 1 | 0 | 5 |
| 07 AI (skipped) | - | - | - | - | - | (8) |
| 08 Work | 2 | 1 | 0 | 0 | 0 | 3 |
| 09 Impact | 2 | 2 | 0 | 0 | 0 | 4 |
| 10 Doomsday | 1 | 0 | 0 | 0 | 0 | 1 |
| 11 Robot Rights | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 Games | 0 | 0 | 0 | 0 | 0 | 0 |
| **Overall** | **23** | **14** | **6** | **2** | **0** | **45** |
