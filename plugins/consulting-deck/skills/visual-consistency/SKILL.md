---
name: visual-consistency
description: >-
  Audits style uniformity across pages and sets a one-page style sheet: colour meaning,
  type levels, positions, number formats, labels. Use when the user says "the deck looks
  stitched together", "several people wrote these slides", "harmonise the format", "define
  our slide rules". Not for arranging a single page (use slide-layout), rewording (use
  slide-copy-editor) or a final review of argument and figures (use deck-quality-check).
---

# Visual consistency

In a consistent deck the reader learns the conventions once: a colour, a position or a
format always means the same thing, so any difference they notice is a difference in
content. Fix meaning first and cosmetics second.

## Inputs

- The pages, or a description of them; a corporate template or brand rules if any.
- Who will apply the fixes and how much time they have.

If only text is provided, audit what text reveals (formats, terms, labels, numbering) and
state that positions and colours were not checked. Do not report on what you did not see.

## Steps

1. Write the style sheet before auditing. Where no brand rule exists, take the most
   frequent current practice, to minimise rework, unless that practice is itself a
   severity A problem:
   - colour: neutrals by default, one accent for "look here", fixed meaning for status
     colours; where entities (firms, segments, options) need their own colour, each keeps
     it on every page and none reuses the accent or a status colour
   - type: three or four levels only (headline, subhead, body, source)
   - positions: headline, page number, source, tracker and legends
   - numbers: decimals, thousands separator, currency, units, rounding, negative values
   - dates and periods: one convention for fiscal years, quarters, actual vs forecast
   - recurring symbols: status marks, ratings, footnote markers
2. Sweep page by page for one category at a time. Mixing categories misses items.
3. Rank findings by damage:
   - A, misleading: same colour with two meanings, mixed units or periods, forecast drawn
     like actual, axis scales that differ on charts meant to be compared
   - B, distracting: drifting titles, mixed type levels, inconsistent number formats
   - C, cosmetic: small alignment and spacing differences
4. Cross-check recurring figures: the same metric must have the same value, unit and
   rounding wherever it appears. Report mismatches as A; do not pick the right one. Tag
   quoted figures [sourced], [assumption] or [unknown].
5. Check colour is never the only carrier of meaning (greyscale print, colour-blind
   readers): add a label, pattern or symbol.
6. Group fixes by those doable once at template level and those done page by page.

Ask at most three blocking questions. Answer in the user's language; for French apply
French number and punctuation conventions.

## Output format

```
Scope checked: [pages; categories; what could not be checked]

Style sheet
| Element | Rule |
|---------|------|

Findings
| Sev. | Pages | Found | Rule | Fix |
|------|-------|-------|------|-----|

Recurring figures: [metric, value and tag per page, match or mismatch; or "none found"]
Template-level fixes: [list]
Page-level fixes: [list]
If time is short: [all A items, then ...]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every finding names the pages and cites a style sheet rule.
- [ ] Each colour in the style sheet has exactly one meaning.
- [ ] Each recurring entity has one colour and one name.
- [ ] Recurring figures were compared and mismatches listed, or "none found" stated.
- [ ] No rule or proposed fix lets colour be the only carrier of a meaning.
- [ ] Severity A items come first.
- [ ] Unchecked categories are declared.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Reporting forty alignment nits and missing that two pages use different fiscal years.
- Imposing a new house style the night before delivery when the majority style would do.
- Red, amber and green used for status on one page and for categories on the next.
- "M", "m", "MM" and "million" mixed; percent change and percentage points confused.
- Trackers that list sections no longer in the deck.
- Pasted charts that keep their original fonts, colours and axis conventions.
- Forcing identical layouts on pages whose content has different structures. Consistency
  applies to conventions, not to composition.
