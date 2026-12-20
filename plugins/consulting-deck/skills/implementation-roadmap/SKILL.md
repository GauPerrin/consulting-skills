---
name: implementation-roadmap
description: >-
  Turns a decided initiative into workstreams, dated milestones, dependencies, owners and a
  critical path. Use when the user asks for "a roadmap", "a 90-day plan", "the next steps
  over 12 months", "a Gantt", "how do we roll this out". Not for getting people to adopt the
  change (use change-plan), who approves or is consulted on each task (use raci-builder), a
  risk register (use risk-assessment) or whether to invest at all (use business-case).
---

# Implementation roadmap

A good roadmap can be managed against: each milestone is an observable state with a date and
one owner, dependencies are explicit, and a slip shows up early enough to act. A bar chart
of activities is not one.

## Inputs

- The decision being implemented and the outcome with its measure and target date.
- Fixed constraints: deadlines, budget, freeze periods, people available.
- Ask at most three blocking questions; otherwise state assumptions.

## Steps

1. State the end state as something verifiable, then work backwards from it.
2. Define 3 to 6 workstreams by deliverable, not by department. Each has one named owner
   (a role if no name is known); two owners means none.
3. Write milestones as states, not activities: "contract signed", not "negotiate". Each has
   an acceptance test. In the first two quarters, leave no active workstream more than 6
   weeks without a milestone (adjustable working default), or slips stay hidden.
4. List dependencies as "B cannot start until A is finished" (if only the end of B depends
   on A, split B), including external ones (approvals, procurement, hiring, IT releases,
   notice periods, holidays).
5. Compute the critical path: for each chain, add durations in order; earliest finish of a
   task is the latest earliest finish of its predecessors plus its duration. Run the
   arithmetic and compare with the target date. If it does not fit, say so and show the
   options (scope, people, date). Never compress durations silently.
6. Check capacity: sum the person-days per role per month against the time available after
   business-as-usual work. Over 100% is infeasible; flag over 80% as too little slack
   (adjustable working default).
7. Add decision gates where money or irreversible steps are released, each with criteria to
   continue, change or stop.
8. Give the first 30 days in detail and later phases coarser; precision a year out is false.
9. Tag every duration, effort and cost [sourced] (source), [assumption] (reasoning) or
   [unknown]. A calculated total takes the weakest tag among its inputs. An [unknown] on
   the critical path becomes a first-month action.

Output in the user's language, French typography for French.

## Output format

```
End state: [verifiable], by [date]

| ID | Workstream | Milestone (state) | Acceptance test | Owner | Due | Depends on | Duration and tag |
|----|------------|-------------------|-----------------|-------|-----|------------|------------------|

Timeline: [workstreams by month or quarter, gates marked]
Critical path: [IDs], total [n] weeks [tag] vs [n] available, slack [n]
If it does not fit: [options on scope, people, date]
Capacity: [role, month, demand, available, gap]
Gates: [date, decision, decider, criteria]
First 30 days: [action, owner, date]
Assumptions and unknowns: [...]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every milestone is a state with an acceptance test, one owner and a date.
- [ ] Every dependency points to an existing ID, with no circular chain.
- [ ] No milestone is dated before its predecessors can finish.
- [ ] Critical path arithmetic is shown and compared with the deadline.
- [ ] Capacity was compared with demand, or marked [unknown] with an action.
- [ ] No workstream has a gap over 6 weeks between milestones in the first two quarters.
- [ ] At least one gate precedes the largest or irreversible commitment.
- [ ] All durations are tagged.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Everything starts in month one and runs in parallel, with the same few people on it.
- Phases that all fall neatly on quarter boundaries, derived from no duration.
- "Workshops", "ongoing communication" listed as milestones.
- External lead times ignored: procurement, employee consultation, data migration.
- No business-as-usual load, so people are planned at full availability.
- A pilot with no success criteria, followed by a rollout already dated as if it passed.
- Benefits starting the day of go-live, with no ramp-up.
