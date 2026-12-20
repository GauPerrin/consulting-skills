---
name: scqa-storyline
description: >-
  Writes the opening narrative of a document or talk as situation, complication,
  question and answer. Use when the user says "help me open this deck", "write
  the intro", "how do I set up the story", "why should they care", or needs a
  30-second spoken pitch. Not for organising the supporting arguments under the
  answer (use pyramid-structure), sequencing several charts (use
  data-storytelling) or defining the study question before any work (use
  problem-framing).
---

# Situation, complication, question, answer

A good opening takes the reader from what they already accept to the answer in under a
minute, so that the question feels like their own. It sets up the argument and does
not try to prove it.

## Inputs

- The answer or recommendation. Without one, say so and either ask for it or draft
  S, C and Q with the answer marked "to be established".
- The reader and what they already know and believe.
- The event or change that makes this urgent.
- Ask at most three blocking questions.

## Steps

1. **Situation**: facts the reader would accept without argument. Start as close to
   the present as possible. At most two sentences.
2. **Complication**: what changed or is about to change that makes the situation
   unstable. Name its type, because it shapes the question: threat, gap (missed
   target), opportunity, external change, or dispute (disagreement between options).
   At most two
   sentences.
3. **Question**: the single question the complication puts in the reader's mind.
   Usual pairs: threat or gap -> "how do we respond" or "why is it happening";
   opportunity -> "should we" or "how"; external change -> "what does it mean for us";
   dispute -> "which option".
4. **Answer**: reply to that exact question, first words first. A yes/no question gets
   yes or no; a "which" question names the option. At most two sentences.
5. Choose the order by reader:
   - standard (S, C, Q, A): reader needs the context;
   - direct (A, S, C): reader knows the topic and is short of time;
   - concern first (C, S, A): urgency is not yet felt.
   The question may stay implicit in the text but must be written in the worksheet.
6. Join the parts into one spoken paragraph of at most 120 words (under a minute at
   ordinary speaking pace [working default]) and read it as a
   listener: any jump means a missing link.
7. Hand the answer on to its supporting arguments; do not list them all here.

Tag every number [sourced: origin], [assumption: reasoning] or [unknown]. Do not
invent a trend or a competitor move to sharpen the complication; if nothing has
changed, say the case for acting now is weak.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Reader: {who}      Order chosen: {standard | direct | concern first} - {why}

S: {situation}
C: {complication}   [type: {threat | gap | opportunity | external change | dispute}]
Q: {question}
A: {answer}

Spoken version ({word count} words):
{one paragraph}

To confirm: {facts in S or C that are assumptions or unknown}
```

For a user who wants alternatives, give two complications of different types rather
than rewordings of one.

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Nod test: the reader would not dispute any sentence of S.
- [ ] "But" test: S, then "but", then C reads as a change or tension.
- [ ] C does not merely restate S and does not contain the answer.
- [ ] Q follows from C and a reader could have asked it.
- [ ] A replies to Q in the same terms; cover the opening and check Q and A match.
- [ ] The spoken version is within 120 words and its count is stated.
- [ ] Unconfirmed facts are listed.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **History lesson.** Three paragraphs of company background before anything happens.
- **Contested situation.** "Our service is losing customers because it is slow" placed
  in S starts a fight before the argument begins.
- **Solution disguised as complication**: "we lack a data platform". The complication
  is what goes wrong without it.
- **A list of problems.** Several unrelated complications produce no single question;
  find the common one or pick the one the reader owns.
- **Answer to a different question**: C asks why margins fell, A announces a growth
  plan.
- **Manufactured drama**, such as "survival is at stake" with nothing to support it.
