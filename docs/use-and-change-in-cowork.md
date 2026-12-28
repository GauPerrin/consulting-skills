# Cowork guide: set up, use, test, change

Checked against Anthropic's documentation on 2026-12-21
([plugins overview](https://claude.com/docs/plugins/overview),
[plugins in Cowork](https://claude.com/docs/cowork/guide/plugins)).
**Not yet tried on a real Cowork account**, so screen labels may differ. The first install is a test.

## 1. Before you start, on a work laptop

- Ask whether your employer allows personal marketplaces and uploads. On a Team or Enterprise
  account an owner can block them (Organization settings > Plugins & skills).
- Check the policy on bringing your own material to work, and who owns it once there.
- Never add client data, names or documents to this repository, private or public.
- You need a paid plan, with code execution switched on for skills.

## 2. Install

Adding the marketplace only adds the catalogue. **Each plugin is installed separately.**

1. In Cowork, open **Customize** in the sidebar, then **Plugins**.
2. **Add > Add marketplace**, then type `GauPerrin/consulting-skills`, or your own copy.
3. The repository is public, so it should not ask you to connect GitHub. A private copy does.
4. Open **Discover**, select a plugin, click **Install** (some screens say **Add**). Install in this order:

| Order | Plugin | For | Needed for tests |
|---|---|---|---|
| 1 | consulting-companion | Plan first, which skill, second view, run report, standing rules | 4, 5, 8 |
| 2 | consulting-quant | Business case, models, sensitivity, charts | 2, 6 |
| 3 | consulting-proposal-admin | Tender, proposal, effort and fees, minutes, status | 3, 5 |
| 4 | consulting-delivery | Deck check, surveys, interviews, pricing, change, decisions | 7 |
| 5 | consulting-framing | Problem framing, issue trees, storylines, sources | when you frame work |
| 6 | consulting-strategy | Market size, competitors, strategy frameworks | when you need them |
| 7 | consulting-deck | Titles, layout, storyline, roadmap, risks, notes | when you build decks |

Remove the plugins you do not use. A crowded skill list can stop skills from being picked.

**No GitHub access?** Run `python tools/build_zips.py`, then **Add > Upload plugin** and pick a zip
from `dist/`.

## 3. Set your standing instructions

Paste the block from [standing-instructions.md](standing-instructions.md) into one of these:

- **All Cowork sessions:** Settings > Cowork > **Edit** next to **Global instructions** > Save.
  Some accounts show Chat and Cowork combined, and this path may not exist there.
- **One project:** **Projects > +**, then put the text in the project's **Instructions**.

The `consulting-companion` plugin also adds the rules through a hook. Anthropic says hooks run in
Cowork sessions **on your computer**, not in ordinary chat, and does not say for cloud sessions.
The hook also needs Python. Pasting the text covers the cases where the hook does not run.

## 4. Daily use

| You want | Do this |
|---|---|
| A mission with several steps | Say what you need, for whom, by when. Claude proposes a work plan and waits. Reply "go", or keep, drop or move steps. |
| One precise task | Describe it, or call it: `/consulting-quant:unit-economics ...` |
| To know which skill | "Which skill should I use for this?" or see the [skill map](skill-map.md) |
| A second opinion | `/consulting-companion:review-answer` |
| To know what was used | Read the Run card, or `/consulting-companion:run-report` |
| To skip a rule once | "No second view this time", "skip the plan" |

Habits that help: say who the answer is for; paste the real figures and documents; one piece of work
per conversation; check every number you will quote.

## 5. Update

In **Customize > Plugins**, use **Check for updates** on the marketplace, or turn on
**Sync automatically**. Then start a **new conversation**.

## 6. Test it

Follow [test-in-cowork.md](test-in-cowork.md), about an hour.

## 7. If something is wrong

| Symptom | What to do |
|---|---|
| Marketplace listed but no plugins | Open **Discover**. Then Check for updates. Then remove the marketplace and add it again. |
| Cannot add the marketplace | Check the spelling `GauPerrin/consulting-skills`. Your organisation may block it. Try the zip upload. |
| Skill not picked | Call it with `/plugin:skill`. Check the plugin is installed and on. |
| Rules ignored | Paste the standing instructions (section 3), then start a new conversation. |
| No Run card | Ask for it. It is an instruction and can be skipped. |
| Script skill fails | Check code execution is on. |

## 8. Change a skill

A skill is one text file, `SKILL.md`. What you edit decides what changes.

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
3. Commit, push, add a tag with the plugin and its version (`git tag consulting-companion-v0.14.0`, then `git push origin consulting-companion-v0.14.0`) so that a result can name the version it used, then in Cowork use **Check for updates**.

**The quick way (only for you):** if the plugin's menu offers to edit with Claude, say what to
change in plain words. Cowork warns before an update overwrites a local edit; copy anything worth
keeping back into the repository.

**Check that a change helped:** run a request from `cases/` before the edit, change one thing, run
it again, twice, and compare. Run `python tools/validate.py` to catch a broken file.
