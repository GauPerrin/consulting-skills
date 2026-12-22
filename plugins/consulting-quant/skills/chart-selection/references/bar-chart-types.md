# The 15 bar-chart forms: when to use, how to build, what goes wrong

Read this after the form is chosen, to set its build rules. For each form: **Use** (the question
it answers), **Build** (rules to apply when drawing or briefing it), **Trap** (the usual fault).
Order: from the everyday forms to the specialist ones. Rules shared by all forms: bars start at
zero (except where noted), the title states the takeaway, one highlight colour on a grey base,
direct labels, and the same colour for the same category in every chart of the deck.

1. **Standard bar.** Use: one number compared across categories. Build: horizontal if labels are
   long; sorted by value unless the order is natural; the message bar in colour, the rest grey; value
   labels at the bar end. Trap: one colour per bar, an unsorted list, a legend as large as the chart.

2. **Histogram.** Use: shape, spread and outliers of one continuous number. Build: bins in numeric
   order, never sorted, touching each other; a dashed median or target line, labelled. Trap: one bin
   width trusted blindly; test a second width before reading a bump.

3. **Grouped bar.** Use: 2 to 4 subgroups inside a few categories. Build: same colour per subgroup in
   every chart; categories sorted by total. Trap: past 4 bars per group it becomes a barcode; switch to
   small multiples with one shared scale.

4. **Stacked bar, volume or 100%.** Use: a total and its parts. The question decides: "how big is each,
   and who buys it" is the volume form; "who owns each" is the 100% form. Build: same segment order and
   colours in both; the segment of interest first, since only the first segment and the total share a
   baseline; one shared legend. Trap: reading middle segments, which is guessing.

5. **Radial bar.** Use: a social post or a hero graphic. Build: one ring per item, sorted, labels at
   the start of each ring. Trap: outer rings read as bigger for the same angle. Not for a budget decision.

6. **Funnel.** Use: sequential stages, each a subset of the one before (pipeline, sign-up flow). Build:
   stages in order, never sorted; count and percentage of the previous stage on each. Name the biggest loss only after listing every
   step's loss, in % and in absolute numbers; they often point to different steps. Trap: stages that
   are not nested. Test every stage against the one before; if one is larger, it is a sorted bar.

7. **Candlestick.** Use: four numbers per period (open, high, low, close), such as prices or latency.
   Build: do not force the price axis to zero; a volume panel below; mark the event with a labelled
   vertical line; a colour-blind-safe up and down pair (blue and orange). Trap: a non-finance reader
   needs the reading key; offer a min-max band instead.

8. **Marimekko.** Use: two part-to-whole stories at once (column width is the size of the group,
   segment height is its mix). Build: widths must sum to a real total; top 4 or 5 segments and one grey
   "Other"; label directly. Trap: tiny segments that cannot be read, and readers who have never seen one.

9. **Butterfly or tornado.** Use: two groups head to head across the same categories. Build: both wings
   on **one shared scale**, labels down the centre, sorted by one side; sorted by the size of the swing it
   is a tornado. Trap: separate axes per wing, which flatters the smaller side; more than about 12 rows.

10. **Waterfall.** Use: what built a total, such as a profit bridge or a year-on-year change. Build: start
    plus the sum of steps equals the end, asserted; steps in one colour, total in dark grey; steps in a
    meaningful order, not sorted. Trap: past about 8 steps, group the small ones into "Other".

11. **Lollipop.** Use: many categories with close values, where bars become a wall of ink. Build: thin
    line plus dot, sorted; the axis is the full natural scale (1-10, 0-100%), stated; highlight the top
    and bottom. Trap: a squeezed axis exaggerates small gaps, because the eye reads the dot, not the stick. If the axis must be zoomed, remove the sticks and label where the axis starts.

12. **Diverging bar.** Use: values above and below a meaningful middle (target, zero, neutral). Build:
    centred on that middle, sorted; colour by sign with a colour-blind-safe pair; value labels at the ends.
    Trap: red and green as the only cue; a middle that is not meaningful.

13. **Segmented unit bar.** Use: readers who are not technical; one bar shows size and mix, and they can
    count. Build: one square equals a fixed amount, stated in a key; coloured by part; the exact number
    at the end of each row. Trap: rounding hides precision, so always write the number.

14. **Extruded map.** Use: place and magnitude both matter, and you need attention (a skeptical
    executive, a launch map). Build: columns proportional to the value, no gaps between adjacent areas,
    tooltip on every column, tilted view. Trap: tall columns hide those behind them. Keep a flat, sorted
    bar chart as backup.

15. **Overlapping bar and bullet chart.** Use: a number means nothing without its target. Overlapping: a
    wide light bar for the target or expected value with a thin dark bar for the actual inside it. Bullet:
    quiet grey bands for context (poor, fair, good), a thin dark bar for actual, a tick for the target.
    Build: bands stay quiet, only the actual bar gets ink; sort by actual minus target; a short legend for
    first-time readers. Trap: bands in traffic-light colours. It replaces most gauges and donuts.

When briefing another AI tool to draw any of these, give three things: the tool or library, the
question with the takeaway as the title, and the house style. What you leave out, the tool fills
with its own defaults, usually a rainbow.
