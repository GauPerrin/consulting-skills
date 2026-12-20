---
name: customer-segmentation
description: >-
  Groups customers by need or behaviour into a few segments that change what the company does, with assignment rules, size, value and a treatment for each. Use when asked "who are our customer types", "segment the base", "which customers should we focus on", "build personas from data" or "we treat everyone the same". Not for sizing a whole market (use market-sizing), CAC or lifetime value arithmetic (use unit-economics), analysing raw questionnaire answers (use survey-analysis) or setting prices per segment (use pricing-strategy).
---

# Customer segmentation

A segmentation is good when a salesperson or a system can place a given customer in one segment, and the company treats the segments differently. Splitting by industry or age because the data has that column usually produces groups that buy for the same reasons.

## Inputs

- The decision it serves (targeting, offer design, coverage model, retention).
- Customer data: transactions, usage, cost to serve, attributes; any needs research.
- Constraints: channels and teams able to treat segments differently.

Ask at most three blocking questions. Without data, deliver a hypothesis segmentation, labelled as such, with the test that would confirm it.

## Steps

1. Write the decision and what could differ by segment (offer, price, channel, service level). If nothing can differ, say segmentation will not help.
2. List candidate bases: needs, buying occasion, purchase or usage behaviour, value. Prefer needs or behaviour as the cut; use firmographics or demographics as **markers** that help identify members, after checking they actually predict membership.
3. Test at least two candidate segmentations. Compare how much behaviour or value differs between segments versus within them, on at least one measure not used to build them.
4. Keep 3 to 6 segments (working default). Fewer rarely changes action; more is rarely operated by a front line.
5. Write an assignment rule using data available at the moment of use, in order of precedence, so each customer lands in exactly one segment. Include an "unassigned" count; over 15 percent (working default) means the rule fails.
6. Size each: number of customers, revenue, contribution margin if known, and trend. Check that customers and revenue sum to the totals (compute it). Value is current margin and potential, kept in separate columns.
7. Apply the pass tests to each segment: identifiable, different in need or behaviour, large enough to justify its own treatment, reachable, stable over a comparison of two periods (report the share that switched).
8. Define per segment what to do and what to stop doing, and rank by attractiveness and ability to win.
9. Check fairness and law: do not segment on sensitive attributes (health, ethnicity, religion and the like) or close proxies, and flag treatment differences that could be discriminatory for legal review. Work on pseudonymised or aggregated data where possible, and flag that profiling individuals needs a lawful basis under data protection law.

Tag every figure **[sourced]** (dataset, period), **[assumption]** (reasoning) or **[unknown]**. Personas, motives and quotes not found in the data are hypotheses; do not dress them up with invented names, ages and percentages. A calculated figure takes the weakest tag among its inputs.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Decision served: ...   Basis: [need | behaviour | occasion | value] — why   Status: tested | hypothesis

| Segment | Defining need or behaviour | Assignment rule | Customers | Revenue | Trend | Margin | Potential |
|---------|----------------------------|-----------------|-----------|---------|-------|--------|-----------|
(rows end with Unassigned and Total)

Per segment: do / stop doing / owner
Priority: ... — why
Unassigned: x — Migration between periods: x
Rejected basis: ... — why
Open tests: ...
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each segment has at least one action that differs from every other segment's.
- [ ] The assignment rule places a sample customer in one segment only.
- [ ] Customers and revenue, unassigned included, reconcile to the base totals.
- [ ] Segment names describe behaviour or need, not a demographic or a cute persona.
- [ ] 3 to 6 segments, unassigned at or under 15 percent, or the failure is stated.
- [ ] Every figure is tagged; an untested segmentation says so.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Value tiers (gold, silver, bronze) presented as needs segments: they say who pays, not why.
- Clusters from an algorithm that nobody can reproduce at the point of sale.
- Personas written from imagination and later quoted as research.
- Ranking on revenue while the largest segment loses money after cost to serve.
- No "stop doing", so every segment gets more service and cost rises.
