---
name: strategic-options
description: >-
  Frames a few distinct, mutually exclusive choices for one strategic decision, compares them on weighted criteria and conditions, and recommends one. Use when the user asks "what are our options", "should we build, buy or partner", "stay or exit", "which path should we take" or "help the board decide between these". Not for inventorying growth sources against a target (use growth-strategy), costing one investment (use business-case) or writing the memo that asks for approval (use decision-memo).
---

# Strategic options

A good set offers real choices: different in kind, each feasible and defensible by someone reasonable, compared on the same basis, ending in one recommendation with the conditions that would overturn it.

## Inputs

- The decision question, decision maker and deadline.
- Constraints (capital, legal, timing) and objectives.
- Known facts, and any option already favoured.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Phrase the question** as one choice with scope and horizon.
2. **Set pass/fail constraints first**, then weighted criteria (four to six, not overlapping, weights totalling 100%). An option failing a constraint is dropped, not scored; a failing baseline stays as the reference, marked as such. Fix weights before scoring; changing them afterwards to favour an answer is the classic manipulation.
3. **Generate options from different logics** (where to play, how to win, build/buy/partner, act now or wait for a trigger). Always include the momentum baseline with its cost of inaction. Keep three or four, baseline included.
4. **Test distinctness**: could two be done together at full scale? Then they are one option or two components. Do they differ only in budget or speed? Then they are variants.
5. **Remove straw men.** Each option needs a sentence saying who would sensibly choose it and why. "Do everything" is not an option.
6. **Describe each identically**: what we do, what we stop doing, investment, value range, time to effect, reversibility, main risk.
7. **State what must be true** for each option to win, then rank those conditions by uncertainty and impact, with the cheapest test for each.
8. **Score** 1 to 5 with written anchors per criterion and a reason per score; 5 is always best, so low risk and low cost score high. Compute weighted totals and recompute them.
9. **Stress the ranking**: vary each weight by plus or minus 10 points (not below zero, rescaling the rest) and each uncertain score by 1, one at a time. If the leader changes, or the top two are within 0.3 points (working default), call it close and name what would separate them.
10. **Recommend one** (or a staged path with a dated trigger). Say what is given up, and the trigger that would reverse the choice. Do not let the total decide alone: explain it in words.

Every figure is tagged **[sourced]**, **[assumption]** or **[unknown]**. A calculated figure takes the weakest tag among its inputs.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
DECISION: <question> | Decider: | By:
RECOMMENDATION: <option>, because <two reasons>. Given up: <...>

CONSTRAINTS AND PROFILE
| | Baseline | Option A | Option B | Option C |
|---|---|---|---|---|
| Passes constraints |
| What we do |
| What we stop |
| Investment |
| Value range |
| Time to effect |
| Reversibility |
| Main risk |

SCORES
| Criterion | Weight | Base | A | B | C | Reason |
| Weighted total | 100% | | | | |
Robustness: <stable / close, what flips it>

WHAT MUST BE TRUE
| Option | Condition | Confidence [tag] | Test | Cost and time |

NEXT STEPS AND REVERSAL TRIGGER:
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] A momentum baseline is included with its consequences.
- [ ] Options are mutually exclusive and differ in logic.
- [ ] No straw man: each has a case for it.
- [ ] Weights total 100% and were set before scores; totals recomputed.
- [ ] Sensitivity of the ranking is reported.
- [ ] Recommendation states what is given up and the reversal trigger.
- [ ] Every figure is tagged.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- One real option between a timid and a reckless one.
- Criteria written to fit the preferred answer.
- False precision: a 3.6 against 3.5 presented as decisive.
- Comparing options over different horizons or with different cost scopes.
- Ending with "further study" and no test, date or provisional choice.
