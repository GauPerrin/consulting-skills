---
name: decision-memo
description: >-
  Writes a short standalone memo that asks a named person or committee for a specific decision, with options, recommendation, risks, cost of waiting and next steps. Use when asked to "write a memo to get approval", "I need the board to decide", "pre-read asking for a go", "make the case for option B in writing" or "list the questions they must settle". Not for summarising an existing document or analysis (use executive-summary), slides (use recommendation-deck), building the investment numbers (use business-case) or generating and comparing choices in depth (use strategic-options).
---

# Decision memo

A good memo lets a busy reader who attended no meeting decide, or say exactly what is missing. The request is in the first three lines, the alternatives are real, and the downside of the recommendation is stated by its own author.

## Inputs

- Decision needed, decider, deadline and why that date.
- Options considered, evidence, costs and benefits.
- Who was consulted and who disagrees.

Ask at most three blocking questions. If the decider or the ask is unknown, ask: the memo cannot be written around it.

## Steps

1. Write the ask first, as a sentence that can be answered yes, no or choose: "Approve [what], [amount], by [date], owner [role]." "Note" or "discuss" is not a decision; if that is all that is wanted, say a memo of this kind is not needed.
2. Test the decider's authority over the amount and scope; if unclear, mark it.
3. Give only the context the decision depends on, in at most 5 sentences. History goes out.
4. Present 2 to 4 options including **do nothing**, each with cost, benefit, main risk, and reversibility. Describe the rejected ones so their advocate would accept the description.
5. Recommend one. Give at most 3 reasons, strongest first, each with its evidence.
6. Name the 2 or 3 assumptions that would reverse the recommendation, with the value at which they do; compute it when numbers exist.
7. State the strongest objection and the answer to it, and record real dissent from consulted parties. Do not claim alignment that was not given.
8. Give cost of delay: what is lost per week or at which date an option closes. Do not manufacture urgency.
9. State what follows approval: first actions, owners, review point and stop condition.
10. Check arithmetic: totals, the same figure in ask and options table, comparable time horizons and net versus gross.
11. Length: 1 to 2 pages (about 400 to 800 words); detail goes to annex.
12. **Several decisions for one person?** Use the decision sheet below instead of the memo. One numbered question per decision, the ones that block others first. Each has a tick box per option with its consequence, the advised option and why, and a line for remarks. A request for information or a document also gets its own answer line: a point with no place to answer tends to come back empty. Say what happens by default if a question is left blank, and never let the default commit the decider to money or a legal duty.
13. Mark who may read it. If it touches jobs, a deal or price-sensitive facts, label it confidential, leave out named individuals who are not needed for the decision, and flag legal or consultation review.

Tag every figure **[sourced]** (source), **[assumption]** (reasoning) or **[unknown]**. If an unknown could change the choice, say so next to the ask and offer a conditional or staged decision.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
To: ...   From: ...   Date: ...   Decision needed by: ... (because ...)
Distribution / confidentiality: ...
Subject: [the decision, not the topic]

Decision requested: ...
Recommendation and why: ...
Context: ...
| Option | Cost | Benefit | Main risk | Reversible? |
What would change our mind: ...
Main objection and response: ...   Views of those consulted: ...
Cost of waiting: ...
If approved: action, owner, date — review point — stop condition
Decision:  [ ] Approve  [ ] Reject  [ ] Amend: ...
Annex: ...
```

Decision sheet, for several decisions:

```
To / from / reply by (because ...) / who may read it
n. [question]   Blocks: [what waits for it]
   [ ] A: ... -> consequence     [ ] B: ... -> consequence     [ ] Other: ______
   Advised: ... because ...      If blank: ...      Remarks: ______
Information needed: n. [item]   Answer: ______   [ ] attached   [ ] not available
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

Memo (the decision sheet has its own check, below):

- [ ] The ask appears in the first three lines of the body and is answerable.
- [ ] "Do nothing" is assessed with its costs.
- [ ] Each option has a risk, including the recommended one.
- [ ] Ask, table and text figures match and are tagged.
- [ ] Reversal conditions are specific, not "if the market changes".
- [ ] Reads without any attachment.
- [ ] Within 2 pages excluding annex.

Both:

- [ ] On a decision sheet, every question has options with consequences, advice and a default if left
      blank, and every information request has a place to answer.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Opening with background and reaching the request on page two.
- Straw options that make the recommendation the only sane one.
- Benefits over five years set against costs over one.
- Burying an unresolved dissent that the decider will hear in the corridor.
- Asking for the full budget when a smaller reversible step would answer the main uncertainty.
