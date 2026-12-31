# Lecture edit plan, Spring 2027

Status: **approved Dec. 31, 2026.** Lectures 7 and 8 are written; the rest are
next. Dates and figures marked † come from web
summaries read on Dec. 31, 2026, and get checked against the original source
when the slide is written.

## Rules for every edit

1. **It goes on a slide.** The slide carries the idea, the case and the
   question. Speaker notes and the chapter page only add depth.
2. **One lecture, one week.** New slides are paid for by cuts, so no lecture grows.
3. **Cut slides are not lost.** "To chapter" means the text stays on the chapter
   page and leaves the deck.
4. **Quiz follows lecture.** Any quiz question resting on a cut slide is replaced.
5. Each new slide gets alt text and passes the overflow and accessibility checks.

| Lecture | Taught | Slides now | Added | Cut | After |
|---|---|---|---|---|---|
| 6 Privacy, security, hacking | Feb 22 | 60 | 8 | 8 | 60 |
| 7 AI, bias and fairness | Mar 15 | 61 | 12 | 12 | 61 |
| 8 Work and AI agents | Mar 22 | 56 | 10 | 10 | 56 |
| 10 AI safety (agent follow-up) | Apr 12 | 54 | 2 | 2 | 54 |
| 12 Games and VR | Apr 26 | 51 | 5 | 4 | 52 |

Lectures 1–5, 9 and 11 get small edits only (last two sections).

---

## Lecture 7: new part, "When AI Decides About People"

Goes after "Contemporary Definitions" and before "Why AI Definitions Matter."
Today COMPAS is one row in a table; the explanation is only in the notes.

| # | New slide | What is on it |
|---|---|---|
| 1 | Section title | When AI Decides About People |
| 2 | Same résumé, different name | Vote first: would a résumé screener notice the name? Then the result (Wilson & Caliskan, 2024†: white-associated names preferred in most comparisons) |
| 3 | Three things "bias" can mean | Statistical error; inherited social pattern; unfair outcome. One example of each |
| 4 | Where bias gets in | Diagram: goal → data → design → use → feedback, with one failure at each step |
| 5 | COMPAS: what ProPublica found | Table: people who did *not* reoffend but were rated high risk, about 45% of Black and 23% of white defendants |
| 6 | COMPAS: what the vendor answered | The same score meant the same risk for both groups. Both claims are true |
| 7 | Why you can't have both | Worked example with 100 people in each group: if reoffense rates differ, equal calibration and equal error rates conflict |
| 8 | What makes it wrong? | Discriminatory intent vs. discriminatory effect; consequentialist, Kantian and Rawlsian answers |
| 9 | Health care: the wrong target | Obermeyer et al. (2019): cost stood in for need, so sicker Black patients were passed over |
| 10 | Hiring: *Mobley v. Workday* | Can the software maker be liable, not just the employer? Still pending; class hearing set for Mar 9, 2027† |
| 11 | What can be done | Why deleting race fails (proxies); audits, better targets, appeals, or not using the tool. Law: Colorado narrowed its AI law, effective Jan 1, 2027† |
| 12 | You Be the Judge: the county's risk tool | Choose which fairness measure to satisfy, then explain it to the group that loses |

**Cut (12):** to chapter: both Key Figures slides, Ada Lovelace profile, Hard
Problem and AI, Chalmers (Lecture 11 teaches both), Other Modern Views, Implications for AI
Research. Drop: the two Transition slides. Merge: Dennett's Functionalism into
Systems Reply; Enveloping and How AI Succeeds Differently into the other two
Floridi slides.

**Quiz:** replace questions 3, 8, 13 and 19 (dates and names) with four on
bias; keep 15 (COMPAS).

## Lecture 8: new part, "When the AI Acts"

Goes after Part III, "How Might AI Transform Work?"

| # | New slide | What is on it |
|---|---|---|
| 1 | Section title | When the AI Acts |
| 2 | From answering to acting | Chatbot vs. agent, side by side: what it does, what can go wrong, who notices |
| 3 | How an agent works | Diagram: goal → plan → use a tool → check → repeat, marking where a person can step in |
| 4 | What the evidence shows | Workers 22–25 in the most exposed jobs: employment about 19% below where it would have been (Stanford, Aug. 2026†). Mostly less hiring, not layoffs. No economy-wide displacement. The authors do not claim proof of cause |
| 5 | The missing first rung | If agents do the beginner's work, how does anyone become an expert? Aristotle and MacIntyre applied |
| 6 | What may you hand over? | Sort six tasks: booking travel, rejecting an applicant, firing someone, an apology, a medical order, an essay |
| 7 | Argument: you delegate, you answer for it | Standard form, plus the objection that nobody could foresee or control the act |
| 8 | Who answers for it? | User, employer, developer, "the AI." California's AB 316 bars the defense that the AI did it on its own† |
| 9 | Agents can be tricked | Hidden instructions in a web page or email; the fixes are limited access, approval steps and logs |
| 10 | You Be the Judge: the refund agent | An agent refunds \$40,000 to scammers. Divide responsibility and choose one safeguard |

**Edit in place:** Job Replacement leads with the evidence above, not the
2017 forecast. The Augmentation slide puts the independent Copilot findings on
the slide, not only in the chapter.

**Cut (10):** to chapter: Arendt profile, Power Loom, *WALL-E*, *Metropolis /
Modern Times*, Balancing Values. Drop: the Transition slide. Merge: Why This
Distinction Matters, Utilitarian Complications, Deontological Complications, and
Lovelace's Objection Revisited, each into the slide before it.

**Quiz:** replace 7 (2017 forecast), 10 (Jacquard), 12 (Arendt's biography)
and 13 (truck count) with four on agents and entry-level work.

## Lecture 10: agents, one step further

| New slide | What is on it |
|---|---|
| Same failure, two scales | The refund agent beside the 2026 lab incidents: what is the same, what is not |
| Meaningful human control | Approve each step / watch and interrupt / review afterward, applied to a weapon, a hospital and an office agent |

**Cut (2):** the two Doomsday Clock slides become one, and Torres merges into TESCREAL.
**Must wait:** the new Clock setting is announced Jan 26, 2027. Update this
slide, the chapter and the quiz that week.

## Lecture 6: ethical hacking and surveillance now

The syllabus titles this lecture "Surveillance, Security, and Ethical Hacking,"
but no slide covered hacking. **Status: written (Dec. 31, 2026).** The exam slides
use this course's own two-camera proctoring as the case.

| # | New slide | What is on it |
|---|---|---|
| 1 | Section title | Hacking for Good? |
| 2 | Three hackers, one skill | Malicious, authorized, and uninvited-but-helpful. What separates them: permission, purpose or result? |
| 3 | You found a flaw. Now what? | Tell everyone / tell the maker with a deadline / say nothing: who is protected by each |
| 4 | What the law says | The Computer Fraud and Abuse Act, *Van Buren* (2021), and the Justice Department's 2022 policy of not charging good-faith research. A policy, not a law; private lawsuits remain possible |
| 5 | You Be the Judge: the student who found the hole | A student gets into the college's grade system, changes nothing and reports it. Discipline, thank or both? |
| 6 | Section 702 | Collects foreigners' messages, sweeps in Americans', searchable without a warrant. Congress voted in Dec. 2026 to extend it to June 2027 without a warrant rule† |
| 7 | Cameras that read your plate | Flock's shared network, immigration searches against local rules, cities canceling†; link to *Carpenter* and *Chatrie* |
| 8 | Watching you take this exam | Two cameras during an exam: apply contextual integrity and fairness to a practice students know |

**Cut (8):** merge three history slides (1970s–2012) into one (saves 2);
merge the Economic Critique into Skeptical Views; use "Nothing to Hide" once,
not twice (saves 1). To chapter: Other Authoritarian States, Exporting
Authoritarianism, Digital Authoritarianism Lessons, Key Tensions.

**Quiz:** replace 6 (GDPR month), 10 (size of Meta's fine) and 11 (Patriot Act
date) with three on disclosure, hacking law and Section 702.

## Lecture 12: who gets to play, and VR

| New slide | What is on it |
|---|---|
| Who is the game for? | Who appears as a hero, who as an extra. Does representation shape character, or only taste? |
| Harassment as a design problem | About three in four US online players met hate or harassment in 2023; 48% of women reported it over gender (ADL†). Moderation as a choice |
| Gamergate (2014) | What happened, and why it is a case about free speech *and* silencing (Lecture 3) |
| Is harm in VR real harm? | Virtual groping: no body touched, but the user feels present. Chalmers vs. "it's only a game" |
| You Be the Judge: the VR moderator | Set the rule: personal-space bubble, ban or warning |

**Cut (4):** merge Three Benches into the loot-box judge slide; merge How a
Panic Unfolds into The Moral Panic Pattern. To chapter: Vallor's Virtues Applied
to Gaming, Games as the Human Constant.

**Quiz:** replace 11 (Fortnite prize pool), 14 (Suits' university) and 20 (dates).

---

## Already in the chapters, missing from the slides

Each chapter has 4–6 passages students never see in lecture. Most are
biographies and can stay there. These should move onto a slide:

| Lecture | Move onto a slide | Why |
|---|---|---|
| 7 | Watson for Oncology | Quiz question 10 tests it |
| 8 | Warning label for job-loss numbers | Needed to read the new evidence |
| 9 | The externalized-cost argument | It is the chapter's main argument |
| 10 | The paperclip maximizer | The standard example of the thesis on that slide |
| 11 | New companion-chatbot laws | The most current part of the topic |
| 12 | 1954 comic-book hearings | Quiz question 5 tests it |

Each replaces weaker text on an existing slide, so counts do not change.

## Click to reveal, and trimming busy slides

**Status: done for all 12 lectures (Dec. 31, 2026).** Slides that were over 110
words are trimmed or split between slide and chapter, and every deck has
click-to-reveal answers. No slide overflows.

New charts: copyright terms (4), exam flags and privacy timeline (6), COMPAS
errors and the fairness trade-off (7), the METR perception gap (8), the
Australian ban (2), data center electricity (9), the Doomsday Clock and Ord's
risks (10), the moral circle (11). After each January clock announcement, add
one line to `chapters/diagrams/10/clock-history.py` and rerun it.

Good places for a reveal: how a court ruled, what a study found, and the reply
to an argument.

## Essays

Two practice cases on the last slide of Lectures 7 and 8, in the format of the
Essay 2 readings: a fairness trade-off (Lecture 7) and an agent's mistake
(Lecture 8). The real essay prompts should **not** go in this public repository.

## Dates to watch

| Date | What | Where |
|---|---|---|
| Jan 26, 2027 | New Doomsday Clock setting | Lecture 10 and quiz |
| Mar 9, 2027 | *Mobley v. Workday* class hearing† (six days before Lecture 7) | Lecture 7 |
| Mid-April 2027 | New Stanford AI Index is usually out by now | Lectures 7–9 |
| June 17, 2027 | Section 702 extension ends† | Lecture 6, next term |
| Before each lecture | Bitcoin price, AI model table, FDA device count | Lectures 5, 7, 9 |

## Order of work

1. Lectures 7 and 8 together, since Essay 2 depends on both.
2. ~~Lecture 6, which is taught first (Feb 22).~~ Written Dec. 31, 2026.
3. Lecture 10 after the Clock announcement, then Lecture 12.
4. Off-slide passages and practice cases alongside each lecture.
