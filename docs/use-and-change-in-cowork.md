# Use and change the skills in Cowork

Checked against Anthropic's documentation on 2026-12-20. **Not yet tried on a real Cowork
account.** The first install is a test.

## Before you start, on a work laptop

- Ask whether your employer allows personal marketplaces and uploads. On a Team or Enterprise
  account an owner can block them.
- Check the policy on bringing your own material to work, and who owns it once there.
- Keep this repository **private** and never add client data, names or documents to it.
- You need a paid plan, with code execution switched on for skills.

## Install

**Option A, from GitHub (updates follow the repository).**

1. Open Customize > Plugins (desktop app, or claude.ai/customize/plugins).
2. Add > Add marketplace, then type `your-account/consulting-skills`.
3. Connect GitHub and give the Claude GitHub App access to this repository only.
4. Add **only the plugins you need**. All of them at once crowds the skill list, and skills can
   then stop being picked.

**Option B, upload a file.** Run `python tools/build_zips.py`, then Add > Upload plugin and pick
a zip from `dist/`.

| Plugin | For |
|---|---|
| consulting-companion (install first) | Run report, independent review. Its measured status line is a Claude Code feature; not confirmed in Cowork |
| consulting-framing | Problem framing, issue trees, storylines, sources |
| consulting-strategy | Market size, competitors, strategy frameworks |
| consulting-quant | Business case, models, sensitivity, charts |
| consulting-deck | Titles, layout, storyline, roadmap, risks, notes |
| consulting-delivery | Deck check, surveys, interviews, pricing, change, decisions |
| consulting-proposal-admin | Tender analysis, proposal, effort and fees, minutes, status report |

Test one script skill first (business case, sensitivity analysis or unit economics): the Python
runs in Claude's sandbox, not on your computer.

## Change a skill

A skill is one text file, `SKILL.md`. To understand how Claude picks one, see the README. What you edit decides what changes.

| Part of the file | Changes | Example edit |
|---|---|---|
| `description` | **When** it is picked | Add the words your team really types, in French too. |
| `## Inputs` | What it asks before working | Require the client's fiscal year. |
| `## Steps` | **How** it works | Add your firm's review step. |
| `## Output format` | **What** comes back | Replace the template with your house one-pager. |
| `## Quality checks` | What it verifies before answering | "Every amount states currency and year." |
| `scripts/` | Calculations | Change the discounting convention. |

**The reliable way (kept and shared):**

1. Edit the file on GitHub, or ask Claude to edit it in a copy of the repository.
2. Raise `version` in that plugin's `.claude-plugin/plugin.json`.
3. Commit, push, then in Cowork use Check for updates.

**The quick way (only for you):** if the plugin's menu offers Edit with Claude, say what to
change in plain words. An update from GitHub can overwrite that edit, so copy anything worth
keeping back into the repository.

## Check that a change helped

1. Pick a request in `cases/` and run it **before** the edit.
2. Change one thing.
3. Run the same request again and compare: right numbers, right shape, shorter or longer.
4. Run it twice. Wording varies between runs, so one good answer proves little.
5. Run `python tools/validate.py` to catch a broken file.

A prompt that works well for this: *"Here is the answer before and after my change. What got
better, what got worse, and what would you revert?"*
