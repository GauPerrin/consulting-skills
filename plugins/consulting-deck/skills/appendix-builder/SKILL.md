---
name: appendix-builder
description: >-
  Plans and organises the backup pages behind a main deck: what to include, which challenge
  each page answers, order, index and traceability of figures. Use when the user says "what
  goes in the appendix", "prepare backup slides", "they will challenge our numbers", "move
  the detail out of the main deck". Not for the main storyline (use recommendation-deck),
  oral answers and talk track (use speaker-notes) or reviewing the finished deck (use
  deck-quality-check).
---

# Appendix builder

A good appendix lets the presenter answer a hard question in seconds with a page that
agrees with the main deck. It is organised by the questions people will ask, not by the
analyses the team happened to run.

## Inputs

- Main deck pages or headlines, with their claims and figures.
- Available analyses, data and sources; audience and their likely concerns.
- Ask at most three blocking questions; otherwise state assumptions.

## Steps

1. List every claim and figure in the main deck. For each, note what a sceptic would ask:
   where does it come from, how was it computed, what was excluded, how sensitive is it,
   what about my unit, what else was considered.
2. Keep a backup page only if it answers one of these or records a required item
   (methodology, definitions, assumptions). Work that answers none stays in the files.
3. Decide placement: if the decision cannot be taken without it, it belongs in the main
   body. Unfavourable evidence that changes the answer must not be buried here.
4. Trace figures: recompute each main-deck number from its backup, matching value, unit,
   period, scope and rounding. Report every mismatch and explain or leave it open.
5. Tag each figure [sourced] (document, date), [assumption] (reasoning) or [unknown]. An
   important claim with no backup is listed as a gap; never fill it with invented data. A
   calculated figure takes the weakest tag among its inputs.
6. Order by main-deck section, number as A1, A2 and so on, and give an index from question
   to page.
7. Make each page stand alone: a headline stating its answer, units, source, date and the
   main page it supports. It may be denser than the main body but must be legible.
8. Before sharing, check for what should not travel: individual salaries or performance,
   named interview quotes, other clients' data, internal comments. Remove or anonymise.

Output in the user's language, French typography for French.

## Output format

```
| Ref | Headline of backup page | Question it answers | Supports main page | Source, date, tag | Status |
|-----|-------------------------|---------------------|--------------------|----------------|--------|

Index: [question -> ref]
Figure reconciliation:
| Figure | Main page value | Backup value | Ref | Match / mismatch (why) / not checkable |
Gaps: [claim without backup, what would close it]
Removed or anonymised: [category and page only, never the removed content]
Left out: [analysis, why]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every backup page answers a named question or is a required reference page.
- [ ] Every main-deck figure appears in the reconciliation with a result.
- [ ] No unexplained mismatch is marked as matching.
- [ ] Every page with figures has source, date, units and the main page it supports.
- [ ] Evidence the decision depends on, including any that would change the answer, is in
  the main body.
- [ ] No individual salary or performance data, attributable quote without consent, other
  client's data or internal comment remains.
- [ ] Gaps are listed, or "none" is stated after the sweep.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- The appendix is a dump of discarded slides, several times longer than the deck.
- Backup built on an older data extract, so totals differ from the main page.
- No index, so the presenter scrolls while the room waits.
- The base of a percentage, the sample size or the period is missing.
- Assumptions scattered across pages with no single list.
- Interview comments identifiable from the role and the wording.
- Nothing on the alternative the audience actually prefers.
