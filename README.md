# Consulting skills for Claude

60 ready-made methods ("skills") for consulting work: frame a problem, size a market, build a business
case, draft a proposal, structure a deck. A **companion** makes Claude plan first, say which skills it
uses and what each does, get a second view, and offer alternatives. Every case in this repository is
fictional. Made for **Cowork**; it also works in **Claude Code**.

## Turnkey: install once, then type `/ccs`

You do not have to learn 60 skill names. **CCS** (Consulting Companion Start) is the one short command
that switches the companion on and walks you through the skills that fit your request.

```
 1. Add the catalogue once       Customize > Plugins > Add > Add marketplace > GauPerrin/consulting-skills
 2. Install the plugins          Discover > Install: consulting-companion first, then the others you want
 3. Type  /ccs                   in a new conversation: the companion is on, and asks about your mission
 4. Answer in one line           mission, who reads the result, the deadline
 5. Read the plan, say  go       it lists the skills it will use and what each does, then works
```

What `/ccs` does for you, whatever the mission:

- **It picks the skills.** Installed skills are the toolbox; `/ccs` is the guide who chooses from it, in order,
  and shows the full name of each so you learn them as you go.
- **It plans before it works.** You see the steps, the choices with a recommendation and what is missing,
  and you keep, drop or change steps before anything is built.
- **It checks itself.** A second opinion from a separate check, at least two alternatives, the assumptions,
  and a short Run card with three numbered ways to improve the answer. Reply with a number to apply one.
- **It steps back when you want.** `/ccs off` (or "quick mode") for a simple decision; `/ccs` or "full mode" to bring it back.

The repository is public, so adding it needs no GitHub connection. Install only what you need: Claude reads
every description, and too many get cut.

| Plugin | Install it for | Skills |
|---|---|---|
| `consulting-companion` | Always: `/ccs`, plan first, second opinion, what was used | 5 |
| `consulting-framing` | A vague request, a question to break down, an argument to structure, many sources to read | 10 |
| `consulting-strategy` | Market size, competitors, an industry, strategic options, growth | 10 |
| `consulting-quant` | Business case, unit economics, scenarios, KPIs, which chart | 10 |
| `consulting-deck` | A steering-committee deck: storyline, titles, layout, roadmap, risks | 10 |
| `consulting-delivery` | Pricing, interviews, surveys, decision memo, deck check before sending | 10 |
| `consulting-proposal-admin` | A tender, a proposal, a fee estimate, minutes, a status report | 5 |

**Four things to type**

| You want | Type |
|---|---|
| To start, or to see the skills | `/ccs` or `/ccs menu` |
| To know what one skill does | `/ccs issue-tree` (any skill name) |
| Simple answers, no plan | `/ccs off`, or say **"quick mode"** |
| The checks back after a long chat | Say **"full mode"** |

If `/ccs` is not in the `/` menu of your window, type the full form `/consulting-companion:ccs` or the
sentence *"consulting menu"*; both work. In **Claude Code**: `/plugin marketplace add GauPerrin/consulting-skills`,
then `/plugin install consulting-companion@consulting-skills`.

**In an ordinary chat window** (outside Cowork or Claude Code) we have not tested the plugins. There,
paste the text of [docs/standing-instructions.md](docs/standing-instructions.md) into your instructions
to get the plan, alternatives and second view, and ask for a method by name.

**Status (2026-12-25): draft for a first trial.** No consultant has reviewed it. The numbers in the skills are
working defaults, most skills have not run on real work, and the Cowork steps above have not yet been tried on a
real account. Test it with [docs/test-in-cowork.md](docs/test-in-cowork.md) and send back what fails. Never put
client names, data or documents in this repository or in a test. No licence is granted yet: you may
read and try it; ask the author before reusing it.

Settings, menus and commands below were checked against Anthropic's documentation on 2026-12-20.
They move often, so recheck before training anyone on them. "Not confirmed" means exactly that.

## Contents

1. [Quick start](#1-quick-start)
2. [What you can and cannot change](#2-what-you-can-and-cannot-change)
3. [How a result is produced](#3-how-a-result-is-produced)
4. [Cheat sheet: I want to change something](#4-cheat-sheet-i-want-to-change-something)
5. [Input: what Claude receives](#5-input-what-claude-receives)
6. [The skill itself](#6-the-skill-itself)
7. [Process: how Claude works](#7-process-how-claude-works)
8. [Output: what comes back](#8-output-what-comes-back)
9. [Temperature, top_p, top_k, logprobs](#9-temperature-top_p-top_k-logprobs)
10. [Context window and helpers](#10-context-window-and-helpers)
11. [See what was used, and improve the answer](#11-see-what-was-used-and-improve-the-answer)
12. [Trace: seeing what happened](#12-trace-seeing-what-happened)
13. [Cost and speed](#13-cost-and-speed)
14. [What we measured](#14-what-we-measured)
15. [Plugins and maintenance](#15-plugins-and-maintenance)

---

## 1. Quick start

Install **`consulting-companion` first**, then **only the plugins you need**. Claude reads every
installed skill's description to decide which one to use. With too many, descriptions get cut and
skills stop being picked.

### Cowork

1. Open **Customize > Plugins** (desktop app, or claude.ai/customize/plugins).
2. **Add > Add marketplace**, then type `GauPerrin/consulting-skills`.
3. Connect GitHub and give the Claude GitHub App access to this repository only.
4. Open **Discover**, select each plugin you want and click **Install**. Use **Check for updates**
   after the repository changes. Full steps: [Cowork guide](docs/use-and-change-in-cowork.md).

No GitHub access? Run `python tools/build_zips.py` and use **Add > Upload plugin** with a file
from `dist/`. You need a paid plan with code execution on. On a company account, an owner may
block personal marketplaces and uploads. These steps have **not yet been tried** on a real Cowork
account.

### Claude Code

Inside a session:

```
/plugin marketplace add GauPerrin/consulting-skills
/plugin install consulting-companion@consulting-skills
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

### Start short: `/ccs`

You do not need to remember the long names (`/consulting-quant:unit-economics`). Type `/` and the
letters **consulting**, then pick **consulting** in the list. It is the on switch and the way in:

| You type | You get |
|---|---|
| `/ccs` | Full mode on for the conversation, and one question: the mission, who reads it, the deadline. Your answer gets a plan for the whole mission |
| `/ccs menu` | A one-screen menu: seven groups, three or four skills each, with the plugin that holds them |
| `/ccs issue-tree` | What that skill does, what it needs, what it is often followed by, and its full command |
| `/ccs` and your situation | A short plan first (the work-plan), with the full command of each step, so you learn the names as you use them |
| `/ccs off` | Quick mode: short direct answers, no plan. `/ccs` brings the full mode back |

The companion is on by default; `/ccs` makes it explicit and starts the mission properly. Every plan
and explanation ends with the full command to type next time. What we checked: the full form
`/consulting-companion:ccs` works in all five uses, and the plain sentence "consulting menu" or
"which consulting skills do you have?" opens it. What we could not check: whether the bare `/ccs`
is accepted in your Cowork window; test 14 of the [checklist](docs/test-in-cowork.md) tells you. If it is
not, use the full form or the sentence. A shorter alias such as `ccs` makes sense only if test 14 shows
that short names work.

### Standing rules: say the skills, second view, alternatives

`consulting-companion` makes seven rules the habit: Claude opens the matching skill instead of answering from memory and says
which it used, gets a **second view** before a recommendation or key number is final, always offers
**at least two alternatives**, states its assumptions, puts verbatim quotes in italics, answers first when data is missing, and reminds you of "full mode" at the end of every Run card.
Say **"quick mode"** for a simple decision and the plugin steps back; say **"full mode"** to bring it back.
All the switches are in [docs/standing-instructions.md](docs/standing-instructions.md). In Claude Code the plugin adds them to
every message by itself. In Cowork, paste the text from
[docs/standing-instructions.md](docs/standing-instructions.md) into your instructions. It is strong
guidance, not a lock: Claude can still skip a rule, and a second view by the same model family can
share its blind spots. Switch a rule off for one request by saying so.

To check all this in Cowork, follow [docs/test-in-cowork.md](docs/test-in-cowork.md) (about an hour).

### Plan first, then work

For a mission that needs several skills, start with `work-plan`: *"Use work-plan: we must answer a
tender and build the first deck."* It replies with a short statement of work (steps, inputs, core
or optional, where helpers would help) and **stops**. You answer "go", or keep, drop or move steps.
To make it a habit, put in your standing instructions: *"When a request needs two or more consulting
skills, start with work-plan and wait for my reply."* That is guidance Claude usually follows, not a
switch it cannot ignore.

### How Claude chooses a skill

The repository does not choose anything. It is only where your skills are stored.

```
1. You install plugins        Claude now sees each skill's NAME and DESCRIPTION, nothing more
2. You write a request        Claude compares it with those descriptions
3. It picks none, one or more it then reads the full text of the chosen skill
4. It follows the steps       and runs the skill's script if the steps say so
```

- The choice is Claude's judgement, not a keyword rule. It can differ from one run to the next.
- **To force it**, call the skill by name: `/consulting-proposal-admin:rfp-analysis`.
- **To see which one was used**, read the Run card, the Run report line (Claude Code), or ask.
- **It may not be picked** if the plugin is not added or is switched off, if the request is so
  simple that Claude answers directly, if your words are far from the description, if too many
  skills are installed and descriptions are cut, or if another skill of yours fits better.
- A test from this repository: *"A water utility sent us a tender for an audit of its asset
  maintenance... Should we go for it?"*, with no skill named and all 60 available, led to
  `rfp-analysis`.

To change when a skill is picked, edit its `description`.

### Marketplace, plugin, skill: what you see where

```
marketplace  consulting-skills        the catalogue (your GitHub repository)
  plugin     consulting-companion     an installable bundle; there are 7
    skill    run-report               one method Claude can follow; there are 60
```

Adding the marketplace only adds the **catalogue**. Each **plugin** is then installed separately
(Claude Code: the **Discover** tab of `/plugin`; Cowork: the plugin list under Customize > Plugins,
or the marketplace entry in Manage marketplaces). Skills are not listed on their own: you find them
inside an installed plugin. If you see the marketplace but no plugins, refresh the marketplace
(Check for updates, or `/plugin marketplace update consulting-skills`), and confirm the account can
read the private repository. The exact Cowork screens have not been checked by us.

**`consulting-companion`** is the plugin that does not do consulting work: it helps you use the
others. It has four skills (`work-plan` proposes the route for a multi-step request and waits for your
choice, `which-skill` recommends one skill, `run-report` explains what was used, `review-answer`
gets an independent second opinion) and, in Claude Code, a
hooks: one adds the standing rules to each message you send, one prints the Run report line after each answer. Install it first. For a list of every
skill by situation, see [docs/skill-map.md](docs/skill-map.md).

### If you do not see the Run card or your latest changes

Connecting GitHub to your Claude account does **not** add the skills. The plugins must be added.

1. **Cowork:** open Customize > Plugins. Are the `consulting-...` plugins listed? If not, follow
   the Cowork steps above. If they are, use **Check for updates** on the marketplace.
2. **Claude Code:** `claude plugin list` shows what is installed. To update:
   `claude plugin marketplace update consulting-skills`, then
   `claude plugin update consulting-quant@consulting-skills`.
3. Check the version: consulting plugins should show **0.3.0** (companion 0.13.0, quant 0.3.5, delivery 0.3.2, proposal and admin 0.1.0).
4. **Start a new conversation.** Skills are read when it starts.
5. Call a skill by name. The Run card only follows an answer in which a skill from this
   repository was used, and it is an instruction, so it can occasionally be skipped.

---

## 2. What you can and cannot change

Three kinds of settings. Only the first is a real switch.

### You set it

| Setting | Cowork | Claude Code |
|---|---|---|
| Model | menu by the send button | `/model` |
| Effort | same menu | `/effort` |
| Thinking on or off | only on models that allow it (not Fable or the 5.5 models) | same limit |
| Web search, connectors, tools | connector settings | MCP servers, `--tools` |
| What needs your approval | Auto or Manual | permission modes |
| Standing instructions | instructions, project, folder | `CLAUDE.md` |
| Memory | Settings, or the **+** menu | `/memory` |
| Which skills are installed, and their text | plugins page, then edit | `/plugin`, then edit |
| Call a specific skill | type `/` | `/plugin-name:skill-name` |
| Output style, fast mode, output token ceiling | not available or not confirmed | yes |

### You can only steer it with words

Claude usually follows, with no guarantee. Check the result.

| Wanted | What to write |
|---|---|
| Length | "under 300 words" |
| Format and tone | show the template, or one example |
| Use helpers, or do not | "have a separate agent check the figures" / "do not use subagents" |
| Think harder on one point | "check this step twice before concluding" |
| Consistency between runs | fixed format, pass or fail checks, a script for numbers |
| Which skill is picked | describe the task in its words, or call it by name (which is a real switch) |
| How full the context gets | attach less, start a new conversation for a new subject |

### Fixed: you cannot change it

| Fixed | Note |
|---|---|
| `temperature`, `top_p`, `top_k` | refused by current models |
| Word probabilities (logprobs), logit bias | not offered |
| Size of the context window | set by the model: you choose the model, not the size |
| The raw reasoning | you see at most a summary |
| What the model learned, and up to when | add files or web search for newer facts |
| The product's own built-in instructions | yours are added to them |
| Your plan's usage limits | |
| What your administrator sets | models, connectors, plugins, approvals |
| Safety refusals | |

Developers calling the API also get `max_tokens`, stop sequences, JSON schemas, their own system
prompt and prompt caching. Cowork users do not.

---

## 3. How a result is produced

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

## 4. Cheat sheet: I want to change something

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

## 5. Input: what Claude receives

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
Put verbatim quotes in italics.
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

## 6. The skill itself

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

## 7. Process: how Claude works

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

## 8. Output: what comes back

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

## 9. Temperature, top_p, top_k, logprobs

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

## 10. Context window and helpers

### The context window

It is Claude's working memory for one conversation. All of this takes room in it:

| What fills it | When |
|---|---|
| The product's instructions and tool descriptions | always, before you type anything |
| Your standing instructions | every conversation |
| The **description** of every installed skill | every conversation |
| The **text** of a skill | once it is used |
| Files read, search results, tool outputs | as they happen. Usually the biggest part |
| Your messages and Claude's answers | they accumulate |

Size depends on the model: 1 million tokens on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5;
200,000 on Haiku 4.5. In our one-question test runs, about 38,000 tokens (Haiku) to 58,000
(Sonnet) were already in use, mostly the product's own instructions.

Why it matters: a full context costs more, answers more slowly, and when it is summarised,
details can be lost. To keep it light: install few plugins, attach only what is needed, start a
new conversation per subject, and in Claude Code use `/context`, `/compact` and `/clear`.

### Helpers (subagents)

A helper is a second Claude working on one sub-task with **its own empty context**.

| Good for | The price |
|---|---|
| A review by someone who did not write the draft | more usage and time |
| Reading a lot without filling your conversation | only its summary comes back |
| Several independent tasks at once | you must check what it reports |

Each helper can have its own model and effort. In Claude Code, define them in `.claude/agents/`
or ask for them in words. In Cowork, ask in words; what it allows you to set is not confirmed.

This pack was built that way: [who did what, and at what size](docs/how-this-was-built.md).

---

## 11. See what was used, and improve the answer

The `consulting-companion` plugin adds four things. They differ in how much you can rely on them.

| Tool | What you get | Source of the figures | Where |
|---|---|---|---|
| **Run report** line, after each answer | model, context used, skills, helpers | **measured** from the session log | Claude Code. Cowork: not confirmed |
| **Run card**, at the end of an answer | skill, files, helpers, weakest point, three improvements | written by Claude | anywhere a skill runs |
| `run-report` skill | the same, for the whole conversation | written by Claude | anywhere |
| `review-answer` skill | a helper checks the answer, you choose the fixes | an independent reading, when helpers are available | anywhere |

The Run report line looks like this, from a real test:

```
Run report: claude-haiku-4-5-20251001 | context ~39k tokens of 200k (19%)
Skills this session: consulting-companion:review-answer
Subagents this session: 1 (Review financial answer independently)
Improve: /consulting-companion:review-answer | Detail: /context
```

It needs Python, only reads the session log, and sends nothing anywhere. To turn it off, set
`CONSULTING_RUN_REPORT=off` or disable the plugin. It relies on an internal log format, so a
Claude Code update could silently stop it.

The Run card is an instruction, so it is not guaranteed: in testing, Sonnet wrote it, and Haiku
at low effort skipped it until the skill also listed it as a check. Say "no run card" to drop it.

Every skill also asks for **verbatim quotes in italics**. For answers that use no skill, add that
line to your standing instructions.

Not covered by any skill: timesheets, expenses, invoicing, contracts and HR matters. They depend
on your firm's tools and rules.

### The improvement loop

1. Read the Run card and pick one of its three improvements, **or**
2. run `/consulting-companion:review-answer` for a second opinion.
3. Change **one** thing: add data, sharpen the request, raise effort, or change model.
4. Compare the two answers.

[A real example](cases/README.md): a review caught a wrong count in an interview synthesis.

---

## 12. Trace: seeing what happened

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

## 13. Cost and speed

| Lever | Effect |
|---|---|
| Smaller model | Cheaper and faster |
| Lower effort | Cheaper and faster |
| Shorter conversation, fewer installed plugins | Less text read at every turn |
| Prompt caching (developers) | Reuses an unchanged start of a prompt. Cuts cost and wait; does not change the answer |
| Fast mode (`/fast` in Claude Code) | Same quality, faster, billed extra. Fable 5.2, Opus 5.5, Opus 5 |

---

## 14. What we measured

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

One run each, in Claude Code. On this calculation every setting reached the right verdict.

**Cheap settings can still get numbers wrong.** In later runs of another skill (unit economics),
Haiku at low effort gave three wrong break-even values (for example an acquisition cost of 186 EUR
instead of about 310), and after that was fixed, still wrote that 5% monthly churn is 60% a year
(it is about 46%). Use Sonnet or better for calculations, and run `review-answer` before relying
on a figure.
[All the answers](cases/README.md).

To test a lever yourself: run one request, change **one** thing, run it again, and repeat each
twice, because wording varies between runs.

---

## 15. Plugins and maintenance

| Plugin | Skills |
|---|---|
| consulting-companion | work-plan, which-skill, run-report, review-answer, and the Run report line |
| consulting-proposal-admin | rfp-analysis, proposal-writer, effort-estimate, meeting-minutes, status-report |
| consulting-framing | problem-framing, audience-brief, research-synthesis, source-validation, executive-summary, scqa-storyline, pyramid-structure, issue-tree, hypothesis-map, mece-check |
| consulting-strategy | market-sizing, competitor-benchmark, swot-analysis, five-forces, pestel-scan, value-chain, vrio-analysis, growth-strategy, strategic-options, portfolio-matrix |
| consulting-quant | business-case, financial-model, scenario-analysis, sensitivity-analysis, unit-economics, kpi-dashboard, chart-selection, data-visualization, exhibit-builder, insight-synthesis |
| consulting-deck | action-titles, slide-layout, slide-copy-editor, visual-consistency, recommendation-deck, implementation-roadmap, risk-assessment, stakeholder-map, appendix-builder, speaker-notes |
| consulting-delivery | deck-quality-check, data-storytelling, survey-analysis, interview-synthesis, customer-segmentation, pricing-strategy, operating-model, change-plan, raci-builder, decision-memo |

- `python tools/validate.py` checks the format of every skill (needs PyYAML).
- `python tools/build_zips.py` builds one upload file per plugin.
- [Skill map: which skill for which situation](docs/skill-map.md)
- [Standing instructions](docs/standing-instructions.md) and [test plan for Cowork](docs/test-in-cowork.md)
- [Writing rules and boundaries between skills](docs/authoring-standard.md)
- After a change, raise `version` in that plugin's `plugin.json`, then commit and push.

### Known limits

- On four trap tests, Claude caught the main errors with and without the skills. What they add is
  a fixed format and some extra checks, often with longer answers.
- Thresholds inside skills are working defaults chosen while drafting, not industry standards.
- The Run card and other skill instructions are usually followed, not always.
- Not yet tried in Cowork.

## Sources

- Chart variants in `chart-selection` and `data-visualization` (lollipop, bullet, butterfly, funnel, unit bar,
  grouped-bar limit) draw on S. Temple, "15 Bar Charts Most Data Analysts Don't Know How to Build", Medium, 27 Nov 2026.
  The wording is ours; the article's examples and prompts are not copied.

[Cowork model and effort settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) ·
[Cowork plugins](https://claude.com/docs/plugins/overview) ·
[Cowork scheduled tasks](https://claude.com/docs/cowork/scheduled-tasks) ·
[Cowork monitoring](https://claude.com/docs/cowork/monitoring) ·
[Claude Code settings](https://code.claude.com/docs/en/settings) ·
[Claude Code models and effort](https://code.claude.com/docs/en/model-config) ·
[Claude Code skills](https://code.claude.com/docs/en/skills) ·
[Claude API reference](https://platform.claude.com/docs/en/api/messages/create)
