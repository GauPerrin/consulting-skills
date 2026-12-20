---
name: value-chain
description: >-
  Breaks a business into its activities, attaches cost, value and performance to each, and locates where margin is made or lost and what to fix, keep or outsource. Use when the user asks "where does our cost come from", "where do we create value", "why is our margin lower", "what should we do in-house versus outsource" or "map our operations end to end". Not for industry-wide profit pools and power (use five-forces), rival scorecards (use competitor-benchmark) or organisation design (use operating-model).
---

# Value chain

A good analysis accounts for the whole cost base activity by activity, shows which activities customers pay for, and ends with a few decisions backed by drivers.

## Inputs

- Business or product line, year, and the margin or cost question.
- Cost data (accounts, headcount by function) and revenue.
- What customers buy on, with any evidence.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Define activities as verbs on an output** ("assemble units", "acquire customers"), not departments. Use 6 to 10 primary activities specific to this business, plus support activities (infrastructure, people, technology, procurement). Replace the textbook generic chain; a software, bank or hospital chain looks different.
2. **Allocate cost** so that activities sum to the total operating cost. Include purchased inputs, labour and depreciation where material; a cost-of-capital charge is not in the accounts, so show it apart, outside the reconciliation. State allocation keys (headcount, time, volume). Tag each figure **[sourced]**, **[assumption]** or **[unknown]**. A calculated figure takes the weakest tag among its inputs.
3. **Reconcile**: the activity total must match the accounts within 5% (working default), over or under. Show the unallocated or over-allocated residual; above 5%, fix the mapping before concluding.
4. **Name the cost driver** of each major activity (volume, complexity, variants, utilisation, location, rework). Cost without a driver offers no lever.
5. **Rate value to the customer**: does it drive a buying criterion (differentiating), is it required to compete (necessary) or neither (questionable)? Cite the evidence.
6. **Benchmark** the largest activities against a peer, internal unit or standard, with unit costs. No comparator means "performance unknown", not "fine".
7. **Look at linkages**: cost created in one activity and paid in another (design complexity paid in service, sales promises paid in operations). The biggest levers often sit here and vanish in a box-by-box view.
8. **Decide per activity**:
   - differentiating and strong: invest and keep in-house;
   - differentiating and weak: fix;
   - necessary and above benchmark cost: redesign, share or outsource;
   - necessary and at or below benchmark: keep, no project;
   - performance unknown: measure before deciding;
   - questionable: reduce or stop, after checking compliance and dependencies.
   Outsource only after checking supplier market depth, switching cost, knowledge loss and transaction cost.
9. **Size the levers** with arithmetic, showing annual run-rate value and one-off cost separately and avoiding double counting.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
SCOPE: <business, year> | QUESTION:
ANSWER: <where margin is made or lost, and the main lever>

CHAIN: activity 1 > activity 2 > ... | support:

| Activity | Cost | % total | Cost driver | Value: diff./necessary/questionable | vs comparator | Tag |
| Residual | | | | | | |
| Total (= accounts) | | 100% | | | | |

LINKAGES: <cause activity, paying activity, size>

| Activity | Decision: invest/keep/fix/redesign/share/outsource/reduce/stop/measure | Lever | Run-rate value per year [tag] | One-off cost [tag] | Risk |
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Activities are verbs and specific to the business.
- [ ] Costs plus residual equal the accounts total; percentages sum to 100.
- [ ] Residual is 5% or less in absolute value, or the gap is declared and conclusions are provisional.
- [ ] Each activity above 10% of cost has a named driver.
- [ ] Value ratings cite customer evidence or are marked assumption.
- [ ] At least one linkage was examined.
- [ ] Each decision follows from the value rating and performance.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- A decorative arrow diagram with no cost on it.
- Relabelling the org chart.
- Ignoring overheads and support activities that hold much of the cost.
- Outsourcing a differentiating activity because it is expensive.
- Summing levers that act on the same cost.
