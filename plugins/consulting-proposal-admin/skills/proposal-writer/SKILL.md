---
name: proposal-writer
description: >-
  Drafts a consulting proposal from the client's need: understanding, approach, work plan, deliverables, team, fees placeholder, assumptions. Use when the user says "write the proposal", "draft our offer", "statement of work", "proposition commerciale" or "answer this brief". Not for analysing the tender first (use rfp-analysis), estimating days and fees (use effort-estimate) or the slide storyline alone (use recommendation-deck).
---

A good proposal shows the client their own problem, better stated than they stated it, and then a
way through it that they can believe. It never invents a reference, a CV, a figure or a price.

## Inputs

- The client's brief, tender or meeting notes.
- What the firm can truthfully claim: references, people, methods. Ask; never invent.
- Which references and CVs may be shown: client permission, anonymisation, the person's consent.
- Scope limits, timing, budget signals, and the format or page limit required.

## Steps

1. Restate the need: situation, why now, the question to answer, what success looks like. Never
   attribute to a person a remark made in private.
2. Set the scope: in, out, and the assumptions the price depends on.
3. Design the approach in phases. For each: question answered, activities, deliverable,
   client inputs needed, decision at the end.
4. Map every mandatory requirement and scored criterion to a section. The buyer's template,
   section order and page limit override the format below.
5. Add team and references only from what was provided and cleared for use; otherwise leave a
   marked placeholder. Name only people confirmed available. In reused text, remove whatever
   identifies another client or its figures.
6. Fees: use figures the user gives, or leave a placeholder. Never guess a rate. If a separate
   price file is required, put no price or rate in the technical document. In a formal tender,
   add no terms, reservations or unrequested variant unless the rules allow it, because the offer
   can be rejected; send any deviation to a lawyer.
7. Add risks with what each side does about them, and the next step.
8. Re-read as the evaluator: could this text be sent to another client unchanged? If so,
   the understanding section is too generic.

## Output format

```
PROPOSAL - [client] - [subject] - draft
1. Our understanding
2. Objectives and success criteria
3. Scope (in / out / assumptions)
4. Approach and work plan (phase, deliverable, client input, decision, weeks)
5. Team [placeholder if not provided]
6. References [placeholder if not provided]
7. Fees and terms [placeholder if not provided]
8. Risks
9. Next step
--- INTERNAL, DO NOT SEND ---
Placeholders to fill; unconfirmed assumptions and unknowns
Coverage: requirement or scored criterion - section - covered | partly | no
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] No reference, name, credential or price that the user did not provide.
- [ ] Every mandatory requirement and scored criterion is mapped to a section.
- [ ] The buyer's structure, page limit and price separation are followed, or none is imposed.
- [ ] Every client reference and CV is cleared for use, or marked "to clear".
- [ ] Each phase ends in a deliverable and a decision.
- [ ] Scope exclusions are written.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Opening with the firm's history instead of the client's problem.
- Activities with no deliverable.
- Silent assumptions that become free work later.
- Invented experience that the team cannot defend at the oral.
- Another client's name or figures left in reused text.
