---
name: data-visualization
description: >-
  Renders a chosen chart cleanly and truthfully: scales and baselines, labels and number
  formats, highlight colour, accessibility, and plotting code whose labels come from the
  data and whose totals are asserted. Use when asked to clean up this chart, make the
  graph readable, fix the axis, colour this chart, or write the code to plot this. Not for
  choosing the chart type (use chart-selection) or for the full page with action title,
  callouts and source (use exhibit-builder).
---

A good rendering lets the reader see the intended comparison in five seconds and cannot
mislead: bars start at zero, scales are shared where comparisons cross panels, every
number shown on the chart equals the number in the source table, and the one element
that carries the message is the only one in colour. Numbers displayed keep the tag of the
data they come from (**[sourced]**, **[assumption]**, **[unknown]**); illustrative data is
labelled "Illustrative" on the chart itself.

## Inputs

- The chart type and the message (if not chosen, pick a form and say which comparison
  it serves).
- The data table with units, period and source.
- The medium (slide, report, screen), brand colours if any, and the tool or library if
  code is wanted.

## Steps

1. Scale. Bars, columns and areas start at zero, always: length encodes value. Lines may start
   elsewhere if the axis is labelled and the variation is the point. Dot and lollipop charts may use the full natural
   scale (1-10, 0-100%) instead of zero, never a squeezed one; say so on the chart. A zoomed axis is
   acceptable only for plain dots with no sticks, and its start is labelled on the axis. Log scales are
   labelled "log scale". Small multiples share one scale unless each panel says otherwise.
2. Units and formats. Put the unit once, in the subtitle or axis title ("EUR m, 2021-25").
   Use one number of decimals per chart; round displayed values only, never the data used
   for totals. Percentages and percentage points are labelled differently.
3. Labels. Prefer direct labels at bar ends or line ends over a legend. Remove gridlines
   or make them light; drop the value axis if every bar is labelled. Sort categories by
   value unless the order is natural (time, age bands, process steps).
4. Colour. One highlight colour for the element the message is about, neutral grey for
   the rest. Use colour for meaning only (actual vs plan, us vs competitors), consistently
   across charts. Marks need at least 3:1 contrast with the background, text 4.5:1;
   at most six colours; use a colour-blind-safe pair (blue and orange) for up and down;
   never use red-green as the only distinction; add a pattern, label or position cue.
5. Annotation. Mark the fact the message relies on (a CAGR arrow, a target line, an
   event) directly on the chart; compute any annotated figure from the data.
6. Code (when asked). Read values from the data structure, generate labels from those
   values, and assert before plotting: segment sums equal stated totals; waterfall start
   plus deltas equals end; no missing or duplicated periods. Make a failed assertion stop
   the script, not draw a wrong chart. Keep styling in one place.
7. If a chart choice was already made, apply its "Build rules and trap" line (lollipop, bullet,
   butterfly, funnel, unit bar and the other bar forms). Otherwise apply the rules in these steps.
   When the user will ask another AI tool to draw the chart, write the request in three parts:
   the tool or library, the question with the takeaway as title, and the house style (these
   steps). Anything left out is filled with the tool's defaults, usually a rainbow.
8. Look at the saved picture (open the image file) before handing it over: no text overlapping text,
   a legend clear of the data and of value labels, the largest item first when sorted, and every value
   coloured by the band it falls in (a value equal to a threshold goes in the band the key states).
   Fix what you see and save again.
9. Verify after rendering: read back every labelled number from the chart or the code's
   label list and compare it with the source table, line by line; recompute any CAGR or
   share shown: CAGR = (end / start)^(1 / years) - 1, with years = number of yearly data
   points minus one; no CAGR if start or end is zero or negative. Report this check.

## Output format

```
RENDERING SPEC - [chart type] for: [message]
Scale: [zero baseline | range, reason]; shared across panels [yes|no]
Unit and period: [subtitle text]
Number format: [decimals, thousands separator, % or pp]
Sort order: [by value | natural]
Labels: [direct | legend, reason]; gridlines [none | light]
Colour: highlight [element, colour]; rest [grey]; accessibility cue [..]
Annotations: [text, computed value, working]
Illustrative stamp: [yes | no]
[Code block, if requested, with asserts]
Label check: [n] labels compared with source, [n] match; CAGR/shares recomputed [..]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Bars, columns and areas start at zero; non-zero line axes are labelled
- [ ] Unit and period appear once and are unambiguous
- [ ] Consistent decimals; % and percentage points not confused
- [ ] Only the message element is highlighted; colour is not the only cue
- [ ] Every displayed number matches the source table (check reported)
- [ ] Any CAGR, share or delta shown was recomputed and matches
- [ ] Code, if any, asserts totals and builds labels from data
- [ ] Illustrative data stamped on the chart
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Truncated bar axes that turn a 3% difference into a visual doubling.
- CAGR computed over the number of data points instead of the number of intervals.
- Rounded labels that no longer add to the rounded total, left unexplained.
- Rainbow palettes where every series competes for attention.
- Labels typed by hand into code, then left stale when the data changes.
- Different y-axis scales on side-by-side panels read as directly comparable.
