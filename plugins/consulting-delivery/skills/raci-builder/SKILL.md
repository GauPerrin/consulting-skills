---
name: raci-builder
description: >-
  Builds or audits a matrix of who is responsible, accountable, consulted and informed for each activity or decision, and fixes the conflicts it exposes. Use when asked "who does what", "clarify roles between these teams", "RACI for this project", "nobody owns this" or "too many people sign off". Not for designing structure and governance of an organisation (use operating-model), planning adoption (use change-plan), milestones and dependencies (use implementation-roadmap) or assessing people's influence and stance (use stakeholder-map).
---

# RACI builder

A good matrix settles arguments: for each contested activity one role answers for the outcome, the people doing the work are named, and consultation is limited to those whose input changes the result. Most matrices fail because they list vague activities and give everyone a letter.

## Inputs

- Scope (process or project) and where it starts and ends.
- Roles involved.
- Where confusion or delay occurs today.

Ask at most three blocking questions. Do not invent roles or assign them without saying the assignment is proposed.

## Steps

1. List 8 to 25 activities or decisions, each as verb plus object with a visible end ("approve the launch budget", not "budget"). Split any row where different people would be accountable for different parts.
2. Use roles, not people's names, as columns. A committee cannot be Accountable; name its chair or a role.
3. Assign:
   - **A** answers for the outcome and has the authority to say yes or no. Exactly one per row.
   - **R** does the work. At least one per row; "A/R" in one cell is allowed.
   - **C** gives input before; two-way, and the A must be able to say what changes with it.
   - **I** is told after; one-way.
   - Blank is the default.
4. Count and test every row and column, and report the counts:
   - rows with zero or several A, or no R;
   - rows with more than 3 C: cut or move to I;
   - with four or more roles, a column that is A on more than about 40 percent of rows (working default): likely bottleneck;
   - a column with no R or A: does the role belong;
   - a column that is C almost everywhere: a veto in disguise;
   - A without the budget, information or authority to decide;
   - the same role doing and approving where a control requires two people (payments, access, safety, compliance).
5. For each problem row, give the current conflict, the proposed assignment and what the losing party gives up. Leave genuinely disputed rows marked "to decide" with who can settle them.
6. Add escalation: who breaks a tie between A and a C, and within how long.
7. State how it will be validated: walk two real recent cases through the matrix with the roles present.

Delays, volumes and other facts are **[sourced]**, **[assumption]** (reasoning) or **[unknown]**; counts taken from the matrix itself need no tag.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Scope: from ... to ...   Status: draft | validated by ...
| # | Activity or decision | Role 1 | Role 2 | Role 3 | Note |
|---|----------------------|--------|--------|--------|------|

Test results: rows without one A: [...] / without R: [...] / over 3 C: [...] / column loads: A, R, C per role
Changes versus today: [row — from — to — who gives up what]
To decide: [row — options — who settles]
Escalation: ...
Validation cases: ...
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every row has exactly one A or is marked "to decide".
- [ ] Every row has at least one R or is marked "to decide".
- [ ] No row has more than 3 C without a written reason.
- [ ] Activities start with a verb.
- [ ] Column counts were computed and match the matrix.
- [ ] No control conflict remains unflagged.
- [ ] Draft assignments are labelled proposed.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Rows as topics ("communication"), so letters mean nothing.
- "R" given to everyone who attends the meeting.
- Accountability placed two levels above the people who have the facts.
- Using C to avoid saying someone is only informed.
- Publishing the grid without testing it on a real case, so it is never used.
