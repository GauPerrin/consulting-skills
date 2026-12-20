---
name: recommendation-deck
description: >-
  Builds the storyline and page-by-page plan of a multi-slide deck that asks an audience to
  decide something. Use when the user says "I need a deck for the steering committee",
  "turn our analysis into a presentation", "structure my board slides", "ghost deck". Not
  for a one-page summary (use executive-summary), a written memo (use decision-memo), only
  the opening narrative (use scqa-storyline) or reviewing a finished deck (use
  deck-quality-check).
---

# Recommendation deck

A good deck gets a decision. The answer appears early, each page proves one link of the
argument, and the pages that are missing evidence are visible before anyone draws them.
The deliverable is a plan (a ghost deck), not decorated slides.

## Inputs

- The decision requested, who takes it, and by when.
- The recommendation, or the leading hypothesis (label it as such).
- Evidence in hand, with sources. Meeting length and whether pages are pre-read.
- Ask at most three blocking questions; decision-maker and decision come first.

## Steps

1. Write the governing answer in one sentence: who should do what, to achieve what, by
   when. "The company should consider its options" is not an answer.
2. Write the ask: the exact approval, budget, people or mandate. No ask means it is an
   update, so say so.
3. Choose the order. Answer first by default. Build up to the answer only when the audience
   is likely to reject it before hearing the reasons.
4. Set 2 to 4 supporting arguments that are non-overlapping and together sufficient. Test:
   delete one; if the decision is still obvious it was padding; if all hold and the decider
   could still say no, one is missing.
5. Cover what deciders ask: why act now, why this option over the alternatives (including
   doing nothing), what it costs and returns, what could go wrong, what happens Monday.
6. Plan pages: one claim per page, headline written as a sentence, the exhibit needed, the
   data, its status (in hand, to get, assumption). As an adjustable working default, leave
   half the slot for discussion and plan one main page per 2 to 3 minutes of the other
   half. The rest goes to backup.
7. Run the headline test: headlines alone, in order, must make the case.
8. Tag every figure [sourced] (source), [assumption] (reasoning) or [unknown]. Recompute
   totals and returns (each takes the weakest tag among its inputs), and confirm the same
   figure matches everywhere. Flag any argument that rests only on assumptions.
9. Name the two strongest objections and the page that answers each.

Write in the user's language, with French typography for French.

## Output format

```
Decision requested: [...]  Decider: [...]  Date: [...]
Governing answer: [one sentence]
Arguments: 1 [...] 2 [...] 3 [...]

| Page | Headline | Exhibit | Data needed and source | Status |
|------|----------|---------|------------------------|--------|
| 1 | [summary with answer and ask] | | | |
| last | [next steps: actions, owners or [unknown], dates; same ask as page 1] | | | |

Backup: [pages and the question each answers]
Objections: [objection -> page]
Critical gaps: [what, who can provide it, effect on the answer if unfavourable]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] The answer and the ask appear by page 2, or the reason for delaying them is stated.
- [ ] Every page supports an argument or answers a question in step 5, or is summary, next
  steps or backup.
- [ ] Headlines read in order make the case without the exhibits.
- [ ] At least one real alternative and "do nothing" are addressed.
- [ ] Every figure is tagged, and repeated figures agree.
- [ ] Each page has a data status; no "to get" page is written as if proven.
- [ ] The final page names actions, owners and dates.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- The deck retells the project in the order the work was done. Diligence goes in backup.
- A "current situation" section of ten pages the audience already knows.
- Arguments that are topics ("market", "finance", "organisation") instead of reasons.
- Straw-man alternatives chosen so the preferred option wins.
- Benefits shown in full, costs without one-off items, ramp-up time or internal effort.
- Exhibits drawn before the storyline, then kept because they took time.
- Headlines that assert what the listed data cannot show.
- An ask that appears only verbally, or differs between the first and last page.
