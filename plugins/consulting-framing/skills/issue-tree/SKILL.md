---
name: issue-tree
description: >-
  Breaks a question into sub-questions down to analyses someone can run, then
  ranks them. Use when the user asks "why are our margins falling", "how can we
  cut delivery times", "break this problem down", "where do I start", or wants a
  driver tree or analysis plan. Not for committing to testable answers (use
  hypothesis-map), for auditing a tree that already exists (use mece-check) or
  for arguing a conclusion already reached (use pyramid-structure).
---

# Issue tree

A good tree turns one question nobody can answer into small ones that somebody can,
with nothing important outside it. Its value shows in what it lets the team skip.

## Inputs

- The key question. If it is vague or contains a solution, restate it and get on with
  a provisional version.
- What is known: figures, past analyses, hypotheses already ruled out.
- Time and data available, which set the depth.
- Ask at most three blocking questions.

## Steps

1. Choose one tree type and keep it throughout:
   - **why** tree (diagnosis): branches are possible causes;
   - **how** tree (solutions): branches are ways to reach the goal.
   An unknown cause calls for the why tree first.
2. Pick the first split, in this order of preference:
   - an arithmetic identity (profit = revenue - cost; revenue = customers x spend),
     which is complete by construction and shows where the money is;
   - stages of a process or customer journey;
   - segments (customer, product, region, channel);
   - a conceptual split (internal / external), only if nothing above works.
   Draft a second candidate split and keep the one that isolates the problem in fewer
   branches. Say why.
3. Use one splitting basis per node, two to five children, each written as a question.
4. Expand only where it matters. Branches may have unequal depth; usually two to four
   levels are enough.
5. Stop at a leaf when one named analysis on a named data source can answer it,
   ideally within a week of one person's work [assumption: default grain].
6. If figures exist, put them on the tree and recompute each parent from its children.
   A gap over rounding means a missing branch, a double count or mismatched periods.
   For change over time, the children's changes must explain the parent's change;
   show any interaction term rather than hiding it.
7. Rank the leaves on impact on the answer and current uncertainty (high or low).
   Work high-high first. Mark pruned branches with the reason and what would reopen
   them.

Tag every number [sourced: origin], [assumption: reasoning] or [unknown]. A branch
without data stays [unknown]; do not fill it with a typical industry value.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Key question: {question}       Type: {why | how}
First split: {basis} - chosen over {alternative} because {reason}

{Key question}
|-- 1. {sub-question} {value, if known}
|   |-- 1.1 {leaf question}
|   `-- 1.2 {leaf question}
|-- 2. {sub-question}
`-- 3. {sub-question}

Work plan (leaves, ranked)
| Leaf | Impact | Uncertainty | Analysis | Data and owner | Priority |

Pruned: {branch} - {why} - reopen if {condition}
Arithmetic check: {calculation and result, or "no figures available"}
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every node is a question; none is a bare noun or a recommended action.
- [ ] The tree is entirely why or entirely how.
- [ ] Each node states or clearly implies one splitting basis.
- [ ] Completeness: if every child were answered, the parent would be answered. Try to
      name a cause or route that fits no branch, and record the attempt.
- [ ] No child appears under two parents.
- [ ] Every priority leaf has an analysis and a data source.
- [ ] At least one branch is pruned or deprioritised.
- [ ] Figures recompute.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Org chart as tree.** Branches named Sales, Marketing, IT find no cross-functional
  cause and assign blame.
- **Generic skeleton**: a tree that would serve any company. Use this business's units,
  products and steps.
- **Bag of ideas** at level one, mixing "price", "Germany" and "new app".
- **"Other" branch**, which hides the part not thought through.
- **Symmetry for its own sake**: six levels under a negligible cost line.
- **Tree with no work plan**, so nothing gets analysed.
