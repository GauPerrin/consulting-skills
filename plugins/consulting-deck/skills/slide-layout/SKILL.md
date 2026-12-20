---
name: slide-layout
description: >-
  Designs the arrangement of one page: zones, reading order, hierarchy, what to cut or move
  to a second page. Use when the user says "this slide is too busy", "how should I lay this
  out", "where do the chart and bullets go", "turn these notes into one page". Not for the
  wording (use slide-copy-editor), a full chart exhibit with annotation and source (use
  exhibit-builder) or consistency across pages (use visual-consistency).
---

# Slide layout

A good page is understood in a few seconds: the eye lands on the headline, then on the one
piece of evidence that proves it, then on the implication. Position and size carry the
logic, so the structure of the layout matches the structure of the argument.

## Inputs

- The page's headline, or the point it must make.
- All content proposed for the page, and whether it will be presented live or read alone.
- Page ratio and any corporate template constraint, if known (assume 16:9 otherwise).

## Steps

1. Write the single point of the page. If there are two, plan two pages.
2. Inventory content and label each item: proof, context, implication, or spare. Spare
   items go to backup or are cut; say which.
3. Pick the pattern from the logical relationship, not from taste:
   - comparison of options on several criteria: table, options as columns, at most 5
     options by 7 criteria
   - sequence in time: left-to-right flow, at most 6 stages
   - hierarchy or breakdown: tree, left to right
   - two dimensions that position items: 2x2, only if both axes can be measured or ranked
   - one quantitative proof: large exhibit (about two thirds) plus takeaway column
   - parallel arguments: 2 to 4 equal columns; equal size means equal weight, so do not
     use it when one argument dominates
4. Assign zones on a grid: headline top, body in the middle, source and footnotes bottom.
   Reading order runs left to right, top to bottom. No crossing arrows.
5. Give one element visual priority (size, position or one accent colour). Only one.
6. Test density (adjustable working defaults). Live presentation: 50 body words or fewer.
   Read-alone: 120. Body words exclude headline, sources, footnotes, numbers and chart
   labels; table text counts, so a large table is usually read-alone or backup. No text
   below 12 pt for body, 9 pt for sources. If it does not fit, cut or split; never shrink.
7. Keep every figure tagged [sourced], [assumption] or [unknown] with a place for its
   source on the page.

If the user gave content without saying live or read-alone, assume read-alone and state it.
Ask at most three blocking questions. Answer in the user's language.

## Output format

```
Point of the page: [one sentence]
Pattern: [name] because [relationship in the content]

+--------------------------------------------------+
| HEADLINE                                         |
+------------------------------+-------------------+
| [zone A: element, content]   | [zone B: ...]     |
+------------------------------+-------------------+
| Source / footnotes                               |
+--------------------------------------------------+

Reading order: 1 [..] 2 [..] 3 [..]
Emphasis: [the one element, and how]
Removed or moved: [item -> backup / cut / second page, reason]
Word count: [n] against limit [n] ([live / read-alone], given or assumed)
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] The page makes exactly one point.
- [ ] Every element on the page is proof, context or implication for that point.
- [ ] A reader can number the reading order without guessing.
- [ ] Only one element has visual priority.
- [ ] Equal-sized blocks hold items of the same level and weight.
- [ ] Body word count is within the limit for the reading mode.
- [ ] Every figure on the page has a source or assumption slot.
- [ ] Removed content is listed with its destination.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Layout chosen for looks: three boxes because three looks neat, forcing a fourth argument
  to be merged or a weak third to be padded.
- Cycle or funnel graphics for things that neither repeat nor narrow.
- A 2x2 where every item lands top right, or where axes are labels without a scale.
- Two exhibits side by side on different periods or units, inviting a false comparison.
- A "key takeaway" box that repeats the headline. Use it for the implication or remove it.
- Takeaway placed bottom left while the exhibit dominates top right, so it is read first
  or never.
- Fitting everything by shrinking type, which moves the editing work to the reader.
- Icons and decoration filling white space. White space separates groups; keep it.
