---
name: chart-selection
description: >-
  Picks the chart that proves one message from a dataset. Use when the user asks which chart, graph
  or visual to use, how to show, present or visualise some data, bar or line, is a pie ok, a graphic
  for a post, who is above or below target, where we lose people, what explains a change, or how two groups compare across topics. Use it
  even when no data is attached: it names the form and the data needed. Not for styling or chart
  code (use data-visualization) or the full slide with title and source (use exhibit-builder).
---

A good chart choice starts from the sentence the chart must prove, identifies the
comparison inside that sentence, and picks the simplest form that makes that comparison
visible at a glance. It also checks that the data has the shape the chart assumes: a
waterfall must add up, a 100% bar must total 100, a pie must be parts of one whole. If the
data does not support the message, say so rather than choosing a chart that hides it.

## Inputs

- The message, as one sentence. If missing, ask for it or propose one from the data.
- The data table: dimensions, measures, units, number of categories and periods. If it is not
  attached, still name the form from the description and list the data needed; do not stop to ask.
- The medium (slide, report, dashboard) and how long the reader will look.

## Steps

1. Write the message and underline the comparison word: "largest" (ranking), "grew" or
   "since" (time), "share of" (composition), "explains" or "bridge" (contribution),
   "spread" or "most" (distribution), "linked to" (correlation), "versus plan" (deviation).
2. Choose from the table below; take the first form that fits.

   | Comparison | Default | Use instead when |
   |---|---|---|
   | Ranking of categories | Horizontal bar, sorted | Few items: column |
   | Ranking, 20+ categories with close values | Lollipop (dot and thin line), sorted | Axis = full natural scale (1-10), not 6.1-7.4: a squeezed axis inflates small gaps. If you must zoom, drop the sticks (plain dot plot) and label the axis start |
   | Subgroups inside categories | Grouped bar, 2-4 subgroups | More than 4: small multiples |
   | Two groups head to head | Butterfly, one shared scale | Sorted by swing: tornado |
   | Value against a target, with context | Bullet chart: bar, target tick, quiet bands | Replaces a gauge or donut |
   | Stages that are subsets of each other | Funnel | Not nested: it is a sorted bar |
   | Range per period (open, high, low, close) | Candlestick | Non-finance reader: min-max band |
   | Counting, for a non-technical reader | Unit bar, one square = a fixed amount | Write the exact value at the row end |
   | Change over time | Line (many periods) | 2-7 periods: column |
   | Composition, one point | Stacked 100% bar | 2-4 parts: pie acceptable |
   | Composition over time | Stacked column | Many periods: stacked area |
   | Contribution, start to end | Waterfall | Many small items: group them |
   | Two-level share (segments x sub) | Marimekko | Only if widths sum to a real total |
   | Distribution | Histogram (bins in order, no gaps) or box plot | Few points: dot plot |
   | Correlation | Scatter | Third measure: bubble size, sparingly |
   | Deviation from target | Diverging bar | Over time: line with target line |

   Once the form is chosen, read `references/bar-chart-types.md` for its build rules and its trap.
3. Reject forms with known traps: 3D (distorts length), dual value axes (any correlation
   can be manufactured by rescaling; use two panels or index both series to 100), pie with
   more than four slices, radar charts for executive audiences, bars on a truncated axis (use dots on the full scale
   instead), radial bars for any decision (outer rings look
   bigger), maps when location is not the point. A 3D extruded map only when place and size
   both matter, with a tooltip and a flat sorted bar as backup.
4. Check the data fits the form and show the arithmetic:
   - waterfall: start + sum of deltas = end, to the unit;
   - 100% stacked or pie: parts sum to 100% (or to the whole) per bar;
   - stacked column: segment totals equal the stated totals;
   - line over time: periods evenly spaced, or the axis must be a true date scale;
   - ranking: one value per category, same unit and period;
   - funnel: every stage is a subset of the one before, else use a sorted bar; write each step's
     loss in % and in absolute numbers, then name the largest by comparing them, one by one;
   - stacked bar: only the first segment and the total share a baseline, so put the segment the
     message is about first; a 100% bar answers "who owns it", a volume bar "how big";
   - waterfall: group past about 8 steps; butterfly: both wings on one scale, about 12 rows at most;
   - histogram: bin width changes the story, so test a second width before trusting a bump.
   - every percentage, share or "largest" claim written in the answer: recompute it from the data.
   If a check fails, fix the data or say which number is wrong; do not proceed.
5. Decide what to highlight (the bar, segment or period the message is about) and what
   to put in grey.
6. Compare three options so the user can overrule knowingly: the recommendation; the familiar
   default most people would draw (a plain bar, a pie, a line) and why it is weaker for this
   message; and a less familiar form when one solves a named problem of this data (many close values,
   a target with context, two groups head to head, a non-technical reader who must count). Say
   when each would win and what a new reader must learn (a key, a sentence). Offer an unfamiliar
   form only for a stated reason; never for novelty.

If the user also asks you to draw, plot or build the chart, open data-visualization next and follow it
for the rendering, then look at the saved picture before handing it over.

## Output format

```
CHART CHOICE
Message: [one sentence]
Comparison type: [ranking | time | composition | contribution | distribution | ...]
Recommended chart: [type], [orientation], sorted by [..]
Encodings: x = [..] with its axis range (zero for bars; the full natural scale for dots, e.g. 1-10, never
  the data's own min-max), y = [..], colour = [highlight vs grey], labels = [direct, unit]
Highlight: [element that carries the message]
Build rules and trap: [2-3 lines for this form, from references/bar-chart-types.md]
Data fit check: [check] -> [arithmetic] -> [pass | fail: which number]
Options compared:
  1. [recommended form] - why it fits this message
  2. [familiar default] - why weaker here, and when it would win
  3. [less familiar form, or "none needed"] - problem it solves, when it would win, what the reader must learn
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
- [ ] Three options compared: recommended, familiar default, and a less familiar form or "none needed"
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Choosing the chart first and writing the message to fit it.
- A pie for shares that do not add to one whole (overlapping survey answers).
- Line charts across unordered categories, implying a trend between them.
- A waterfall whose bars do not reconcile to the end value because of rounding or a
  missing "other" bar.
- Dual axes that make two unrelated series look correlated.
- A clustered column with twelve series when the message concerns one of them.
- A funnel whose stages are not nested, or a butterfly whose two sides use different scales.
