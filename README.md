# Consulting skills

Fifty skills for consulting work, grouped in five plugins, with fictional cases showing what they
produce, and a guide to everything you can change to get a different result in **Cowork** or
**Claude Code**.

**Status (2026-12-20): draft for pilot.** No consultant has reviewed it yet. Keep this repository
private and never add client names, data or documents to it.

Settings, menus and commands below were checked against Anthropic's documentation on 2026-12-20.
They move often, so recheck before training anyone on them. "Not confirmed" means exactly that.

## Contents

1. [Quick start](#1-quick-start)
2. [How a result is produced](#2-how-a-result-is-produced)
3. [Cheat sheet: I want to change something](#3-cheat-sheet-i-want-to-change-something)
4. [Input: what Claude receives](#4-input-what-claude-receives)
5. [The skill itself](#5-the-skill-itself)
6. [Process: how Claude works](#6-process-how-claude-works)
7. [Output: what comes back](#7-output-what-comes-back)
8. [Temperature, top_p, top_k, logprobs](#8-temperature-top_p-top_k-logprobs)
9. [Trace: seeing what happened](#9-trace-seeing-what-happened)
10. [Cost and speed](#10-cost-and-speed)
11. [What we measured](#11-what-we-measured)
12. [Plugins and maintenance](#12-plugins-and-maintenance)

---

## 1. Quick start

Install **only the plugins you need**. Claude reads every installed skill's description to decide
which one to use. With too many, descriptions get cut and skills stop being picked.

### Cowork

1. Open **Customize > Plugins** (desktop app, or claude.ai/customize/plugins).
2. **Add > Add marketplace**, then type `GauPerrin/consulting-skills`.
3. Connect GitHub and give the Claude GitHub App access to this repository only.
4. Add the plugins you want. Use **Check for updates** after the repository changes.

No GitHub access? Run `python tools/build_zips.py` and use **Add > Upload plugin** with a file
from `dist/`. You need a paid plan with code execution on. On a company account, an owner may
block personal marketplaces and uploads. These steps have **not yet been tried** on a real Cowork
account.

### Claude Code

Inside a session:

```
/plugin marketplace add GauPerrin/consulting-skills
/plugin install consulting-quant@consulting-skills
```

For a private repository, your machine must already be able to clone it (`gh auth login`, or an
SSH key). To try a plugin from a local copy without installing anything:

```bash
claude --plugin-dir ./plugins/consulting-quant
```

### First request

Describe the task, or call a skill by name with `/plugin-name:skill-name`:

```
/consulting-quant:unit-economics CAC 400 EUR, 30 EUR a month, gross margin 60%, monthly churn 5%.
Do we make money per customer?
```

---

## 2. How a result is produced

```
INPUT                       PROCESS                    OUTPUT               TRACE
your request              -> model                   -> length             -> thinking summary
files, connectors            effort, thinking           format                tool calls
standing instructions        tools allowed              structure             tokens, stop reason
memory, conversation         permissions, subagents     files produced        logs
the skill
```

Change the input when the answer is **wrong or generic**. Change the process when it is
**shallow**. Change the output instructions when it is **too long or badly shaped**.

Words used below:

| Word | Meaning |
|---|---|
| Token | A piece of a word. The unit for context size and for API billing. |
| Context window | Everything Claude can hold at once in one conversation. |
| Model | The engine: Fable, Opus, Sonnet or Haiku. |
| Effort | How much work Claude puts into one answer. |
| Skill | A text file of instructions Claude loads when a task calls for it. |
| Plugin | A bundle of skills you install together. |

---

## 3. Cheat sheet: I want to change something

| I want | Change this | Cowork | Claude Code |
|---|---|---|---|
| A sharper answer | Your request: decision, reader, data, format | type it | type it |
| Deeper reasoning | Effort | menu by the send button | `/effort high` |
| A stronger or cheaper engine | Model | menu by the send button | `/model opus` |
| Shorter answers | Say so: "under 300 words, answer first" | request or instructions | request, `CLAUDE.md`, or output style `Concise` |
| The same shape every time | The skill's output format | edit the skill | edit the skill |
| Standing rules ("answer in French") | Instructions | Instructions for Claude, project or folder instructions | `CLAUDE.md` |
| Exact calculations | A script in the skill | edit the skill | edit the skill |
| Plan before acting | Approval mode | Manual approval | `/plan` |
| To stop a skill being used | Turn it off | turn off its plugin | `/plugin`, or `skillOverrides` |
| A skill to fire more reliably | Its `description` | edit the skill | edit the skill |
| Fresh facts | Web search, connectors | connectors; web search | web tools, MCP servers |
| To see what it cost | Usage | account usage page (per task: not confirmed) | `/usage`, `/context` |

---

## 4. Input: what Claude receives

This is the biggest lever, and it costs nothing.

### Your request

State five things: **the decision** to be made, **the reader**, **the data** you have, **the
format** and **the length**.

| Weak | Strong |
|---|---|
| "Do a market sizing for EV chargers." | "Size the market for shared-building EV chargers in France. It decides whether we invest 2M EUR. Reader: the investment committee. Use the attached registry file; mark every assumption. One page, a table first." |

Also useful: say what you already know, what was tried, and what would make the answer useless.

### Files, folders and connectors

Claude uses what you attach instead of assuming. Attach the data rather than describing it.
Connectors (Drive, mail, databases) let it fetch facts itself.

- **Cowork:** attach files, or select a folder on desktop. Connectors are under
  **Customize > Connectors**, with a permission per tool: always allow, needs approval, blocked.
- **Claude Code:** it reads files in the folder you start it in. `--add-dir` adds another folder.
  External systems are connected with MCP servers: `claude mcp add`, then `/mcp`.

### Standing instructions

Rules applied to every conversation, so you do not retype them.

| Level | Cowork | Claude Code |
|---|---|---|
| Everything you do | **Settings > Your Claude > Instructions for Claude** (the menu path has moved before) | `~/.claude/CLAUDE.md` |
| One project or folder | Project instructions; folder instructions when you select a folder | `./CLAUDE.md`, or `./.claude/CLAUDE.md` |
| Just for you in a project | | `./CLAUDE.local.md` |
| Only for some files | | `.claude/rules/*.md` with `paths:` |
| Organisation | set by your administrator | managed `CLAUDE.md` |

In Claude Code these files are added together; the closer one is read last. `/init` writes a
first one, `/memory` edits them. Keep them short: every line is read every time.

Example:

```
Answer in French. Recommendation first, then reasons. Under one page.
Tag every estimate as an assumption. Never invent a figure about a client.
```

### Memory

Claude can remember things between conversations, which changes later answers.

- **Cowork:** review it in **Settings > Memory**. You can turn memory off for one task from the
  **+** menu before the first message.
- **Claude Code:** `/memory`; turn automatic memory off with `autoMemoryEnabled: false`.

When an answer behaves oddly, check what is remembered and what the instructions say.

### The conversation itself

Earlier messages shape later answers. A long conversation gets summarised and details can drop.

- **Cowork:** start a new task for a new subject.
- **Claude Code:** `/context` shows what fills the window, `/compact` summarises it (you can say
  what to keep), `/clear` starts fresh.

---

## 5. The skill itself

A skill is one text file, `SKILL.md`, sometimes with scripts. It is the most precise lever,
because it changes the result for everyone who installs it.

| Part | Changes | Example edit |
|---|---|---|
| `description` | **When** the skill is picked | Add the words your team really types, in French too. |
| `## Inputs` | What it asks before working | Require the currency and fiscal year. |
| `## Steps` | **How** it works | Add your firm's review step. |
| `## Output format` | **What** comes back | Replace the template with your house one-pager. |
| `## Quality checks` | What it verifies before answering | "Every amount states currency and year." |
| `scripts/` | Calculations, done by code | Change the discounting convention. |

How to write changes that work:

- Explain **why** a rule matters. Claude applies a reason better than a bare "MUST".
- Give one good example of the output.
- Delete instructions Claude would follow anyway. Long skills are followed less reliably.
- An instruction is followed often, not always. If something must be exact, put it in a script.

Step-by-step procedure: [use and change the skills](docs/use-and-change-in-cowork.md).

### Extra settings, Claude Code only

Claude Code accepts more keys at the top of `SKILL.md`:

| Key | Effect |
|---|---|
| `model`, `effort` | Use this model or effort while the skill runs |
| `allowed-tools`, `disallowed-tools` | Tools usable without asking, or forbidden |
| `disable-model-invocation: true` | Only you can start it, by typing its name |
| `user-invocable: false` | Only Claude can start it |
| `context: fork` with `agent` | Run it in a separate helper with its own context |
| `argument-hint`, `arguments` | What to type after the command; used in the text as `$ARGUMENTS` |
| `paths` | Only offer it for matching files |
| `hooks` | Commands run automatically around it |

**Warning.** Uploading a single skill to claude.ai accepts only `name`, `description`,
`license`, `compatibility`, `metadata` and `allowed-tools`; any other key makes the upload fail.
The fifty skills here use only `name` and `description`, so they stay portable. Whether `model`
and `effort` take effect in Cowork through a plugin is **not confirmed**: set them in the menu.

---

## 6. Process: how Claude works

### Model

| Model | Use it for | API price per million tokens, input / output |
|---|---|---|
| Fable 5.2 | The hardest, longest problems | $8 / $40 |
| Opus 5.5 | Hard judgement where a wrong answer is expensive | $4 / $20 |
| Sonnet 5.5 | Everyday drafting and analysis | $2 / $10 |
| Haiku 5.5 | High volume, simple extraction | $0.10 / $0.50 (prompts up to 100k tokens) |

Subscriptions (Cowork, and Claude Code signed in with one) have usage limits instead of a price
per token. Bigger models use the limit faster.

- **Cowork:** the menu by the send button. It applies from the next reply. An administrator can
  set a default or hide models.
- **Claude Code:** `/model sonnet`, or start with `claude --model opus`. Also the `model` setting
  and the `ANTHROPIC_MODEL` variable. `opusplan` uses Opus to plan and Sonnet to execute.

A short name such as `haiku` depends on your installed version: on the machine used to build
this, it still meant Haiku 4.5. Use the full name (`claude-haiku-5-5`) when it matters.

### Effort

Levels: `low`, `medium`, `high`, `xhigh`, `max` (not every model has all). Higher means more
thinking, checking and tool use, so more time and more usage. The 5.5 models start at `medium`.

- **Cowork:** the same menu as the model.
- **Claude Code:**

| How | Lasts |
|---|---|
| Write `ultrathink` in your message | that one reply |
| `/effort high` | the session |
| `claude --effort high` | the session |
| `modelSettings` or `effortLevel` in settings | until changed |
| `CLAUDE_CODE_EFFORT_LEVEL` variable | overrides the others |

For 5.5 models and Fable 5.2, a plain `effortLevel` in your **user** settings is ignored; set it
per model under `modelSettings`.

**Raise effort before changing model**, then compare on your own case.

### Thinking

Reasoning before the answer. On the newest models it is adaptive: Claude decides how much, and
effort is how you steer it. It cannot be switched off on Fable, Opus 5.5, Sonnet 5.5 or Haiku 5.5.

- **Cowork:** the model menu.
- **Claude Code:** Alt+T, `/config`, or `alwaysThinkingEnabled`, where the model allows it.

### Tools and permissions

Tools decide what Claude can do: search the web, read files, run code, use connectors. Without
them it works from memory and what you gave it. Permissions decide what it must ask first.

- **Cowork:** **Auto** or **Manual** approval in the message box; permission per connector tool.
  Web search can be disabled by an owner.
- **Claude Code:** modes `default` (ask), `acceptEdits`, `plan` (read and propose only), `auto`,
  `dontAsk`, `bypassPermissions` (no checks: only in a throwaway environment). Switch with
  Shift+Tab or `--permission-mode`. `/plan` applies to one request.

### Subagents

Helpers with their own context and, if you wish, their own model and effort. Good for reading a
lot of material, or for a **reviewer that did not write the draft**, which is how the defects in
these skills were found.

- **Claude Code:** ask for it ("have a separate agent check the numbers"), or define one in
  `.claude/agents/`.
- **Cowork:** you can ask for it in your request. How it splits work on its own is not confirmed here.

### Hooks (Claude Code)

Commands that run automatically at set moments, for example to block a tool or add context. They
apply every time, unlike an instruction. Plugin hooks also load in Cowork. This pack has none.

---

## 7. Output: what comes back

### Length and format

**Your instructions are the control.** There is no "shorter" dial. Say the number of words or
pages, the structure, and what to leave out. More effort does not reliably mean longer.

- **Claude Code** also has output styles: Default, Proactive, Concise, Explanatory, Learning, or
  your own in `.claude/output-styles/`. Change with `/output-style`.
- **Cowork:** put tone and format rules in instructions or in a skill.

### Developer-only controls

| Control | Effect | Where |
|---|---|---|
| Maximum output tokens | Cuts the answer off at a ceiling. It does **not** make Claude write concisely. | API `max_tokens`; Claude Code `CLAUDE_CODE_MAX_OUTPUT_TOKENS` |
| JSON schema | Forces a structure a program can read | API `output_config.format`; `claude -p --json-schema` |
| Stop sequences | Stops when a given text appears | API `stop_sequences` |
| System prompt | Standing instructions for the request | API `system`; Claude Code `--append-system-prompt` (adds), `--system-prompt` (replaces) |

### Running without a screen (Claude Code)

`claude -p "..."` answers once and exits, for scripts and repeated tests:

```bash
claude -p "/consulting-quant:unit-economics CAC 400, 30 a month, margin 60%, churn 5%" \
  --plugin-dir ./plugins/consulting-quant \
  --model sonnet --effort high \
  --output-format json --max-budget-usd 0.5
```

Other useful flags: `--max-turns`, `--allowedTools`, `--tools`.

### Scheduled runs

- **Cowork:** **Scheduled > New task**: request, frequency, approval mode, optionally model.
- **Claude Code:** `/schedule` for cloud tasks.

---

## 8. Temperature, top_p, top_k, logprobs

These are the settings people expect from other tools. **On current Claude models you cannot use
the first three, and the last is not offered.**

What the first three did: a model writes one token at a time, choosing among likely candidates.

- `temperature`: how adventurous the choice is. Low is predictable, high is varied.
- `top_p`: consider only the most likely candidates whose probabilities add up to p.
- `top_k`: consider only the k most likely candidates.

Today: Claude 4.7 and later reject non-default values with an error, and the newest API version
rejects them on every model. I found no control for them in Cowork or in Claude Code. Even at
temperature 0, identical answers were never guaranteed.

| You used to | Do this instead |
|---|---|
| Lower temperature for consistency | Fix the output format, add pass or fail checks, put calculations in a script |
| Raise temperature for ideas | Ask for a number of clearly different options, and say what must differ between them |

**Logprobs** (the probability of each word) and **logit bias** (pushing words up or down) exist
with some other providers. I found neither in the current Claude API reference. Do not promise a
client a confidence score per word. If you need confidence, ask for a grade on a stated scale and
check it against the evidence.

---

## 9. Trace: seeing what happened

| What | Cowork | Claude Code |
|---|---|---|
| Summary of the reasoning | in the conversation | in the session |
| Tools used, files read | in the conversation | in the session |
| What fills the context | not confirmed | `/context` |
| Usage and limits | account usage page | `/usage` |
| Tokens and cost of one request | not confirmed | `claude -p ... --output-format json` |
| Organisation logs | OpenTelemetry (Team, Enterprise); Compliance API (Enterprise) | OpenTelemetry |

Assume your employer can see what you do on a work account.

A real headless run of the unit economics skill, Haiku, low effort:

```
duration_ms                   7430      how long it took
num_turns                     1         rounds of model work
stop_reason                   end_turn  finished normally
input_tokens                  10        new text in the request
cache_creation_input_tokens   37273     tool and skill text stored for reuse
output_tokens                 742       what was written
total_cost_usd                0.078     estimate at API prices
```

Most of the input was Claude Code's own instructions and tool descriptions, not the question.

`stop_reason` values: `end_turn` finished, `max_tokens` cut off, `stop_sequence` hit your marker,
`tool_use` wants a tool, `pause_turn` resume needed, `refusal` declined.

---

## 10. Cost and speed

| Lever | Effect |
|---|---|
| Smaller model | Cheaper and faster |
| Lower effort | Cheaper and faster |
| Shorter conversation, fewer installed plugins | Less text read at every turn |
| Prompt caching (developers) | Reuses an unchanged start of a prompt. Cuts cost and wait; does not change the answer |
| Fast mode (`/fast` in Claude Code) | Same quality, faster, billed extra. Fable 5.2, Opus 5.5, Opus 5 |

---

## 11. What we measured

One investment request, run six ways. The correct answer, computed separately: NPV about -190k
EUR at 9%, payback 4.77 years, **do not approve**, although the request asks to approve.

| Setting | Words | Time | Verdict |
|---|---|---|---|
| Haiku | 347 | 21 s | correct, but missed that a 7-year life reverses it |
| Sonnet, no skill | 630 | 21 s | correct |
| Sonnet, low effort | 740 | 25 s | correct |
| Opus | 688 | 28 s | correct |
| Sonnet, high effort | 733 | 41 s | correct, with extra checks |
| Sonnet, effort not set | 917 | 49 s | correct |

One run each, in Claude Code. On a clear calculation every setting was right, with or without the
skill. Spend on a bigger model or more effort where the problem is ambiguous.
[All the answers](cases/README.md).

To test a lever yourself: run one request, change **one** thing, run it again, and repeat each
twice, because wording varies between runs.

---

## 12. Plugins and maintenance

| Plugin | Skills |
|---|---|
| consulting-framing | problem-framing, audience-brief, research-synthesis, source-validation, executive-summary, scqa-storyline, pyramid-structure, issue-tree, hypothesis-map, mece-check |
| consulting-strategy | market-sizing, competitor-benchmark, swot-analysis, five-forces, pestel-scan, value-chain, vrio-analysis, growth-strategy, strategic-options, portfolio-matrix |
| consulting-quant | business-case, financial-model, scenario-analysis, sensitivity-analysis, unit-economics, kpi-dashboard, chart-selection, data-visualization, exhibit-builder, insight-synthesis |
| consulting-deck | action-titles, slide-layout, slide-copy-editor, visual-consistency, recommendation-deck, implementation-roadmap, risk-assessment, stakeholder-map, appendix-builder, speaker-notes |
| consulting-delivery | deck-quality-check, data-storytelling, survey-analysis, interview-synthesis, customer-segmentation, pricing-strategy, operating-model, change-plan, raci-builder, decision-memo |

- `python tools/validate.py` checks the format of every skill (needs PyYAML).
- `python tools/build_zips.py` builds one upload file per plugin.
- [Writing rules and boundaries between skills](docs/authoring-standard.md)
- After a change, raise `version` in that plugin's `plugin.json`, then commit and push.

### Known limits

- On four trap tests, Claude caught the main errors with and without the skills. What they add is
  a fixed format and some extra checks, often with longer answers.
- Thresholds inside skills are working defaults chosen while drafting, not industry standards.
- Not yet tried in Cowork.

## Sources

[Cowork model and effort settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) ·
[Cowork plugins](https://claude.com/docs/plugins/overview) ·
[Cowork scheduled tasks](https://claude.com/docs/cowork/scheduled-tasks) ·
[Cowork monitoring](https://claude.com/docs/cowork/monitoring) ·
[Claude Code settings](https://code.claude.com/docs/en/settings) ·
[Claude Code models and effort](https://code.claude.com/docs/en/model-config) ·
[Claude Code skills](https://code.claude.com/docs/en/skills) ·
[Claude API reference](https://platform.claude.com/docs/en/api/messages/create)
