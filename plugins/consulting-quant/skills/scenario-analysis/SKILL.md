---
name: scenario-analysis
description: >-
  Builds a small set of internally consistent alternative futures in which several drivers
  move together, runs each through the same model, and tests which choice holds up across
  them. Use when asked what if the market turns, best and worst case, stress test the
  plan, plan for uncertainty, or how robust is this decision. Not for moving one or two
  drivers at a time, tornado charts or break-even (use sensitivity-analysis), or for
  building the model itself (use financial-model).
---

Good scenarios are a few coherent stories, each a specific combination of driver values
that could plausibly happen together, run through one unchanged model. They are named for
what happens in the world, not "good" and "bad", and they lead to a decision rule: which
option wins in each, which is robust, and which early signal tells us which world we are
in. Every driver value carries a tag: **[sourced]**, **[assumption]** (with reasoning) or
**[unknown]**. Probabilities are optional and must be defended if used.

## Inputs

- The decision or plan being tested, and the output metric (NPV, EBITDA, cash low point).
- The model or the base-case numbers with their drivers. If there is no model, build a
  minimal driver formula first and show it.
- Known external uncertainties (demand, price, input cost, regulation, competitor moves).
- Whether the client wants probabilities. Default: no probabilities, robustness instead.

## Steps

1. List the drivers of the output metric and rate each on impact and uncertainty. If a
   sensitivity analysis exists, use its tornado ranking for impact.
2. Pick the two most uncertain high-impact drivers that are not correlated as the axes
   (a 2x2 gives four worlds). Correlated drivers do not form axes; they move inside a world.
3. Write each world as a two-line story, then set every driver to a value consistent with
   that story. Check pairs that must move together: demand and price in a commodity cycle,
   volume and unit cost through scale, inflation in both prices and wages, rates and
   valuation multiples. Write the linkage rule you used.
4. Keep three to four scenarios. A "base case" is usually one of them; say which and why.
   Base plus and minus 10% on every driver is a sensitivity, not a scenario.
5. Run every scenario through the same model with only driver values changed. Do not
   edit formulas per scenario.
6. Verify the arithmetic: the base scenario must reproduce the base-case output exactly;
   for one non-base scenario, recompute the output by hand from its drivers and show it.
7. If probabilities are used: they sum to 1.00 (check it), each has a stated rationale,
   and expected value = sum of probability x scenario output, computed on outputs. Never
   compute the output of averaged inputs: with non-linear models (margins, discounting,
   capacity limits) that is not the expected value.
8. For a choice among options, build the option x scenario grid, then report: the winner
   per scenario, the option with the best worst case, and the maximum regret of each
   option (best output in that scenario minus the option's output).
9. Define signposts: for each scenario, one or two observable indicators with a threshold
   and date that would tell management it is unfolding, and the action it triggers.

## Output format

```
SCENARIOS - [decision / plan], metric: [NPV | EBITDA | ...] in [unit]
Axes: [driver A] (low/high) x [driver B] (low/high); linkage rules: [..]

| Driver | Base | [Scenario 1 name] | [Scenario 2 name] | [Scenario 3 name] | Tag |

Stories
  [Scenario name]: [two lines on what happens and why the drivers combine this way]

Results ([unit])
| Option | [Scen 1] | [Scen 2] | [Scen 3] | Worst | Max regret | [Expected value] |

Probabilities (if used): [p1 + p2 + p3 = 1.00], rationale: [..]
Reading: [which option wins where; which is robust; what would change the call]
Signposts: [indicator, threshold, date -> scenario -> action]
Arithmetic check: base reproduces base case [yes/no]; [scenario] recomputed by hand
  [working] = [value], match [yes/no]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Three or four scenarios, each with a story, named for the world not the outcome
- [ ] Every scenario moves several drivers, with stated linkage rules between them
- [ ] Same model and formulas for all scenarios; only driver values differ
- [ ] Base scenario reproduces the base case exactly
- [ ] One non-base scenario recomputed by hand and matching
- [ ] If probabilities appear, they sum to 1.00 and expected value is taken on outputs
- [ ] Each driver value tagged
- [ ] Signposts are observable, with a threshold
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- "Optimistic / pessimistic" built by flexing every driver in the same direction, which
  describes no real world and overstates the spread.
- Impossible combinations, such as booming demand with collapsing prices in a tight market.
- Probabilities invented to two decimals to produce an expected value nobody can defend.
- Expected value computed from the average of inputs rather than the average of outputs.
- Scenarios that change the decision nobody is taking, so the exercise informs nothing.
- Treating the base case as the most likely without saying why.
