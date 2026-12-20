---
name: action-titles
description: >-
  Writes or repairs slide headlines so each states the page's conclusion and the titles read
  in order tell the whole argument. Use when the user says "fix my slide titles", "give this
  chart a headline", "my titles just say Market Overview", "make the titles tell the story".
  Not for body text or bullets (use slide-copy-editor), planning a deck from scratch (use
  recommendation-deck) or a whole-deck review (use deck-quality-check).
---

# Action titles

A good title is the one sentence the reader should repeat after seeing the page: a claim,
supported by what is on the page, short enough to read in one breath. Someone reading only
the titles, in order, should get the recommendation and why.

## Inputs

- For each page: the content (data, bullets, exhibit) and the current title if any.
- The answer the deck argues for, and who reads it.
- If the page content is missing, ask for it. A title written from a topic alone is invented.
  Ask at most three blocking questions; otherwise state assumptions.

## Steps

1. For each page, list what the content actually shows: the largest gap, the trend, the
   exception. Then ask what it means for the decision. The title is that second thing.
2. Draft a full sentence with a subject and a verb. Limits (adjustable working default):
   15 words and 2 lines. A title that needs more usually carries two claims, so split the
   page or demote one.
3. Set claim strength to the evidence: "causes" needs a mechanism or test, "will" needs a
   forecast with stated assumptions, "most" needs a count above half. Otherwise write
   "coincides with", "could", "several".
4. Check every number in the title against the page: same value, unit, period, base and
   rounding. Recompute percentages and differences. "Up 20 points" and "up 20%" are
   different claims.
5. Tag each figure in the title report as [sourced] (with source), [assumption] (with
   reasoning) or [unknown]. A calculated figure takes the weakest tag among its inputs.
   Never add a figure the page does not support.
6. Read all titles in sequence, without the pages. Mark every jump, repeat and
   contradiction, and fix it by rewriting, reordering or declaring a missing page.
7. Keep the user's language. For French, apply French typography (espace insécable before
   : ; ? ! and %, comma as decimal mark).

Decision rules:
- Pages that exist only to be looked up (methodology, data tables) may keep a descriptive
  title; say so instead of forcing a claim.
- If the page supports no conclusion, do not polish. Report "no so-what yet" and name the
  comparison or data that would produce one.
- If the content contradicts the title the user wants, show the contradiction.

## Output format

```
| # | Current title | Proposed title | Proof on the page | Flag |
|---|---------------|----------------|-------------------|------|
| 1 | [old]         | [new]          | [element that proves it] | [ok / weak proof / split / no so-what / contradicted / lookup page] |

Titles read in sequence:
1. [title]
2. [title]

Gaps in the argument: [missing step, or "none found"]
Figures: [value, tag, source or reasoning]
Alternatives (only for flagged pages): [one other wording]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every title has a verb and states a claim someone could disagree with (pages flagged
  "lookup page" or "no so-what" excepted).
- [ ] Every title is 15 words or fewer, or the exception is explained.
- [ ] Each title points to a specific element on its page that proves it.
- [ ] Every number in a title matches the page after recalculation.
- [ ] No title joins two claims with "and" or "while" when either could stand alone.
- [ ] The titles read in sequence reach the stated answer, or each gap is listed.
- [ ] No two titles say the same thing.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Topic label with a verb added: "Revenue shows several trends". Still says nothing.
- Chart narration: "Sales by region from 2022 to 2025". Describes the axes, not the point.
- Action plan disguised as finding: "Launch in the south" above a page that only sizes the
  south. The page proves attractiveness, not that the company should launch.
- Stronger than the data: a single survey of a few respondents titled "Customers want X".
- Cherry-picked headline: true for one segment, false for the total. Name the scope.
- Adjectives in place of magnitude: "significant growth". Give the figure and the base.
- Every title the same template ("X drives Y"), which hides which pages matter most.
