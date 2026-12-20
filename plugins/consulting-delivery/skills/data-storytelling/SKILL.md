---
name: data-storytelling
description: >-
  Orders several charts, tables or data findings into one narrative, deciding which lead, which go to backup and what links each step to the next. Use when asked "what story do these numbers tell", "I have six charts, what order", "turn this analysis into a narrative" or "walk the client through the data". Not for picking a chart type (use chart-selection), drawing it (use data-visualization), finishing one exhibit page (use exhibit-builder), the full recommendation storyline and pages (use recommendation-deck) or deriving implications from non-data findings (use insight-synthesis).
---

# Data storytelling

A good data story is a short chain of claims, each proved by one exhibit, where each exhibit raises the question the next one answers. It ends on what the reader should decide or do. Most analyses are presented in the order the work was done; the reader needs the order of the argument.

## Inputs

- The exhibits or findings, with their figures and sources.
- The audience and what they need to decide.
- Length limit (pages or minutes).

Ask at most three blocking questions. If the decision is unknown, state the one you assume.

## Steps

1. Write one sentence per exhibit: what it shows, with the number. An exhibit you cannot summarise is not ready.
2. Write the governing message in one sentence: the answer this data supports. If two unrelated answers appear, there are two stories; ask which matters.
3. Sort each exhibit: **Core** (the message fails without it), **Support** (answers a likely challenge; goes to backup), **Cut** (true and interesting, changes nothing; never counter-evidence). As a working default keep 3 to 5 core exhibits, fewer if fewer were supplied or suffice; more than 5 means the message is not sharp.
4. Choose one spine and say why:
   - *Gap*: target or peer, shortfall, where it comes from, what closes it.
   - *Change*: what moved, decomposition, cause, outlook.
   - *Concentration*: total, where it sits, why there, where to act.
   - *Comparison of options*: criteria, performance, trade-off, choice.
5. Order the core exhibits and write the link between each pair as the reader's question ("so which region drives the drop?"). If no honest question connects them, an exhibit is missing or misplaced.
6. Run the continuity tests between consecutive exhibits:
   - same metric definition, period, currency and perimeter, or the change is announced;
   - a decomposition adds back to the total on the previous exhibit (compute it);
   - the same entity keeps the same name and colour role.
7. Audit each causal word ("because", "drives", "led to"). Keep it only with evidence beyond co-movement; otherwise write "coincides with" and say what would test it.
8. Name the strongest counter-evidence in the data and show where the story deals with it. Removing an inconvenient period, segment or baseline to sharpen the story is not allowed.

Every figure is tagged **[sourced]** (with the source), **[assumption]** (with the reasoning) or **[unknown]**. Do not fill a gap in the chain with an invented number.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Governing message: [one sentence with the key figure]
Spine: [gap | change | concentration | options] — [why]

| Step | Claim (headline) | Exhibit used | Figure and tag | Question it raises |
|------|------------------|--------------|----------------|--------------------|

Closing ask: [decision or action, owner, date]
Backup: [exhibit — challenge it answers]
Cut: [exhibit — why]
Counter-evidence: [what, and how it is handled]
Gaps: [missing exhibit or data]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Reading the claim column alone gives a complete argument ending on the ask.
- [ ] Core exhibits number 5 at most; fewer than 3 is explained.
- [ ] Each step's closing question is answered by the next step.
- [ ] Decompositions reconcile to their totals, with the arithmetic done.
- [ ] Every causal word has evidence other than correlation.
- [ ] Every input exhibit appears once: core, backup or cut.
- [ ] Every figure carries one of the three tags.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Chronology of the analysis ("first we looked at...") instead of the argument.
- Keeping every chart because it took effort to produce.
- A headline that describes the axes ("Revenue by region") instead of the finding.
- Silent perimeter switches between two exhibits, so the decomposition does not add up.
- Starting the y-axis or the time window where the trend looks most dramatic.
