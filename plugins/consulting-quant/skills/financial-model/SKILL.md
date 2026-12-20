---
name: financial-model
description: >-
  Designs or reviews the logic of a driver-based financial model: input sheet, time axis,
  linked P and L, cash flow and balance sheet, working capital, integrity checks and a
  scenario switch. Use when asked to build a model, structure a forecast, make the
  spreadsheet driver-based, check why the balance sheet does not balance, or audit a
  model before a board. Not for the investment verdict itself (use business-case), what-if
  cases (use scenario-analysis) or per-customer economics (use unit-economics).
---

A good model lets anyone change one assumption in one place and trust every output that
moves. It separates inputs, calculations and outputs, runs on drivers (volume x price,
headcount x cost) rather than typed totals, links profit to cash through working capital
and capex, and carries a row of checks that must all read zero. Every input carries a tag:
**[sourced]** (with source), **[assumption]** (with reasoning) or **[unknown]**. This skill
covers model logic and formulas; leave file mechanics to a spreadsheet tool.

## Inputs

- Purpose and the decision it supports (sets granularity and horizon). Ask if unclear.
- Historical actuals for at least one year, to calibrate drivers. If none, say so.
- Time step (month, quarter, year), horizon, currency, nominal or real.
- Scope: P and L only, or full three statements (needed whenever cash or funding matters).

## Steps

1. Draw the driver tree before any formula: each output line is a product or sum of
   drivers you can source or defend (revenue = units x price; payroll = FTE x cost per FTE
   x (1 + on-costs)). Stop decomposing when a driver can be observed or benchmarked.
2. Lay out three zones: Inputs (one value per cell, units column, tag column), Calculations
   (formulas only, no typed numbers), Outputs (statements, KPIs, charts). One time axis,
   identical columns on every sheet.
3. Set conventions and write them on the input sheet: sign (costs negative or positive,
   once), units (thousands or millions, once), period-end dates, nominal or real.
4. Derive cash from profit: EBITDA - tax paid - capex - increase in working capital = free
   cash flow. Working capital from days: receivables = revenue x DSO / days in period;
   inventory = COGS x DIO / days; payables = purchases (or COGS) x DPO / days. Use the
   days in the period, not 365, in a monthly or quarterly model.
5. Close the balance sheet with cash (or a revolver) as the balancing flow from the cash
   flow statement, never as a plug typed into the balance sheet.
6. Avoid circularity (interest on average cash). If unavoidable, compute interest on the
   opening balance or add an on/off switch, and say which.
7. Apply inflation through an index row (1.00, 1.02, ...) multiplying price and cost
   drivers; then the nominal or real choice is one switch, and the discount rate in any
   valuation must match it.
8. Add a scenario selector: each driver has base, low and high columns; the active value
   is picked by one index cell. Scenario values belong to scenario-analysis; the model
   only has to accept them.
9. Build the checks row and make it compute, every period:
   - balance sheet: assets - liabilities - equity = 0;
   - cash: closing cash on the balance sheet = closing cash in the cash flow statement;
   - retained earnings: opening + net income - dividends = closing;
   - sum of segments = consolidated total; sum of months = year.
10. Run the integrity tests and report results: set one driver to zero and confirm the
   lines that depend on it go to zero; raise price 10% and confirm revenue rises 10%,
   volume-driven costs do not move and revenue-linked costs (commissions, payment fees)
   rise 10%; change the time step label and confirm nothing breaks.
11. Sanity-check outputs against history: growth, gross margin and DSO in forecast year 1
   within a stated band of the last actual year, or an explanation.
12. Recompute by hand one period of one statement (for example year 2 free cash flow) and
   show the arithmetic in the output.

## Output format

```
MODEL SPECIFICATION - [entity / purpose]            [time step], [horizon], [currency]
Conventions: signs [..]; units [..]; [nominal|real]; period end [..]

Driver tree:
  [Output line] = [driver] x [driver] (+ ...)

Inputs
| Driver | Unit | Base | Low | High | Tag and source |

Calculation logic (one line per output row)
| Row | Formula in words or cell logic | Depends on |

Checks (must equal 0 each period)
| Check | Formula | Status |

Integrity tests run: [test -> expected -> observed]
Hand check: [period, line, arithmetic, match yes/no]
Known limits: [circularity treatment, simplifications, unknowns]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] No typed number inside a calculation formula; every constant lives on the input sheet
- [ ] Every input has a unit and a tag
- [ ] Cash flow derived from profit via tax paid, capex and change in working capital
- [ ] Balance sheet balances in every period with no plug
- [ ] Working-capital days use days in the period
- [ ] Inflation treatment and nominal/real stated, one switch
- [ ] Checks row present and reads zero; integrity tests listed with results
- [ ] One period hand-recomputed and matching
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Hard-coded overrides inside formulas that survive into the next scenario run.
- A balance sheet "balanced" by a typed difference in other assets.
- Profit treated as cash: no working capital, capex replaced by depreciation.
- Growth applied to last year's total instead of to the driver, so mix shifts vanish.
- Monthly revenue x DSO / 365, which understates receivables about twelvefold.
- Mixed units (thousands on one sheet, units on another) silently added together.
- Inflated cost lines next to flat prices, creating margin erosion nobody chose.
