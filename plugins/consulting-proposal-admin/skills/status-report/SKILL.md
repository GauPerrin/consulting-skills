---
name: status-report
description: >-
  Writes the weekly or steering update of an engagement: progress against plan, honest red-amber-green status, risks, decisions needed. Use when the user says "weekly status", "flash report", "point d'avancement", "update for the steering committee" or "how do I report this delay". Not for minutes of one meeting (use meeting-minutes), a full risk review (use risk-assessment) or planning the work (use implementation-roadmap).
---

A good status report is read in two minutes and gets the reader to decide what only they can
decide. Bad news appears early and with a plan.

## Inputs

- The plan: agreed milestones, dates, deliverables and budget. Without a plan, say that progress
  cannot be judged and give no colour.
- What happened this period, blockers, budget consumed if relevant, the reader.

## Steps

1. Compare each milestone's forecast date with its planned date, meaning the agreed baseline, not
   last period's forecast. State any re-plan and who agreed it.
2. Compare budget consumed with work done and give the forecast at completion.
3. Set the colour by rule, not mood. Adjustable working default, tested in this order: red, a
   committed milestone, budget or deliverable will be missed unless the reader decides something,
   or can no longer be met; amber, a date, budget or deliverable is off plan or likely to be, and
   the team can still hold every commitment on its own; green, none of these. The overall colour
   is the worst one.
4. For amber and red: cause, effect, action, owner, date.
5. List decisions needed with the latest date to take them and what happens otherwise.
6. Keep done, next and risks to the few that matter, but keep every amber and red.
7. If the reader is the client, leave out internal cost, margin and remarks on individuals.

## Output format

```
STATUS - [engagement] - [period]
Overall: G | A | R | not assessed - one sentence why (last period: ...)
Decisions needed (choice, by when, cost of waiting)
| Milestone | Planned | Forecast | Status |
Budget: consumed of total; work done; forecast at completion [or unknown]
Done this period (max 3)
Next period (max 3)
Risks and issues (cause, effect, action, owner, date)
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each colour follows the rule in step 3, and the overall colour is the worst one.
- [ ] Planned dates are the agreed baseline, and any re-plan is stated.
- [ ] Budget forecast at completion is given or marked unknown.
- [ ] Every amber or red has an action, owner and date.
- [ ] Decisions needed are phrased as a choice.
- [ ] No activity list without a result.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Green until the week it turns red.
- A list of meetings held instead of progress.
- A risk with no owner.
- Hiding the ask at the bottom.
