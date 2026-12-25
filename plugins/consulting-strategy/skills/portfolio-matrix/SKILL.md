---
name: portfolio-matrix
description: >-
  Places several business units or product lines on a growth-share or nine-box matrix with stated axes and thresholds, and derives where to invest, hold, harvest or exit, with a cash check. Use when the user asks "which businesses should we invest in", "review our portfolio", "where should the capital go", "which lines should we divest" or mentions a growth-share matrix or a nine-box. Not for one unit's growth moves (use growth-strategy) or a single either-or decision such as exiting one business (use strategic-options).
---

# Portfolio matrix

A good portfolio view uses comparable units, declares how each axis is measured before placing anything, and turns positions into an allocation that the cash can fund.

## Inputs

- Three or more units with separable markets and economics.
- Per unit: revenue, margin, capital employed, cash flow or capital need, market size and growth, own share and largest rival's share.
- Corporate constraints: capital available, hurdle rate.

With fewer than three units, say a matrix adds nothing.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Define units** by market and economics, not by org chart. Define each unit's market once and justify it: narrowing a market turns a follower into a leader.
2. **Choose the matrix.**
   - Growth-share: when units are in markets where scale drives cost and share is measurable.
   - Nine-box (industry attractiveness against business strength, as used by top-tier consulting firms): when share or growth alone misses what matters (regulated, fragmented, project-based or service businesses).
3. **State the axes and thresholds.**
   - Growth-share. Vertical: annual market growth (not unit growth), same period for all, real or nominal stated; default split at the revenue-weighted average of the portfolio's markets, or a stated corporate rate (10% is a common convention). Horizontal: relative market share = own share / largest competitor's share; split at 1.0x, log scale. Leader: ratio above 1.
   - Nine-box. Attractiveness and business strength, each a weighted score from 1 to 5 over three to six factors with anchors, weights totalling 100%. Bands (thirds of the scale, a working default): low below 2.34, medium 2.34 to below 3.67, high 3.67 and above. Same factors and weights for every unit; strength is relative to competitors.
4. **Tag every input** **[sourced]**, **[assumption]** or **[unknown]**. A calculated figure takes the weakest tag among its inputs. An unplaceable unit is listed as such, not guessed.
5. **Place and size** bubbles by revenue (or capital employed, stated). Recompute ratios and scores.
6. **Flag borderline units** (working defaults: market growth within 1 point of the split or relative share from 0.9x to 1.1x; within 0.25 of a band edge in the nine-box) and show whether the verdict changes if moved. Do not let a threshold decide alone.
7. **Treat labels as hypotheses.** Check return on capital and cash flow: a "dog" earning above hurdle and self-funding is kept; a "star" that never reaches returns is not.
8. **Check interdependencies** (shared costs, customers, technology, stranded overhead) before any exit.
9. **Allocate**: give each unit one posture (invest, hold, harvest, exit, or test with a limit). Sum operating cash generated minus investment required. Any net shortfall, after dividends and debt service the group owes, must fit available funding; otherwise cut or name the source.
10. **Check balance**: today's cash sources, tomorrow's growth engines, and concentration risk. Show expected movement over three years.
11. **Restrict circulation**: exit and harvest verdicts affect staff and value, and may be price-sensitive for a listed group. Mark the output confidential and flag possible consultation duties.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
PORTFOLIO VERDICT: <where money moves, from where to where>
AXES: <definitions, period, thresholds, weights>

| Unit | Revenue | Y value | X value | Cell | Borderline? | Return on capital | Tags |

MATRIX: <text grid with units in their cells>

| Unit | Posture | Capital need (3y) | Cash generated (3y) | Net | Milestone or exit condition |
| Total | | | | | within funding: yes/no |

INTERDEPENDENCIES AND RISKS:
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Axis definitions and thresholds appear before the placements.
- [ ] Vertical axis uses market growth; relative share is against the largest rival, not total market share.
- [ ] Nine-box weights total 100% and are identical across units.
- [ ] Borderline units are flagged.
- [ ] Each unit has one posture supported by economics, not only its cell.
- [ ] Cash totals recomputed and within funding.
- [ ] Every number is tagged.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Using the unit's own growth on the vertical axis.
- Thresholds moved until favourite units look good.
- Scores given by each unit's own managers without anchors or challenge.
- Automatic divestment of low-share units without stranded cost or buyer value.
- Spreading capital evenly despite the matrix.
