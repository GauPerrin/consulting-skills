---
name: exhibit-builder
description: >-
  Assembles one complete consulting exhibit: an action title stating the insight, a
  subtitle with measure, unit and scope, the chart, callouts that point at the evidence, a
  takeaway, footnotes and a dated source line, with every number in the title traced to the
  chart. Use when asked to make this into a slide, build the exhibit, turn this analysis
  into a page, or put this chart on a page for the steering committee. Not for choosing
  the chart type (use chart-selection), rendering details (use data-visualization) or
  ordering several exhibits (use data-storytelling).
---

A good exhibit can be understood with no presenter: the title states what the reader
should conclude, the chart proves exactly that claim, callouts point the eye to the proof,
and the footer says where the numbers come from and how they were treated. Every number on
the page carries a tag in the footnotes or source line: **[sourced]** (source, date),
**[assumption]** (reasoning) or **[unknown]**. If the data is illustrative, the page says
"Illustrative" in the subtitle.

## Inputs

- The finding or analysis result, with its data table.
- The audience and the decision the page supports.
- The chart type if already chosen; otherwise choose one and name the comparison it shows.
- Source details: publisher or system, date, sample size, definitions.

## Steps

1. Write the action title: one full sentence, two lines at most, stating the conclusion
   with its size ("Three sites account for 70% of overtime cost, driven by night shifts"),
   not the topic ("Overtime analysis").
2. Test the title against the chart: every number and every claim in the title must be
   visible or derivable on the chart. Recompute each title number from the chart data and
   show the arithmetic. If the chart shows more than the title claims, trim the chart; if
   it shows less, change the title.
3. Write the subtitle: measure, unit, scope, period ("Overtime cost, EUR k, 12 sites, FY2025").
4. Place the chart from the chosen type, with the message element highlighted.
5. Add at most three callouts, each attached to a specific data point, each adding
   something the chart does not show by itself (a driver, a comparison, a consequence).
6. Optional takeaway box: the implication or decision, one or two lines, not a repeat of
   the title.
7. Footnotes: definitions, exclusions, rounding ("totals may not add due to rounding"),
   currency conversion, sample size (n = ...).
8. Source line: "Source: [publisher or system], [document], [date]; [team] analysis". Mark
   estimates and assumptions explicitly.
9. Run the number audit: list every number on the page, its location, its value in the
   source table, and whether it matches. Check rounding: displayed parts versus displayed
   total; percentages within each bar; consistency with the same figure on other pages
   if known.

## Output format

```
EXHIBIT [n]
Title: [full-sentence conclusion with magnitude, two lines max]
Subtitle: [measure, unit, scope, period] [Illustrative, if applicable]
Chart: [type]; highlight [element]; sorted [..]
  [data table or chart spec]
Callouts:
  1. [anchored to data point]: [text]
Takeaway: [implication / decision, optional]
Footnotes: 1. [definition] 2. [rounding] 3. [n = ..]
Source: [publisher/system], [document], [date]; [team] analysis

Number audit
| Number on page | Where | Source value | Match | Tag |
Title numbers recomputed: [working] = [value]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Title is a full sentence with a conclusion and a magnitude, at most two lines
- [ ] Every number in the title is recomputed from the chart data and matches
- [ ] Subtitle gives measure, unit, scope and period
- [ ] Callouts are anchored to data points and add information
- [ ] Source line has publisher or system, document and date
- [ ] Footnotes cover definitions, rounding and sample size where relevant
- [ ] Number audit lists every number with match status; all match or are explained
- [ ] Illustrative data labelled as such on the page
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Topic titles ("Market overview") that leave the reader to find the point.
- Title claims a trend the chart does not show, or a number found nowhere on the page.
- "Source: internal data" with no system, date or owner.
- Callouts that repeat the bar labels.
- Shares that add to 101% with no rounding note.
- The same figure differing between this exhibit and the executive summary.
