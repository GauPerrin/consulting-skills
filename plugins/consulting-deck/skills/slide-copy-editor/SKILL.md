---
name: slide-copy-editor
description: >-
  Edits the body wording on slides: bullets, labels, box text and callouts, made shorter,
  parallel and precise without changing the meaning. Use when the user says "tighten these
  bullets", "too wordy", "this sounds like AI", "make this crisper", "proofread my slide
  text". Not for headlines (use action-titles), moving things around the page (use
  slide-layout) or checking the logic and numbers of a whole deck (use deck-quality-check).
---

# Slide copy editor

Good slide text is scannable and specific: each line says one thing, lines in a list are the
same kind of thing, and every vague word has been replaced by a fact or removed. The
meaning and the level of certainty of the original survive the cut.

## Inputs

- The text as it stands, with the headline of each page.
- Reading mode (presented or read alone) and audience, if known.
- Terms or acronyms that must be kept.

## Steps

1. Before editing, list every commitment in the text: promises, limits, conditions, dates, amounts,
   and words that set certainty ("may", "for example", "up to", "only", "if"). This is the promise
   list. Rewriting loses these more often than anything else, and the reader relies on them.
2. Read each list and name what its items are (causes, actions, findings, criteria). Items
   of another kind move elsewhere or get flagged. Parallel grammar cannot fix mixed logic.
3. Make items parallel: same opening form (actions start with a verb, findings are all
   sentences or all noun phrases).
4. Apply limits (adjustable working defaults): 5 bullets per list at most, 2 levels at
   most, aim for 12 words per bullet and never exceed 20 (about 2 lines). Two items stay
   two; never pad to three. More than 5 means group them under labels.
5. Remove, in this order: repetition of the headline; throat-clearing ("it is important to
   note that"); hollow verbs ("leverage", "enable", "drive", "optimise", "enhance") unless
   replaced by what actually happens; unquantified intensifiers ("significant", "key",
   "robust", "seamless").
6. For each vague claim, substitute a number or a named thing from the source material. If
   there is none, leave a visible placeholder [unknown: what is needed]. Never invent one.
7. Keep hedges that carry information ("in two of five sites", "estimate"). Cutting them
   turns an assumption into a fact.
8. Define each acronym at first use and keep one term per concept throughout.
9. Keep numbers unchanged, with their tag: [sourced] (source), [assumption] (reasoning) or
   [unknown]. Flag totals that do not add up and figures that conflict between boxes.
10. Keep the user's language. In French: espace insécable before : ; ? ! %, « guillemets »,
   comma as decimal mark, sentence case in headings, no English title case.
11. Compare the new text with the promise list, line by line. Restore anything lost, softened or
    made stronger: split the line first, and pass 20 words only if splitting breaks the meaning. A new commitment never enters by editing.

Ask at most three blocking questions, only where two readings change the meaning;
otherwise choose one and say which.

## Output format

```
Page [n] - [headline, unchanged]

Revised:
- [line]
- [line]

Changes that alter content or need your call:
- [original] -> [revised or removed]: [reason]

Promise list: [n] commitments, [n] kept as they were
| Original | Revised | Kept, or changed and why |
(show only the lines whose wording changed; if none, say so)

Figures: [value, tag, source or reasoning; kept out of the slide lines]
Open items: [unknown: ...]
Words: [before] -> [after]
```

Do not list pure trimming; list anything that drops information or changes emphasis.

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every list contains one kind of item.
- [ ] Every list is grammatically parallel.
- [ ] No bullet exceeds 20 words, except to keep a commitment whole; no list exceeds 5 items; no third level.
- [ ] No claim is stronger or weaker than in the original unless flagged.
- [ ] Every item of the promise list is in the new text with the same strength, or listed as changed.
- [ ] All original figures are present and identical, or their removal is listed.
- [ ] No number, name or fact appears that was not in the input.
- [ ] One term per concept; acronyms defined once.
- [ ] No bullet restates the headline.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Compression into noun stacks ("supplier performance management process uplift") that are
  short and unreadable. Add the verb back.
- Dropping the actor, so "approve budget" does not say who approves.
- Replacing one filler with another: "leverage" becomes "harness".
- Triplets by reflex, inventing a third item or merging a fourth.
- Every bullet shaped "Bold label: explanation that repeats the label".
- Over-cutting a read-alone page until it only makes sense with the speaker in the room.
- Silently fixing a number that looks wrong. Flag it; the author decides.
