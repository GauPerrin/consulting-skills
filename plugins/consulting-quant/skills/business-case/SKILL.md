---
name: business-case
description: >-
  Builds an investment business case: incremental cash costs and benefits against a
  do-nothing baseline, NPV, IRR, payback, the funding ask and the condition that flips the
  decision. Use when someone asks should we invest, is this project worth it, what is the
  ROI or payback, justify this budget, or build the case for the steering committee. Not
  for a full linked spreadsheet (use financial-model), per-customer margins (use
  unit-economics) or sizing a market (use market-sizing).
---

A good business case answers one question, "should we commit this money?", with
incremental cash flows against a realistic baseline, discounted on a stated convention,
NPV as the decision metric, and the single driver change that would reverse the answer.
Every number carries a tag: **[sourced]** (with source), **[assumption]** (with reasoning)
or **[unknown]**. A wrong NPV in front of a steering committee does more damage than no
NPV, so the arithmetic is computed by script and spot-checked by hand before it is shown.

## Inputs

- The investment: amount, phasing, what it buys. Ask if missing (blocking).
- The benefit mechanism: which revenue rises or which cost falls, by how much, from when.
- The baseline: what happens if we do nothing (often decline, not stand-still).
- Discount rate: the company's hurdle rate or WACC for this risk class. Ask; if unknown,
  use an explicit **[assumption]** and show NPV at two other rates.
- Horizon, tax rate, currency, and whether figures are nominal or in constant prices.

## Steps

1. Write the counterfactual in one sentence. Model only flows that differ between
   "invest" and "do nothing". Exclude sunk costs and unchanged allocated overheads;
   include cannibalisation, dual-running costs and the opportunity cost of assets reused.
2. Model cash, not profit. Capex enters when paid, not as depreciation. Depreciation
   matters only through the tax shield (tax = rate x incremental EBIT). A rise in working
   capital is an outflow; release it at the end of the horizon if the activity stops.
3. Ramp benefits (adoption, learning curve) and front-load costs. A full-year benefit in
   year 1 is a red flag unless sourced.
4. Fix the timing convention and say it: period 0 is the decision date, undiscounted;
   year-end discounting by default, mid-year (t - 0.5) when operating flows arrive evenly.
   In Excel, `=NPV(r, CF1:CFn) + CF0`: NPV() discounts its first argument by one period.
5. Match money to rate. Nominal flows (with inflation) at a nominal rate; constant-price
   flows at a real rate: (1 + nominal) = (1 + real) x (1 + inflation). Never mix them.
6. Put risk in one place. Either adjust the rate for systematic risk or haircut the flows
   for execution risk, not both; show downside through cases, not a padded rate.
7. Terminal value only if the activity really continues past the horizon: Gordon growth
   TV = CF(n+1) / (r - g) with g below r and below long-run nominal growth, discounted
   from year n. Report the share of NPV that comes from TV; above 50% is a flag.
8. Run the numbers with `scripts/cashflow_metrics.py` (stdlib Python):
   `python scripts/cashflow_metrics.py --flows=-500,100,150,200,250 --rate 0.08`
   Add `--timing mid`, `--periods-per-year 12` for monthly flows, `--json` to parse.
   It returns NPV, every IRR, simple and discounted payback, and warnings.
9. Verify by hand before writing: recompute the discount factor and PV of one middle
   year; confirm the NPV sign agrees with IRR versus rate (single IRR, outflows first);
   confirm cumulative cash at the payback year is the first non-negative one.
10. Read the warnings. Several IRRs or none: drop IRR, decide on NPV. Comparing mutually
   exclusive options: rank on NPV, not IRR (IRR ignores scale and favours early cash).
   Payback "not reached": say so; never extrapolate beyond the horizon.
11. Find the flip point: the value of the most uncertain driver at which NPV = 0, and how
   far it is from base in %. For a full tornado, use sensitivity-analysis.
12. State the ask: amount, phasing, the gate at which funding is released, and the
   metric that will prove the benefit.

## Output format

```
BUSINESS CASE - [initiative]                       [currency, nominal|real], [date]
Recommendation: [invest | do not invest | invest in phase 1 only], because [one line]

Baseline (do nothing): [one sentence]
Incremental cash flow ([unit])   Y0     Y1     Y2  ...   Yn    Tag
  Investment (capex, one-offs)
  Benefits (by line)
  Running costs
  Tax on incremental EBIT
  Change in working capital
  Net cash flow
  Cumulative cash flow

Discount rate [x%] [tag]   Timing [end|mid]   Horizon [n] yrs   TV [none|% of NPV]
NPV [x]   IRR [x% | none | multiple: not meaningful]   Payback [x yrs | not reached]
Discounted payback [x yrs | not reached]
Decision flips if: [driver] reaches [value] ([+/-x%] vs base)
Ask: [amount], released in [phases/gates]; success metric [KPI, target, date]
Open points [unknown]: [list]
Arithmetic check: [row recomputed by hand, result, match yes/no]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Only incremental flows versus a written baseline; no sunk cost, no allocated overhead
- [ ] Capex and working capital appear as cash; depreciation appears only via tax
- [ ] Timing convention stated; period 0 undiscounted
- [ ] Nominal flows with nominal rate, or real with real; stated in the header
- [ ] Every number tagged [sourced], [assumption] or [unknown]
- [ ] NPV, IRR and paybacks come from the script output, and one year was hand-checked
- [ ] IRR omitted or flagged when the script reports none or several
- [ ] Flip point stated with its distance from base
- [ ] Terminal value share of NPV shown if a TV is used
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Comparing against "today" instead of the do-nothing future, which inflates benefits.
- Profit-based payback: counting depreciation instead of capex, so payback looks shorter.
- Off-by-one discounting from Excel NPV(), worth a full year of discount on every flow.
- Inflated benefits at a real rate, or constant-price benefits at a nominal rate.
- Reporting "ROI 240%" without saying it is undiscounted cumulative benefit over cost.
- A single IRR quoted for flows that change sign twice (closure costs, refurbishments).
- Terminal value carrying most of the NPV without anyone noticing.
