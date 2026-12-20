---
name: pyramid-structure
description: >-
  Organises an argument as one governing answer, a few supporting arguments and
  the evidence under each. Use when the user says "my argument is all over the
  place", "structure my thinking", "I have lots of points, what's the message",
  or wants the reasons behind a recommendation laid out. Not for breaking down
  an open question not yet answered (use issue-tree), for the
  situation-complication opening (use scqa-storyline) or for auditing a finished
  list (use mece-check).
---

# Pyramid structure

A good pyramid can be cut at any level and still make sense: the top alone is the
message, the top two levels are the briefing, the rest is proof. Each box is a
sentence that could be disputed.

## Inputs

- The raw material: notes, findings, draft text, or a list of points.
- The question being answered and the reader.
- The answer, if the user has one. If not, propose one from the material and label it
  provisional.
- Ask at most three blocking questions.

## Steps

1. List every point as a full sentence with its evidence status.
2. Write the governing answer: one sentence that replies to the question and takes a
   side.
3. Group points from the bottom up. For each group, write the sentence that the group
   proves. That sentence is the parent; "there are three issues" is not one.
4. Settle two to four arguments directly under the answer (five at most).
5. Give each group one logic and say which:
   - **parallel** (inductive): same kind of items, nameable by one plural noun
     (reasons, actions, risks, segments);
   - **chain** (deductive): premise, premise, therefore.
   Prefer parallel at the first level: a chain fails entirely if the reader rejects
   one link. Use a chain when the logic truly depends on each step.
6. Do not mix "why" children and "how" children under one parent. Each child answers
   the one question its parent raises.
7. Order each group on purpose: time, structural parts, or importance.
8. Stress the structure. Remove one argument at a time. If the answer collapses, mark
   it load-bearing and check its proof first. If the reader would be just as convinced
   without it, merge or drop it. In a parallel group no single reason is usually
   necessary on its own; keep each one that adds independent support.
9. Run the numbers. If arguments quantify parts of a total in the answer, add them;
   they must reconcile without double counting. Recompute percentages and check that
   the same quantity has the same value everywhere.
10. Park points that fit nowhere. Do not force them in and do not delete them silently.

Tag every number [sourced: origin], [assumption: reasoning] or [unknown]. A branch
resting only on assumptions or unknowns is marked "not yet proven". Never write a
supporting fact to fill an empty branch.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Question: {question}
Answer: {governing sentence}

1. {argument as a sentence}            [parallel | chain] [load-bearing?]
   1.1 {sub-argument or evidence} [sourced | assumption | unknown]
   1.2 {...}
2. {argument}
   2.1 {...}
   2.2 {...}
3. {argument}
   3.1 {...}
   3.2 {...}

Key line read alone: {answer} because {1}, {2} and {3}.
Parked points: {point} - {why it does not fit}
Proof still needed: {branch} - {analysis or data}
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every node is a sentence with a verb; no label such as "Financials".
- [ ] No parent has a single child, and no group exceeds five.
- [ ] Each parallel group can be named by one plural noun.
- [ ] Each parent follows from its children alone, without outside material.
- [ ] "Answer because 1, 2 and 3" reads as a convincing sentence.
- [ ] Quantities reconcile across levels, with the calculation shown.
- [ ] Every input point is used, parked or listed as removed with a reason.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **The story of the work**: we gathered, we analysed, we concluded. Readers want the
  conclusion and its grounds, not the route.
- **Filing cabinet.** Groups called Market, Finance, Operations sort by department and
  assert nothing.
- **Empty summary**: "several factors explain the decline" adds no information above
  its children.
- **Evidence promoted to argument** because it was hard to obtain.
- **Same reason twice** under different words, which inflates apparent support.
- **Unanswered objection**: the strongest counter-argument appears nowhere. Put it in a
  risk branch or beside the argument it threatens.
