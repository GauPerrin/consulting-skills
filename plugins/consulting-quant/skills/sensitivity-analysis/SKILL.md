---
name: sensitivity-analysis
description: >-
  Tests how an output moves when one or two drivers change at a time: tornado ranking,
  break-even values with headroom versus base, and two-way tables. Use when asked which
  assumptions matter most, what if price drops 10 percent, how much can volume fall before
  we lose money, what is the break-even, or how robust is the NPV. Not for coherent
  multi-driver futures or stress stories (use scenario-analysis) or for the investment
  verdict itself (use business-case).
---

Good sensitivity analysis tells the reader which two or three assumptions the answer
really rests on, and how far each can move before the conclusion flips. Ranges reflect
each driver's real uncertainty, not a uniform plus or minus 10%; the base output is
identical on every bar; break-evens are plugged back into the model to confirm they hit
the target. Every range end carries a tag: **[sourced]** (history, benchmark, quote),
**[assumption]** (with reasoning) or **[unknown]**.

## Inputs

- The output metric and the model (formula, spreadsheet logic or base-case table).
- The driver list with base values. Ask for the model if none exists (blocking).
- For each driver, a defensible low and high: historical range, P10/P90 of forecasts,
  contract terms, competitor spread. If none exists, say the range is an assumption.
- The break-even target: usually NPV = 0, EBIT = 0, or a hurdle (IRR = cost of capital).

## Steps

1. Write the model as one formula or a short chain of formulas over named drivers. If it
   is a spreadsheet, extract the formula path from drivers to output.
2. Set ranges per driver from evidence. Uniform ranges (every driver plus or minus 10%)
   measure elasticity, not risk: label them "elasticity test" if used, never "risk".
3. Run one driver at a time, others held at base, with `scripts/tornado.py`:
   `python scripts/tornado.py --model "price*volume - unit_cost*volume - fixed"
   --driver price=10:9:11 --driver volume=1000:800:1200 --driver unit_cost=6:5:7
   --driver fixed=3000:2500:3500` (one line). Every name in the model needs a --driver.
   Format: name=base:low:high, actual values. `--target 500` changes the break-even
   target; `--json` for parsing. The model accepts + - * / ** ( ) min max abs, so a flat
   annuity NPV can be written as `-capex + cf/r*(1-(1+r)**-n)`.
4. Read the output: bars sorted by swing; break-even per driver with change versus base
   in %. Smaller headroom means a more fragile answer. "none found" means the driver
   cannot alone reach the target within 1000x its base value; say so.
5. Act on warnings. Non-monotonic: the output peaks or dips inside the range, so the bar
   understates risk; show the curve instead. Undefined: the model breaks inside the range.
6. Verify by hand: recompute the output at the low value of the top driver and at its
   break-even, and show both lines of arithmetic. Plug the break-even back in: it must
   return the target.
7. For the top two drivers, build a two-way table (5 x 5 grid) and mark the break-even
   frontier. If the two drivers are correlated, say so and send the joint case to
   scenario-analysis rather than reading corners of the grid as plausible.
8. Translate headroom into business terms: "volume can fall 25% (to 750 units) before
   profit reaches zero; last year's worst quarter was minus 12% [sourced]".

## Output format

```
SENSITIVITY - [output metric] in [unit]; base output [x]; target [x]
Model: [formula]
Illustrative or real: [state]

Tornado (sorted by swing)
| Driver | Base | Low - High (tag) | Output @low | Output @high | Swing |

Break-even (others at base)
| Driver | Break-even value | Change vs base | Comparable historical move |

Two-way table: [driver A] x [driver B], cells = [output]
  [grid, break-even frontier marked]

Reading: the answer rests on [driver 1] and [driver 2]; it flips if [..]
Warnings: [non-monotonic / undefined / range not evidenced]
Arithmetic check: [driver] at [low] -> [working] = [value]; break-even plugged back
  -> [value] = target [yes/no]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every range has a tag and a reason; uniform ranges are labelled elasticity tests
- [ ] Base output identical across all tornado rows
- [ ] Bars sorted by swing, largest first
- [ ] Break-even given as a value and as a % change from base
- [ ] Top driver recomputed by hand at one range end, matching the script
- [ ] Break-even plugged back into the model returns the target
- [ ] Non-monotonic or undefined drivers called out, not drawn as normal bars
- [ ] Correlated drivers referred to scenario-analysis
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Plus or minus 10% on everything, which ranks drivers by size, not by uncertainty.
- Swings computed against different base values because a cell was left changed.
- Discount rate shown as a top driver while volume risk, much less certain, looks small.
- Break-even quoted without the historical move that makes it reassuring or alarming.
- Reading the corner of a two-way table as a scenario when the drivers cannot co-occur.
- A tornado on profit where the real decision metric is cash or NPV.
