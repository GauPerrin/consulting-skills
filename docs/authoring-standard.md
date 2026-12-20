# Authoring standard for the consulting skill pack

Last modified: 2026-12-20. Applies to every `plugins/<plugin>/skills/<slug>/SKILL.md`.

## Who uses these skills

A consultant or manager who asks Claude for one piece of engagement work (a market
size, an issue tree, a slide title). The reader of the output is usually their client
or steering committee. The skill is read by Claude, not by the person.

## What makes a skill worth installing

Claude already knows what a SWOT or a pyramid structure is. A skill that restates the
textbook definition adds nothing and costs context. Each skill must change behaviour:

- the specific failure modes a junior produces on this task, and how to catch them
  (for example, a SWOT whose "opportunities" are really actions the company could take);
- decision rules with thresholds where they exist (when to use this method, when not);
- an exact output format, so that two runs look alike;
- checks that can be answered pass or fail against the output;
- arithmetic or consistency tests Claude must actually run, not just mention.

Cut any sentence Claude would follow anyway.

## Hard rules

1. Original wording, from public consulting practice. No text copied from books or sites.
2. Never use a consulting firm's name as a brand or claim affiliation with one. Established
   framework names that contain a firm name (the GE nine-box) are allowed as references.
3. No fabricated figures. Every factual or estimated figure in an output is tagged
   **[sourced]** (with the source), **[assumption]** (with the reasoning) or **[unknown]**.
   A calculated figure takes the weakest tag among its inputs.
   Counts about the document itself (words, pages, options) need no tag. Every skill that
   can produce such figures says so. Examples inside a skill are marked as illustrative.
   Tags stay in working notes and backup, never in text meant to be forwarded.
4. Do not invent facts about a client, a competitor or a market. Ask, or state the gap.
5. Ask at most three blocking questions; otherwise proceed with stated assumptions.
6. Output follows the user's language (French output uses French typography).
7. Each skill works alone: no file references to other skills. Naming a neighbouring
   skill in prose is fine ("for the slide itself, use exhibit-builder").
8. The fifty consulting skills end their answer with a Run card (what was used, the weakest
   point, three numbered improvements), never inside the deliverable and never with estimated
   token counts.
9. Verbatim quotes are always in italics inside quotation marks; paraphrases never are.

## Format

```
plugins/<plugin>/skills/<slug>/SKILL.md          required
plugins/<plugin>/skills/<slug>/scripts/*.py      only when a deterministic calculation is worth bundling
```

Frontmatter, exactly two keys:

```yaml
---
name: <slug, identical to the folder name>
description: >-
  What it does. Use when ... (phrases a user would really type, including ones that do
  not name the framework). Not for ... (use <neighbour-slug>).
---
```

- `description`: third person, 250 to 600 characters, no `<` or `>`. It is the only thing
  Claude sees when choosing among 50 skills, so the boundary with neighbours matters most.
- Body: 50 to 130 lines, imperative, with these sections in this order:
  one short paragraph on what good looks like; `## Inputs`; `## Steps`;
  `## Output format` (a fenced template); `## Quality checks` (checkbox list, each
  pass/fail); `## Common failures`. Explain why a rule matters when it is not obvious.
- Scripts: Python 3 standard library only, `--help` works, and you have run it on a
  sample before delivering it. SKILL.md says when and how to run it.

## Boundary map (who owns what)

Writers must respect these splits in both `description` and steps.

| Cluster | Split |
|---|---|
| problem-framing / audience-brief | the question to answer / who will read the answer and what they need to decide |
| research-synthesis / insight-synthesis / interview-synthesis / survey-analysis | combine documents and desk sources / turn findings already in hand into "so what" / code interview notes / analyse questionnaire response data |
| source-validation | judges the reliability of claims and sources; does not summarise them |
| executive-summary / decision-memo / recommendation-deck | one-page summary of an existing document or analysis / standalone written memo asking for a decision / multi-slide storyline and pages |
| scqa-storyline / pyramid-structure | opening narrative (situation, complication, question, answer) / hierarchy of arguments under an answer |
| issue-tree / hypothesis-map / mece-check | decompose a question / state testable answers with the data that would kill them / audit any existing list or tree |
| swot-analysis / vrio-analysis / five-forces / pestel-scan / value-chain | one firm's internal and external position / which resources give durable advantage / industry structure and profit pool / macro environment / where cost and value arise in activities |
| growth-strategy / strategic-options / portfolio-matrix | where growth can come from / compare distinct choices and recommend one / allocate across several business units |
| business-case / financial-model / unit-economics / market-sizing | should we invest (costs, benefits, payback, ask) / linked driver-based spreadsheet logic / per-customer or per-unit margin, CAC, LTV / size of a market |
| scenario-analysis / sensitivity-analysis | coherent alternative futures moving several drivers together / one or two drivers at a time, tornado and break-even |
| chart-selection / data-visualization / exhibit-builder / data-storytelling | which chart type / how to render it cleanly (encoding, labels, colour, code) / a complete consulting exhibit page (title, chart, annotation, source) / sequencing several exhibits into a narrative |
| action-titles / slide-copy-editor / slide-layout / visual-consistency / deck-quality-check | headline of each slide / body wording / arrangement on one page / consistency of style across pages / final review of the whole deck, logic and numbers first |
| implementation-roadmap / change-plan / raci-builder | workstreams, milestones and dependencies / adoption by people / who does, approves, is consulted and informed |
| stakeholder-map / risk-assessment | people, influence, stance / events, likelihood, impact, mitigation |
| appendix-builder / speaker-notes | backup pages supporting the main deck / what the presenter says |
| competitor-benchmark / customer-segmentation / pricing-strategy / operating-model / kpi-dashboard | compare named competitors on defined metrics / group customers by need or behaviour / set price level and structure / how the organisation delivers the strategy / choose and define metrics to steer by |

## Note for writers

Some users also have general skills installed for PowerPoint files, charts and data.
These consulting skills cover the thinking and the content; keep file-format mechanics
out of them.
