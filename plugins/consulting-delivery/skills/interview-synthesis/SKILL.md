---
name: interview-synthesis
description: >-
  Codes notes or transcripts from interviews, focus groups and workshops into themes with counts, disagreements and attributed-safe quotes, protecting who said what. Use when asked to "synthesise these interviews", "what did people tell us", "pull out themes from my notes" or "summarise the discovery calls". Not for questionnaire data (use survey-analysis), reports and desk sources (use research-synthesis), drawing the so-what from findings already in hand (use insight-synthesis) or mapping who supports what (use stakeholder-map).
---

# Interview synthesis

A good synthesis shows what recurs, among which kinds of people, where they disagree and how solid each point is, without letting a reader work out who spoke. Interviews give perceptions: they show what people believe and experience, not what is measured fact.

## Inputs

- Notes or transcripts, with each interviewee's role group.
- The questions the interviews were meant to answer.
- What interviewees were told about confidentiality, and who will read the output.

Ask at most three blocking questions. If the confidentiality promise is unknown, apply strict anonymity.

## Steps

1. Replace names with codes (P01, P02) and keep no name-to-code table in the output. The coded line-by-line extract is working material, not for distribution. Group roles so that every group shown has at least 3 people.
2. Extract one observation per line: code, group, statement, type (**fact reported** by a direct witness, **opinion**, **hearsay**, **suggestion**), and whether it was volunteered or prompted by a question.
3. Label every quotation:
   - **[verbatim]** only if the words are in a transcript or were noted in quotation marks. Copy them exactly; mark cuts with [...] and never join two passages into one sentence.
   - **[paraphrase]** for everything else, with no quotation marks.
   - A translated quote is marked **[verbatim, translated]**.
4. Cluster observations into themes written as claims ("Approvals stall because two teams both sign off"), not topics ("Governance").
5. For each theme count distinct people, not mentions, as "x of N", split by group. Before writing a count, list the codes that say that exact claim and count them; a remark on a related subject is not support. Never convert to percentages: N is small and not sampled.
6. Rate evidence (working defaults): **Strong** = 3 or more people from at least 2 groups, mostly volunteered, with first-hand examples; **Moderate** = any other theme from 3 or more people; **Weak signal** = 1 or 2 people. Keep weak signals that would be serious if true, and say how to check them.
7. Record contradictions with both sides and what data would settle them. Do not average them away.
8. State who was not interviewed and how that may tilt the picture.
9. **Re-identification pass.** For every quote and detail ask: could a colleague guess the author from role, vocabulary, a named project, an incident or a date? If yes, generalise, paraphrase or drop it. For a sensitive theme, give only the total, with no group split, when the split would show one person or nearly a whole group. With fewer than 8 interviews, also generalise counts, dates and incidents that point to one site or person.
10. **Confidences.** Anything said on condition it not be passed on, and claims about a person's conduct, stay out of the shared text completely. The shared text must not even hint that something was withheld. Tell the user in a note placed before the synthesis, headed *For you only*, without saying who raised it, and never propose passing it on without that person's agreement. The Run card does not repeat it.

Any number mentioned by an interviewee is tagged **[assumption]** (one person's estimate, not verified); counts from your coding are **[sourced]** (interview notes); missing values are **[unknown]**.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Coverage: N interviews — by group: ... — not covered: ...
Top messages: [3 to 5 claims]

Theme: [claim]
  Heard from: x of N (group split, unless step 9 removes it) — Evidence: Strong | Moderate | Weak
  Illustration: *"..."* [verbatim] — group   |   ... [paraphrase]
  Dissent: ...
  To verify with: [data or observation]

Contradictions: ...
Weak signals worth checking: ...
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase. In notes, only words inside quotation marks are
verbatim; a remark the note-taker wrote without quotation marks is a paraphrase, so it is neither italic nor
quoted. Never write the labels [verbatim] or [paraphrase] in text meant for the client.

## Quality checks

- [ ] No name, initials or unique job title appears.
- [ ] Every group label covers at least 3 interviewees.
- [ ] Every quotation is marked verbatim or paraphrase, and verbatim text matches the notes.
- [ ] Every verbatim quote is in italics and no paraphrase is.
- [ ] Every theme has a distinct-person count and an evidence rating.
- [ ] The shared text does not reveal or hint that anything was said in confidence or left out.
- [ ] No staffing, date or incident detail points to one site or person.
- [ ] No percentages of interviewees.
- [ ] Contradictory views are visible.
- [ ] Perceptions are worded as perceptions ("respondents report"), not as established facts.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Tidying a paraphrase into a punchy quote nobody said.
- One vocal person appearing as three themes.
- Themes that mirror the interview guide headings, so nothing unexpected surfaces.
- "Only the plant manager in Lyon..." which is a name in all but spelling.
- Filling silence: a topic nobody raised is not agreement.
