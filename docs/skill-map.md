# Skill map: which skill for which situation

You do not need to remember them. Describe your situation in plain words and Claude picks.
Use this page when you want to choose yourself, or when Claude picked something else.
To force one, type `/plugin-name:skill-name`, for example `/consulting-quant:unit-economics`.
To start without remembering any name, type `/ccs` (full mode on, it asks for the mission), `/ccs menu` (the skills), `/ccs issue-tree` (what a skill does and its full command), `/ccs` and your situation (a plan), or `/ccs off` (quick mode).
To ask for a recommendation, say "which skill should I use for this?" (that is `which-skill`).

## What has been tested

Compared with no skill on one to three cases each ([scores](../cases/05-with-and-without/README.md)):
`slide-copy-editor`, `decision-memo` and `proposal-writer` ranked first, the last by a margin small
enough to be chance. `deck-quality-check` found no more errors than Claude alone. `review-answer`
showed no gain alone, and caught one real defect in two tries with a separate helper.
`business-case` was compared once and gave the same verdict as no skill. Treat every other skill as
untested: useful in principle, not proven better than asking Claude directly.

## By situation

| You are... | Start with | Then |
|---|---|---|
| Handed a vague request | `problem-framing` | `issue-tree`, `hypothesis-map` |
| Not sure who you are writing for | `audience-brief` | `executive-summary` |
| Facing a tender or client brief | `rfp-analysis` | `proposal-writer`, `effort-estimate` |
| Pricing a mission | `effort-estimate` | `proposal-writer` |
| Reading many documents | `research-synthesis` | `source-validation` |
| Doubting a number or a source | `source-validation` | |
| Sizing a market | `market-sizing` | `competitor-benchmark` |
| Judging an industry or a firm | `five-forces`, `swot-analysis`, `vrio-analysis` | `strategic-options` |
| Choosing between strategic moves | `strategic-options` | `business-case` |
| Looking for growth | `growth-strategy` | `market-sizing`, `portfolio-matrix` |
| Deciding whether to invest | `business-case` | `sensitivity-analysis`, `scenario-analysis` |
| Checking if the unit makes money | `unit-economics` | `pricing-strategy` |
| Building a model | `financial-model` | `sensitivity-analysis` |
| Defining what to measure | `kpi-dashboard` | |
| Holding interviews or a survey | `interview-synthesis`, `survey-analysis` | `insight-synthesis` |
| Turning findings into messages | `insight-synthesis` | `pyramid-structure`, `data-storytelling` |
| Building a deck | `recommendation-deck` | `action-titles`, `slide-layout` |
| Making a chart | `chart-selection` | `data-visualization`, `exhibit-builder` |
| Polishing a deck | `slide-copy-editor`, `visual-consistency` | `deck-quality-check` |
| About to send a deck | `deck-quality-check` | |
| Presenting tomorrow | `speaker-notes` | `appendix-builder` |
| Planning the rollout | `implementation-roadmap` | `risk-assessment`, `change-plan`, `raci-builder` |
| Needing buy-in | `stakeholder-map` | `decision-memo` |
| Writing up a meeting | `meeting-minutes` | |
| Reporting progress | `status-report` | |
| Not knowing where to start | `ccs` | the skill it points to |
| Starting a mission with several steps | `work-plan` | the skills it proposes |
| Wanting a second opinion | `review-answer` | |
| Wondering what Claude used | `run-report` | |

## Every skill, in one line

**consulting-framing** (frame the problem, structure the answer)
`problem-framing` one decidable question. `audience-brief` who reads, what they decide.
`hypothesis-map` testable answers up front. `issue-tree` the question broken into analyses.
`mece-check` overlaps and gaps in a list. `pyramid-structure` answer first, then support.
`scqa-storyline` the opening narrative. `executive-summary` one page that stands alone.
`research-synthesis` many sources into one answer. `source-validation` is this claim safe to quote.

**consulting-strategy** (frameworks)
`market-sizing` TAM, SAM, SOM by two routes. `competitor-benchmark` like-for-like comparison.
`swot-analysis` evidence-based SWOT. `five-forces` industry structure. `pestel-scan` macro forces
that matter. `value-chain` where margin is made or lost. `vrio-analysis` which resources give lasting
advantage. `growth-strategy` sources of new revenue against the target. `strategic-options` a few
exclusive choices, compared. `portfolio-matrix` where to invest, hold, harvest, exit.

**consulting-quant** (numbers and charts)
`business-case` NPV, IRR, payback against do-nothing. `financial-model` model logic and checks.
`scenario-analysis` consistent alternative futures. `sensitivity-analysis` which assumption matters.
`unit-economics` margin, CAC, LTV per customer. `kpi-dashboard` what to steer by.
`chart-selection` the chart that proves the message. `data-visualization` clean, truthful rendering.
`exhibit-builder` one complete exhibit. `insight-synthesis` findings into a few insights.

**consulting-deck** (build the deck, plan delivery)
`recommendation-deck` storyline and page plan. `action-titles` headlines that carry the argument.
`slide-layout` one page arrangement. `slide-copy-editor` tighter body text.
`visual-consistency` one style across pages. `appendix-builder` backup pages.
`speaker-notes` what to say. `implementation-roadmap` workstreams and milestones.
`risk-assessment` risk register. `stakeholder-map` who can shape the decision.

**consulting-delivery** (quality, customer, operations, decision)
`deck-quality-check` final send or hold verdict. `data-storytelling` order several findings.
`survey-analysis` questionnaire data with bias checks. `interview-synthesis` themes, counts, safe quotes.
`customer-segmentation` segments that change action. `pricing-strategy` level and structure.
`operating-model` structure and forums. `change-plan` adoption by group.
`raci-builder` who does what. `decision-memo` ask a named person for a decision.

**consulting-proposal-admin** (proposals and engagement admin)
`rfp-analysis` requirements, scoring logic, go or no-go. `proposal-writer` draft the offer.
`effort-estimate` days, fees, margin. `meeting-minutes` decisions and actions.
`status-report` honest weekly status.

**consulting-companion** (install first)
`work-plan` proposes the route first and lets you drop steps. `which-skill` picks one skill.
`run-report` what was used. `review-answer` independent second opinion.
It also adds the Run report line at the end of each turn in Claude Code.

## Typical chains

- **New mission:** `rfp-analysis`, `proposal-writer`, `effort-estimate`, then `problem-framing`.
- **Analysis to decision:** `problem-framing`, `issue-tree`, `hypothesis-map`, analysis skills,
  `insight-synthesis`, `pyramid-structure`, `recommendation-deck`, `deck-quality-check`.
- **Investment question:** `strategic-options`, `business-case`, `sensitivity-analysis`,
  `scenario-analysis`, `decision-memo`.
- **Each week:** `meeting-minutes`, `status-report`.

You do not have to run a chain in one go. Do one step per message, read it, correct it, then go on.

## Plan first, then work

For anything that needs several skills, ask for the plan before the work:
"Use work-plan: I need X for Y by Z." You get a short statement of work: the steps (skills) in
order, what each needs and produces, which are core and which optional, where a helper
(subagent) would help, and what is missing. You reply "go", or the numbers to keep, drop or move.
Nothing runs until you answer.

To make this the habit, add one line to your standing instructions (Cowork: Settings, global
instructions; Claude Code: CLAUDE.md): *"When a request needs one or more consulting skills, start
with work-plan and wait for my reply before doing the work."* Claude then follows it as a rule of
thumb, not a guarantee.

## Habits that give the best results

0. **Let the standing rules work.** Claude should name the skills first, get a second view of a recommendation
   and offer alternatives ([how](standing-instructions.md)). If it does not, say so.
1. **Say who it is for and what they decide.** Add one line: "for the CFO, who must approve by Friday".
2. **Give real inputs.** Paste the figures and documents. Skills mark unknowns instead of inventing them.
3. **One skill per message** for important work. Chaining many in one request dilutes each.
4. **Read the Run card** at the end: which skill ran, what was read, the weakest point, three ways to improve.
5. **Reply with a number** from the Run card to take that improvement.
6. **Ask `review-answer` before anything leaves your hands.** The reviewer did not write the answer.
7. **Name the skill when it matters.** `/consulting-quant:business-case` removes the guessing.
8. **Open a new conversation per piece of work.** A long conversation crowds out earlier content.
9. **Check every number you will quote.** The skills reduce errors; they do not remove them.
10. **Keep client data out of the repo.** Put it in the conversation or in a Sia-approved folder, never in the plugin files.

## If a skill does not trigger

- Say the situation as you would to a colleague, or call it with `/plugin:skill`.
- Check the plugin is installed and updated: Customize > Plugins, then Check for updates.
- With many skills installed from many sources, Claude may drop some descriptions from its list. Remove
  plugins you do not use.
