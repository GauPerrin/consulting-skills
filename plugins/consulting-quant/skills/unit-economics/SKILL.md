---
name: unit-economics
description: >-
  Computes per-customer or per-unit economics: contribution margin per order or customer,
  CAC, lifetime value on gross margin with churn and discounting, LTV to CAC and CAC
  payback. Use when asked do we make money on each customer, what is our LTV or CAC, is
  growth profitable, payback on acquisition, or margin per order. Not for the total
  investment decision (use business-case), the full company model (use financial-model)
  or market size (use market-sizing).
---

Good unit economics show whether one more customer or one more order creates value, on
definitions a finance director would accept: LTV built on gross margin after cost to
serve, discounted, with churn; CAC counting all acquisition spend over new customers only;
payback stated both simply and after churn. Every number carries a tag: **[sourced]**,
**[assumption]** (with reasoning) or **[unknown]**. Headline ratios are computed by script
and reconciled to the P and L before they are shown.

## Inputs

- Revenue per customer per period (ARPU) or per order (AOV), net of discounts and refunds.
- Gross margin after cost to serve: COGS, hosting, payment fees, delivery, support,
  returns. Ask which costs are included (blocking if unclear).
- Churn: logo churn per period, ideally by cohort; state whether monthly or annual.
- Acquisition spend for the same period: paid media, sales and marketing salaries and
  commissions, agencies, tools, onboarding; and the number of new customers acquired.
- Discount rate (annual) and any revenue expansion of retained customers.

## Steps

1. Pick the unit (customer, order, subscription, site) and the period, and keep both fixed.
2. Contribution per unit = revenue - all variable costs that scale with the unit. Revenue
   x gross margin from the income statement is acceptable only if cost to serve sits in
   COGS; otherwise subtract it explicitly.
3. CAC = acquisition spend / new customers in the same period (lag spend by the sales
   cycle if it is long). Use gross new customers, not net adds. Exclude retention and
   account-management cost. Report blended CAC and, if data allows, paid-only CAC; never
   present paid-only CAC as the company's CAC.
4. Convert churn consistently: monthly = 1 - (1 - annual)^(1/12). Annual churn of 20% is
   1.84% a month, not 1.67%.
5. Compute with `scripts/unit_econ.py`:
   `python scripts/unit_econ.py --arpu 100 --gross-margin 0.70 --churn 0.02 --cac 1500
   --discount-rate 0.10` (add `--annual-churn`, `--expansion`, `--horizon`, `--period`,
   `--json`). Conventions: one customer acquired at t = 0, margin received at period end.
   Closed form (no expansion, no horizon): LTV = ARPU x GM / (churn + d), d the
   per-period discount rate. The churn-adjusted payback is also discounted.
6. Handle the edge cases the script flags. Zero churn, or (1 - churn) x (1 + expansion)
   of 1 or more (expansion at least churn / (1 - churn)): LTV has no finite undiscounted value; quote a horizon-capped LTV (for example 5
   years) and say so. Net revenue retention above 100% makes the formula explode for the
   same reason. CAC payback "never": lifetime margin does not cover CAC.
7. Prefer cohorts over averages: early-life churn is usually higher, so one average rate
   overstates the life of new customers. If cohort curves exist, sum survival-weighted
   margin per cohort month instead of using the formula, and compare both.
8. Reconcile to totals: CAC x new customers = acquisition spend; contribution per unit x
   units is within a few percent of reported gross margin. Explain any gap.
9. Verify by hand: recompute one LTV from the closed form and one payback month, and
   show the arithmetic next to the script's figure.
10. Judge against stated benchmarks only: an LTV/CAC near 3x and payback inside 12 to 24
   months are common rules of thumb [assumption], not targets; cite a sector source if
   one is available.
11. Compute any break-even or target value (the CAC, price or churn that gives LTV / CAC = k);
    never estimate one. With no expansion or horizon: CAC = LTV / k; price = k x CAC x
    (churn + d) / GM; churn = GM x price / (k x CAC) - d. Substitute each result back and
    show that the ratio equals k.

## Output format

```
UNIT ECONOMICS - [business / segment]      unit: [customer|order], period: [month|..]
| Line | Value | Unit | Tag and source |
  Revenue per unit (net)
  Variable costs (list)
  Contribution per unit, margin %
  Churn per period (logo), source period
  CAC (blended) = spend [x] / new customers [y]
  Discount rate (annual -> per period)
LTV, gross margin, discounted [x]   undiscounted [x]   horizon [none|n]
LTV / CAC [x]x   CAC payback simple [x] periods   churn-adjusted [x | never]
Reconciliation: CAC x new = spend [ok/gap]; contribution x units vs P and L GM [gap %]
Arithmetic check: LTV = [ARPU x GM] / ([c] + [d]) = [x], script [x], match [yes/no]
Reading: [does one more customer create value; which lever moves it most]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] LTV built on contribution or gross margin, never on revenue
- [ ] Churn period matches the ARPU period; annual-to-monthly converted by compounding
- [ ] CAC includes salaries and tools, uses gross new customers, same period as spend
- [ ] LTV is discounted, or the output says plainly that it is not
- [ ] Zero churn or NRR above 100% handled with an explicit horizon
- [ ] Both payback figures shown; "never" reported when the script says so
- [ ] CAC x new customers reconciles to acquisition spend
- [ ] One LTV and one payback recomputed by hand, matching the script
- [ ] Each break-even value, substituted back into the formula, gives the stated ratio
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- LTV = ARPU / churn on revenue, overstating value by the inverse of the margin.
- CAC from paid media only, divided by all new customers including organic ones.
- Annual churn divided by 12, which understates monthly churn and so overstates LTV.
- An LTV/CAC of 8x driven entirely by an assumed 1% monthly churn nobody has observed.
- Average churn applied to new cohorts whose first-year churn is twice the average.
- Unit economics that do not add up to the reported gross margin.
