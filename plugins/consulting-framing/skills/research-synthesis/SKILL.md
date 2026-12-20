---
name: research-synthesis
description: >-
  Combines several documents, reports and web sources into one answer organised by
  question, showing agreement, contradictions, confidence and gaps. Use when the
  user says "what do these reports say", "summarise the research on X", "do desk
  research", or attaches a pile of files. Not for drawing implications from findings
  already extracted (use insight-synthesis), interview notes (interview-synthesis),
  survey responses (survey-analysis) or only vetting claims (source-validation).
---

# Research synthesis

A good synthesis answers the user's questions, and a reader cannot tell the order in
which the sources were read. Every finding shows what supports it, how much to trust
it, and where the sources disagree.

## Inputs

- The questions the research must answer. If none are given, derive two to five from
  the request and state them before going on.
- The sources provided, and whether to search for more. If search is wanted and no
  search tool is available, say so and work from what is provided.
- Scope: geography, period, segment, currency.
- Ask at most three blocking questions; otherwise state the assumed scope.

## Steps

1. Log each source: author or publisher, date, type (primary data, official
   statistics, filing, analyst, press, vendor, internal), and interest in the outcome.
   Record what was actually read: full text, extract, abstract or headline. Never cite
   a source that was not opened.
2. Extract evidence as atomic claims with location (page, section, table). Keep the
   source's definition, unit, year and perimeter attached to each number.
3. Sort claims under the questions, never under the sources.
4. Trace shared origins. Five articles quoting one study are one source. Count
   independent origins only.
5. Before comparing numbers, align definition, perimeter, year, currency, and nominal
   or real terms. When two figures still differ by more than about 15% [assumption:
   default materiality, tighten if the decision is sensitive], show both, give the
   likely reason, and say which one to use and why. Do not average them: a midpoint of
   two definitions measures nothing.
6. Run the arithmetic: parts add to totals, shares add to 100% within rounding, growth
   rates recompute from their end points, units convert correctly. Report every
   mismatch found inside a source.
7. Grade each finding:
   - **High**: an authoritative primary source, or two independent origins that agree,
     with no unresolved contradiction;
   - **Medium**: one credible secondary source, or agreement with material caveats;
   - **Low**: an interested party only, undated, method not shown, or extract only.
   When criteria point to different grades, take the lower one. Exception: audited or
   statutory figures (a filing's reported revenue) count as authoritative for the
   filer's own results, even though the filer is an interested party.
8. Flag age. For fast-moving subjects treat data older than three years as context,
   not as current state [assumption: default, adjust to the sector].
9. Write the bottom line per question, then the gaps: what was looked for and not
   found, and the cheapest way to get it.

Tag every number [sourced: document, location], [assumption: reasoning] or [unknown].
A number you derived shows its calculation and inputs. Background knowledge not found
in the sources is labelled as such and never presented as a research result.

## Output format

Write in the user's language, headings included; in French,
apply French typography.

```
Research questions and scope: {list; geography, period, currency}

Bottom line
- Q1: {direct answer in one or two sentences} [confidence]

Q1. {question}
| Finding | Key evidence | Sources (independent origins) | Confidence |

Where sources disagree
| Point | Figure or view A | Figure or view B | Why they differ | Use |

Gaps and next steps
| Missing | Why it matters | How to get it |

Sources
| # | Title, publisher, date | Type | Read in full? | Interest or bias |
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] No heading or paragraph is organised as "source A says, source B says".
- [ ] Every question has a direct answer, or "cannot be answered from these sources".
- [ ] Every number carries a tag and its year and unit.
- [ ] Every High finding names an authoritative primary source or two independent
      origins.
- [ ] Contradictions are shown, none averaged.
- [ ] Every cited source was opened, and partial reading is disclosed.
- [ ] Sums and growth rates were recomputed.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- **Annotated bibliography.** One paragraph per document pushes the synthesis back
  onto the reader.
- **False corroboration** through circular citation.
- **Silent perimeter mixing**: a European figure next to a global one, or revenue next
  to gross merchandise value.
- **Forecast reported as fact.** Keep "forecast by {who}, made in {year}".
- **Dropped qualifiers**: "among surveyed large firms" becomes "companies".
- **No gaps section**, which suggests completeness that was never tested.
