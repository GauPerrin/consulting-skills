---
name: source-validation
description: >-
  Fact-checks claims and figures and judges how far each source can be trusted,
  giving a verdict and a safe wording per claim. Use when the user asks "is this
  number right", "can I quote this", "where does this statistic come from", "check
  my sources", or before client material goes out. Not for summarising what sources
  say (use research-synthesis) or for reviewing a whole deck's logic and layout
  (use deck-quality-check).
---

# Source validation

The unit of judgement is the claim, not the source: a good publisher can carry a bad
number. A good result tells the author, claim by claim, what can be said, in which
words, and what must be removed.

## Inputs

- The claims or the document containing them, and the cited sources where available.
- What the claims will be used for, which sets how strict to be.
- Whether web access or the original files are available.
- Ask at most three blocking questions; usually only the missing source file matters.

## Steps

1. Split the text into atomic claims (one fact each). Triage: first those that would
   change the decision or embarrass the author if wrong. If there are more than about
   15 [working default, adjust to the time available], check the 15 most consequential
   in full and list the rest as not checked.
2. Trace each to its origin: the study, dataset or filing that first produced it.
   An article quoting a report is a relay, not evidence.
3. Open the origin and locate the passage. Compare wording, number, unit, year,
   population and strength of verb ("may" turned into "will").
4. Examine how it was produced: who paid, who was asked or measured, sample size,
   period, definition, and whether it is a measurement, an estimate or a forecast.
5. Look for independent corroboration and for credible contradiction. Search for the
   opposite claim, not only for support.
6. Run the arithmetic: recompute percentages, ratios and growth rates; check parts
   against totals; divide large numbers by a base (per person, per firm, share of GDP)
   to see whether the magnitude is possible. Tag the base used.
7. Give a verdict:
   - **Confirmed**: seen in the origin, method adequate for this use;
   - **Partly supported**: true in a narrower form than stated;
   - **Unverified**: origin not found or not accessible;
   - **Contradicted**: origin or better evidence says otherwise.
8. Decide the use: **use**, **use with caveat** (write the caveat), or **remove**.
   Only Confirmed may be used plain. Partly supported and Unverified need a caveat or
   removal; Contradicted is removed or replaced by the corrected figure.

Without access to the origin, the verdict cannot exceed Unverified, however familiar
the figure looks. Memory is not verification; say what you recall and label it.
Never supply a citation, title, page or link that has not been checked.

Tag every number [sourced: origin, location], [assumption: reasoning] or [unknown].

Warning signs that call for a full check: a round number with no method; "studies
show"; a percentage with no base; a relative change with no absolute level; a survey
of the publisher's own customers; a market forecast visible only in a sales teaser;
causation drawn from correlation; a chain of citations that loops back.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Verdict summary: {n} confirmed, {n} partly, {n} unverified, {n} contradicted,
{n} not checked
Fix before sending: {claims that must change, most serious first}

| # | Claim as written | Origin found | Verdict | Problem | Use | Safe wording |

Source notes
| Source | Type | Date | Interest | Method visible? | Fit for this use |

Not checked: {claims and why}
To verify next: {claim - where to look or whom to ask}
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every row is a single claim.
- [ ] No "Confirmed" verdict without the origin having been opened.
- [ ] Verdict counts add up to the number of claims listed, including not checked.
- [ ] Each "use with caveat" and "partly supported" row has a ready-to-paste wording.
- [ ] Recomputable numbers were recomputed.
- [ ] No row marked "use" has a verdict other than Confirmed.
- [ ] No link or reference appears that was not actually retrieved or supplied.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Reputation shortcut.** A known name accepted without finding the passage.
- **Relay counted as proof**, or two relays counted as two proofs.
- **Right number, wrong object**: a global figure used for one country, a forecast
  quoted as an actual, an old year presented as current.
- **Vague verdicts** such as "seems reliable", which tell the author nothing to do.
- **Calling a claim false because it was not found.** Not found is Unverified;
  Contradicted needs contrary evidence.
