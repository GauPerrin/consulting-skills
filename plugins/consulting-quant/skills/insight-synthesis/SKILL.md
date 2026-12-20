---
name: insight-synthesis
description: >-
  Turns findings already in hand (analysis results, data cuts, notes from several
  workstreams) into a few insights that state what is true, why it matters for the
  client's question, how big it is and what to do, with the evidence and confidence
  behind each. Use when asked so what, what does this tell us, what are the key insights,
  pull this together, or what should we conclude. Not for gathering or summarising source
  documents (use research-synthesis), coding interviews (use interview-synthesis) or
  analysing survey responses (use survey-analysis).
---

A good insight is specific, non-obvious, sized and actionable: "Repeat buyers are 18% of
customers but 52% of margin, and their churn doubled after the price change" rather than
"customer loyalty matters". It answers the client's question, rests on at least two
independent findings or says it does not, and survives an honest look for contrary
evidence. Every number carries a tag: **[sourced]** (finding or source), **[assumption]**
(reasoning) or **[unknown]**. Synthesis adds no new facts: if an insight needs one, it
becomes an open question.

## Inputs

- The question the work must answer (if absent, ask: without it there is no "so what").
- The findings: results, tables, workstream notes, each with its source.
- The decision-maker and what they can act on.

## Steps

1. List every finding as one factual sentence with its source tag. Remove opinions
   presented as facts; keep them as hypotheses.
2. Group findings by what they imply for the question, not by the source they came from.
3. For each group, climb the ladder: what (the fact), so what (the consequence for the
   question), now what (the action). Ask "so what?" until the answer names something the
   decision-maker controls.
4. Size each insight: value at stake, share of the problem, number of customers or sites.
   Show the arithmetic from the findings and recompute it; a size you cannot compute is
   **[unknown]**, not estimated in prose.
5. Stress-test each insight:
   - counter-evidence: which finding contradicts it, and does the insight survive;
   - denominator: is the percentage of the right base (share of customers vs of revenue);
   - base rate: is the effect large compared with normal variation;
   - causation: is it a correlation presented as a cause; name the alternative cause;
   - single source: if only one finding supports it, say so.
6. Rate confidence: High (several independent sources, consistent), Medium (one strong
   source or consistent but indirect evidence), Low (single source or conflicting data).
7. Rank insights by size times confidence and keep three to five. Move the rest to a
   backup list rather than diluting the main message.
8. Write each insight as one sentence a steering committee could repeat, with the number
   in it, then its evidence, implication and action.
9. Final check: every number in every insight appears in, or is computed from, the
   findings list; recompute each computed number and show it.

## Output format

```
INSIGHTS - question: [..]
1. [Insight sentence with magnitude]
   Evidence: [finding A (tag)], [finding B (tag)]
   So what: [consequence for the question]
   Now what: [action, owner if known]
   Size: [working] = [value] [tag]
   Counter-evidence considered: [..] -> [survives | qualified]
   Confidence: [High | Medium | Low], because [..]
2. ...
Backup findings (not elevated): [list]
Open questions (would need new facts): [list]
Arithmetic check: [each computed number, working, match yes/no]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each insight is one sentence with a magnitude and links to the question
- [ ] Each insight cites at least two findings or is flagged single-source
- [ ] No fact appears that is not in the findings list
- [ ] Every computed number shows its working and was recomputed
- [ ] Denominators stated for every percentage
- [ ] Counter-evidence and an alternative cause considered for each insight
- [ ] Confidence rated with a reason
- [ ] Three to five insights in the main list, rest in backup
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Restating findings ("sales fell 8%") and calling them insights.
- Generic truisms that would apply to any client.
- A correlation presented as a cause without naming another explanation.
- Percentages whose base changes between sentences (share of users, then of revenue).
- New numbers appearing in the synthesis that no finding supports.
- Ten insights of equal weight, so the reader cannot tell what matters.
