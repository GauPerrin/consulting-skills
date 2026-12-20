---
name: run-report
description: >-
  Tells the user what went into the answers in this conversation - skills, files, tools, helpers
  (subagents), assumptions, state of the context - and how to improve them. Use when the user asks
  "what did you use", "which skill or agents did that", "how full is the context", "why is this
  answer like that" or "what could make it better". Not for checking the content of an answer (use
  review-answer) or a slide deck (use deck-quality-check).
---

A good report lets a user decide what to change next. It states only what can be seen in this
conversation, and says plainly what cannot be known. A guessed token count is worse than none,
because the user will act on it.

## Inputs

- The answer or answers in question. Default: the last substantial one.
- Nothing else. Do not ask questions before reporting.

## Steps

1. List the skills that were actually loaded. If none, say so.
2. List files and sources read, searches run and tools used, as they appear in the conversation.
3. List every helper (subagent) started: its task, its model and effort only if shown, and what
   it returned. If none, say "none".
4. State the assumptions the answer rests on, and which would change the conclusion if wrong.
5. Describe the context qualitatively: how long the conversation is, the large items in it, and
   whether early content may have been summarised. Give no number you did not read from a tool.
6. Say where to measure: `/context` and `/usage` in Claude Code. In Cowork, exact context use
   may not be visible.
7. Offer three improvements, each tied to a weakness you can point to, with the lever to use
   (request, data, instructions, model, effort, skill, independent review).

## Output format

```
RUN REPORT
Skills used:        ...
Read:               files, sources, searches
Helpers:            task, model if shown, result   (or: none)
Assumptions:        the ones that matter
Context:            qualitative state; where to measure it
Weakest point:      one sentence

Improve (reply with a number):
1. [lever] what to do, and what it should change
2. [lever] ...
3. [lever] ...

Not knowable from here: ...
```

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every skill, file and helper listed appears in this conversation.
- [ ] No token count or percentage unless a tool displayed it.
- [ ] Each improvement names a weakness and a lever.
- [ ] The "Not knowable from here" line is filled.

## Common failures

- Listing skills that are installed but were not used.
- Guessing the model or effort of a helper.
- Generic advice ("add more detail") that would fit any answer.
- Reciting the whole conversation instead of what shaped the answer.
