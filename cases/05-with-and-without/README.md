# Do the skills help? Five cases, with and without

Run on 2026-12-28 in Claude Code with Sonnet, on invented cases. Each case was answered four
times: twice with one skill, twice without any. A separate helper scored the four answers against
a list of checks written before the runs, without being told which answers used a skill.

## Results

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

## What it changes

- Use `slide-copy-editor` and `decision-memo` for this kind of work. `proposal-writer` is a reasonable
  default, on weaker evidence.
- For a few short documents, ask Claude directly. `deck-quality-check` has not been compared on a
  long deck, which is what it was first written for.
- `review-answer`: no gain shown without a helper. With a separate helper, which is how it is meant
  to run, it was not compared.
- No skill is removed. One case each is too little to retire a skill.
- The other skills are **untested** in this sense. Only `business-case` was compared, once, and the
  verdict was the same with and without it ([case 2](../README.md)).

## Limits

- Five cases and two runs each. A gap of one check can be chance or a strict reading.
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
  corrected versions were not run again.
