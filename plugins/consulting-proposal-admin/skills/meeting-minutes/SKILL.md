---
name: meeting-minutes
description: >-
  Turns notes or a transcript of a meeting into minutes: decisions, actions with owner and date, open points and a short follow-up message. Use when the user says "write up this meeting", "minutes", "compte rendu", "what did we agree" or pastes raw meeting notes. Not for themes across several interviews (use interview-synthesis) or a weekly engagement update (use status-report).
---

Good minutes let someone who was absent know what was decided and who does what by when.
A discussion is not a decision, and a suggestion is not an action.

## Inputs

- Notes or transcript, attendees, date and purpose.
- Who the minutes go to. It changes what may be written. If unknown, ask, or write for the
  widest likely reader.

## Steps

1. Extract decisions: only what was agreed. Record who has authority if stated. Flag to the user
   any change of scope, fees or contractual date: minutes alone may not amend a contract.
2. Extract actions: verb, owner, date. A missing owner or date is written as missing, not
   assigned by you.
3. List open points and disagreements without taking a side.
4. Leave out side remarks, personal judgments and anything said in confidence; tell the user
   separately that something was left out.
5. Draft a follow-up message of five lines at most. The minutes stay a draft until attendees
   have had the chance to correct them.

## Output format

```
MINUTES - [subject] - [date] - draft, corrections by [date]
Present / absent
Decisions: 1. ... (decided by: ..., if stated)
| Action | Owner | Due | Status |
Open points
Next meeting
---
Follow-up message
--- FOR YOU ONLY, DO NOT FORWARD ---
What was left out, what is unclear, assumptions and unknowns, changes needing written agreement
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every action has an owner and a date, or says "missing".
- [ ] No decision recorded that the notes do not support.
- [ ] Any quotation is verbatim, and the notes record it as the speaker's own words.
- [ ] The shared part has no confidential remark, personal judgment or private matter (health,
      pay, individual performance).
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- A chronological retelling of the discussion.
- Turning "we could" into "we will".
- Naming who disagreed when that was not meant to travel.
- Actions with "team" as owner.
