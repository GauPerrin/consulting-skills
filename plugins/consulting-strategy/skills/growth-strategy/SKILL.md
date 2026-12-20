---
name: growth-strategy
description: >-
  Maps where a business can find new revenue (core, adjacencies, new markets or offers, acquisitions), sizes each source against the growth target and shows the gap. Use when the user asks "how do we grow", "where can the next revenue come from", "we need to double in five years", "growth has stalled" or wants growth levers or an Ansoff view. Not for choosing between a few defined, exclusive paths (use strategic-options), capital allocation across business units (use portfolio-matrix) or sizing one market (use market-sizing).
---

# Growth strategy

A good answer starts from the gap between the target and what the current business will deliver by itself, then fills it with sourced, sized and risk-adjusted moves, core first.

## Inputs

- Current revenue (and margin) by product and customer segment, recent growth split.
- Target, date, and any limits (capital, risk appetite, excluded areas).
- Market growth and share where known.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Decompose past growth**: market volume growth, share change, price, acquisitions, currency. Use volume for market and share, or price is counted twice; show any interaction term so the parts sum to the total. A business growing 6% in a market growing 10% is losing (illustrative).
2. **Build the momentum case**: revenue in the target year with the current business and already committed actions only (nothing in it may reappear as a move), including churn, price erosion and product decline. **Gap = target - momentum.** Recompute the implied annual growth: (target / current)^(1/years) - 1. As a working default, flag targets implying more than about twice market growth (or any growth in a flat or shrinking market) as needing exceptional proof.
3. **Generate sources in this order**:
   - core: retention, price, share of wallet, penetration, sales coverage;
   - adjacencies, one step away: new segment, geography, channel or product for current customers;
   - new businesses, two or more steps (new offer and new customer);
   - acquisitions or partnerships as a route to any of the above.
4. **Do not skip the core.** If retention or penetration is unexamined, the plan is incomplete.
5. **Score adjacency distance**: count what is new among customer (segment or geography, counted once), offer, channel, capability, business model. Two or more new items: treat as high risk and require a specific right to win.
6. **Size each move**: reachable market x achievable share x ramp by year. Tag every number **[sourced]**, **[assumption]** or **[unknown]**. A calculated figure takes the weakest tag among its inputs. Add investment, time to first revenue and margin effect.
7. **Risk-adjust**: probability of success with its reasoning (lower with distance), expected value = size x probability. Net out cannibalisation and overlap between moves.
8. **Fill the gap**: sum expected values and compare. If short, say so and show the choices: more moves, acquisitions, or a lower target. Never raise probabilities to close it.
9. **Sequence** by year, check capacity (people, capital, management attention), and set a kill criterion per move. Three to five moves beat fifteen.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
TARGET: <value, year, implied CAGR> | MOMENTUM: | GAP:
ANSWER: <moves that fill the gap, and the shortfall if any>

PAST GROWTH: | Market volume | Share | Price | M&A | FX | Total |

| Move | Type: core/adjacent/new/M&A | New dimensions | Revenue in target year | Probability | Expected | Investment | Margin effect | First revenue | Right to win | Tag |
Overlap and cannibalisation adjustment:
BRIDGE: current -> momentum -> move 1 -> move 2 -> ... -> target (shortfall)

SEQUENCE
| Move | Year 1 milestone | Kill criterion | Owner |
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Momentum case exists and includes erosion.
- [ ] Bridge adds up exactly; CAGR recomputed.
- [ ] Core moves examined before new ones.
- [ ] Each move has a size, probability, investment, timing and right to win.
- [ ] Overlap is netted.
- [ ] Shortfall is shown, not hidden.
- [ ] Each move has a kill criterion.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- A target spread across moves backwards until it balances.
- Hockey stick: all value in the last two years with no early milestone.
- "Enter new markets" with no named market or reason to win.
- Adding gross revenue from moves that steal from each other.
- Revenue growth that destroys margin or cash, unmentioned.
