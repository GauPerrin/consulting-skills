---
name: review-answer
description: >-
  Gets a second opinion on an answer or document from a helper that did not write it, then offers
  numbered fixes and applies the ones the user picks. Use when the user says "can you improve
  this", "double check that", "is this right", "challenge your answer" or "review before I send
  it". Not for a full slide deck (use deck-quality-check) or a list of what was used to produce an
  answer (use run-report).
---

The author of an answer tends to confirm it. A reviewer who sees only the request and the result
finds more. The goal is a short list of real defects and a choice for the user, not a rewrite
in another style.

## Inputs

- The answer to review and the request that produced it. Default: the last substantial answer.
- The files or data it relied on.
- What it is for and who reads it. Ask only if it changes the verdict.

## Steps

1. Write down the criteria before reviewing: what the user asked, the quality checks of the
   skill that produced the answer, and any standing instructions.
2. If you can start a helper (subagent), start one with fresh context. Give it only the request,
   the answer, the source files and the criteria, never your reasoning. Ask it to recompute
   figures, to look for unsupported claims, and to report defects rather than opinions. For a
   rewritten text, give it the original too, and ask which promises, limits or conditions changed.
   For a page, slide or PDF, it looks at the rendered page, not only the text: overflow, alignment,
   sections that look alike but mean different things, contrast.
3. If no helper is available, review it yourself and label the review "not independent".
4. Check each finding against the source before you accept it. Drop the ones that do not hold,
   and say how many you dropped.
5. Present findings by severity with numbered fixes, and wait for the user's choice.
6. Apply only the chosen fixes. Fixes bring new defects, so check again before you deliver: a helper
   (or yourself, labelled "not independent", if there is none) that sees the new version, the source and the list of fixes, and answers two questions only: is
   each fix done, and did a fix break or add anything? Correct what the fixes
   broke; offer anything else as a new numbered fix. One recheck is enough,
   unless it finds a high-severity defect; then do one more, and stop there.
7. State what changed, what the recheck found, and what is still unverified. If the last corrections
   were not rechecked, say so.

Tell the user that a review costs extra time and usage. It pays off when a promise, a contract term,
money or a person's confidence is at stake. For an ordinary check, one careful reading is enough: say
so rather than start a helper.

## Output format

```
REVIEW
Reviewer:   independent helper (model if shown) | self, not independent
Verdict:    ready | fix first | do not use
Checked:    what was compared with what

| # | Severity | Defect | Evidence | Fix |
|---|----------|--------|----------|-----|

Dropped after checking: n
Not verified: ...

Reply with the numbers to apply, or "all".

After the fixes:
RECHECK     independent helper | self, not independent
Fixes done: n of n      New defects: ... | none      Still open: ...
```

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] The criteria were set before the review.
- [ ] Every finding points to a line, figure or source.
- [ ] Figures were recomputed, not reread.
- [ ] The reviewer line says truthfully whether the review was independent.
- [ ] Nothing was changed before the user chose.
- [ ] The corrected version was checked again, or the answer says it was not.
- [ ] A visual document was looked at as rendered, or the answer says it was not.

## Common failures

- Giving the helper your reasoning, so that it agrees with you.
- Reporting style preferences as defects.
- Accepting a finding without checking it: reviewers make mistakes too.
- Delivering the corrected version as reviewed when only the earlier one was.
- Rewriting the whole answer when two lines were wrong.
- Calling an answer verified when the source data was never available.
