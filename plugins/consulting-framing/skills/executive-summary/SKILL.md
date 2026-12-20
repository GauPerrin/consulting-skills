---
name: executive-summary
description: >-
  Condenses an existing report, deck or analysis into one page that leads with the
  answer and stands alone. Use when the user says "summarise this for the board",
  "give me the exec summary", "one-pager of this report", or "my boss will only
  read the first page". Not for a standalone memo seeking a decision (use
  decision-memo), for building the slide storyline and pages (use
  recommendation-deck) or for merging several research sources (use
  research-synthesis).
---

# Executive summary

A good executive summary lets a reader who never opens the document take the same
position as one who read it all. It states what the document concludes, why, at what
cost or risk, and what happens next. It is not a tour of the sections.

## Inputs

- The full document or analysis. If only part is available, say which part was read.
- Who reads it and what they are expected to do; assume a busy senior reader who has
  not followed the work if not told.
- Ask at most three blocking questions.

## Steps

1. Read the whole source before writing. Find the conclusion; it is often near the end
   or in the appendix, not where the introduction promises it.
2. Write the answer in one sentence: what should be done or what is true, with the
   decisive number. If the source reaches no conclusion, say so and summarise what is
   established and what is missing. Do not invent a recommendation the document does
   not make; offer one below the page, outside it, labelled as yours.
3. Choose two to four supporting arguments, by weight in the decision rather than by
   space in the source. Each opens with a full-sentence claim in bold, then one to
   three lines of proof.
4. Carry over what a reader would feel misled to discover later: main risk, key
   condition, cost, the assumption the answer is most sensitive to, any dissent.
5. State the ask or next step: who, what, by when. If the source gives none, write
   "no action requested".
6. Cut method, background the reader knows, and adjectives that stand in for numbers
   ("significant", "substantial").
7. Keep it to one page, at most about 400 words [working default, adjust to the
   reader's format]. Shorter is fine when the source is short; never pad.
8. Reconcile. For every number and claim in the summary, note where it is in the
   source. Recompute totals and percentages. If the source contradicts itself, report
   the conflict to the user instead of picking a value silently.

Every number keeps the source's status: [sourced: page or section] in the trace table,
[assumption: reasoning] where the source assumes it, [unknown] where it is missing.
On the page itself, mark assumptions and unknowns visibly; locations go in the trace.

## Output format

Write in the user's language, headings included; in French,
apply French typography. The page is what gets forwarded; the
trace table is for the author.

```
{Title that states the conclusion}

{Answer: one or two sentences with the decisive figure}

Context: {at most two sentences: the question and why now}

**{Argument 1 as a full sentence}** {proof}
**{Argument 2}** {proof}
**{Argument 3}** {proof}

Risks and conditions: {what must hold; what could overturn this}
Decision or next step: {who} - {what} - {by when}

--- not part of the page ---
Trace
| Statement or number | Where in the source | Status |
Left out deliberately: {items the author might expect, with reason}
Problems found in the source: {inconsistencies, unsupported claims, or none}
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] The first two lines give the answer without any preamble.
- [ ] Reading only the title, answer and bold sentences yields a complete argument.
- [ ] The page is within 400 words; count them.
- [ ] Every figure appears in the trace and matches the source exactly.
- [ ] Nothing on the page is absent from the source.
- [ ] The main risk and the ask (or "no action requested") are present.
- [ ] No sentence starts by describing the work ("this report analyses",
      "we then looked at").
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Table of contents in prose.** It tells the reader what was studied, not what was
  found.
- **Suspense.** The conclusion sits in the last line, after the context.
- **Upgraded certainty.** "Could save" in the body becomes "will save" on the page.
- **Proportional compression**: every section gets a sentence, so the decisive point
  weighs the same as a minor one.
- **Orphan terms**: acronyms and project code names a new reader cannot decode.
- **New material.** A fresh idea slipped into the summary has no support behind it.
