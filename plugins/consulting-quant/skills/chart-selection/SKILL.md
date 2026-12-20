---
name: chart-selection
description: >-
  Picks the chart type that proves one message from a given dataset, using the kind of
  comparison the message makes (ranking, change over time, composition, contribution,
  distribution, correlation), and checks the data fits the form. Use when asked which
  chart should I use, how to show this data, bar or line, is a pie ok, how to visualise
  this table, or best way to present these numbers. Not for styling or chart code (use
  data-visualization) or the full slide with title and source (use exhibit-builder).
---

A good chart choice starts from the sentence the chart must prove, identifies the
comparison inside that sentence, and picks the simplest form that makes that comparison
visible at a glance. It also checks that the data has the shape the chart assumes: a
waterfall must add up, a 100% bar must total 100, a pie must be parts of one whole. If the
data does not support the message, say so rather than choosing a chart that hides it.

## Inputs

- The message, as one sentence. If missing, ask for it or propose one from the data.
- The data table: dimensions, measures, units, number of categories and periods.
- The medium (slide, report, dashboard) and how long the reader will look.

## Steps

1. Write the message and underline the comparison word: "largest" (ranking), "grew" or
   "since" (time), "share of" (composition), "explains" or "bridge" (contribution),
   "spread" or "most" (distribution), "linked to" (correlation), "versus plan" (deviation).
2. Choose from the table below; take the first form that fits.

   | Comparison | Default | Use instead when |
   |---|---|---|
   | Ranking of categories | Horizontal bar, sorted | Few items: column |
   | Change over time | Line (many periods) | 2-7 periods: column |
   | Composition, one point | Stacked 100% bar | 2-4 parts: pie acceptable |
   | Composition over time | Stacked column | Many periods: stacked area |
   | Contribution, start to end | Waterfall | Many small items: group them |
   | Two-level share (segments x sub) | Marimekko | Only if widths sum to a real total |
   | Distribution | Histogram or box plot | Few points: dot plot |
   | Correlation | Scatter | Third measure: bubble size, sparingly |
   | Deviation from target | Diverging bar | Over time: line with target line |

3. Reject forms with known traps: 3D (distorts length), dual value axes (any correlation
   can be manufactured by rescaling; use two panels or index both series to 100), pie with
   more than four slices, radar charts for executive audiences, maps when location is not
   the point.
4. Check the data fits the form and show the arithmetic:
   - waterfall: start + sum of deltas = end, to the unit;
   - 100% stacked or pie: parts sum to 100% (or to the whole) per bar;
   - stacked column: segment totals equal the stated totals;
   - line over time: periods evenly spaced, or the axis must be a true date scale;
   - ranking: one value per category, same unit and period.
   If a check fails, fix the data or say which number is wrong; do not proceed.
5. Decide what to highlight (the bar, segment or period the message is about) and what
   to put in grey.
6. Name one rejected alternative and why, so the user can overrule knowingly.

## Output format

```
CHART CHOICE
Message: [one sentence]
Comparison type: [ranking | time | composition | contribution | distribution | ...]
Recommended chart: [type], [orientation], sorted by [..]
Encodings: x = [..], y = [..], colour = [highlight vs grey], labels = [direct, unit]
Highlight: [element that carries the message]
Data fit check: [check] -> [arithmetic] -> [pass | fail: which number]
Rejected: [chart type] because [reason]
Data needed but missing: [list or none]
```

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Message written as one sentence before the chart was chosen
- [ ] Chart type matches the comparison type in the message
- [ ] Data-fit arithmetic shown and passing (waterfall adds up, parts sum to whole)
- [ ] No 3D, no dual value axis, no pie above four slices
- [ ] Highlight element identified
- [ ] One rejected alternative with a reason
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Choosing the chart first and writing the message to fit it.
- A pie for shares that do not add to one whole (overlapping survey answers).
- Line charts across unordered categories, implying a trend between them.
- A waterfall whose bars do not reconcile to the end value because of rounding or a
  missing "other" bar.
- Dual axes that make two unrelated series look correlated.
- A clustered column with twelve series when the message concerns one of them.
