---
name: consulting
description: >-
  Starts a guided consulting session with one short command. /consulting switches full mode on and asks
  for the mission; /consulting menu shows the skills; with a skill name it explains that skill; with a
  situation it gives a plan; /consulting off switches to quick mode. Use whenever a message starts with
  /consulting, and when the user asks how to start, switch the companion on or off, or what a named
  skill does. Not for doing the analysis: it starts, points to a skill, or hands a situation to work-plan.
---

# Consulting

The skills have long names (`/consulting-quant:unit-economics`) that nobody remembers. This skill is the
short way in and the on switch: one word to type, then the companion guides the mission, and it teaches
the long names as it goes so the user can call them directly next time.

## Inputs

What follows `/consulting`, if anything. Five cases:

1. **Nothing, or "on"**: start the session.
2. **"menu" or "list"**: show the menu.
3. **A skill name** (for example `issue-tree`, `unit-economics`): explain it.
4. **"off"**: switch to quick mode.
5. **Anything else** (a situation, a request): hand it to a plan.

## Steps

1. Decide the case from the text after the command. A word that matches a skill name in the table
   below is case 3. A sentence describing a job is case 5. When unsure, case 5.
2. **Case 1, start.** Say that full mode is on for the rest of the conversation, in one line, and what
   that means: a plan first, the skills named, a second view, alternatives. Then ask one question only:
   the mission, who reads the result, and the deadline. Add the four ways to continue (menu, a skill
   name, `/consulting` and a situation, `/consulting off`). Run no skill and write no plan yet.
   When the user answers, open `work-plan` for the whole mission, so the route is proposed once and the
   user keeps, drops or reorders steps before any work.
3. **Case 2, menu.** Show the menu in the format below. Run no skill and write no plan: it is a map.
4. **Case 3, explain.** Read the skill's description from the skills list you have, and answer in the
   format below, with the exact command and its plugin prefix. Do not run the skill unless asked.
5. **Case 4, off.** Say that quick mode is on for the rest of the conversation: short direct answers,
   no skill opened unless named, no plan, no second view, no alternatives, no Run card, and that
   `/consulting` brings it back. Then follow quick mode from that point.
6. **Case 5, situation.** Full mode is switched on. Open `work-plan` with the Skill tool and follow its
   format, including the closing line that asks the user to reply go or change it. Stop there. Do the
   work only in the next turn.
7. End a menu or an explanation with one line: `Next time you can type /plugin:skill directly.`, using
   the skill you named. In Claude Code the plugin prefix can usually be left out; in Cowork, type `/`
   and the first letters of the name and pick from the list.

## Where each skill lives

Spell every command from this table: a wrong prefix sends the user to a command that fails.

- `consulting-framing`: problem-framing, audience-brief, hypothesis-map, issue-tree, mece-check,
  pyramid-structure, scqa-storyline, executive-summary, research-synthesis, source-validation
- `consulting-strategy`: market-sizing, competitor-benchmark, swot-analysis, five-forces, pestel-scan,
  value-chain, vrio-analysis, growth-strategy, strategic-options, portfolio-matrix
- `consulting-quant`: business-case, financial-model, scenario-analysis, sensitivity-analysis,
  unit-economics, kpi-dashboard, chart-selection, data-visualization, exhibit-builder, insight-synthesis
- `consulting-deck`: recommendation-deck, action-titles, slide-layout, slide-copy-editor,
  visual-consistency, appendix-builder, speaker-notes, implementation-roadmap, risk-assessment,
  stakeholder-map
- `consulting-delivery`: data-storytelling, deck-quality-check, customer-segmentation, pricing-strategy,
  survey-analysis, interview-synthesis, operating-model, change-plan, raci-builder, decision-memo
- `consulting-proposal-admin`: rfp-analysis, proposal-writer, effort-estimate, meeting-minutes,
  status-report
- `consulting-companion`: consulting, which-skill, work-plan, review-answer, run-report

A command is `/{plugin}:{skill}`, for example `/consulting-framing:issue-tree`.

## Output format

Write in the user's language; in French, apply French typography.

Start (case 1):

```
Consulting mode is on for this conversation: I will plan first, name the skills I use and what each does,
get a second view, and offer alternatives. Say /consulting off (or "quick mode") to stop.

One question to start: what is the mission, who reads the result, and when is it due?

Or: /consulting menu (the skills) - /consulting {skill name} (what it does) - /consulting {your situation} (a plan)
```

Menu (case 2):

```
Consulting skills: 60 of them, in 7 groups.

Frame and structure   consulting-framing   problem-framing (vague request), issue-tree (break a question down), audience-brief (who reads), executive-summary
Strategy              consulting-strategy  market-sizing, competitor-benchmark, five-forces, strategic-options (compare moves)
Numbers               consulting-quant     business-case (should we invest), unit-economics (does a customer pay), chart-selection (which chart), sensitivity-analysis
Deck                  consulting-deck      recommendation-deck, action-titles, slide-layout, speaker-notes
Delivery and people   consulting-delivery  decision-memo, interview-synthesis, pricing-strategy, deck-quality-check (before sending)
Proposal and admin    consulting-proposal-admin  rfp-analysis (tender), proposal-writer, effort-estimate, meeting-minutes, status-report
This tool             consulting-companion work-plan (plan first), which-skill (one recommendation), review-answer (second opinion), run-report

Try: /consulting issue-tree    or    /consulting we got a tender and must decide whether to bid
Full call: /{plugin}:{skill}, for example /consulting-quant:unit-economics
```

Explain (case 3):

```
{skill}: {what it does, one sentence}
Use it when: {the situation}    Not for: {the nearest skill that is, and why}
It needs from you: {inputs}     It produces: {output}
Call it: /{plugin}:{skill}      Often followed by: {one or two skills with their commands}
Next time you can type /{plugin}:{skill} directly.
```

Situation (case 5): the `work-plan` format, unchanged.

Do not add a Run card to the start, the menu, an explanation or the off message: they are navigation,
not an analysis. A plan built through `work-plan` carries its own.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] The start message says the mode is on, how to turn it off, and asks one question only.
- [ ] The menu fits on one screen and names every one of the seven plugins.
- [ ] Every command carries the right plugin prefix, taken from the table.
- [ ] An explanation names the nearest other skill and when to prefer it.
- [ ] A situation produced a plan and a stop, not an analysis.
- [ ] No skill was run from the start, the menu or an explanation.
- [ ] After "off", the next answers are short and direct.

## Common failures

- **Running a skill from the start or the menu.** They are maps. The user chooses, then calls.
- **Asking three questions at the start.** One question: mission, reader, deadline.
- **Listing all 60 skills.** The menu shows three or four per group; the user asks for more by naming one.
- **A wrong prefix.** `/consulting-deck:issue-tree` does not exist. Check the table.
- **Answering a situation directly.** A sentence after the command is a job: it goes to `work-plan`.
