---
name: vrio-analysis
description: >-
  Tests which of a firm's resources and capabilities give a real, lasting competitive advantage, using value, rarity, imitability and organisation. Use when the user asks "what is our competitive advantage", "what is our moat", "what do we do that others cannot copy", "are our strengths really differentiating" or wants to assess capabilities before a diversification or acquisition. Not for the full internal and external picture (use swot-analysis) or where cost arises across activities (use value-chain).
---

# VRIO analysis

A good analysis is sceptical. Most claimed advantages fail rarity or imitability, and saying so is the value of the exercise. Expect zero to three sustained advantages; more than three signals lenient testing.

## Inputs

- Firm or unit, market and the customers it competes for.
- Candidate resources and capabilities.
- Evidence on competitors. Without it, rarity cannot be judged.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Unpack candidates into testable items.** "Brand" becomes "unaided awareness among target buyers that supports a price premium". "Our people" becomes a specific capability. List 6 to 12, including ones that may be liabilities.
2. **Run the four tests in order** and stop at the first "no".
   - Value: does it, or could it, raise willingness to pay or lower cost? Name the metric and the evidence; capture is tested under Organised.
   - Rare: do few or none of the relevant competitors have an equivalent? Name who does.
   - Inimitable: would copying take years or disproportionate money? Name the mechanism (path dependency, causal ambiguity, social complexity, legal protection, network effects, locked-in assets) and estimate time and cost to replicate. "Hard to copy" alone is a fail. Include substitution: can a rival get the same result another way?
   - Organised: do incentives, processes, pricing and management actually capture it? Show where value leaks.
3. **Classify**: not valuable = disadvantage or neutral; valuable not rare = parity; valuable and rare but imitable = temporary advantage; all of V, R, I = sustained advantage if O is yes, unexploited if O is no.
4. **Cross-check against performance.** A sustained advantage should show in margin, share, retention or price premium. If it does not, either a test was too generous or value leaks; say which.
5. **Test durability** over three to five years: what technology, regulation, departures or rival investment would erode it, and is it held by a few individuals?
6. **Set an action per item**: protect and extend, capture (fix organisation), exploit fast (temporary), maintain at parity cost, divest or repair, or test (unproven).

Answers are Yes / No / Unproven. Unproven stops the sequence like a no, but the result is marked provisional, goes to a validation list and gets the action "test"; never divest on an unproven answer. Tag every fact and number **[sourced]**, **[assumption]** or **[unknown]**; do not invent competitor capabilities.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
UNIT / MARKET / COMPARATOR SET:
ANSWER: <the advantages that hold, or "none proven">

| Resource or capability | V (metric) | R (who else) | I (mechanism, time to copy) | O (leak) | Result | Action |

PERFORMANCE CROSS-CHECK: <expected signature vs observed [tag]>
EROSION RISKS
| Advantage | Threat | Signal | Protective move |
TO VALIDATE: <unproven items and the test>
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each item is specific enough to compare with a named competitor.
- [ ] Every "rare" states who else was checked.
- [ ] Every "inimitable" names a mechanism and a time or cost to copy.
- [ ] Classification follows the V, R, I, O sequence with no exceptions.
- [ ] No unproven answer is treated as yes.
- [ ] Sustained advantages are matched to an observable performance signature.
- [ ] Each item has one action.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Listing management virtues (quality, agility, customer focus) as capabilities.
- Calling something rare without looking at competitors or substitutes.
- Confusing a large past investment with an advantage.
- Ignoring the O test, which is where value is often lost.
- Treating a patent as durable without checking expiry and design-around.
