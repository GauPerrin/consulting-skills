---
name: speaker-notes
description: >-
  Writes what the presenter says: talk track per page, transitions, timing, opening, ask and
  answers to likely questions. Use when the user says "I present this tomorrow", "write my
  notes", "what do I say on this slide", "I only have ten minutes", "prepare me for Q and
  A". Not for text on the pages (use slide-copy-editor), backup pages (use appendix-builder),
  building the deck (use recommendation-deck) or a document meant to be read (use
  decision-memo).
---

# Speaker notes

Good notes sound like a person talking, fit the time, and add what the page does not: why it
matters, how to read it and where it leads. The presenter can glance at them and recover
their place.

## Inputs

- The pages, the time slot and how much of it is for discussion.
- Who is in the room, the decision wanted, and the presenter's language.
- Ask at most three blocking questions; otherwise state assumptions.

## Steps

1. Build the time budget first. Talk time is at most half the slot when a decision is
   wanted, two thirds otherwise. Count the words to be spoken for each page (opening, Say,
   Transition, close) at 130 per minute and check the sum against the budget. Both figures
   are adjustable working defaults.
2. Write the opening (under 45 seconds): the question, the answer, what is asked today.
3. Per page: say the point in plain words, show where to look in the exhibit, give the
   implication, then a transition that states why the next page follows. Do not read the
   headline or bullets aloud.
4. Mark for each page a cut line: what to skip if time runs short. Also give a 3-minute
   version of the whole talk, since executives shorten slots.
5. Draft the 5 to 8 hardest questions, including the one the presenter hopes to avoid.
   Answer in under 30 seconds each, with the backup page if one exists.
6. For a question with no evidence, script an honest reply: what is known, what is not, by
   when it will be answered. Never script a confident answer from nothing.
7. Every figure spoken must match the page. Tag it [sourced], [assumption] or [unknown] in
   the notes, so the presenter can say "our estimate" where it is one.
8. Keep cautions private: notes often travel with the file, so put no remarks about
   attendees or internal doubts in them. The question table, with its confidence ratings,
   goes in a separate private document, never in the slide notes field. Tell the user to
   strip notes before sending.

Write in the user's language, in spoken register.

## Output format

```
Slot [n] min = talk [n] + discussion [n]

Opening: [...]

Page [n] - [headline]  ([mm:ss], [n] words)
Say: [...]
Point to: [...]
Transition: [...]
If short: [skip ...]

Close and ask: [exact wording]

Private, keep out of the slide notes:
| Likely question | Answer | Backup | Confidence |
|-----------------|--------|--------|------------|

3-minute version: [...]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Word count divided by 130 fits the talk budget, and the sum is shown.
- [ ] Apart from the ask, no sentence is a verbatim reading of the page.
- [ ] Every page has a transition and a cut line.
- [ ] The ask is worded as a decision someone can accept or refuse.
- [ ] Spoken figures match the pages; assumptions are voiced as such.
- [ ] At least one question attacks the core assumption.
- [ ] No remarks about individuals appear in the notes.
- [ ] Spoken sentences average 20 words or fewer.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Written prose that cannot be said: long clauses, nested figures, "as mentioned above".
- Notes filling the whole slot, leaving the decision for "offline".
- Equal time on every page instead of most on the contested one.
- Apologising openings and a tour of the agenda.
- Methodology narrated before the answer.
- Figures rounded differently aloud than on screen.
- Ending on "any questions?" instead of restating the ask.
