---
name: five-forces
description: >-
  Analyses the structure of one industry with the five competitive forces, shows who captures the profit and how that is shifting. Use when the user asks "is this an attractive industry", "why are margins so low here", "who has the power in this market", "should we enter this sector" or "how exposed are we to new entrants or substitutes". Not for comparing named rivals metric by metric (use competitor-benchmark), regulation and macro trends (use pestel-scan) or one firm's internal activities (use value-chain).
---

# Five forces

A good analysis explains the industry's profit level by mechanisms, identifies the one or two forces that dominate it, says where the trend is heading and what a participant can do about it.

## Inputs

- Industry definition: product, buyers, geography, stage of the chain.
- Viewpoint: incumbent, entrant or investor.
- Any margin, concentration, price and switching data.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Draw the boundary** before rating anything. Too broad ("healthcare") averages unlike economics; too narrow hides substitutes. Test: do the players share buyers, suppliers and cost structure? If not, split.
2. **Anchor on profitability.** State typical returns or margins versus a reference and their spread; prefer return on capital when capital intensity differs, since a low-margin stage can earn high returns. Tag **[sourced]**, **[assumption]** or **[unknown]**. Ratings that contradict observed profits need an explanation.
3. **Assess each force with its drivers**, not an impression:
   - Rivalry: concentration, growth, fixed cost share, differentiation, exit barriers, capacity additions.
   - Entrants: scale needed, capital, access to channels, regulation, switching costs, expected retaliation.
   - Substitutes: a different way to meet the same need, its price-performance trend and switching cost. A rival's product is not a substitute.
   - Buyers: concentration, purchase weight in their costs, price visibility, switching, backward integration.
   - Suppliers (including scarce labour and platforms): concentration, input uniqueness, switching, forward integration.
4. **Rate** each High / Medium / Low, where High means it strongly compresses profit. Give the two decisive drivers with evidence, and the direction over three to five years.
5. **Segment when needed.** If buyer or channel segments differ by a full rating level, rate them separately.
6. **Treat complements and government** as factors that change the five forces, not as extra scores.
7. **Follow the money**: map the stages of the chain and who earns the highest returns, and why.
8. **Name the dominant force(s).** Never average the ratings; one strong force can cap profit alone.
9. **Derive moves** for the stated viewpoint: position where forces are weaker, or change a force (raise switching costs, concentrate purchasing, differentiate). Each move names the force and driver it acts on. Never propose coordinating with rivals on prices, capacity, customers or wages; flag joint purchasing and similar moves for competition-law review.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
INDUSTRY: <boundary> | Viewpoint: | Horizon:
VERDICT: attractive / mixed / unattractive for <viewpoint>, because <dominant force>

| Force | Rating now | Trend | Decisive drivers | Evidence [tag] |

PROFIT POOL
| Stage or segment | Revenue [tag] | Operating margin [tag] | Profit pool (revenue x margin) | Return on capital [tag] | Who captures it and why |

WHAT WOULD CHANGE THE VERDICT: <trigger, signal to watch>

MOVES
| Move | Force and driver targeted | Precondition | Risk of rivals copying |
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Boundary states product, buyers, geography and chain stage.
- [ ] Each rating cites drivers specific to this industry.
- [ ] Each force has a direction of change.
- [ ] No substitute listed is merely a competitor.
- [ ] Verdict names the dominant force; it matches observed profitability, or the mismatch is explained, or profitability is marked unknown.
- [ ] Every number is tagged.
- [ ] Each move acts on a named driver.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Five paragraphs of generic description with everything rated Medium.
- A snapshot that ignores a force that is moving fast.
- Judging attractiveness for the industry and applying it unchanged to a firm with a protected niche.
- Confusing fast growth with high profit.
- Market share assumed to equal power, ignoring switching costs.
