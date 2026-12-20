---
name: risk-assessment
description: >-
  Builds a risk register: uncertain events, their causes and consequences, likelihood,
  impact, mitigations, owners and triggers. Use when the user asks "what could go wrong",
  "risks and mitigations slide", "heat map", "pre-mortem", "why might this fail". Not for
  individual people's influence and stance (use stakeholder-map), alternative futures (use
  scenario-analysis), varying numeric drivers (use sensitivity-analysis) or the plan itself
  (use implementation-roadmap).
---

# Risk assessment

A good register changes what people do: each risk is a specific event that may or may not
happen, rated on a stated scale, with an action that reduces it, someone watching for it and
a short list of the few that leadership must decide on.

## Inputs

- The objective and time horizon the risks are measured against.
- The plan or decision, known constraints, any existing list or company rating scale.
- Ask at most three blocking questions; otherwise state assumptions.

## Steps

1. State objective and horizon. Impact means damage to this objective.
2. Generate risks across demand, delivery, technology, suppliers, people, finance, legal
   and external. Then run a pre-mortem: assume it failed at the horizon and write why.
3. Write each as "Because of [cause], [event] may occur, leading to [consequence]".
   Already certain items are issues, list them apart. "Lack of budget" alone is a cause.
   Name a dependency on a person by role, and never speculate on anyone's health, plans to
   leave, competence or motives.
4. Define scales before rating. Adjustable working default, [assumption] until the user
   confirms: likelihood within the horizon 1 = under 10%, 2 = 10 to under 30%, 3 = 30 to
   under 50%, 4 = 50 to under 70%, 5 = 70% or more; impact 1 to 5 anchored in the
   objective's units (money, weeks of delay, quality), written out for each level.
5. Rate inherent level, then residual after mitigation. A mitigation lowers likelihood
   (prevention) or impact (contingency); say which. A residual improvement needs a named
   action with a date, and is the level expected once that action is done, not today's.
6. Score = likelihood x impact, and check every multiplication. Scores only rank roughly:
   every inherent impact 5 goes to the top list even if unlikely, then the highest residual
   scores fill it up to 5. If impact-5 risks alone exceed 5, list them all.
7. Look for links: several risks sharing one cause are one exposure, not independent ones.
8. Choose a response: avoid, reduce, transfer, or accept (with who accepts).
9. Give each top risk a trigger: an observable early signal, threshold and check date.
10. Tag every probability and amount [sourced] (source), [assumption] (reasoning) or
    [unknown]. Without data, a likelihood is a judgment: say so.

Do not invent facts about the client or its market; phrase unverified exposure as a
question to check. Output in the user's language.

## Output format

```
Objective and horizon: [...]
Scales: [likelihood levels; impact levels with units]

| ID | Because of... | Event | Consequence | L (tag) | I (tag) | Score | Response: action, who, date | Residual L x I | Risk owner | Trigger |
|----|---------------|-------|-------------|---------|---------|-------|-----------------------------|----------------|------------|---------|

Top risks (5, more only if all are impact 5): [ID, why, decision needed from leadership]
Shared causes: [cause -> IDs]
Issues already happening: [...]
Unknowns to resolve: [question, who, by when]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every risk has cause, uncertain event and consequence.
- [ ] Scales are written out with units before any rating.
- [ ] All scores equal likelihood times impact.
- [ ] Every impact-5 risk is in the top list or its exclusion is justified.
- [ ] Every mitigation is an action with an owner and date.
- [ ] Residual ratings differ from inherent only where an action explains it.
- [ ] Each top risk has an observable trigger.
- [ ] No issue already happening is listed as a risk.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Generic risks valid for any project ("resistance to change", "delays").
- Every risk rated medium-medium, so nothing is prioritised.
- "Monitor closely" or "communicate regularly" offered as mitigation.
- The risk that the recommendation itself is wrong (core assumption false) left out.
- Owner set to "the project team".
- Likelihood judged without a horizon.
- Risks about named individuals written into a register that circulates widely. Describe
  the dependency by role ("single holder of pricing knowledge") and keep judgments out.
