---
name: market-sizing
description: >-
  Estimates the size of a market (TAM, SAM, SOM) with two independent routes, top-down and bottom-up, reconciled by an explicit gap rule and fully tagged inputs. Use when the user asks "how big is this market", "what is our addressable market", "estimate the number of potential customers" or "is this opportunity large enough". Not for investment cost and payback (use business-case), per-customer margin (use unit-economics) or multi-year driver spreadsheets (use financial-model).
---

# Market sizing

A good sizing is a number a steering committee can attack line by line and that survives: one defined market, two routes that share no key input, a visible gap between them, and the two or three assumptions that move the answer.

## Inputs

- Product or service, geography, year, currency.
- Unit of measure: value (which price level: end-user spend, manufacturer revenue, or fees) or volume.
- The decision the number serves. It sets the precision needed.
- Any data in hand (statistics, filings, internal sales, pipeline).

Ask at most three blocking questions. Otherwise state the definition you chose.

## Steps

1. **Write the market definition in one sentence** containing buyer, need, geography, year, price level and what is excluded. Without it, two sources "disagree" only because they count different things.
2. **Define the layers.** TAM: all spend on the need. SAM: the part reachable with the current offer, channels, geography and regulation. SOM: what this firm can realistically win by a stated year. SOM needs a capacity or win-rate argument, never "1% of TAM".
3. **Top-down.** Start from a published aggregate and apply filters. Each filter gets a value, a tag and a source or reasoning. As a rule of thumb, more than five multiplied filters means the starting aggregate is too far from the market; find a closer one.
4. **Bottom-up.** Number of buyers x adoption x purchases per year x price, split into segments when price or frequency differs by more than about 2x between them. Averaging across such segments is the most common source of large errors.
5. **Check independence.** If both routes use the same penetration rate, price or source report, the triangulation is fake. Replace the shared input in one route or declare a single-route estimate.
6. **Apply the gap rule** to the two routes at the same layer (normally SAM), with ratio = larger result / smaller result:
   - ratio up to 1.25: accept; report a range bounded by the two results and a central value.
   - above 1.25 up to 2: reconcile. Find the input that explains the gap (definition, price level, year, double counting, adoption), correct it on evidence and rerun. If unexplained, report the range only and say why.
   - above 2: publish no point estimate. The definitions or a driver are wrong. Return to step 1.
   Never close a gap by tuning an assumption with no evidence, and never simply average. These thresholds are working defaults; tighten them when the decision is close to a hurdle.
7. **Compute, do not eyeball.** Recalculate every product, check units cancel to currency (or units, for volume) per year, and verify TAM >= SAM >= SOM.
8. **Sensitivity on the drivers.** Move each of the main inputs to its plausible low and high; keep the top three by swing. State the value of each at which the conclusion for the decision flips.
9. **Reality checks.** Implied spend per buyer is plausible; leading suppliers' known revenues do not exceed the total; SOM implies a share and a number of customers the sales capacity can actually serve.

Every number is tagged **[sourced]** (name, year), **[assumption]** (reasoning) or **[unknown]**. Never attach a source you have not seen. A calculated figure takes the weakest tag among its inputs. An unknown driver stays unknown, with the cheapest way to obtain it.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
MARKET DEFINITION: <one sentence>

ANSWER: TAM <range> | SAM <range> | SOM <range, year>   (currency, price level)
Confidence: high / medium / low, because <reason>

TOP-DOWN
| Step | Value | Tag and source or reasoning |
Result:

BOTTOM-UP
| Segment | Buyers | Adoption | Frequency | Price | Value | Tags |
Result:

RECONCILIATION: ratio <x.xx>, verdict <accept / reconciled / range only / no point estimate / single route>, cause of gap

TOP 3 DRIVERS
| Driver | Low | Base | High | Effect on SAM | Flip value |

OPEN UNKNOWNS: <item, how to get it>
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Definition states buyer, geography, year, price level and exclusions.
- [ ] Both routes are present and share no key input, or the estimate is declared single-route.
- [ ] The ratio is computed and the matching verdict applied.
- [ ] Every number carries one of the three tags.
- [ ] Arithmetic recomputed; TAM >= SAM >= SOM.
- [ ] SOM rests on capacity, win rate or comparable ramp-up, not a round percentage.
- [ ] Precision matches the evidence (two significant figures at most for assumption-driven results).
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Calling the whole industry revenue the TAM of a niche offer.
- Mixing retail value with supplier revenue between the two routes.
- Counting the same spend twice along the value chain (components and finished goods).
- Treating every potential buyer as buying now: replacement cycles divide annual demand.
- Using a forecast growth rate from one source on a base from another with a different scope.
- Reporting one precise figure and hiding that one assumption carries it.
