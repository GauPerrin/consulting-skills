# Chart gallery: the question, and the chart drawn for it

Fictional. Every number is invented, and each chart is stamped "Illustrative".

**What this is, and is not.** On 2026-12-21 we asked 15 plain questions with no skill named (Claude Code, all seven plugins, one run each). Claude's answers were chart *recommendations*, not pictures. The charts below were then **drawn by a script, [make_charts.py](make_charts.py), that applies the chart-selection and data-visualization rules** to invented data: zero baselines for bars, sorted, one highlight colour on grey, direct labels, a takeaway as the title, a colour-blind-safe pair for up and down. They are **not** output of the skills themselves: asking the skills to draw each one is a separate, untested step. Run the script with `python make_charts.py out_folder` (needs matplotlib and numpy).

Between the question and the chart, the column "Skill opened" says whether Claude actually loaded `chart-selection` in the rerun, and "Proposed" is the form it recommended.

## 01 Standard bar

**Question asked:**

> I have 2025 revenue for our 9 business units and I want the executive committee to see at a glance which unit is the biggest. How should I show it?

| Skill opened | Proposed | Drawn |
|---|---|---|
| No: named it, did not open it | Sorted horizontal bar | As proposed. |

![01 Standard bar](01-standard-bar.png)

## 02 Histogram

**Question asked:**

> I have the delivery time in days for 4,000 orders from last quarter. I want to show what a typical delivery looks like and whether there are outliers. What visual should I use?

| Skill opened | Proposed | Drawn |
|---|---|---|
| No: named it, did not open it | Histogram (box plot as add-on) | As proposed. |

![02 Histogram](02-histogram.png)

## 03 Grouped bar

**Question asked:**

> Our 4 main product lines sell in France, Germany and Spain. I want to show that the three countries do not prefer the same products. How do I present it?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | 100% stacked bar (grouped bar as alternative) | Drawn as the alternative, grouped bars, to show the form. Sorted by total. |

![03 Grouped bar](03-grouped-bar.png)

## 04 Stacked bar

**Question asked:**

> I have 2025 sales split by channel (stores, web, partners) and by region. I want to show which region owns each channel, as a share. What do I draw?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | 100% stacked bar | As proposed. |

![04 Stacked bar](04-stacked-100.png)

## 05 Radial bar

**Question asked:**

> I need an eye-catching graphic for a LinkedIn post showing our 8 offices ranked by headcount. What would grab attention?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Horizontal bar, not a radial form | As proposed: the skill declines the radial form for a ranking. |

![05 Radial bar](05-ranking-for-social-post.png)

## 06 Funnel

**Question asked:**

> Out of 5,000 website visitors, 1,200 create an account, 300 start a trial and 60 buy. I want to show where we lose people. What chart?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Funnel, nesting checked | As proposed. The skill's first answer misnamed the largest percentage loss; here both lenses are shown. |

![06 Funnel](06-funnel.png)

## 07 Candlestick

**Question asked:**

> I have daily open, high, low and close prices of a client's share over six months, and the date of a product launch. How should we chart it?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Candlestick with a launch line | As proposed. The volume panel is left out. |

![07 Candlestick](07-candlestick.png)

## 08 Marimekko

**Question asked:**

> I want one picture showing how big each of our 5 customer segments is and, inside each segment, the mix of products they buy.

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Marimekko | As proposed. |

![08 Marimekko](08-marimekko.png)

## 09 Butterfly

**Question asked:**

> Compare satisfaction scores between women and men across 10 workplace topics (pay, workload, management...) so we see where the two groups differ most.

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Butterfly, one shared scale | As proposed, sorted by gap size. |

![09 Butterfly](09-butterfly.png)

## 10 Waterfall

**Question asked:**

> Operating profit fell from 12 to 9 million EUR between 2024 and 2025. Drivers: price -1.5, volume -0.8, raw materials -2.0, FX +0.6, savings +0.7. How do I show what explains the drop?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Waterfall | As proposed. Start plus steps equals the end, asserted in the code. |

![10 Waterfall](10-waterfall.png)

## 11 Lollipop

**Question asked:**

> Average NPS for our 30 stores, all between 41 and 48. The point is to show which stores sit at the bottom. What visual?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Lollipop on the full natural scale | Axis 0-60, not -100 to 100: the full scale would squeeze 30 dots into a sliver. A judgement call, stated on the chart. |

![11 Lollipop](11-lollipop.png)

## 12 Diverging bar

**Question asked:**

> I have the budget variance (actual minus budget) for 15 departments, some over and some under. I want the CFO to see who is over and who is under. What chart?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Diverging bar | As proposed. Blue and orange, not red and green. |

![12 Diverging bar](12-diverging-bar.png)

## 13 Unit bar

**Question asked:**

> I am presenting to shop-floor staff who are not comfortable with charts: 6 plants, tonnes produced by each, split by product type. I want people to be able to count it. What do I do?

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Unit bar, one square = a fixed amount | As proposed. |

![13 Unit bar](13-unit-bar.png)

## 14 Extruded map

**Question asked:**

> We must choose cities for a roadshow in France. I have the population of every departement. I need to show where the people are and how large each place is. What would you build?

| Skill opened | Proposed | Drawn |
|---|---|---|
| No: your own `dataviz` skill answered | Map with department shading and city markers | No map drawn (no boundary data here). Drawn: the flat sorted bar that the skill asks to keep as backup. Population values are approximate. |

![14 Extruded map](14-ranked-bar-backup-for-map.png)

## 15 Bullet

**Question asked:**

> Each of our 10 sales teams has a quarterly target and an actual result. I want the director to see in one view who is below, close to or above target.

| Skill opened | Proposed | Drawn |
|---|---|---|
| Yes | Diverging bar styled like a bullet (bullet as alternative) | Drawn as the bullet chart, the alternative, to show the form. |

![15 Bullet](15-bullet.png)

---

# Drawn by the skills themselves

On 2026-12-21 we also asked Claude (Claude Code, all seven plugins, Sonnet at low effort, one run each) to **draw** five of the questions with invented data, with no skill named. The pictures are in [drawn-by-the-skills](drawn-by-the-skills). Some were run twice, after a fix to the skills. Read them as a test of the skills, not as finished charts.

| Question | Picture | What the run did | What is still wrong |
|---|---|---|---|
| 3. Countries and products | [100% stacked bar](drawn-by-the-skills/q03-100pct-stacked.png) | Opened `chart-selection`, chose 100% stacked, kept one segment order | Four-colour palette with red and green; fine with direct labels |
| 13. Counting for non-experts | [stacked bar](drawn-by-the-skills/q13-stacked-not-unit-bar.png) | Opened `chart-selection`, drew labelled stacked bars and listed the unit bar only as an alternative | The reader was meant to *count*, which is the unit bar's case. The earlier recommendation run chose the unit bar, so the choice varies from run to run |
| 9. Women vs men | [first try](drawn-by-the-skills/q09-butterfly-first-try.png), [after the fix](drawn-by-the-skills/q09-butterfly-after-fix.png) | First try: title overlapped, legend on a value, largest gap at the bottom, and the run asked for permission to edit its own script. After: both skills opened, largest gap on top, shared scale | Small "gap" labels overlap the bars |
| 11. 30 stores, NPS 41-48 | [first try](drawn-by-the-skills/q11-lollipop-first-try.png), [after the fix](drawn-by-the-skills/q11-lollipop-after-fix.png) | First try: truncated axis 35-50 with sticks, which the rules forbid; the run defended it. After: full 0-100 scale, bottom five in colour | A strong claim in the title ("should be prioritized") not supported by the data |
| 15. Target vs actual | [first try](drawn-by-the-skills/q15-bullet-first-try.png), [after the fix](drawn-by-the-skills/q15-bullet-after-fix.png) | First try: one value (105%) coloured against its own band. After: bands correct, target line at 100 | It is bars against a target line, not a true bullet chart (no grey bands) |

What changed in the skills after the first tries: `chart-selection` now hands drawing to `data-visualization`, which now says to open the saved picture and fix overlaps, legend placement and band colours before handing it over; a zoomed lollipop axis is allowed only as plain dots with the axis start labelled. The picture check helped, but it is not perfect: look at every chart yourself.
