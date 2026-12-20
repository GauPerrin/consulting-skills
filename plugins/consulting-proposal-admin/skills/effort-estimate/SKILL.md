---
name: effort-estimate
description: >-
  Estimates days by role and phase for an engagement and converts them to fees using rates the user provides, with margin checks and options. Use when the user asks "how many days is this", "price this mission", "build the staffing plan", "budget the proposal" or "chiffrage". Not for setting a product's price (use pricing-strategy), an investment decision (use business-case) or writing the offer (use proposal-writer).
---

A good estimate is built from tasks, can be challenged line by line and states what it excludes.
Rates, discounts and margin targets belong to the firm: they are inputs, never guesses.

## Inputs

- Phases and deliverables.
- Roles available and their day rates, cost rates and margin floor if the margin matters.
- People per role, their availability in days per week, and the duration of each phase.
- Contract type (fixed fee or time and materials), travel and expense rules.

## Steps

1. Break each phase into tasks with a deliverable. Estimate days per role and per task.
2. Add time people forget: management, quality review, steering meetings, client waiting,
   travel, handover. Show each as its own line.
3. Add contingency as its own line, in days by role, with its reason, and say whether it is
   billed. Under a fixed fee the firm carries the overrun; under time and materials the client does.
4. Check load phase by phase, not only on average: days / weeks / people must not exceed the
   availability stated, contingency included. If availability is not given, show the days per
   person per week required and mark the check not testable.
5. Fees = sum of billed days x rate, before tax, with expenses shown apart. Recompute totals by
   row and by column; they must match.
6. If cost rates are given, margin = (fees - cost) / fees. Cost covers every planned day, billed
   or not, contingency included, plus expenses not billed on top (expenses billed on top stay out of
   both). Below the floor, say so and show what would fix it: scope, role mix or an approval.
7. Show two options that change scope, not the unit price. In a formal tender, put them in the
   offer only if it allows options or variants. Cost rates and margin never go to the client.

## Output format

```
EFFORT ESTIMATE - [engagement] - [fixed fee | time and materials]
| Phase / task | Deliverable | Role A d | Role B d | Total d | Tag |
Contingency: x days by role, billed | not billed, because ...
Totals by role; days per person per week, by phase
Fees before tax: role x days x rate [rates: provided by user | placeholder]
Expenses: billed on top | included in the fee | none, with amount or basis
Assumptions and exclusions
Options: smaller scope | larger scope
--- INTERNAL, DO NOT SEND ---
Margin: x% vs floor y% (only if cost rates given)
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Row totals and column totals agree, contingency included.
- [ ] No rate or margin target was invented.
- [ ] No phase loads anyone above stated availability, or the check is marked not testable.
- [ ] Cost rates and margin appear only in the internal block.
- [ ] Management and review time appear as lines.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- A top-down total spread backwards over tasks.
- Forgetting reviews and steering committees.
- Cutting days to hit a budget while keeping the same scope.
- A senior role planned at a volume no senior can give.
