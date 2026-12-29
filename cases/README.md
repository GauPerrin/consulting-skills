# Fictional cases

Maison Lormeau does not exist. Every figure and interview note is invented.
Run on 2026-12-20 in Claude Code, not in Cowork. One run each. Cases 1 and 2 were produced before the Run card and italic quotes were added; case 3 is newer.

| Case | Request | Result | Skills used | Look at |
|---|---|---|---|---|
| 1. Margin is falling | [request](01-framing/request.md) | [result](01-framing/result.md) | problem-framing, issue-tree | It questions the shop openings before blaming flour and butter. About 1,800 words: longer than a CEO would read. |
| 2. Central kitchen | [request](02-investment/request.md) | [result](02-investment/settings/sonnet-default.md) | business-case | The request asks to approve. The answer is no: it pays back, but NPV is about -190k EUR. |
| 3. Shop manager interviews | [request](03-interviews/request.md) | [result](03-interviews/result.md) | interview-synthesis | Quotes in italics, a confidence kept out of the shared text, a Run card. |
| 4. Chart gallery | [15 plain questions](04-chart-gallery/README.md) | 15 charts, drawn by a script that applies the chart rules | chart-selection (opened in 12 of 15 reruns) | Each question next to its chart. The skills only recommended the forms. |
| 5. With and without a skill | invented, not published | [scores](05-with-and-without/README.md) | slide-copy-editor, decision-memo, proposal-writer, review-answer, deck-quality-check | Three skills ranked first (one by a hair), two showed no gain. Seven cases, run on 2026-12-28 and 29. |

## Why you still check (case 3)

An [earlier attempt](03-interviews/first-attempt.md) said 3 managers criticised ordering. Only 2
did. [`review-answer`](03-interviews/review.md) used a separate helper and caught it, with two
smaller faults.

The [current result](03-interviews/result.md) has that count right and still has small faults:
the waste theme counts the manager who says waste is low among the 3, one paraphrase sits in
quotation marks, and the evidence ratings are missing.

## Same request, different settings (case 2)

The correct answer, computed separately: NPV about -190k EUR, payback 4.77 years, do not approve.

| Setting | Words | Time | Run tokens | Figures and verdict | Difference seen |
|---|---|---|---|---|---|
| [Haiku](02-investment/settings/haiku-default.md) | 347 | 21 s | 45k | correct | Shortest. Did not raise that a 7-year life would reverse the answer. |
| [Sonnet, no skill](02-investment/settings/sonnet-no-skill.md) | 630 | 21 s | 42k | correct | No IRR. |
| [Sonnet, low effort](02-investment/settings/sonnet-low.md) | 740 | 25 s | 46k | correct | |
| [Opus](02-investment/settings/opus-default.md) | 688 | 28 s | 46k | correct | |
| [Sonnet, high effort](02-investment/settings/sonnet-high.md) | 733 | 41 s | 49k | correct | Extra checks on discount rate, timing and tax. |
| [Sonnet, effort not set](02-investment/settings/sonnet-default.md) | 917 | 49 s | 52k | correct | Longest. |

Run tokens include a large fixed overhead from the tool that ran the tests, so compare the
differences, not the totals.

How to read it:

- On a clear calculation like this one, every setting got the answer right, with or without the
  skill. Pay for a bigger model or more effort on harder, more ambiguous work.
- "Effort not set" came out slower and longer than "high". With one run each, that can be
  chance. Do not read a trend from this table.
- The skills ask to keep tags such as [sourced] out of forwarded text. Haiku, Sonnet low and
  Opus still show some. An instruction in a skill is followed often, not always.

## Try it yourself

Run a request above in Cowork, change one thing (model, effort, or one line of the skill), run it
again and compare. See [how to change a skill](../docs/use-and-change-in-cowork.md).
