---
name: mece-check
description: >-
  Audits an existing list, segmentation or tree for overlaps, gaps, mixed levels
  and double counting, then returns a corrected version. Use when the user asks
  "is this MECE", "are we missing anything", "do these categories overlap",
  "clean up this list", or "why don't these categories add up". Not for building
  a breakdown from a question (use issue-tree), turning points into an argument
  (use pyramid-structure) or defining customer segments from data (use
  customer-segmentation).
---

# Overlap and gap audit

A good audit shows the specific case that lands in two boxes or in none, says whether
it matters, and repairs the list with the smallest change. "Not quite MECE" without a
case is not a finding.

## Inputs

- The list or tree as it stands, and what it is supposed to cover (the parent).
- What it will be used for: counting and budgeting demand strict separation; an agenda
  or a brainstorm does not.
- Any figures attached to the items.
- Ask at most three blocking questions.

## Steps

1. Write the parent in one line. If it is missing, infer it and say so.
2. Name the sorting basis of each level (region, product, stage, cause). Two bases in
   one level is usually the root defect; report it first.
3. **Overlap**: for each pair that could collide, try to name one concrete case that
   belongs to both. Over about eight items, group first, then test within and across
   groups.
4. **Gap**: construct awkward cases and place them: the newest, the smallest, the
   largest, the mixed one, the one that is neither. Also ask what a sceptical insider
   would say is absent. Label added items as proposals.
5. **Level**: find items that are a subset or an example of another, or the parent
   restated.
6. **Boundaries**: ranges and dates must have no shared or missing edge. "0-10, 10-50"
   leaves 10 in two places; write "under 10, 10 to under 50".
7. **Arithmetic**, when figures exist: sum the items against the parent total, and
   shares against 100%. A sum above the total signals overlap or mixed periods; below
   it, a gap. State the difference. A matching total does not prove separation, since
   an overlap can offset a gap.
8. **Severity**:
   - **blocking**: double counting in a quantified list, or an omission that could
     change the decision;
   - **worth fixing**: a reader would be confused about where something goes;
   - **tolerable**: edge cases; state a tie-break rule instead of restructuring.
9. Repair. Choose one basis per level, redefine edges, merge or split. Map every
   original item to its new place.

Do not force separation where the content interacts: causes can reinforce each other
and risks can trigger one another. Make the definitions distinct and note the link.
"Other" is acceptable only if small (under about 10% of the total [assumption: default])
and its contents are stated.

Tag every number [sourced: origin], [assumption: reasoning] or [unknown]. Never adjust
a figure to make a total close.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Parent: {what the list must cover}     Use: {purpose}
Verdict: {sound | sound with tie-break rules | needs rework} - {one-line reason}

| Defect | Items | Case that proves it | Severity | Fix |

Cases tried: {case -> where it lands, in original and corrected versions}
Arithmetic: {sum vs total, difference, or "no figures"}

Corrected version (basis: {basis})
- {item}: {definition, including edges}

Mapping
| Original item | Now in | Note |

Tie-break rules: {rule}
Proposed additions to confirm: {item} - {why}
```

If the list is sound, say so, show the cases tried, and change nothing.

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each overlap or gap finding names a concrete case.
- [ ] The sorting basis of every level is stated.
- [ ] Every original item appears in the mapping; none vanished.
- [ ] The corrected version was run through the same overlap and gap cases.
- [ ] Sums were computed wherever figures exist.
- [ ] Added items are marked as proposals, not presented as facts about the business.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Judging by the labels.** Distinct words can cover the same things ("retention" and
  "loyalty"). Test with cases, not names.
- **Completeness by "Other"**, which makes any list exhaustive and useless.
- **Cosmetic repair**: renaming items while keeping two bases.
- **Over-correction**: rebuilding a good-enough agenda into a matrix nobody can use.
- **Time buckets without dates**: "short, medium, long term" with no limits.
- **Checking only the top level**, while the double count sits two levels down.
