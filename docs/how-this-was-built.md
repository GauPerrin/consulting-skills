# How this pack was built

Written on 2026-12-20. It is a worked example of using helpers (subagents) with a model and effort
chosen by difficulty. Token figures are those the tool reported for each helper.

## Writing

| Task | Model | Effort | Tokens | Time |
|---|---|---|---|---|
| 10 framing skills | Sonnet | high | 75k | 224 s |
| 10 strategy skills | Sonnet | medium | 61k | 156 s |
| 10 finance and chart skills | Opus | high | 107k | 603 s |
| 10 deck skills | Sonnet | medium | 61k | 151 s |
| 10 delivery skills | Sonnet | medium | 62k | 166 s |

## Independent review (helpers that had not written the text)

| Reviewed | Model | Effort | Tokens | Time | Found |
|---|---|---|---|---|---|
| Strategy and delivery | Sonnet | high | 107k | 212 s | Statistics, classification and template errors |
| Deck | Sonnet | high | 86k | 141 s | Overlapping risk bands, confidentiality gaps |
| Framing | Opus | medium | 72k | 96 s | A test that would have discarded every supporting reason |
| Finance and charts | Opus | high | 110k | 248 s | A documented command that failed; made-up results for an impossible rate |
| Proposal and admin | Sonnet | high | 73k | 154 s | No equal-treatment or conflict rules for tenders; price and margin could leak to the client |

## What this shows

- **Every reviewed batch had real defects**, including some whose author had reported all tests
  passing. A second reader is worth its cost.
- The hardest batch used the strongest model and took about four times as long.
- Each helper starts with a fresh context, so each pays the fixed overhead again. Use them when
  the independence or the parallel work is worth it.
