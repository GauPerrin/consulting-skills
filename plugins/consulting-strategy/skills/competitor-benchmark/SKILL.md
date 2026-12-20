---
name: competitor-benchmark
description: >-
  Compares named competitors with the client on a few defined metrics, like for like, with sourced values, explicit gaps and what the gaps imply. Use when the user asks "how do we compare to X", "benchmark our competitors", "who is ahead on price, cost or features", "build a comparison table" or "where are we behind". Not for the structure and attractiveness of an industry (use five-forces), one firm's overall strengths and weaknesses (use swot-analysis) or setting a price (use pricing-strategy).
---

# Competitor benchmark

A good benchmark compares the same thing, over the same period, on metrics that matter to a named decision, shows what is not known, and ends with gaps worth closing and gaps to ignore.

## Inputs

- The decision the comparison serves (pricing, cost programme, product roadmap, investment).
- The client's scope: business unit, segment, geography, year.
- Competitor names, or the criteria to pick them.
- Available data. Ask for internal data on the client; do not estimate it.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Choose the peer set by the decision**: three to six names. State why each is in. Include at least one that wins the customers the client loses (from lost deals if known), including substitutes or entrants, not only the familiar rivals of similar size.
2. **Choose five to eight metrics** tied to the decision. Mix outcome metrics (share, growth, margin) with driver metrics (cost per unit, win rate, delivery time). A benchmark of outcomes alone says who is ahead and not why.
3. **Write a definition card for each metric before collecting**: formula, unit, scope, period, better direction. "Revenue per employee" shifts materially depending on whether contractors count.
4. **Collect and tag every value**: **[sourced]** (document, date), **[assumption]** (estimation method) or **[unknown]**. Company marketing claims are sourced claims, label them as such. Never fill a cell to complete the table. Use only public or lawfully obtained data. Exchanging prices, costs, wages, capacity or volumes with rivals creates antitrust exposure; a third-party benchmarking exchange needs counsel first.
5. **Test comparability** cell by cell: same year, currency and exchange rate, accounting basis, segment (not group consolidated), price basis (list or realised, with or without tax). Normalise and note the adjustment, or mark the cell "not comparable" and exclude it from rankings.
6. **Compute gaps** against the peer median and the best peer, in units and percent, with the better direction applied. The median and best exclude the client. With fewer than three comparable peer values, show them but give no median and no rank. Gaps between percentages are stated in points; give no relative gap when the median is zero or negative.
7. **Explain the material gaps** (working default: more than 10% relative to the median, or any gap the decision hinges on). For each, separate structural causes (scale, mix, location, asset age) from controllable ones. Only controllable gaps become targets.
8. **Size the prize** where possible: gap x client volume. Show the arithmetic.
9. **Check the composite trap**: do not add up "best in class" on every metric into a target no single firm achieves (low price and high service usually trade off).

## Output format

Answer in the user's language, template headings included (French typography in French).

```
QUESTION: <decision served> | Scope: <segment, geography, year>
ANSWER: <two sentences: where the client stands and the gap that matters most>

PEER SET
| Company | Why included |

METRIC DEFINITIONS
| Metric | Formula | Unit | Period | Better = |

SCORECARD
| Metric | Client | Peer A | Peer B | Peer C | Median | Best | Gap to median |
(a tag in every value cell; footnotes: source and adjustment for each value)

GAPS
| Gap | Size | Structural or controllable | Cause [sourced/assumption] | Value at stake | Act / accept |

NOT KNOWN: <cells missing, how to obtain them legally>
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each peer has a stated reason for inclusion.
- [ ] Each metric has a definition card.
- [ ] Every value is tagged; unknown cells are shown as unknown.
- [ ] Periods, currency and scope match, or the cell is flagged and excluded.
- [ ] Medians and gaps recomputed; better direction correct for cost and time metrics.
- [ ] Each material gap is classed structural or controllable.
- [ ] No ranking on a metric with fewer than three comparable peer values.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Qualitative ratings (filled circles) with no scoring anchor. If scoring is unavoidable, define what a 1, 3 and 5 require and cite the evidence.
- Comparing a pure player's margin with a conglomerate's group margin.
- Choosing metrics on which the client already looks good.
- Feature checklists that count presence and ignore whether customers care.
- Treating list price as price paid.
- Using a rival's confidential material, for example brought in by a former employee.
