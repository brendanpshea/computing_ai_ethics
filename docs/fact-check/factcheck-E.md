# Fact-check E: second pass on quotations and attributions (primary texts)

Method. Texts fetched with curl from the allowed hosts and stripped to plain text. Wikipedia pages were read as raw wikitext (`index.php?title=...&action=raw`). Limits on access:
- supreme.justia.com returned a Cloudflare "Just a moment... Enable JavaScript" page for every opinion, so no U.S. Supreme Court opinion text could be read. I did not try to get around this.
- thebulletin.org timeline and 2023 statement returned 403; the 2024, 2025 and 2026 pages loaded.
- The Wikipedia search API returned an error page.
- No allowed host has *Homo Ludens*, *The Grasshopper*, *Reality Is Broken*, *The Precipice*, UN report S/2021/229, Bentham's *Introduction*, Lovelace's Notes or Berlin's essay in full.

Where I fell back on Wikipedia or SEP quotations, or on memory, the evidence is labelled [WP], [SEP] or [memory].

Line numbers are those in the working tree on 2026-12-09. Every "Current" string below was copied from the .qmd file and can be used as the `old_string` of an exact string replacement.

---

## 1. Mill's metaphor, Holmes in *Abrams*, and "marketplace of ideas" (Ch01, Ch03)

**Verdicts:** Mill has no market metaphor: **CORRECT** (verified in the primary text). Your new "later label" wording: **CORRECT**. Two bullets that make truth's victory sound like Mill's claim are **IMPRECISE** (optional fix below).

**Mill, *On Liberty* ch. II** (https://www.gutenberg.org/cache/epub/34901/pg34901.txt, ch. II = lines 998-2466 of the .txt):
- A search for `market|competit|trade` across the whole book finds only one hit in ch. II: "Unless opinions favourable to democracy and to aristocracy, to property and to equality, to co-operation and to competition, to luxury and to abstinence, ..." Here "competition" is one side of a debate, not a metaphor for debate.
- The other hits are all in ch. IV-V: "trades unions", "Free Trade" (ch. V: "trade is a social act ... This is the so-called doctrine of Free Trade"), "competitive examination" and similar.
- "Market" does not occur anywhere in the book.
- Mill's own image is "collision": "If the opinion is right, they are deprived of the opportunity of exchanging error for truth: if wrong, they lose, what is almost as great a benefit, the clearer perception and livelier impression of truth, produced by its collision with error."
- Mill explicitly **denies** that truth simply wins: "the dictum that truth always triumphs over persecution, is one of those pleasant falsehoods which men repeat after one another till they pass into commonplaces, but which all experience refutes. ... It is a piece of idle sentimentality that truth, merely as truth, has any inherent power denied to error, of prevailing against the dungeon and the stake. ... The real advantage which truth has, consists in this, that when an opinion is true, it may be extinguished once, twice, or many times, but in the course of ages there will generally be found persons to rediscover it ..."

**Holmes, *Abrams v. United States*, 250 U.S. 616, 630 (1919), dissent (joined by Brandeis; the case was decided 7-2).** Justia was blocked, so this wording is quoted from [WP] https://en.wikipedia.org/wiki/Abrams_v._United_States_(1919):
> "But when men have realized that time has upset many fighting faiths, they may come to believe even more than they believe the very foundations of their own conduct that the ultimate good desired is better reached by free trade in ideas — that the best test of truth is the power of the thought to get itself accepted in the competition of the market, and that truth is the only ground upon which their wishes safely can be carried out."

The same Wikipedia article says: "While he did not use the term himself, this focus ... has since been dubbed the marketplace of ideas."

**Who first used "marketplace of ideas".** [WP] https://en.wikipedia.org/wiki/Marketplace_of_ideas says "The actual phrase 'marketplace of ideas' first appears in a concurring opinion by Justice William O. Douglas in ... *United States v. Rumely*" (345 U.S. 41, 56 (1953)): "Like the publishers of newspapers, magazines, or books, this publisher bids for the minds of men in the market place of ideas." The same article says of Milton, Jefferson and Mill: "These writers did not rely on the economic analogy to a market."
- Caveat: Rumely is the first use *in a U.S. Supreme Court opinion* and the one usually cited. I could not check for earlier non-judicial uses, so "first used by" should be worded as "commonly traced to".

**Your new wording.** All of the following are accurate:
- `chapters/01_history.qmd:845` "- Open contest of ideas (later called the “marketplace of ideas”)"
- `chapters/01_history.qmd:890` "Mill assumes an open contest of ideas (later called the “marketplace of ideas”) where truth wins out."
- `chapters/03_free_speech.qmd:318` "**The metaphor** (a later label; the phrase is not Mill's)"
- `chapters/03_free_speech.qmd:1135` "The metaphor, attached to Mill's argument by later writers and U.S. courts, ..."
- `chapters/03_free_speech.qmd:1120` "Mill had no naive faith in any market" is supported by the "pleasant falsehoods" passage above.

Optional fixes. Mill says truth has no inherent power over persecution, so these two bullets overstate his view:
- 03_free_speech.qmd:322
  - Current: `- Truth has a **natural advantage** in fair competition`
  - Proposed: `- Truth's **real advantage** (Mill): suppressed, it tends to be rediscovered until it takes hold`
- 01_history.qmd:846
  - Current: `- Truth wins through **free competition**`
  - Proposed: `- Truth emerges, slowly, from **free discussion**`

Minor: 01_history.qmd:514 "Where Luther saw a marketplace of ideas" is anachronistic but not presented as a quotation. Leave it.

---

## 2. Brandeis in *Whitney*; *Red Lion* (Ch03)

**Whitney block quote (03_free_speech.qmd:619): CORRECT** [memory + factcheck-A's secondary sources; primary not reachable because Justia was blocked]. Text, 274 U.S. 357, 377 (Brandeis, J., concurring, joined by Holmes): "If there be time to expose through discussion the falsehood and fallacies, to avert the evil by the processes of education, the remedy to be applied is more speech, not enforced silence." The slide matches word for word.
- [WP] https://en.wikipedia.org/wiki/Whitney_v._California confirms the concurrence ("Concurrence=Brandeis | JoinConcurrence=Holmes") and that the Court unanimously upheld the conviction. The article does not quote the sentence.

**"Counter-speech alternative" bullet (03_free_speech.qmd:607): CORRECT.** "the remedy to be applied is more speech, not enforced silence" is a verbatim fragment of the sentence above.

Optional: label the opinion as a concurrence.
- 03_free_speech.qmd:617
  - Current: `### Justice Brandeis, *Whitney v. California* (1927) [@whitney_1927]`
  - Proposed: `### Justice Brandeis, concurring, *Whitney v. California* (1927) [@whitney_1927]`

**Red Lion vote: WRONG. It was 7-0, not 8-0** (factcheck-A's "8-0" was also wrong).
- [WP] infobox, https://en.wikipedia.org/wiki/Red_Lion_Broadcasting_Co._v._FCC: "Majority=White | JoinMajority=Warren, Black, Harlan, Brennan, Stewart, Marshall | NotParticipating=Douglas". That is seven Justices in the majority.
- The ninth seat was vacant. Abe Fortas's term ended "May 14, 1969" ([WP] https://en.wikipedia.org/wiki/Abe_Fortas), before the June 1969 decision. Burger was not sworn in until June 23, 1969.
- Douglas did not participate. He later said (in *CBS v. DNC*) that he would have dissented.

Fix:
- 03_free_speech.qmd:677
  - Current: `**Holding**: Supreme Court **upheld** Fairness Doctrine (8–0).`
  - Proposed: `**Holding**: Supreme Court **upheld** Fairness Doctrine (7–0; Justice Douglas did not participate, and one seat was vacant).`

Key quote at :679: wording CORRECT [memory: 395 U.S. at 390]. The italics on *viewers and listeners* are the slide's, not the Court's. Either remove them or add "(emphasis added)".

---

## 3. Berlin box (Ch02)

**Verdict: WRONG as a quotation.** The box sentence (02_virtues.qmd:1032) is not in Berlin's essay. "Freedom to flourish" is also not how Berlin or SEP defines positive liberty.

SEP, "Positive and Negative Liberty" (https://plato.stanford.edu/entries/liberty-positive-negative/):
- On positive liberty: "it seems to require the presence of something (i.e. of control, self-mastery, self-determination or self-realization)."
- Berlin's own question for the positive concept: "'What, or who, is the source of control or interference that can determine someone to do, or be, this rather than that?' (1969, pp. 121–22)".
- Standard statement of the worry (§2 "The Paradox of Positive Liberty"): "Many liberals, including Berlin, have suggested that the positive concept of liberty carries with it a danger of authoritarianism." SEP also describes Berlin as "clearly moved by the way in which the apparently noble ideal of freedom as self-mastery or self-realization had been twisted and distorted by the totalitarian dictators of the twentieth century".
- Berlin quoted in SEP: "'Once I take this view', Berlin says, 'I am in a position to ignore the actual wishes of men or societies, to bully, oppress, torture in the name, and on behalf, of their 'real' selves, in the secure knowledge that whatever is the true goal of man ... must be identical with his freedom' (Berlin 1969, pp. 132–33)."
- Caveat: I believe the original reads "torture them in the name" [memory] and that SEP dropped "them". The option (b) text below uses an ellipsis at that point so it is correct either way.

Current box (02_virtues.qmd:1029-1033):
```
::: {.box .quote}
### Isaiah Berlin, “Two Concepts of Liberty”

“Positive liberty”—the freedom *to* flourish—has historically justified tyranny in the name of people's “true” interests.
:::
```

**Option (a), recommended (paraphrase, no quotation marks):**
```
::: {.box .quote}
### Isaiah Berlin, “Two Concepts of Liberty” (1958): the worry, paraphrased

Positive liberty, freedom as **self-mastery**, can be turned against people: rulers who claim to know their "real" selves coerce them in its name. Berlin saw this in the twentieth century's tyrannies.
:::
```

**Option (b) (a real sentence, as quoted in SEP, with omissions marked):**
```
::: {.box .quote}
### Isaiah Berlin, “Two Concepts of Liberty” (1958)

“Once I take this view, I am in a position to ignore the actual wishes of men or societies, to bully, oppress, torture … in the name, and on behalf, of their ‘real’ selves …”
:::
```

Also 02_virtues.qmd:1099 (IMPRECISE):
- Current: `:   (Isaiah Berlin) is freedom *from* interference; **positive liberty** is freedom *to* flourish. The key objection to virtue-ethics regulation is that positive liberty arguments have historically justified paternalism and tyranny.`
- Proposed: `:   (Isaiah Berlin) is freedom *from* interference; **positive liberty** is self-mastery, freedom *to* govern oneself. The key objection to virtue-ethics regulation is that positive liberty arguments have historically justified paternalism and tyranny.`

The prose at :1017 is fine. Its Mill quote is verbatim from Gutenberg #34901, line 806: "His own good, either physical or moral, is not a sufficient warrant."

---

## 4. Marx, Phaedrus, Brand (Ch01)

**Marx: CORRECT.** 01_history.qmd:817 reads “The ruling ideas of each age have ever been the ideas of its ruling class”.
- Source: https://www.marxists.org/archive/marx/works/1848/communist-manifesto/ch02.htm (Moore/Engels 1888 translation): "What else does the history of ideas prove, than that intellectual production changes its character in proportion as material production is changed? The ruling ideas of each age have ever been the ideas of its ruling class."
- :858 "Ruling ideas = ideas of rulers" has no quotation marks, so it is fine.

**Phaedrus, Fowler translation (Perseus):**
- 274e: https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0174%3Atext%3DPhaedrus%3Asection%3D274e
- 275a: same URL ending `section%3D275a`
- 275b: same URL ending `section%3D275b`

The full Fowler text, 275a-b:
> "... and now you, who are the father of letters, have been led by your affection to ascribe to them a power the opposite of that which they really possess. For this invention will produce forgetfulness in the minds of those who learn to use it, because they will not practice their memory. Their trust in writing, produced by external characters which are no part of themselves, will discourage the use of their own memory within them. You have invented an elixir not of memory, but of reminding; and you offer your pupils the appearance of wisdom, not true wisdom, for they will read many things without instruction and will therefore seem [275b] to know many things, when they are for the most part ignorant and hard to get along with, since they are not wise, but only appear wise."

Thamus's reply begins at 274e ("Most ingenious Theuth, one man has the ability to beget arts..."). The quoted passage itself is 275a-b.

**"Plato, Phaedrus" box (01_history.qmd:318-326): CORRECT.** It matches Fowler word for word, from "For this invention" to "only **appear** wise." The citation "275a-b" is right. Notes:
- The break into two paragraphs after "within them." is the slide's own; nothing is omitted there.
- The bold and italics are added emphasis.

**Cold open (01_history.qmd:25-27): IMPRECISE.** Deviations from Fowler:
1. "For this invention" becomes "This invention". Dropping the leading "For" is acceptable.
2. After "practice their memory." two sentences and a clause are omitted with no ellipsis: "Their trust in writing ... within them. You have invented an elixir not of memory, but of reminding; and".
3. "and you offer" becomes "You offer". A clause from the middle of a sentence is turned into a new sentence, so separate pieces are joined as if continuous.
4. The passage is cut after "ignorant" (Fowler continues "and hard to get along with, since they are not wise, but only appear wise.") and closed with a full stop, with no ellipsis.
5. Italic *seem* and the bold words are added emphasis.

Fix. Mark the omissions and keep the "anonymous speaker" effect:
- Current line 25: `“This invention will produce **forgetfulness** in the minds of those who learn to use it, because they will not practice their memory.`
- Proposed line 25: `“This invention will produce **forgetfulness** in the minds of those who learn to use it, because they will not practice their memory. …`
- Current line 27: `You offer your pupils the **appearance of wisdom**, not true wisdom, for they will read many things without instruction and will therefore *seem* to know many things, when they are for the most part ignorant.”`
- Proposed line 27: `… [Y]ou offer your pupils the **appearance of wisdom**, not true wisdom, for they will read many things without instruction and will therefore *seem* to know many things, when they are for the most part ignorant …”`

**Brand: IMPRECISE (truncated).** Source: [WP] https://en.wikipedia.org/wiki/Information_wants_to_be_free, which transcribes the video of the first Hackers Conference, **1984**. Brand to Steve Wozniak:
> "On the one hand you have—the point you're making Woz—is that information sort of wants to be expensive because it is so valuable—the right information in the right place just changes your life. On the other hand, information almost wants to be free because the costs of getting it out is getting lower and lower all of the time. So you have these two things fighting against each other."

The later printed form is in *The Media Lab* (Viking Penguin, 1987), p. 202: "Information Wants To Be Free. Information also wants to be expensive. ...That tension will not go away." The 1985 *Whole Earth Review* write-up of the conference is the usual print source for the 1984 remark; I did not verify it.
- 01_history.qmd:1178
  - Current: `- “**Information wants to be free**”—Stewart Brand`
  - Proposed: `- “**Information wants to be free**”—Stewart Brand (1984), who added that information also “wants to be expensive”`

---

## 5. Huizinga, Caillois, Suits, McGonigal (Ch12)

**"Features of Play" slide (12_games.qmd:137-149): WRONG attribution.** The list is Caillois's (five of his six features), not Huizinga's.

Huizinga's summary definition (*Homo Ludens*, ch. 1, Eng. tr. p. 13). The book is not on an allowed host; this is quoted from [WP] https://en.wikipedia.org/wiki/Roger_Caillois (citing the Roy Publishers 1950 translation, p. 13), and the same text is at https://en.wikipedia.org/wiki/Play_(activity):
> "Summing up the formal characteristics of play we might call it a free activity standing quite consciously outside "ordinary" life as being "not serious," but at the same time absorbing the player intensely and utterly. It is an activity connected with no material interest, and no profit can be gained by it. It proceeds within its own proper boundaries of time and space according to fixed rules and in an orderly manner. It promotes the formation of social groupings which tend to surround themselves with secrecy and to stress their difference from the common world by disguise or other means."

[WP] https://en.wikipedia.org/wiki/Homo_Ludens lists Huizinga's five characteristics as: free; not "ordinary" or "real" life; distinct in locality and duration; creates order; connected with no material interest.

**Caillois's six** ([WP] https://en.wikipedia.org/wiki/Man,_Play_and_Games): free (not obligatory); separate (its own time and space); uncertain; unproductive (creates no wealth); governed by rules; make-believe.
- "Uncertain" and "make-believe" are Caillois's, not Huizinga's. "Second reality" is also Caillois's phrase [memory: "a special awareness of a second reality or of a free unreality, as against real life"].
- The prose at 12_games.qmd:172 already describes Caillois's list correctly.

**Minimal fix (recommended): re-attribute the list and add Caillois's missing sixth feature.** The "Puzzle" box (which relies on "unproductive" and "separate") then still works.
- 12_games.qmd:137
  - Current: `Huizinga identifies defining features of **genuine play** [@huizinga_homo_ludens]:`
  - Proposed: `Building on Huizinga, Roger Caillois (*Man, Play and Games*, 1958) lists the defining features of **play** [@caillois_man_play]:`
- 12_games.qmd:148
  - Current: `- **Unproductive**: creates no goods outside itself`
  - Proposed:
    ```
    - **Unproductive**: creates no goods outside itself
    - **Governed by rules**: its own rules suspend ordinary ones
    ```

(Alternative, if you would rather keep Huizinga: replace the five bullets with Free and "not serious" yet absorbing / Outside "ordinary" life / Bounded in time and space / Orderly, with fixed rules / No material interest or profit. The Puzzle box would then need "unproductive" changed to "without material interest".)

**Suits: CORRECT wording, IMPRECISE subject.**
- [WP] https://en.wikipedia.org/wiki/Lusory_attitude (citing *The Grasshopper*, Broadview 2005, pp. 54-55): "Suits defines the playing of a game as 'the voluntary attempt to overcome unnecessary obstacles'".
- [WP] https://en.wikipedia.org/wiki/Bernard_Suits: "Definition of game-playing as 'the voluntary attempt to overcome unnecessary obstacles'".
- So the phrase is right, but it defines *playing a game*, not *a game*.
- Full definition [WP Lusory_attitude]: "To play a game is to attempt to achieve a specific state of affairs [prelusory goal], using only means permitted by rules [lusory means], where the rules prohibit use of more efficient in favour of less efficient means [constitutive rules], and where the rules are accepted just because they make possible such activity [lusory attitude]."

Fixes:
- 12_games.qmd:269
  - Current: `Suits' famous summary: a game is “the **voluntary attempt to overcome unnecessary obstacles**.”`
  - Proposed: `Suits' famous summary: playing a game is “the **voluntary attempt to overcome unnecessary obstacles**.”`
- 12_games.qmd:1045
  - Current: `:   a game = prelusory goal + constitutive rules + **lusory attitude** (the voluntary attempt to overcome unnecessary obstacles).`
  - Proposed: `:   a game = prelusory goal + constitutive rules + **lusory attitude**; playing one is “the voluntary attempt to overcome unnecessary obstacles.”`
- 12_games.qmd:217 (optional). The slide labels the "means permitted by rules" clause "constitutive rules", but Suits calls that clause "lusory means", and "constitutive rules" is the next clause.
  - Current: `To play a game is to attempt to bring about a specific state of affairs (**prelusory goal**), using only means permitted by rules (**constitutive rules**), where the rules prohibit more efficient means, and where such rules are accepted because they make the activity possible (**lusory attitude**).`
  - Proposed: `To play a game is to attempt to bring about a specific state of affairs (**prelusory goal**), using only means permitted by rules (**lusory means**), where the rules prohibit more efficient means (**constitutive rules**), and where such rules are accepted because they make the activity possible (**lusory attitude**).`

**McGonigal phrase (12_games.qmd:670): UNVERIFIABLE as a quotation.** *Reality Is Broken* is not reachable. The phrase is a gloss on Suits; McGonigal quotes Suits's definition in ch. 1 of *Reality Is Broken* [memory]. I cannot confirm that "unnecessary obstacles we volunteer to tackle" is her exact wording, so drop the quotation marks.
- Current: `Games are “**unnecessary obstacles we volunteer to tackle**” — in tackling them we become more resilient and connected.`
- Proposed: `Following Suits, McGonigal treats games as **unnecessary obstacles we volunteer to tackle** — in tackling them we become more resilient and connected.`

Aside [memory, not checked]: the four items at 12_games.qmd:663-668 (urgent optimism, social fabric, blissful productivity, epic meaning) come from McGonigal's 2010 TED talk ("superpowers" gamers develop). The book's four defining traits of a game are goal, rules, feedback system and voluntary participation, so the label "four features of game-based meaning" is loose.

---

## 6. Ord, *The Precipice*, Table 6.1 (Ch10)

**Verdict: WRONG.** There is no "Other natural risks 0.03%" row. "Other future risks" merges two rows, and the total is 1 in 6 (about 17%).

Source: I could not reach the table on any allowed host. Wikipedia's *The Precipice*, *Global catastrophic risk*, *Human extinction*, *Existential risk from AI*, *Toby Ord* and *Global catastrophe scenarios* articles do not reproduce it, and an arXiv search found nothing. What Wikipedia does give:
- Total: "Ord estimates a 1 in 6 total risk of existential catastrophe occurring in the next century" (https://en.wikipedia.org/wiki/The_Precipice:_Existential_Risk_and_the_Future_of_Humanity).
- AI: "1 in 10 over the next century".

The rows below are [memory], and they agree with factcheck-C's secondary sources (80,000 Hours, EA Forum).

Table 6.1, existential catastrophe within the next 100 years:

| Risk | Ord |
|---|---|
| Asteroid or comet impact | ~1 in 1,000,000 |
| Supervolcanic eruption | ~1 in 10,000 |
| Stellar explosion | ~1 in 1,000,000,000 |
| **Total natural risk** | **~1 in 10,000** |
| Nuclear war | ~1 in 1,000 |
| Climate change | ~1 in 1,000 |
| Other environmental damage | ~1 in 1,000 |
| "Naturally" arising pandemics | ~1 in 10,000 |
| Engineered pandemics | ~1 in 30 |
| Unaligned artificial intelligence | ~1 in 10 |
| Unforeseen anthropogenic risks | ~1 in 30 |
| Other anthropogenic risks | ~1 in 50 |
| **Total anthropogenic risk** | **~1 in 6** |
| **Total existential risk** | **~1 in 6** |

The rows are not additive; Ord stresses that they are rough.

Proposed fix, keeping seven rows. Current lines 192-202 of 10_doomsday.qmd:
```
@ord_precipice_2020 gives explicit probability estimates this century:

| **Risk Type** | **Est. Probability** |
|------------------------------|------------------------------|
| Nuclear war |  0.1% |
| Climate change |  0.1% |
| Other natural risks |  0.03% |
| Engineered pandemics |  3% |
| **Unaligned AI** |  **10%** |
| Other future risks |  3% |
| **Total (rounded)** |  **16%** |
```
Proposed:
```
@ord_precipice_2020 gives explicit estimates of existential catastrophe this century (selected rows of his Table 6.1; the rows do not add up to the total):

| **Risk Type** | **Est. Probability** |
|------------------------------|------------------------------|
| Nuclear war |  ~1 in 1,000 (0.1%) |
| Climate change |  ~1 in 1,000 (0.1%) |
| All natural risks combined |  ~1 in 10,000 (0.01%) |
| Engineered pandemics |  ~1 in 30 (3%) |
| **Unaligned AI** |  **~1 in 10 (10%)** |
| Unforeseen and other human-made risks |  ~1 in 30 and ~1 in 50 |
| **Total** |  **~1 in 6 (about 17%)** |
```
Confidence: high on the total and the AI row (both in Wikipedia); medium-high on the other rows (memory plus factcheck-C's secondary sources). Check against the book (p. 167 in the Hachette edition) before publishing.

---

## 7. Kargu-2 and the Doomsday Clock (Ch10)

### Kargu-2 (10_doomsday.qmd:675-677)

**Verdict: WRONG as punctuated.** The quotation splices in text that is not in the report.
- Report S/2021/229 is on undocs.org and digitallibrary.un.org, neither of which is allowed. [WP] https://en.wikipedia.org/wiki/STM_Kargu cites it but does not quote para. 63.

Para. 63 as I recall it [memory; widely reproduced, medium-high confidence]:
> "Logistics convoys and retreating HAF were subsequently hunted down and remotely engaged by the unmanned combat aerial vehicles or the lethal autonomous weapons systems such as the STM Kargu-2 (see annex 30) and other loitering munitions. The lethal autonomous weapons systems were programmed to attack targets without requiring data connectivity between the operator and the munition: in effect, a true 'fire, forget and find' capability."

How each part of the slide compares with that text:
- "programmed to attack targets without requiring data connectivity": verbatim.
- "… no human was in-the-loop": **not in para. 63**. As far as I know it is not in the report at all; it is a media gloss.
- "The drones were": the report's subject is "The lethal autonomous weapons systems".
- "may have been the first recorded lethal autonomous strike": the report does not say this. The framing is from New Scientist and other media, which Wikipedia cites.
- "Government-allied forces deployed": the report says GNA-affiliated forces "likely" received Kargu drones ([WP] STM Kargu: "A UN panel says that Government of National Accord affiliated forces have likely received STM Kargu drones").

Proposed replacement for lines 675-677:
- Current:
```
- Government-allied forces deployed **Kargu-2** loitering munitions (Turkish-made drones with autonomous targeting)
- The drones were “programmed to attack targets without requiring data connectivity … no human was in-the-loop”
- This may have been the first recorded **lethal autonomous strike** on human targets
```
- Proposed:
```
- Government-allied forces had likely received **Kargu-2** loitering munitions (Turkish-made drones capable of autonomous targeting)
- Retreating forces were “hunted down and remotely engaged by the unmanned combat aerial vehicles or the lethal autonomous weapons systems such as the STM Kargu-2”, which “were programmed to attack targets without requiring data connectivity between the operator and the munition”
- Commentators asked whether this was the first **lethal autonomous strike** on human targets; the report does not say so
```
Verify the two quoted strings against the PDF (para. 63) before publishing.

### Doomsday Clock settings 2023-2026 (10_doomsday.qmd:234-235): CORRECT

| Year | Setting | Evidence |
|---|---|---|
| 2023 | 90 s (24 Jan 2023) | [WP] https://en.wikipedia.org/wiki/Doomsday_Clock ("On January 24, 2023, the Clock was moved to 90 seconds"); the Bulletin's 2023 page returned 403 |
| 2024 | held at 90 s | https://thebulletin.org/doomsday-clock/2024-statement/ : "Today, we once again set the Doomsday Clock at 90 seconds to midnight" |
| 2025 | 89 s (28 Jan 2025) | https://thebulletin.org/doomsday-clock/2025-statement/ : "we now move the Doomsday Clock from 90 seconds to 89 seconds to midnight—the closest it has ever been to catastrophe" |
| 2026 | 85 s (27 Jan 2026) | https://thebulletin.org/2026/01/press-release-it-is-85-seconds-to-midnight/ : "January 27, 2026 – The Doomsday Clock was set at 85 seconds to midnight, the closest the Clock has ever been to midnight in its history." The release also calls for "meaningful guidelines regarding the incorporation of artificial intelligence in their militaries, particularly in nuclear command and control systems." |

### Image credits: WRONG author on the clock face; incomplete on the graph

Commons file pages were read via `action=raw` plus the file-history table.

**Clock face.** https://commons.wikimedia.org/wiki/File:Doomsday_clock_(1.5_minutes).svg
- `|author=[[User:RicHard-59|RicHard-59]]`, `|date=2023-01-02`, licence `{{self|cc-by-sa-4.0}}`.
- File history: first uploaded 25 Jan 2023 by RicHard-59 ("Uploaded own work"), later edited by Andrew Pertsev (Oct 2023) and Minoa (Nov 2023).
- **The author is RicHard-59, not Ryanicus Girraficus.**
- Ryanicus Girraficus is the author of the 100-second file, https://commons.wikimedia.org/wiki/File:Doomsday_clock_(1.67_minutes).svg (credits item 4b). That file's licence is `{{PD-textlogo}}` plus `{{Trademarked}}`; the cc-zero tag is commented out. So credits item 4b's "CC0" is also wrong: it should read "public domain (simple geometry; trademarked)".
- An 85-second version exists: https://commons.wikimedia.org/wiki/File:Doomsday_clock_(1.42_minutes).svg, `|author=[[User:Freedoxm]] based on work by [[User:RicHard-59|RicHard-59]]`, `|date=2026-01-28`, `{{self|cc-by-sa-4.0}}`.

**History graph.** https://commons.wikimedia.org/wiki/File:Doomsday_Clock_graph.svg
- `|author={{U|Fastfission}} 15:00, 14 April 2008 (UTC)`, `|permission={{PD-User|Fastfission}}`, plus the note "If you want to credit someone, credit "Wikimedia Commons." Otherwise don't credit anyone, that's fine by me."
- The page is tagged `{{update needed}}` and categorized "Charts showing data through 2023".
- File history: updates by Ryanicus Girraficus (2018, 2020), JoKalliauer (2020) and RicHard-59 (24 Jan 2023, "2023: 90 sec"; that is the current version).
- "Public domain, by Fastfission" is accurate as to author and licence.

Credit lines:
- 10_doomsday.qmd:243, if you keep the current 90-second image (images/doomsday_clock.png):
  - Current: `[Doomsday Clock at 90 seconds to midnight. CC BY-SA 4.0, by Ryanicus Girraficus, via Wikimedia Commons.]{.credit}`
  - Proposed: `[Doomsday Clock at 90 seconds to midnight. CC BY-SA 4.0, by RicHard-59, via Wikimedia Commons.]{.credit}`
- Better, since the slide is titled "85 Seconds to Midnight": replace the image with File:Doomsday_clock_(1.42_minutes).svg and use
  `[Doomsday Clock at 85 seconds to midnight. CC BY-SA 4.0, by Freedoxm, based on work by RicHard-59, via Wikimedia Commons.]{.credit}`
- 10_doomsday.qmd:254:
  - Current: `[Doomsday Clock historical settings. Public domain, by Fastfission, via Wikimedia Commons.]{.credit}`
  - Proposed: `[Doomsday Clock settings, 1947–2023. Public domain, by Fastfission (later updates by other Commons users), via Wikimedia Commons.]{.credit}`
- 10_doomsday.qmd:1026: change `Doomsday Clock at 90 seconds to midnight: CC BY-SA 4.0, by Ryanicus Girraficus, via Wikimedia Commons.` to `Doomsday Clock at 90 seconds to midnight: CC BY-SA 4.0, by RicHard-59, via Wikimedia Commons.` (or the 85-second wording above). Optionally change `Doomsday Clock historical settings: public domain, by Fastfission` to `Doomsday Clock settings, 1947–2023: public domain, by Fastfission (later updates by other Commons users)`.
- images/endofworld_image_credits.txt, item 4a: Author should be "RicHard-59". Item 4b: licence should be "{{PD-textlogo}} (trademarked)", not CC0.

---

## 8. *Google Spain*, C-131/12 (Ch06)

**Verdict: quotation CORRECT; the framing is slightly IMPRECISE.** Source: EUR-Lex, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62012CJ0131

- Para. 92 (the Directive's own phrase): "... also from the fact that they are inadequate, irrelevant or excessive in relation to the purposes of the processing, that they are not kept up to date, or that they are kept for longer than is necessary ..."
- Para. 93: "That is so in particular where they appear to be inadequate, irrelevant or no longer relevant, or excessive in relation to those purposes and in the light of the time that has elapsed."
- Para. 94: "... because that information appears, having regard to all the circumstances of the case, to be inadequate, irrelevant or no longer relevant, or excessive in relation to the purposes of the processing at issue carried out by the operator of the search engine, the information and links concerned in the list of results must be erased."

The slide text at 06_privacy.qmd:351, “inadequate, irrelevant or no longer relevant, or excessive”, matches paras 93 and 94 exactly. The exact phrase is at paras **93-94**, not 92 (factcheck-B's uncertainty is resolved).

Optional framing fix: the right is to have *links delisted from name searches*, not to have the information itself removed.
- 06_privacy.qmd:351
  - Current: `**EU Court ruling**: Individuals can request removal of information that is “inadequate, irrelevant or no longer relevant, or excessive”.`
  - Proposed: `**EU Court ruling**: Individuals can ask a search engine to remove links, from searches on their name, to information that is “inadequate, irrelevant or no longer relevant, or excessive” (paras 93–94).`

---

## 9. Lovelace (Ch08, Ch07)

**Note A at 08_work.qmd:519: CORRECT [memory; not verifiable on allowed hosts].** No allowed host had the Notes: the Wikipedia articles on Ada Lovelace, Note G, Jacquard machine and Computing Machinery and Intelligence do not quote Note A, and Wikisource is not allowed. Note A (Taylor's *Scientific Memoirs* III, 1843, p. 696) reads: "We may say most aptly that the Analytical Engine weaves algebraical patterns just as the Jacquard-loom weaves flowers and leaves." The slide's fragment matches.

**Note G at 07_ai.qmd:245, 07_ai.qmd:630 and 08_work.qmd:902.** [WP] https://en.wikipedia.org/wiki/Computing_Machinery_and_Intelligence quotes Note G as: "The Analytical Engine has no pretensions whatever to ''originate'' anything. It can do whatever ''we know how to order it'' to perform. It can follow analysis; but it has no power of anticipating any analytical relations or truths."
- The first two sentences on all three slides are CORRECT. The italic *originate* is Lovelace's own.
- 07_ai.qmd:630 adds "Its province is to assist us in making available what we're already acquainted with." The original reads "what we are already acquainted with" [memory], so the contraction is **WRONG** in a quotation.
  - Current: `“The Analytical Engine has no pretensions whatever to *originate* anything. It can do whatever we know how to order it to perform... Its province is to assist us in making available what we're already acquainted with.”`
  - Proposed: `“The Analytical Engine has no pretensions whatever to *originate* anything. It can do whatever we know how to order it to perform. … Its province is to assist us in making available what we are already acquainted with.”`

---

## 10. Quotations in 11_robot_rights.qmd and 07_ai.qmd (Nagel, Searle, Turing, Bentham, Asimov)

| # | File:line | Slide text | Verdict | Source |
|---|---|---|---|---|
| a | 11:93 | “The question is not, Can they *reason*? nor, Can they *talk*? but, Can they *suffer*?” (Bentham 1789) | CORRECT (wording) | [WP] https://en.wikipedia.org/wiki/An_Introduction_to_the_Principles_of_Morals_and_Legislation quotes ch. XVII footnote: "...But suppose they were otherwise, what would it avail? The question is not Can they ''reason''? nor Can they ''talk''? but, Can they ''suffer?''" (citing pp. 310-11n). Wikipedia omits the commas after "not" and "nor"; the slide's commas match the commonly reproduced 1823/Clarendon text [memory]. The primary text is not on an allowed host (Gutenberg search: "No records found"). |
| b | 11:241 | **“something it is like”** (Nagel) | CORRECT | [WP] https://en.wikipedia.org/wiki/What_Is_It_Like_to_Be_a_Bat%3F : "an organism has conscious mental states if and only if there is something that it is like to be that organism—something it is like for the organism." |
| c | 11:372-374 | Three Laws (no quotation marks, but presented as the Laws) | 1st law CORRECT; 2nd and 3rd IMPRECISE | [WP] https://en.wikipedia.org/wiki/Three_Laws_of_Robotics (citing *I, Robot*, 1950, p. 40, as an "exact transcription"): "1. A robot may not injure a human being or, through inaction, allow a human being to come to harm. 2. A robot must obey the orders given it by human beings except where such orders would conflict with the First Law. 3. A robot must protect its own existence as long as such protection does not conflict with the First or Second Law." |
| d | 11:469 | “can it think?” (Turing) | CORRECT as a scare quote of Turing's question | [WP] Computing Machinery and Intelligence: Turing's paper "considers the question 'Can machines think?'" |
| e | 11:297 | Frankenstein: “I was benevolent and good; misery made me a fiend. Make me happy, and I shall again be virtuous.” | CORRECT | https://www.gutenberg.org/cache/epub/84/pg84.txt : "I was benevolent and good; misery made me a fiend. Make me happy, and I shall again be virtuous." |
| f | 07:154, 583, 597 | “Can machines think?” (Turing) | CORRECT | [WP] as in (d); Turing proposes to "replace the question by another, which is closely related to it and is expressed in relatively unambiguous words." |
| g | 07:575-589 | Turing's prediction (no quotation marks) | CORRECT in substance | [memory] Turing 1950: in about fifty years an average interrogator "will not have more than 70 per cent chance of making the right identification after five minutes of questioning". |
| h | 07:774 | Searle's target: the claim that “the mind is a computer program” | IMPRECISE: not Searle's formulation | [WP] https://en.wikipedia.org/wiki/Chinese_room : "Searle's original formulation was: 'The appropriately programmed computer really is a mind, in the sense that computers given the right programs can be literally said to understand and have other cognitive states.'" (Searle 1980, p. 1). Searle's 1990 *Scientific American* title was "Is the Brain's Mind a Computer Program?" |
| i | 07:792 | **Searle's counter**: “Memorize the rules and do it in your head—still no understanding.” | WRONG as a quotation (a paraphrase in quotation marks) | [WP] Chinese room: "he asks what happens if the man memorizes the rules and keeps track of everything in his head? ... Searle argues that if the man does not understand Chinese then the system does not understand Chinese either". 11_robot_rights.qmd:531 already words this correctly without quotation marks. |
| j | 07:245, 630 | Lovelace | see item 9 | |

Fixes:
- 11_robot_rights.qmd:373
  - Current: `2. A robot must obey orders given by human beings, except where such orders conflict with the First Law.`
  - Proposed: `2. A robot must obey the orders given it by human beings except where such orders would conflict with the First Law.`
- 11_robot_rights.qmd:374
  - Current: `3. A robot must protect its own existence, except where such protection conflicts with the First or Second Law.`
  - Proposed: `3. A robot must protect its own existence as long as such protection does not conflict with the First or Second Law.`
- 07_ai.qmd:774
  - Current: `**Searle's target**: The claim that “the mind is a computer program”—that running the right software is sufficient for mentality.`
  - Proposed: `**Searle's target**: The claim that “the appropriately programmed computer really is a mind”—that running the right software is sufficient for mentality.`
- 07_ai.qmd:792
  - Current: `**Searle's counter**: “Memorize the rules and do it in your head—still no understanding.”`
  - Proposed: `**Searle's counter**: Let the person memorize the rules and do it all in their head — still no understanding.`

No Nagel, Bentham or Asimov quotations appear in 07_ai.qmd.

---

## Summary of required changes (by priority)

1. 03:677: Red Lion was 7-0, not 8-0 (Douglas did not participate; Fortas's seat was vacant).
2. 10:192-202: correct Ord's table (no 0.03% row; total about 1 in 6, about 17%).
3. 10:675-677: Kargu-2 quotation splices in "no human was in-the-loop" and claims "first".
4. 10:243 and 10:1026, and the credits file: the 1.5-minute clock face is by RicHard-59, not Ryanicus Girraficus. An 85-second version by Freedoxm is available.
5. 12:137: the "Features of Play" list is Caillois's, not Huizinga's.
6. 02:1029-1033: the Berlin "quotation" is not Berlin's; also 02:1099.
7. 01:25-27: cold-open Phaedrus has unmarked omissions.
8. 07:792 and 07:774: Searle paraphrases are in quotation marks.
9. 11:373-374: Asimov's 2nd and 3rd Laws are paraphrased.
10. 07:630: "we're" should be "we are" (Lovelace).
11. 12:269, 12:1045: Suits defines "playing a game", not "a game"; 12:670: drop the quotation marks on the McGonigal gloss.
12. Optional: 01:1178 (Brand), 03:322 and 01:846 (Mill on truth), 03:617 (concurring), 06:351 (delisting framing).

Verified CORRECT: your Mill "later label" wording (01:845, 01:890, 03:318, 03:1135); Holmes's *Abrams* wording; the Whitney block quote and the 03:607 bullet; Marx "have ever been"; the Phaedrus box at 01:318-326; the Google Spain wording (paras 93-94); Lovelace Note A and the first two sentences of Note G; Bentham; Nagel; Turing's "Can machines think?"; the Frankenstein quote; Doomsday Clock settings for 2023-2026.
