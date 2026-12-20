---
name: hypothesis-map
description: >-
  States the likely answer early as testable hypotheses, each with the data that
  would kill it, a threshold set in advance and an order of testing. Use when
  the user says "I think the problem is X, how do I check", "what would have to
  be true", "we only have two weeks", or "test this idea". Not for exploring
  every branch of an open question (use issue-tree), for vetting a published
  claim (use source-validation) or for arguing a proven conclusion (use
  pyramid-structure).
---

# Hypothesis map

A good map says what the team currently believes, what would prove it wrong, and what
to test first. It is useful because it can lose: a map in which every test can only
agree is a plan to collect supporting quotes.

## Inputs

- The question and the deadline.
- The user's current belief and the evidence behind it.
- Data and people accessible for testing.
- Ask at most three blocking questions.

## Steps

1. Write the lead hypothesis: the answer if forced to give it today, with subject,
   direction or size, and time frame.
2. Write at least one rival that would explain the same facts and lead to a different
   action. Prefer tests that separate the two.
3. List the conditions, usually three to six and never padded, that must all be true
   for the lead to hold. Test
   necessity: if a condition failed and the answer survived, remove it.
4. Make each condition falsifiable. "There is demand" becomes "at least {N} of the
   target firms will pay {price} within {period}".
5. For each, name the test, the data, the person who gets it and the effort.
6. Set the kill threshold before looking at the data, and derive it from the economics
   where possible. Show the calculation. Illustrative: fixed cost 500 000 a year and
   contribution margin 50 per unit [assumption] require 500 000 / 50 = 10 000 units a year; the
   condition "demand is sufficient" dies below that.
7. Order by risk: high chance of failing and severe consequence first, cheapest first
   among equals. Do not start with the test that is easy and sure to pass.
8. State the decision rules: what happens if a condition is killed (stop, switch to
   the rival, or revise), and the date of the checkpoint.
9. When results arrive, mark each condition untested, holding, weakened or killed, and
   rewrite the lead hypothesis. Never move a threshold to save it; if a threshold was
   wrong, say so and record old and new.

Tag every number [sourced: origin], [assumption: reasoning] or [unknown]. A threshold
chosen by judgement is an assumption to be agreed with the decision owner. A belief is
never recorded as a result.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Question: {question}                Decide by: {date}
Lead hypothesis: {statement}        Confidence today: {low | medium | high} - {basis}
Rival: {statement}                  Would lead to: {different action}

| # | Must be true | Test | Data and owner | Effort | Kill if | Status | Order |

Threshold calculations: {for each derived threshold}
If killed: {condition -> stop, switch or revise}
Checkpoint: {date} - {what will be decided}
Not being tested, and why: {beliefs taken as given}
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] For every condition a realistic result exists that would kill it.
- [ ] Every kill column holds a number or an observable event, set before testing.
- [ ] No row is a task in disguise ("analyse the market").
- [ ] A rival hypothesis exists and at least one test distinguishes it from the lead.
- [ ] The first test in order is among the riskiest conditions.
- [ ] Derived thresholds were recomputed.
- [ ] Total effort fits before the decision date; if not, say what will stay untested.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Unkillable wording**: "there is an opportunity to improve", "partly driven by".
- **Confirmation shopping**: asking sales whether the product sells well, interviewing
  only existing happy customers.
- **Conditions that are all internal**, ignoring whether customers or competitors
  behave as assumed.
- **Sample too thin to decide.** A few friendly conversations suggest questions; they
  do not hold up a condition. Say what strength of evidence each test gives.
- **Anchoring.** The lead hypothesis survives because it was written first. Re-read the
  rival at every checkpoint.
- **Stated intention counted as behaviour**: "I would buy it" is weaker than a signed
  order or a paid pilot.
