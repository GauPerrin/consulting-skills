---
name: rfp-analysis
description: >-
  Reads a tender, request for proposal or client brief and turns it into a requirements checklist, the scoring logic, the traps and a go or no-go view. Use when the user says "we got an RFP", "analyse this tender", "should we bid", "what are they really asking" or "appel d'offres". Not for writing the answer (use proposal-writer) or pricing it (use effort-estimate).
---

A good analysis stops the team from losing on a technicality or bidding on something it cannot win.
Every requirement is traced to its place in the document, and what the client did not say is kept
apart from what they did.

## Inputs

- The tender or brief, with all annexes. List any annex referred to but not provided.
- What the team knows about the client and incumbents, kept apart from the document, and how it
  was learned.
- Past or current work with this buyer or its advisers, and any link that could be a conflict.
- The team's capacity and the bid deadline if not in the document.

## Steps

1. Extract every dated item: questions deadline, submission, orals, decision, start. Look for
   amendments and published answers: they can change the first version.
2. List each requirement with its page or section. Mark it mandatory or desired using the
   document's own wording; if unclear, mark it unclear and draft a question to the client. If the
   questions deadline has passed, take the stricter reading and record it.
3. Rebuild the scoring grid: criteria, weights, pass thresholds. If weights are absent, say so and
   ask: public buyers often have to publish weights or an order of importance.
4. Flag disqualifiers (format, page limit, signatures, references, certifications, insurance,
   liability terms, lots, variants, separate price file, submission platform and e-signature).
   Contract clauses go to a lawyer: point to them, do not judge them.
5. Read between the lines: repeated words, constraints, what a previous failure may have been.
   Label these as hypotheses.
6. Apply the rules of the procedure, which prevail over habit. In a public or formal tender,
   contact the buyer only through the stated channel and expect questions and answers to reach all
   bidders: a question must reveal no approach, price or client name. Do not use information
   obtained from the buyer outside the procedure or held in confidence from other work. Send it,
   any conflict of interest and any part we played in preparing the tender to legal or compliance.
7. Give a go, no-go or go-if view on five tests: are we free to bid (conflicts, eligibility), can
   we meet every mandatory item, can we win on the scored criteria, can we staff it, is it worth
   it. A mandatory item that cannot be met by submission, alone or with a partner the rules allow,
   means no-go. While the conflict check is open, the view is at best go-if. State what would
   change the view.

## Output format

```
RFP ANALYSIS - [client, subject]
Dates: ...            Annexes and amendments not provided: ...
| # | Requirement | Where | Mandatory / desired / unclear | Can we meet it? | Owner |
Scoring: criterion - weight - pass threshold - our position
Disqualifiers and legal points: ...
Questions to send by [date] through [channel], safe for all bidders to read: ...
Hypotheses about what matters to them: ...
Tests: free to bid / mandatory / win / staff / worth it - pass, fail or not checked, and why
View: go | no-go | go if ...
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every requirement has a page or section reference.
- [ ] Every mandatory item has an owner or is marked as a gap.
- [ ] Weights are copied from the document, or stated as absent.
- [ ] Hypotheses are separated from what the document says.
- [ ] Each of the five tests is marked pass, fail or not checked, with a reason.
- [ ] No question to the buyer reveals our approach, price or another client.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Summarising the tender instead of listing what must be done.
- Treating a desired item as mandatory, or the reverse.
- Missing a requirement hidden in an annex or a template.
- A go view with no test behind it.
- Ringing a contact at the buyer during a formal tender.
