# Do the skills help? Seven cases, with and without

Run on 2026-12-28 in Claude Code with Sonnet, on invented cases. Each case was answered four
times: twice with one skill, twice without any. A separate helper scored the four answers against
a list of checks written before the runs, without being told which answers used a skill.

## First round

| Case | Skill | Checks passed, with (2 runs) | Without (2 runs) | Rank by usefulness, with | Reading |
|---|---|---|---|---|---|
| Shorten a client leaflet (French) | `slide-copy-editor` | 13 and 13 of 13 | 12 and 11 of 13 | 1st and 2nd | Helped: without it, a limit on what the client receives was dropped, unannounced |
| Decisions a founder must take alone, on a phone | `decision-memo` | 14 and 14 of 14 | 10 and 10 of 14 | 1st and 2nd | Helped: options, reasons and what happens if a question is left blank |
| Proposal for a public tender | `proposal-writer` | 15 and 15 of 15 | 14 and 14 of 15 | 1st and 2nd | Slightly better, within chance: a named deliverable for each phase |
| Check and correct a results note | `review-answer`, without a helper | 11 and 11 of 12 | 12 and 10 of 12 | 2nd and 4th | No gain shown |
| Three documents that contradict each other | `deck-quality-check` | 11 and 11 of 12 | 11 and 11 of 12 | 3rd and 4th | No gain shown: same conflicts found, about twice as long |

After this, `deck-quality-check` was changed to report each problem once. Two new runs scored 12
and 12 against 11 and 11 for the same two answers without the skill. They were still about 1,150
words against 594 and 644, and a new blind reviewer again ranked them 3rd and 4th.

## Second round, 2026-12-29: two harder cases

The cases and checks were written by a helper that had not seen the skills. Same model, same blind
scoring.

| Case | Skill | With (2 runs) | Without | Rank, with | Reading |
|---|---|---|---|---|---|
| 18-page deck, 15 planted errors, 4 traps | `deck-quality-check` | 22 and 22 of 22, about 1,680 words | 22 and 21 of 22, about 990 words | 3rd and 4th of 4 | Every error found either way. The skill only made the review longer |
| Same deck, after the skill was shortened | `deck-quality-check` | 22 and 22 of 22, about 1,050 words | same two answers | 2nd and 3rd of 4 | Level with no skill |
| Client letter, 14 planted errors, 3 traps | `review-answer`, no helper available | 18 and 18 of 19 | 19, 19, 19 and 18 of 19 | 4th and 6th of 6 | No gain. All errors were corrected either way |

The three contradicting documents of round one were also run again with the shortened skill: 12 and
12 of 12 against 11 and 11, about 1,000 words against 620, ranked 3rd and 4th.

`review-answer` with separate helpers: two fresh reviewers each checked one letter that already
scored 19 of 19. One found a real defect: the letter asked the client to give notice before sharing
it, where the contract requires written consent. The other found only gaps in the change list.
Neither raised a false alarm. The step where a helper checks the corrected version was not tested.

## What it changes

- Use `slide-copy-editor` and `decision-memo` for this kind of work. `proposal-writer` is a reasonable
  default, on weaker evidence.
- For a few short documents, ask Claude directly. On a long deck, `deck-quality-check` is now level
  with no skill: use it for its fixed format, not to find more errors.
- `review-answer`: use it with a separate helper, when a promise, a contract term or money is at
  stake. Without a helper it showed no gain in two cases.
- No skill is removed, but `deck-quality-check` is the first candidate if it shows no gain in real use.
- The other skills are **untested** in this sense. Only `business-case` was compared, once, and the
  verdict was the same with and without it ([case 2](../README.md)).

## Limits

- Seven cases, and two runs with each skill. A gap of one check can be chance or a strict reading.
- The same author improved four of the skills and wrote the checks. The
  `decision-memo` checks ask for things the skill had just been taught, so its gap is probably
  overstated. The same applies, less strongly, to `slide-copy-editor` and `deck-quality-check`, and
  the second `deck-quality-check` runs used the case it had just been changed on.
- The blind reviewers' own ranking points the same way as the checks, but a reviewer may recognise a
  skill's layout.
- Runs and reviewers are Claude models. No human scored anything.
- The skill was opened on purpose. The test does not show that Claude picks it by itself.
- The full cases and answers are not published.
- After these runs, wording that contradicted itself was corrected in the four improved skills. The
  corrected versions of `slide-copy-editor` and `decision-memo` were not run again.
