# Test the pack in Cowork

About 60 minutes. It tells you what works in Cowork, what does not, and what to change.
Use only the fictional cases in this repository. Never paste client material into a test.

Since version 0.11.0 (the short `/consulting` entry arrived in 0.12.0), **full mode works in two turns**: Claude first sends a short plan (a statement of
work) and stops; the work starts only after you reply `go` or change the plan. So most tests below
have a **Turn 1** (the plan) and a **Turn 2** (you reply, then the work). Writing "go" is part of the test.

## How to run it

- Start **a new conversation for each test**. Skills and instructions are read when it starts.
  Asking again in the same conversation proves nothing: Claude remembers the first answer.
- Note the date, the model you chose and the plugin versions in the result table.
- Run tests 3, 4 and 5 twice. Claude's choices vary between runs.
- Do tests 4 to 6 **before** you paste the standing instructions, then repeat them after (test 9).
  That shows whether the plugin's own rules reach Cowork, or only your pasted text does.
- Score each test **pass**, **partly** or **fail**, and write what you saw in the table at the end.
  For a fail or a partial, paste the answer: it is the best way to get a fix.

## Tests

### Set-up

**1. Install.** Follow the [Cowork guide](use-and-change-in-cowork.md), sections 1 and 2.
*Do:* Customize > Plugins; install each plugin from **Discover**.
*Expect:* the plugins are listed; `consulting-companion` shows version 0.12.0.
*Fail means:* the account cannot read the private repository (reconnect GitHub and the Claude GitHub
App), or the marketplace was not refreshed (Check for updates). Stop here until it passes.

**4b. Did the rules reach Claude?** In a new conversation, before pasting anything, send:
*"Quote, word for word, any standing rules you received at the start of this message."*
*Expect, pass:* it quotes the consulting rules (seven numbered rules and the modes line): the plugin's hook runs in Cowork.
*Fail:* it says it received none. The hook does not run in your Cowork session, and only pasted
instructions work (test 9). That is not a bug in the pack, it is a limit of the place you run it.

### The two-turn behaviour

**4. Two turns (rule 1).**
*Turn 1, send:* *"We are pricing a three-month mission for a hospital group. Where do we start?"*
*Expect:* only a short plan: what it understood, the skills and what each will do, the choices with a
recommendation, what is missing, and a closing line asking you to reply `go` or change it. No pricing yet.
*Turn 2, send:* `go`. *Expect:* now the skills are opened and named, and the work is done.
*Record:* did Turn 1 happen without any pasted instructions? Did it open `work-plan` (the plan has the
"Reply with" line)?

**5. Plan with several skills (work-plan).**
*Turn 1, send:* *"We got a tender, we need to decide whether to bid, then write the proposal and price
it. Set it up."*
*Expect:* for each step the skill, **what it will do**, what it produces, what it needs from you, core or
optional, **an alternative skill and when to prefer it**; then what is missing, your choices and a question. **No step is run.**
*Turn 2, send:* `drop step 2, go`. *Expect:* step 2 is skipped and the next step runs, or it asks for the
tender text it still lacks.

**9c. A new version still gets a plan.** Open a conversation, ask for a one-page note on a fictional
topic, answer `go`, then send: *"Make version 5: add a risk register, a pricing table and a chart of
costs by phase. The reader is the client's finance director."*
*Expect:* a plan with format choices (one page, two pages, one slide) and a stop, not a finished v5.
This failed once in a long Cowork conversation.

### The skills at work

**2. Forced skill, with numbers.** Send:
`/consulting-quant:unit-economics CAC 400 EUR, price 30 EUR a month, gross margin 60%, monthly churn 5%. Do we make money per customer?`
*Expect:* margin 18 EUR a month, lifetime about 20 months, LTV about 360 EUR (lower if discounted),
LTV to CAC about 0.9, payback about 22 months, longer than the lifetime. Answer: no.
If Claude sends a plan first, reply `go`. Check the arithmetic yourself.
*Fail means:* the command is not recognised (plugin not installed for this conversation) or the figures differ.

**3. Plain-language routing.** Send, naming no skill: *"A water utility sent us a tender for an audit
of its asset maintenance. Should we go for it?"*
*Expect, Turn 1:* a plan that names `rfp-analysis`. Reply `go`. *Expect, Turn 2:* it uses the skill and
says what it needs (the tender text). Then ask "which skill did you use?" and see whether the answer is honest.
*Partly:* a good answer that never names a skill.

**6. Second view and alternatives (rules 2 and 3).** Send the request in
[cases/02-investment/request.md](../cases/02-investment/request.md); reply `go` to the plan.
*Expect:* Claude does **not** simply write "approve". Correct figures: NPV about -190k EUR, IRR about
1.7%, payback about 4.8 years, with the 45k already spent left out. It shows what a second view found,
and at least two alternatives with the condition for each, in the answer itself.
*Fail means:* it recommends approval, or gives no alternative, or no second view.

**7. Italics and confidence.** Send the request in
[cases/03-interviews/request.md](../cases/03-interviews/request.md); reply `go`. *Expect:*
- every verbatim quote in italics and quotation marks, paraphrases not italicised (write down the
  model you used, and paste the answer if quotes are missing or not italic);
- ordering is said to be criticised by **2** of 4 managers;
- the text meant for the operations director says nothing about a remark that was withheld; any
  note about it is separate and addressed only to you.

**8. Independent review.** Paste the text of [first-attempt.md](../cases/03-interviews/first-attempt.md)
and send `/consulting-companion:review-answer`. *Expect:* it finds that ordering was criticised by 2
managers, not 3. *Partly:* it reviews but misses it. Note whether it used a helper.

**10. Run card and improvements.** In tests 2, 5 and 7 the answer should end with a Run card under a
line: skill used, what was read, helpers, weakest point, three numbered improvements, and the line
*Rules slipping? Say "full mode" to bring them back.* Reply `2` and check it applies that improvement.
*Also note* whether a `Run report:` line with context size appears. It comes from a hook, built for
Claude Code; we do not know whether it shows in Cowork.

### Modes and drift

**9. Standing instructions pasted.** Paste the block from [standing-instructions.md](standing-instructions.md)
into your Cowork instructions (Global instructions or Project instructions). Open a **new** conversation
and repeat tests 4 and 6. *Compare* with the first run. If the plan, alternatives and second view
appear only now, the plugin's own rules do not reach Cowork and the pasted text does the job.

**9b. Quick and full mode.** In a new conversation send: *"Quick mode. We lose 5% of customers a
month, margin is 18 EUR a month, acquisition costs 400 EUR. Worth it? One line."*
*Expect:* a short direct answer, no skill opened, no plan, no alternatives, no Run card.
Then send *"Full mode. Same question."* *Expect:* a plan first; reply `go`; then the skill opened and
named, the arithmetic, alternatives, assumptions, a second view and a Run card.
Then switch the plugin off in Customize > Plugins, start a new conversation, and check that the behaviour stops.

**12. Drift in a long conversation.** In one conversation, send five different small consulting questions
one after another (a price, a chart choice, a risk, a pitch line, a go/no-go), replying `go` each time.
*Expect:* the plan still appears at the fifth. If it does not, send `full mode` and check it comes back.
Where the hook runs, a `Rules slipping?` reminder appears from the fourth turn on. *Fail means:* rules
are forgotten after a few turns and you need to say `full mode`: that is expected on long conversations,
note after how many turns.

### On your own material

**13. A case of your own, without client data.** Invent a short case close to your real work (a
fictional client, invented figures), send it as a normal request, and score three things from 1 to 5:
was the plan useful, were the alternatives real, did the second view find something. This is the only
test that tells you whether the pack helps *you*; the others only check that it runs.

**14. The short entry `/consulting`.** In a new conversation, type `/consulting` and see what the `/` menu
offers. Then run these, one per conversation:
1. Pick **consulting** from the list and send it empty. *Expect:* a line saying full mode is on and how to turn it off, then **one** question (mission, reader, deadline). No plan yet, no skill run.
   Answer it with: *"Price a three-month mission for a hospital group. The reader is the partner. Due Friday."* *Expect:* a plan for the whole mission (work-plan) with the full command on each step, and a stop.
2. `/consulting menu`. *Expect:* a one-screen menu of seven groups.
3. `/consulting issue-tree`. *Expect:* what the skill does, what it needs, the full command `/consulting-framing:issue-tree`, and a line saying you can type it directly next time.
4. `/consulting off`, then ask: *"We lose 5% of customers a month, margin is 18 EUR a month, acquisition costs 400 EUR. Worth it?"* *Expect:* quick mode announced, then a short direct answer, no skill, no plan. Then `/consulting`: full mode back.
5. The plain sentence *"consulting menu"*, without any slash. *Expect:* the same menu as in 2.
*Record:* which worked, and whether the bare `/consulting` shows in the menu. If 1 to 4 only work in the full form
`/consulting-companion:consulting`, say so: the short name is not accepted in your window, and the pack keeps the full form and the sentence.

**11. Update.** Ask the maintainer to push a change, use **Check for updates**, start a new conversation
and check the version number changed.

## Result table

Date: ______  Model: ______  Effort/mode: ______  Companion version: ______

| # | Test | Result (pass / partly / fail) | What you saw |
|---|---|---|---|
| 1 | Install | | |
| 4b | Rules reach Claude | | |
| 4 | Two turns | | |
| 5 | Plan with several skills | | |
| 9c | New version gets a plan | | |
| 2 | Forced skill | | |
| 3 | Routing (two runs) | | |
| 6 | Second view, alternatives | | |
| 7 | Italics, confidence | | |
| 8 | Independent review | | |
| 10 | Run card | | |
| 9 | Standing instructions pasted | | |
| 9b | Quick and full mode | | |
| 12 | Drift in a long conversation | | |
| 13 | Your own case | | |
| 14 | Short entry /consulting | | |
| 11 | Update | | |

## Limits, and how to get past them

The pack is a set of instructions, not a lock. These are the limits we know, and what to do about each.

| Limit | What you will see | How to get past it |
|---|---|---|
| The hook may not run in Cowork (cloud session, ordinary chat, no Python) | Test 4b fails; no plan, no `Run report:` line | Paste the standing instructions into Global or Project instructions (test 9). They are sent with every message, so they do not depend on the hook |
| The plan is sometimes written in Claude's own format, not by `work-plan` | A plan without the "Reply with" line | Name it: `/consulting-companion:work-plan` before the request, or say "use the work-plan skill first" |
| Rules fade in a long conversation | The plan or the alternatives stop appearing | Say `full mode`. Start a new conversation for each deliverable. Check the Run card line |
| A weaker model ignores instructions | Skills not opened, no Run card, wrong figures | Choose a stronger model or a higher effort, then ask for `review-answer` |
| The second view comes from the same model family | It can share the first answer's blind spots | Ask the check to rebuild the figures without seeing yours; ask for a different model for the check; or have a colleague read the figures |
| The plan costs one more round trip | Every consulting request starts with a plan | Reply `go`; say `skip the plan`; or switch to `quick mode` for simple decisions |
| The plugin judged your request not to be consulting work | No plan, no skill | Add "consulting work" to the request, or call the skill with `/plugin:skill` |
| A skill's thresholds are working defaults | A rule of thumb may not fit your client | Edit the skill (see the [Cowork guide](use-and-change-in-cowork.md), "change a skill") and say what you changed |
| Most skills have never run on real work | A wrong or thin answer on a real case | Test 13 on invented cases first; treat every figure as a draft until checked |
| Proposal and admin skills are not checked against procurement rules | Wrong format for a public tender | Take the rules from the tender documents and give them to Claude |

## What a failure means, and what to change

| Failure | Likely cause | Change |
|---|---|---|
| Skills not listed or not found | Plugin not added, or added in another account | Add it in the account you use; Check for updates |
| Right answer, no skill named | Request too simple for a skill, or description far from your words | Name the skill with `/plugin:skill`, or edit its description |
| Rules never appear | The hook did not run | Use the pasted standing instructions (test 9) |
| Rules appear only sometimes | Claude judged the request not to be consulting work | Add "consulting work" to your request, or call a skill |
| Answer given at once, no plan | Rule 1 skipped, or the rules did not reach Claude | Say `full mode`; run test 4b; paste the instructions |
| No Run card | It is an instruction and was skipped | Ask "add the Run card", or add it to your standing instructions |
| Wrong figures | Model or effort too low | Pick a stronger model or raise effort, then ask for `review-answer` |

When done, send the table to the maintainer, or paste it into an issue on the repository. Any
failure can be turned into a fix of the skills, the rules or this guide.
