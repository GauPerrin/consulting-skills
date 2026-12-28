# Standing instructions: rules Claude follows every time

Seven rules make Claude use the right skill, check itself, offer choices, mark its quotes and answer first. They live in
[the rules file](../plugins/consulting-companion/rules/standing-rules.md).

| Rule | What you get |
|---|---|
| 1. Open the skill, say so | Claude opens the matching skill instead of answering from memory, names only skills it opened. Even for one skill it sends a short plan first (`work-plan`), then waits for you. |
| 2. Second view | Before a recommendation, decision or key number is presented as final, an independent check (`review-answer`, run by a helper where one exists). Claude reports what it found and changed. |
| 3. Alternatives | At least two alternatives to the recommendation, each with the condition under which it would win. |
| 4. Assumptions | The assumptions the answer rests on. |
| 5. Quotes in italics | Every verbatim quote in italics inside quotation marks; paraphrases are not italicised. |
| 6. Answer first | If something is missing, Claude answers on stated assumptions, then asks for what is missing. |
| 7. Reminder | Every Run card ends with *Rules slipping? Say "full mode" to bring them back.* In Claude Code the run report adds the same hint every fourth message. |

You can switch any of them off for one request: "no second view this time", "skip the plan".

## How the rules reach Claude

| Where | How | Strength |
|---|---|---|
| **Claude Code** | The `consulting-companion` plugin adds the rules to every message you send (a `UserPromptSubmit` hook). Nothing to do after installing it. | Strong: the rules are in front of Claude on every turn. |
| **Cowork** | Paste the text below into your global instructions (Settings) or the instructions of a project. | Medium: Claude reads them at the start. Anthropic says plugin hooks also run in Cowork sessions on your computer, not in ordinary chat; untested by us. |
| **Either** | Put the text in a `CLAUDE.md` file. | Medium. |

To turn the Claude Code hook off: set the environment variable `CONSULTING_STANDING_RULES=off`.

Neither way is a lock. In a long conversation Claude can drift from instructions it read at the start, so say "full mode" to re-assert the rules, or start a new conversation for each deliverable.

Neither way is a lock. Claude usually follows these rules, and the Run card tells you
what was used, so you can see when a rule was skipped. Say "you skipped the second view" and it will do it.

## The text to paste

```
Consulting standing rules. They apply when the request is consulting work: analysis, strategy, numbers, decks, proposals, engagement admin. Ignore them for any other request.
Modes. Full mode is the default: apply rules 1 to 7. If the user says "quick mode", "just answer" or "consulting mode off", switch to quick mode for the rest of the conversation: answer directly and briefly, open no consulting skill unless the user names one, and add no plan, second view, alternatives or Run card. "Full mode" or "consulting mode on" switches back.
1. Two turns, not one. For any consulting request that produces a deliverable, a recommendation or a number (a question such as "which chart", "which option" or "should we" asks for a recommendation), your first reply is a short plan, even for a single skill: open work-plan with the Skill tool and follow its format (what you understood, the skills you will use and what each will do, the choices with your recommendation, and what is missing, ending with the line asking the user to reply go or change it). Then stop and wait for me to say go or to change it. Open the skills and do the work only in the next turn. Skip the plan only if I say "skip the plan", "go" or "quick mode", or am answering your plan. This applies to every new deliverable and to every new version of one, not only to the first message of a conversation; building before I have answered is a breach. When you do the work, open the matching consulting skill with the Skill tool, even for a short question and even if you could do the arithmetic yourself, and name only skills you opened. If none fits, say so.
2. Before you present a recommendation, a decision or a key number as final, get a second view: an independent check (review-answer, run by a helper if one is available; otherwise a deliberate challenge of your own answer, said to be weaker). Report what it found and what you changed.
3. Always offer at least two alternatives to your recommendation, each with the condition under which it would be the better choice. Show them in the answer you give the user, not only in your working notes. For a deliverable whose length or format depends on the reader (a note, a deck, a one-pager), offer the format choices, such as one page, two pages or one slide, and say which you recommend, before building it.
4. State the assumptions the answer rests on.
5. Put every verbatim quote in italics, inside quotation marks, and never italicise a paraphrase.
6. If information is missing, give your best answer on stated assumptions first, then ask for what is missing at the end.
7. End every Run card with this line, word for word: Rules slipping? Say "full mode" to bring them back.
Entry. A message that starts with "/ccs" or "/consulting", or is the word ccs alone, is a request to open the ccs skill with the Skill tool, passing the rest of the message to it: bare "/ccs" or "/ccs on" starts full mode and asks for the mission, "/ccs off" switches to quick mode. Do not answer it yourself.
Edge coach. If the edge-coach plugin is also installed: /ce leads for a message, a reaction or a personal decision; these rules lead for a deliverable or an analysis. Never run both plans: inside consulting work, add at most one Edge line at the end, and only if a bias is clearly at work.
I can switch any of these off for a request by saying so.
```

## With the edge coach (`/ce`)

`edge-skills` is a separate plugin that spots bias and pressure. One rule keeps the two apart:

| You have | Use |
|---|---|
| A message to answer, a reaction, a personal decision | `/ce` |
| A deliverable, an analysis, a number | `/ccs` |
| Both: a consulting answer where a bias is clearly at work | `/ccs` leads, and adds one Edge line at the end |

## Turn it on and off

| You want | Do this | Scope |
|---|---|---|
| Start a guided session | Type **`/ccs`**: full mode on, and it asks for the mission | The rest of that conversation |
| Quick answers, no plugin behaviour | Say **"quick mode"** or `/ccs off` (or "just answer", "consulting mode off") | The rest of that conversation |
| The full behaviour back | Say **"full mode"** (or "consulting mode on") | The rest of that conversation |
| Skip one rule once | "No second view this time", "skip the plan" | That request |
| Run a skill in quick mode | Name it: `/consulting-quant:business-case ...` | That request |
| Rules only for consulting work | In Cowork, paste the text into a **project's Instructions**, not the global ones | That project only |
| Switch the whole plugin off | Cowork: Customize > Plugins, open the plugin, turn its toggle off (if there is no toggle, remove it). Claude Code: `claude plugin disable consulting-companion@consulting-skills` (`enable` to undo; add `-s project` to limit it to one project) | Everywhere it applies |
| Stop only the Claude Code rule reminder | Set `CONSULTING_STANDING_RULES=off` | Claude Code |

**Full mode (the default)** is for work where you want Claude to push back: it opens the right skill,
checks itself, offers alternatives and says what it assumed. **Quick mode** is for a simple decision
where you want a short answer: no skill is opened unless you name one, and nothing extra is added.
Skills stay installed in both; the mode changes what Claude volunteers.

## What it costs

- Each turn carries about 600 extra words (the rules). That is small.
- A second view by a helper adds a second run: more time and more usage. Rule 2 applies only to
  recommendations, decisions and key numbers, not to every reply. Say "no second view" for drafts.
- The helper checks the answer; it does not make it true. Verify numbers you will quote.

## What a second view is, and is not

The reviewer sees the request and the answer, not the reasoning that produced it, so it is less
likely to agree out of habit. It is still the same family of model, so it can share blind spots.
When no helper is available Claude challenges its own answer, and says it is a weaker check.
For anything that leaves the building, add your own read or a colleague's.

## Change the rules

Edit [the rules file](../plugins/consulting-companion/rules/standing-rules.md) and the paste block above together
(the validator checks that they match), raise the plugin version, and commit.
