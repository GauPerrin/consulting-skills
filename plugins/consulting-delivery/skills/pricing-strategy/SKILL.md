---
name: pricing-strategy
description: >-
  Recommends price level and structure (metric, tiers, discounts, rollout) from customer value, costs and public market prices, with break-even volume arithmetic. Use when asked "how much should we charge", "should we raise prices", "design our tiers", "usage or per seat", "our discounts are out of control" or "respond to a competitor's price cut". Not for margin per customer, CAC or LTV (use unit-economics), grouping customers (use customer-segmentation) or comparing competitors across many metrics (use competitor-benchmark).
---

# Pricing strategy

Good pricing advice says what unit to charge for, at what level, for whom, what volume the company can afford to lose or must gain, and how to test before committing. Cost plus a markup, or the competitor's price minus five percent, answers none of this.

## Inputs

- Offer, customers, current price list and discount data.
- Variable cost per unit and contribution margin.
- Value evidence (customer alternatives, savings, win/loss) and publicly available competitor prices.
- Objective: margin, share, penetration or simplicity. Pick one as primary.

Ask at most three blocking questions.

## Steps

**Legal guardrail, applies to every step.** Set prices independently. Never propose agreeing, signalling or aligning prices, discounts or market allocation with competitors, exchanging non-public price information with them (directly, through a trade body or a shared tool), or fixing what resellers must charge. Public prices may be observed. If the request goes there, refuse that part, say it raises competition-law risk and needs counsel, and continue with independent options.

1. Choose the price metric first: it should rise with the value the customer gets, be predictable for them, and be measurable and hard to game.
2. Set the range: floor = variable cost (relevant cost), ceiling = value of the customer's next best alternative plus or minus the worth of your differences. Show the value calculation line by line, per segment where the alternative differs.
3. Place the price within the range using the objective and public reference prices.
4. Structure: tiers (usually 3), each with a fence based on a real need difference, so high-value buyers cannot easily take the cheap tier. No tier without a named buyer.
5. Leakage: build list-to-pocket price (discounts, rebates, free services, payment terms). Where discounts do not track volume or commitment, fix the rules before touching list price.
6. **Break-even arithmetic**, computed for every price move, with m = current contribution margin as a share of price and x = price change:
   - increase x: tolerable volume loss = x / (m + x);
   - cut x: required volume gain = x / (m - x); if x is at least m, no volume recovers it.
   - Illustrative: m = 40%, x = 10% gives 20% tolerable loss for a rise, 33% required gain for a cut.
7. Compare with what evidence says the volume response will be (past changes, tests). Stated willingness to pay in surveys tends to overstate; do not treat it as demand.
8. Competitor moves: assess which segments are exposed; consider non-price responses and a targeted offer before a general cut. Do not use public announcements to invite a competitor to follow. Flag pricing below variable cost for legal review.
9. Plan rollout: test group, existing-customer treatment (contract price clauses, grandfathering, notice), success metric, rollback trigger.

Tag every figure **[sourced]**, **[assumption]** (reasoning) or **[unknown]**. Never invent an elasticity or a competitor price; give the break-even threshold instead. A calculated figure takes the weakest tag among its inputs.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Recommendation: [metric, level, structure, for whom]   Objective: ...
Price range: floor ... / value ceiling ... — calculation
| Tier | Buyer | Price | What is included | Fence |
|------|-------|-------|------------------|-------|

| Move | m | x | Break-even volume | Expected response and tag |
|------|---|---|-------------------|---------------------------|

Discount rules: ...
Rollout: test, existing customers, metric, rollback trigger
Risks and legal points: ...
Unknowns to close: ...
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every price move shows its break-even volume computation.
- [ ] The price sits between floor and ceiling, or the exception is justified.
- [ ] Each tier has a buyer and a fence.
- [ ] No element relies on coordination with competitors or non-public competitor data.
- [ ] Existing customers and a rollback trigger are addressed.
- [ ] Every figure is tagged.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Judging a discount on revenue: the volume needed is computed on margin and is far larger.
- Tiers that differ by feature count rather than by buyer need.
- A new list price while sales keep discounting as before, so nothing changes.
- Applying an average elasticity to every segment.
