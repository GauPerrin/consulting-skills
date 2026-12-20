---
name: pestel-scan
description: >-
  Scans the macro environment (political, economic, social, technological, environmental, legal) and keeps only the forces that move this business, with direction, timing, impact channel and signals to watch. Use when the user asks "what external trends should we worry about", "what is changing around us", "regulatory and economic context for entering a country" or for a PESTEL or PEST. Not for industry competition and bargaining power (use five-forces) or building alternative futures (use scenario-analysis).
---

# PESTEL scan

A good scan is a short ranked list of external forces, each linked to a line of the client's economics, with a date and a signal. Six filled boxes of general news is the failure it replaces.

## Inputs

- Business, geographies, time horizon (default five years).
- The decision served.
- The client's main revenue and cost drivers. Ask if unknown; they are the filter.

Ask at most three blocking questions; otherwise proceed with stated assumptions.

## Steps

1. **List the driver lines first**: demand, price, main cost items, capital, talent, licence to operate.
2. **Scan all six categories** for each relevant geography. A category may end empty; say "nothing material" rather than padding.
3. **Write each factor as a change**: what moves, from what to what, by when. "Regulation" fails; "mandatory reporting extends to mid-size firms from a given year" passes.
4. **Separate fact from forecast.** Adopted law, proposed law and announced intentions are three statuses; label them (non-legal factors are trends). Check effective dates and say when your knowledge may be outdated. Tag every number and date **[sourced]**, **[assumption]** or **[unknown]**; verify anything recent or give it as to be confirmed. A calculated figure takes the weakest tag among its inputs.
5. **Apply the transmission test**: factor, then mechanism, then driver line. If you cannot write that chain, drop it.
6. **Score** impact (1 to 5 on the driver line over the horizon) and likelihood (1 to 5), with one-line anchors for this client. As adjustable working defaults, retain factors with impact x likelihood of 12 or more (at most ten, highest first), and list any with impact 5 and likelihood 1 or 2 as watch items.
7. **Quantify the top three** as a rough effect range on the driver, showing the arithmetic and assumptions.
8. **Note interactions** where two factors compound or offset. Do not count the same force twice across categories; assign it to the one where it originates.
9. **Set signals**: an observable indicator, a threshold and an owner or review date for each retained factor.

## Output format

Answer in the user's language, template headings included (French typography in French).

```
SCOPE: <business, geographies, horizon>
BOTTOM LINE: <the two or three forces that matter and why>

| # | Factor (change, by when) | P/E/S/T/E/L | Status: adopted/proposed/announced/trend | Mechanism to driver line | Tailwind, headwind or ambiguous (condition) | I | L | Evidence [tag] |

TOP 3 EFFECT: <driver, range, calculation>

SIGNALS (every retained factor and watch item)
| Factor | Signal | Threshold | Owner or review date | Response if crossed |

CHECKED, NOT MATERIAL: <items and why>
```

Evidence tags belong in working tables, notes and backup. Leave them out of any text meant to be
forwarded to a client or executive, and list the assumptions and unknowns under it instead.

Finish with a short **Run card** under a `---` line, marked as not part of the deliverable (skip it
if the user asks): skill used; files and sources read; helpers (subagents) used and why, or "none";
the weakest point of this answer; and three numbered improvements the user can pick. Do not state
token counts or context percentages: they cannot be measured from inside a skill.

Put every verbatim quote in italics, inside quotation marks. Never italicise a paraphrase.

## Quality checks

- [ ] Each factor is stated as a change with a timing.
- [ ] Each has a mechanism ending on a named driver line.
- [ ] Each has a direction: tailwind, headwind or ambiguous with the condition.
- [ ] Ten factors or fewer, ranked.
- [ ] Legal items carry a status and date.
- [ ] Every number is tagged.
- [ ] Each retained factor and watch item has a signal, a threshold and an owner or review date.
- [ ] The answer ends with the Run card, outside the deliverable, unless the user asked to skip it.

## Common failures

- Generic megatrends (ageing, AI, climate) with no link to the client.
- Treating a multi-country footprint as one environment.
- Presenting a consultation draft as binding law.
- Industry forces (a new rival, a supplier merger) filed here; they belong to industry structure analysis.
- A one-off scan with no signals, obsolete within a quarter.
