---
name: kpi-dashboard
description: >-
  Chooses and defines the metrics a team should steer by: a KPI tree from the objective to
  operational drivers, a short list per audience, and a definition card per KPI with
  formula, source, owner, frequency, baseline, target and alert thresholds. Use when asked
  what should we measure, which KPIs for this program, set up a performance dashboard,
  track the transformation, or define our scorecard. Not for drawing the charts (use
  data-visualization) or per-customer economics (use unit-economics).
---

A good KPI set is short, traceable to the objective, balanced between lagging results
and leading drivers, and defined so precisely that two analysts computing the same KPI
from the same data get the same number. Each KPI has an owner who can act on it, a
baseline, a target with a date, and thresholds that trigger a named action. Every
baseline and target carries a tag: **[sourced]**, **[assumption]** (with reasoning) or
**[unknown]**. A target without a measured baseline is marked **[unknown]** baseline.

## Inputs

- The objective in measurable form (for example "EBIT +3 points by 2027").
- The audience and cadence: board quarterly, executive committee monthly, operations weekly.
- Data available: systems, refresh frequency, history. Ask if unknown (blocking only if
  no data source exists at all).
- Existing KPIs, if any, to keep continuity.

## Steps

1. Build the KPI tree top-down: objective, then its arithmetic components (EBIT = revenue
   - costs; revenue = customers x revenue per customer), then the operational drivers of
   each. Keep only branches management can influence.
2. Check the tree adds up: for the latest actual period, children must combine to the
   parent (product or sum) within rounding. Show this reconciliation; a tree that does
   not reconcile has a definition error.
3. Select per audience: 5 to 9 KPIs for an executive view, at least one leading
   indicator for each lagging result (pipeline before bookings, defect rate before
   returns), and at least one cost or quality metric against every growth metric.
4. Pair any metric that can be gamed with a counter-metric (call handle time with
   first-contact resolution; sales volume with discount depth).
5. Write a definition card for each KPI: exact formula with numerator and denominator,
   inclusions and exclusions, unit, aggregation rule, source system, owner, frequency,
   baseline (value, period), target (value, date), thresholds and the action each triggers.
6. Fix the aggregation rule. Ratios across units are recomputed from summed numerators
   and denominators, never averaged (an average of site margins is not the group margin).
   Percentage-point change and percentage change are labelled differently.
7. Set thresholds that cover every value with no gap or overlap (for example green at or
   above 95%, amber 90% to below 95%, red below 90%) and say which direction is good.
8. Test each formula on a worked sample row: compute the KPI from sample numerator and
   denominator and show it. Verify any target against the tree: if the parent target is
   +3 points of margin, the child targets must arithmetically deliver it.
9. List data gaps: KPIs with no source today, their proxy, and the date the real one
   becomes available.

## Output format

```
KPI SET - [objective], audience: [..], cadence: [..]

KPI tree
  [Objective KPI] = [child] x|+ [child]
    [child] = ...
Tree reconciliation ([period]): [children combined] = [x] vs parent [y], gap [z]

| # | KPI | Type (lead/lag) | Formula | Unit | Owner | Freq | Baseline (tag) | Target, date (tag) | Green / Amber / Red | Counter-metric |

Definition card - [KPI]
  Formula: [numerator] / [denominator]; includes [..]; excludes [..]
  Aggregation: [recompute from totals | sum | latest value]
  Source: [system, table, refresh]   Owner: [role]
  Thresholds: [..] -> action: [..]
  Worked sample: [numbers] -> [result]

Data gaps: [KPI, proxy, date available]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every KPI traces to the objective through the tree
- [ ] Tree reconciles to the parent for the latest actual period, gap shown
- [ ] Executive view has 9 KPIs or fewer, with at least one leading indicator
- [ ] Each ratio KPI states numerator, denominator and aggregation rule
- [ ] Each KPI has an owner, frequency, baseline, dated target and thresholds
- [ ] Thresholds are exhaustive and non-overlapping, direction stated
- [ ] Child targets arithmetically deliver the parent target
- [ ] Each formula tested on a worked sample
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Thirty KPIs on one page, so nothing is steered.
- Vanity metrics (downloads, page views) with no link to value.
- "Margin" with no stated denominator, so finance and sales report different numbers.
- Averaging percentages across sites or months instead of recomputing from totals.
- Targets set without a baseline, or child targets that do not sum to the parent.
- Only lagging indicators, so the dashboard reports problems a quarter too late.
