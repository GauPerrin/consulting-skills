---
name: deck-quality-check
description: >-
  Final review of a whole deck, or of several documents sent together, before it goes out, testing storyline logic first, then numbers, then pages, and returning a ranked fix list with a send or hold verdict. Use when asked to "review my deck", "is this ready to send", "sanity check before the steerco", "QA these slides" or "do these documents agree". Not for rewriting headlines only (use action-titles), body wording (use slide-copy-editor), one page's arrangement (use slide-layout), style alignment only (use visual-consistency) or building the storyline (use recommendation-deck).
---

# Deck quality check

A good review finds what would embarrass the team in the room: an answer that does not follow from the pages, two figures that disagree, a claim with no support. It ranks findings by damage and says whether to send. A list of forty cosmetic notes with the broken total on line 31 is a failed review.

## Inputs

- The deck (all pages, including appendix). If only part is supplied, say which checks could not run.
- Audience and the decision expected of them.
- Related documents the same reader will see (offer, contract terms, leaflet, earlier version). Ask which one is the reference.
- Source files or backup for the numbers, if available.

Ask at most three blocking questions. Otherwise state the assumed audience and decision and proceed.

## Steps

1. **Title read-through.** List every page title in order and read only that list. It must give the answer and the reasons for it. Mark topic labels ("Market overview"), leaps, repeats, and pages the story would not miss.
2. **Answer test.** State the recommendation in two sentences from the deck alone. If you cannot, or it differs between the summary and the closing page, that is a blocker.
3. **Title-to-body test**, page by page. Name the element on the page that proves the title. A title stronger than its evidence ("will", "drives", "best" on a correlation or one data point) is a finding.
4. **Number trace.** Build a ledger of every figure used more than once or feeding the recommendation: value, unit, period, currency, perimeter, pages, source. Then compute, do not eyeball:
   - totals against the sum of parts; percentages against 100 (rounding gap over 1 point needs a note);
   - growth rates from the two endpoints, checking the number of periods (2022 to 2026 is 4 years, not 5);
   - percent versus percentage points;
   - the same metric across summary, body and appendix;
   - gross versus net, run-rate versus in-year, cumulative versus annual.
5. **Provenance.** Every figure is **[sourced]** (with the source), **[assumption]** (with the reasoning) or **[unknown]**. A source footnote or stated assumption in the deck counts; literal bracket tags are not required in the deck. A figure on a decision page with neither is a blocker. Never supply a missing number yourself.
6. **Across documents**, when there is more than one. Build one table: a row per fact that appears in two or more documents, a column per document. Cover prices, dates and deadlines, what is included, how things are counted, limits, refunds, who does what, and defined terms. Quote each version. A conflict on money, rights or obligations is a blocker; a fact that one document should state and does not is a major. Say which version to keep only if the reference is known; otherwise ask the owner.
7. **Hostile reader.** Write the three questions the most sceptical attendee would ask and say which page answers each, or "none".
8. **Page hygiene**, last: unreadable labels, unsourced exhibits, undefined acronyms, draft stickers, leftover comments, another client's name or confidential data in text, footers, speaker notes, hidden slides, embedded chart data or file properties (list under Not checked whatever you cannot open). Any such leak is a blocker, however small it looks.
9. **Cut before you send.** Report each problem once: conflicts between documents in the documents table, everything else in the findings table. Group findings that one correction fixes. A rounding gap that changes no decision is a minor note, never an error. Keep the whole review under about 900 words, even for a long deck: the first screen says what changes the decision and by how much, and minor items share one line. Working lists (titles, ledger, figures that are ok) stay out unless asked.
10. Rank and give the verdict: **Hold** if any blocker; **Send after fixes** if only major; **Send** otherwise.

Severity: **Blocker** = wrong or unsupported in a way that changes the decision or destroys trust. **Major** = the reader will stumble or challenge. **Minor** = polish.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
Verdict: Send | Send after fixes | Hold — [one sentence why]
Recommendation as the deck states it: ...
What changes the decision: [at most 5 blockers, each with the corrected figure; if several combine, the combined effect]
Titles to fix: [only those that fail the read-through]

Everything else:
| # | Severity | Page | Problem | Fix |
|---|----------|------|---------|-----|

Across documents: | Severity | Fact | Document A, page | Document B, page | Fix, with wording to paste | [only if
several documents; it replaces the lines above for those conflicts, do not list them twice]
If the meeting cannot move: [the smallest set of corrections that makes the deck honest, or what to ask for instead]
Likely challenges: [question — answered on page X / not answered]
Not checked: [what and why]
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Every finding has a page number and a fix someone could apply without asking.
- [ ] Each mismatch shows its computation, no problem is described twice, and the review is under about 900 words.
- [ ] Blockers appear first; minor items are capped at 10, the rest summarised by type.
- [ ] The verdict follows the severity rule above.
- [ ] "Not checked" lists every figure that could not be traced to a source.
- [ ] No replacement number was invented.
- [ ] With several documents, every shared fact was compared, and each conflict quotes both sides.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Starting with fonts and alignment and running out of attention before the logic.
- Reviewing page by page only, so contradictions between pages 3 and 17 survive.
- "Numbers look consistent" with no ledger.
- Checking each document alone, so two correct-looking pages promise the client different things.
- Vague notes ("tighten the story") that cannot be actioned.
- Rewriting the deck instead of reviewing it; rewrite only the titles or lines needed to illustrate a fix.
