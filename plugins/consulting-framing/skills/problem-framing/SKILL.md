---
name: problem-framing
description: >-
  Turns a vague request or brief into one decidable question with its owner,
  deadline, scope and success criteria. Use when the user says "help me frame
  this", "what are we actually trying to solve", "my boss wants a strategy for X",
  "scope this engagement", or pastes a fuzzy brief. Not for breaking a settled
  question into sub-questions (use issue-tree), proposing testable answers (use
  hypothesis-map) or profiling the readers (use audience-brief).
---

# Problem framing

A good frame lets two people on the team work separately and still answer the same
question. It names who decides, by when, between which actions, and what would
count as success. It fits on one page and contains no analysis yet.

## Inputs

- The request in the requester's own words (brief, email, meeting note).
- Whatever is known about the decision: owner, date, baseline, target, constraints.
- Ask at most three blocking questions. The usual three, in this order: who decides,
  what they will do differently depending on the answer, and by when. Everything else
  becomes a labelled assumption and the frame is delivered anyway.

## Steps

1. Quote the original request verbatim. The distance between it and the final question
   is what the requester needs to approve.
2. Name at least two different actions the decision owner could take once answered.
   If only one action is possible, this is an implementation brief, not a question:
   say so and frame the "how" instead, recording the choice as a given.
3. Strip smuggled solutions. A tool, vendor, hire, reorganisation or acquisition inside
   the question ("how do we roll out a CRM") goes up one level to the objective ("how
   do we raise repeat sales") unless the owner has already decided it; then list it
   under Givens.
4. Set the altitude. Write one version broader (why do we want this) and one narrower
   (how would we do it). Keep the widest version the owner has authority to decide
   within the deadline. Show the two rejected ones.
5. Quantify the gap: baseline, target, date. Then run the arithmetic:
   gap = target - baseline, and required annual rate =
   (target / baseline) ^ (1 / years) - 1. Compare with the historical rate if known.
   A required rate far above history is a finding to raise now, not after the study.
   If the measure can be zero or negative, state the absolute change only. If it is
   itself a ratio or percentage (margin, churn, share), state the change in
   percentage points per year, not a compound rate: 8% to 12% margin is +4 points.
6. Write one question, with one verb of choice or cause. An "and" joining two
   decisions means two frames; say which one gates the other.
7. Set up to three success criteria the owner would use to accept the answer, each
   with a measure or an observable test.
8. Bound the scope on the dimensions that apply: business units, geographies,
   customers, products, time horizon, levers. Each "out" item gets a reason.
9. State the default: what happens if no answer arrives by the date. If the default
   is acceptable to everyone, tell the user the work may not be worth doing.

If the request already holds an owner, a date and a clear yes/no, do not inflate it:
deliver the question, the success criteria and the scope in a few lines, and drop the
template lines that would be empty or restate the request.

Tag every number [sourced: origin], [assumption: reasoning] or [unknown]. Never fill
a missing baseline or target with a plausible value.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Key question: {one sentence ending in a question mark}
Original request: "{verbatim}"

Decision owner: {name or role}      Decides by: {date}
Options open to them: {action A} / {action B} / {others}
Default if unanswered: {what happens}

Situation: {up to 3 bullets of agreed facts}
Gap: {baseline} -> {target} by {date}; required {rate or change} vs history {rate}

Success criteria
1. {criterion} - measured by {test}

In scope: {items}
Out of scope: {item} - {why}
Givens and constraints: {decisions already taken, budget, legal, people}

Framings considered and rejected: {broader} - {why}; {narrower} - {why}
Assumptions to confirm: {assumption} - {what changes if wrong}
Open questions: {max 3, each with who can answer}
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] The key question is one sentence, ends with "?", and could not be a slide title
      for a topic ("digital strategy").
- [ ] It contains no solution, unless that solution is listed under Givens.
- [ ] Two or more distinct actions are listed for the owner.
- [ ] Owner and date are filled, or marked [unknown] and listed as open questions.
- [ ] The gap arithmetic was recomputed and its units match.
- [ ] Each success criterion can be judged pass or fail at the end of the work.
- [ ] No more than three open questions.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Topic posing as question.** "Improve customer experience" can be worked on forever
  because nothing answers it.
- **The requester is not the decider.** A manager relays a director's wish; frame for
  the director and flag that the framing needs their confirmation.
- **Symptom framed as problem.** "Reduce call volume" when calls rise because invoices
  are wrong. If the cause is unknown, ask a "why" question first.
- **Success defined as delivery.** "Have a roadmap by June" measures the study, not
  the business result.
- **Scope with no exclusions.** If nothing is out, the scope has not been set.
