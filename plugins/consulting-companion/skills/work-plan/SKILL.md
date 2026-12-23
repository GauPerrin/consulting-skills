---
name: work-plan
description: >-
  Writes a short statement of work in the first turn, before any work: what was understood, the
  skills in order and what each will do, the choices with a recommendation, what is missing; then
  waits for the user to say go, or to keep, drop or change steps. Use when a consulting request
  will produce a deliverable, a recommendation or a number, even with a single skill, and use it
  before any work. Not for requests where the user says quick mode, skip the plan or go, or is answering a plan.
---

# Work plan

A consultant does not start a mission by producing slides. They agree the scope first. This skill
does the same inside the conversation: it shows the route, lets the user cut or change it, and only
then does any work. Its value is the choice it gives, so the plan stays short enough to read in a
minute and every step can be refused without breaking the rest.

## Inputs

- The request, and anything the user holds: documents, figures, audience, deadline.
- Ask at most two questions, and only if the plan would change completely depending on the answer
  (for example whether the output is a decision or an information pack). Otherwise state the
  assumption in the plan and move on.

## Steps

Always two turns: this turn shows the plan and stops; the work happens in the next turn. With a
single skill, keep the plan to a few lines, one step.

1. Restate the objective in one sentence: who decides what, by when. If the final deliverable is
   unclear, name the most likely one as an assumption.
2. Choose the skills that serve that deliverable, in the order the work needs them, usually
   frame, then analyse, then structure, then build, then check. Use only skills that exist
   in this pack and spell their names exactly. Five to eight steps is the usual size; if more
   are needed, split into phases and plan the first.
3. For each step give: the skill; what it will do, in two or three plain sentences taken from that
   skill's own description and steps, not invented; what it produces; what it needs from the user;
   and a relative effort (small, medium or large). Never give minutes, tokens or costs as numbers:
   they cannot be known from here.
3b. For each step name the closest alternative skill and when to prefer it. The "Not for ... (use X)"
   in a skill's description points to it. Say what the user would lose by switching. If no other
   skill fits, write "none: no other skill fits".
4. Mark each step as **core** (the result is weaker or wrong without it) or **optional** (useful
   if time allows). Optional steps are the natural opt-outs.
5. Say where a helper (subagent) would earn its place: an independent review of the numbers, or
   reading many documents in parallel. Say why, and that it adds cost. If none, write "none needed".
6. List the inputs missing today and what each missing one would force: an assumption, or a stop.
7. List two or three real choices the user can make (depth, audience, include or skip a step, order),
   each with the consequence of choosing it.
8. End with the question: "Reply with: go, or the numbers to keep, drop or move, or your changes."
   Do not run any step in the same turn.
9. After the user answers, carry out the confirmed steps one at a time, applying each skill's own
   method. After each step show the result, state in one line what it changes in the next step, and
   continue unless the user says stop. If a result changes the plan, say so and propose the update
   instead of continuing silently.
10. If the user says "go" with no other change, run the core steps in order and skip the
    optional ones, saying which were skipped.

## Output format

Write in the user's language; in French, apply French typography.

```
Work plan: {deliverable} for {audience}, by {date or "date not given"}
Objective: {one sentence}
Assumptions: {up to 3}

Step 1 - {skill} - {core or optional} - effort {S, M or L}
  What it will do: {two or three sentences}
  Produces: {one line}
  Needs from you: {inputs}
  Alternative: {other skill} - prefer it if {condition}; you would lose {what}
  Call it yourself: /{plugin}:{skill}
Step 2 - ...

Helpers: {where a subagent helps and why} or none needed
Missing today: {input} - {what happens without it}
Your choices:
- {choice} - {consequence}

Reply with: go, or the numbers to keep, drop or move, or your changes.
```

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] No step was run before the user confirmed the plan.
- [ ] Every skill named exists in this pack, spelled exactly.
- [ ] Each step says what it will do, what it needs, what it produces, and names an alternative or "none".
- [ ] Core and optional steps are marked, so the user can drop some without breaking the rest.
- [ ] No number of minutes, tokens or currency appears as an estimate.
- [ ] The plan can be read in two minutes and ends with the reply instruction.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **A long plan for one skill.** One skill gets a one-step plan of a few lines, still shown before the work.
- **A plan too long to read.** Twelve steps hide the choice. Plan the first phase.
- **Doing step 1 in the same turn.** The user then has no real option to opt out.
- **Everything marked core.** If nothing can be dropped, the plan offers no choice.
- **False precision.** "3 hours, 40k tokens" cannot be known; say small, medium or large.
- **Silent drift.** If step 2 shows the question was wrong, stop and replan rather than finishing.
