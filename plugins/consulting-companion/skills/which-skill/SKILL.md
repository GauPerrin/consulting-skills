---
name: which-skill
description: >-
  Recommends which consulting skill to use for a situation, in what order, and what to give it, so the
  user does not have to remember 60 skill names. Use when the user asks "which skill should I use",
  "where do I start", "what can you do for this", "what is the best way to approach this mission",
  "list the skills", or describes a task and wants the right method. Not for doing the work itself:
  it points to the skill, then the user or Claude runs it.
---

# Which skill

The user has many skills and cannot keep them in mind. A good recommendation names one skill to run
now, the next one or two, and the three things that skill needs from the user. It is short, because
its job is to start the work, not to replace it.

## Inputs

- The situation in the user's words: the request, the audience, the deadline, what they hold.
- Nothing else. Ask at most one question, only if two very different skills fit equally well
  (for example "a deck" could mean a storyline or a final check).

## Steps

1. Restate the situation in one line: who decides what, and what the user holds today.
2. Place it on the mission path: frame, analyse, structure, build, check, deliver, administer.
3. Choose the one skill to run now, using the guide below. Prefer the skill that matches the
   user's actual deliverable over one that matches a keyword.
4. Name up to two follow-on skills and say what each adds.
5. List what the chosen skill needs from the user (figures, documents, audience, deadline) and
   what is missing today. A skill run without its inputs produces assumptions, not analysis.
6. Say how to start it: just describe the task, or call it by name, for example
   `/consulting-quant:unit-economics`.
7. If nothing fits, say so and name the closest skill with what it would not cover. Do not stretch
   a skill to a job it was not built for.

## Guide

Frame and structure: problem-framing (vague request), audience-brief (who reads), hypothesis-map
(likely answer to test), issue-tree (break the question down), mece-check (audit a list),
pyramid-structure (organise the argument), scqa-storyline (opening), executive-summary (one page),
research-synthesis (many sources), source-validation (can I quote this).

Strategy: market-sizing, competitor-benchmark, swot-analysis, five-forces, pestel-scan, value-chain,
vrio-analysis, growth-strategy, strategic-options (compare a few choices), portfolio-matrix.

Numbers: business-case (should we invest), financial-model, scenario-analysis, sensitivity-analysis
(which assumption matters), unit-economics (margin, CAC, LTV), kpi-dashboard, chart-selection,
data-visualization, exhibit-builder, insight-synthesis (findings into messages).

Deck and delivery: recommendation-deck (storyline and pages), action-titles, slide-layout,
slide-copy-editor, visual-consistency, appendix-builder, speaker-notes, implementation-roadmap,
risk-assessment, stakeholder-map, deck-quality-check (before sending), data-storytelling.

Customer and organisation: customer-segmentation, pricing-strategy, survey-analysis,
interview-synthesis, operating-model, change-plan, raci-builder, decision-memo.

Proposal and admin: rfp-analysis (tender), proposal-writer, effort-estimate (days and fees),
meeting-minutes, status-report.

The short front door: consulting (type /consulting to start and switch full mode on, /consulting menu, /consulting and a skill name, /consulting off for quick mode).
About an answer already given: review-answer (second opinion), run-report (what was used).
A request that needs several skills: work-plan (proposes the route and waits for the user's choice).

Common confusions: which-skill points to one skill to run now, work-plan lays out the whole route
for several skills and waits for approval; slide-layout shapes one page, recommendation-deck shapes the whole deck;
deck-quality-check reviews a finished deck, review-answer reviews any answer; business-case decides
an investment, unit-economics tests per-customer margin; issue-tree breaks a question down,
hypothesis-map proposes answers to test; insight-synthesis turns findings into messages, executive-summary
shortens a document that already exists.

## Output format

Write in the user's language; in French, apply French typography.

```
Situation: {one line}
Run now: {skill} - {why it fits, one line}
Give it: {inputs it needs} - missing today: {list or "nothing"}
Then: {skill} ({what it adds}); {skill} ({what it adds})
Start with: {a sample sentence the user can paste, or the /plugin:skill command}
Not covered: {anything the skills do not do, or "none"}
```

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] One skill is named to run now, not a list of five.
- [ ] Every skill named exists in the guide above, spelled exactly.
- [ ] The missing inputs are stated, not assumed.
- [ ] The sample sentence is specific to this user's situation.
- [ ] The recommendation fits on one screen.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Keyword matching.** "Deck" does not always mean recommendation-deck; the user may hold a deck and
  need deck-quality-check.
- **Recommending the whole chain.** The user needs the next step, not a plan of twelve.
- **Stretching a skill.** A request for a legal contract, timesheet or invoice has no skill here; say so.
- **Naming a skill from memory.** Check the guide; a wrong name sends the user to a command that fails.
