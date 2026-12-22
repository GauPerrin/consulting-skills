---
name: survey-analysis
description: >-
  Analyses questionnaire response data with checks on response rate, bias, sample size and small subgroups before any conclusion. Use when asked to "analyse these survey results", "what does the engagement survey say", "is this difference significant", "break down NPS by team" or "can we conclude this from 40 answers". Not for interview or workshop notes (use interview-synthesis), documents and desk sources (use research-synthesis), turning finished findings into implications (use insight-synthesis) or building customer segments (use customer-segmentation).
---

# Survey analysis

Good survey analysis says what the respondents answered, how far that can be stretched to the people who did not answer, and how big a difference must be before it means anything. The commonest error is a confident ranking of teams built on a dozen answers each.

## Inputs

- Response data (row level preferred) and the exact question wording and scales.
- Population size, who was invited, how, when, and whether it was anonymous.
- The decision the survey should inform.

Ask at most three blocking questions. If population or invitation method is unknown, mark it **[unknown]** and limit conclusions to "among respondents".

## Steps

1. **Clean and record.** Count invited, started, completed, excluded (duplicates, speeders, identical answers down a grid) with the rule used for each.
2. **Response and bias.** Compute response rate = usable / invited. Compare respondents with the population on the known attributes (site, level, tenure, spend). Flag gaps over 5 points. Weight only if the population split is known and every weighted cell has at least 30 answers (both working defaults); show weighted and unweighted, and note that weighting widens the true margin.
   - Name the likely direction of non-response bias. A high response rate does not remove it, and a low one does not prove it.
   - Read the wording for leading, double-barrelled and forced-choice questions; agree-disagree scales inflate agreement.
3. **Precision.** For a proportion at 95 percent confidence, margin = 1.96 x sqrt(p(1-p)/n). At p = 50 percent: n=30 gives about 18 points, n=100 about 10, n=400 about 5. Multiply by sqrt((N-n)/(N-1)) when n exceeds 5 percent of population N. These formulas assume random sampling; for an open link or volunteer panel, say the margin is only indicative.
   - When n x p or n x (1-p) is under 10, that formula fails (0 of 40 gives a margin of zero). Use the Wilson 95 percent interval: (p + 1.92/n plus or minus 1.96 x sqrt(p(1-p)/n + 0.96/n^2)) / (1 + 3.84/n).
4. **Subgroups.**
   - n under 10: do not report; merge or suppress (also protects anonymity, including by subtraction from a total). Use a higher floor if respondents were promised one.
   - n 10 to 29: counts only ("7 of 18"), directional, no ranking, no NPS.
   - n 30 or more: percentages with margin.
5. **Differences.** For two independent groups, margin of the difference = 1.96 x sqrt(p1(1-p1)/n1 + p2(1-p2)/n2). A gap smaller than this is "not distinguishable". Compare a group with the rest, not with a total that contains it. The formula does not apply to the same people measured twice, nor when the small-count rule above applies; say the test was not run. For NPS, margin = 1.96 x sqrt((P + D - (P - D)^2)/n), with P and D the promoter and detractor shares, result times 100; for two NPS, the margin of the difference is sqrt(m1^2 + m2^2). When scanning many cuts, about 1 in 20 will look significant by chance; report how many you ran.
6. **Scales.** Show the distribution (top-2, neutral, bottom-2), not only the mean. Report "don't know" separately and state the base of every percentage.
7. **Correlation.** Report associations as associations. Before any "driver" wording, name a plausible reverse direction and a third factor, and what test would separate them. Answers from the same form tend to correlate through mood and response style.
8. **Open text.** Code into themes, count respondents rather than mentions, and remove identifying details from quotes.

Tag figures **[sourced]** (the survey, question number, n), **[assumption]** or **[unknown]**. Show the computation for margins.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Bottom line: [2-3 sentences, scoped to whom it applies]
Sample: invited / usable / response rate / population — bias: [who is over or under, likely direction]

| Question | Base n | Result | Margin | Reading |
|----------|--------|--------|--------|---------|

Subgroup differences that hold: ...
Gaps that are noise or too small to report: ...
Associations (not causes): [pair — alternative explanations — test]
Cannot be concluded: ...
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

If the user asks how to show a result, or no chart is yet chosen, use chart-selection for the form.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every percentage has its base n and question number.
- [ ] No subgroup under 10 is reported or recoverable by subtraction.
- [ ] No percentage is shown for a base under 30.
- [ ] Every "higher" or "lower" passed the difference test.
- [ ] No causal verb rests on correlation alone.
- [ ] Trend comparisons use identical wording, scale and population, or say otherwise.
- [ ] "Cannot be concluded" is filled in.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Ranking managers or sites on differences inside the margin.
- "Employees think..." when 22 percent of them answered.
- Comparing this year's result with last year's after the question changed.
- Averaging an ordinal scale and reporting 3.4 versus 3.6 as progress.
- Dropping non-answers, which turns 40 percent agreement into 60.
