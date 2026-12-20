---
name: swot-analysis
description: >-
  Builds a strict, evidence-based SWOT of one firm or unit and crosses it into a few strategic implications. Use when the user asks for a SWOT, "our strengths and weaknesses", "where do we stand", "what are we good and bad at and what is coming at us" or wants a situation diagnosis for an offsite or strategy review. Not for testing whether a strength is a durable advantage (use vrio-analysis), industry structure (use five-forces), macro trends alone (use pestel-scan) or choosing between strategies (use strategic-options).
---

# SWOT analysis

A good SWOT is short, comparative and falsifiable: each entry is a fact about the firm or its environment with evidence, and the grid leads to choices. A list of adjectives is not an analysis.

## Inputs

- Unit analysed, market, geography, time horizon (default three years).
- The question the SWOT informs. Without one it grows without limit.
- Evidence in hand: performance data, customer feedback, competitor information.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **Fix the unit and the question.** One SWOT per business unit and market; strengths in one segment are often irrelevant in another.
2. **Sort with two tests.** Internal or external: is it something this firm has, does or achieves (strength or weakness), or a condition of its environment that others in the market also face (opportunity or threat)? Helpful or harmful: judged against the stated question.
3. **Reject disguised actions.** An opportunity is an external condition ("competitor B is withdrawing from the mid-market", illustrative), not "launch in the mid-market". If the sentence starts with a verb, it is an option; move it to implications.
4. **Make S and W relative.** Each names a comparator or benchmark. "Good quality" fails; "defect rate half the peer median" passes if evidenced. A table-stakes capability is not a strength.
5. **Require evidence** per entry, tagged **[sourced]**, **[assumption]** (reasoning) or **[unknown]**. An entry that rests only on management belief is labelled assumption and listed for validation. Do not invent facts about the firm or rivals.
6. **Rank and cut** to at most five per box. Score impact on the question (high, medium, low); for O and T add likelihood within the horizon. Drop entries that would change no decision.
7. **Check the mirror trap**: the same fact must not appear as both strength and weakness without stating for which customer or goal it is each.
8. **Cross the boxes** and keep only pairs with a real mechanism: SO (use a strength to capture), WO (fix to be able to capture), ST (use a strength to blunt), WT (exposure to reduce). Produce three to five implications, each citing entry IDs.
9. **State the so-what**: the one or two issues leadership must decide.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
UNIT / QUESTION / HORIZON:
BOTTOM LINE: <two sentences>

| ID | Strengths (vs whom) | Evidence [tag] | Impact |
| ID | Weaknesses (vs whom) | Evidence [tag] | Impact |
| ID | Opportunities (external condition) | Evidence [tag] | Impact / likelihood |
| ID | Threats (external condition) | Evidence [tag] | Impact / likelihood |

IMPLICATIONS
| # | Type (SO/WO/ST/WT) | Entries | Implication | What must be true |

DECISIONS NEEDED:
TO VALIDATE: <assumptions and unknowns>
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] No opportunity or threat is an action by the firm.
- [ ] Every strength and weakness names a comparator.
- [ ] Every entry has evidence and a tag.
- [ ] No box exceeds five entries.
- [ ] No entry is a bare adjective or generic ("brand", "people", "digital").
- [ ] Each implication cites at least one internal and one external ID.
- [ ] Swapping in a competitor's name would make the strengths and weaknesses wrong.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Aspirations listed as strengths ("innovative culture").
- Weaknesses softened to opportunities to spare the audience.
- Trends everyone faces, listed with no effect on this firm.
- Stopping at the four boxes, with no implications.
- Balanced boxes forced for symmetry: if threats dominate, say so.
