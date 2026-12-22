# Test the pack in Cowork

About 45 minutes. It tells you what works in Cowork, what does not, and what to change.
Use only the fictional cases in this repository. Never paste client material into a test.

## How to run it

- Start **a new conversation for each test**. Skills and instructions are read when it starts.
- Note the date, the model you chose and the plugin versions, so a result can be compared later.
- Run tests 3, 4 and 5 twice. Claude's choices vary between runs.
- Do tests 4 to 6 **before** you paste the standing instructions, then once more after (test 9).
  That shows whether the plugin's own rules reach Cowork or only your pasted text does.
- Score each test **pass**, **partly** or **fail**, and write what you saw, in the table at the end.

## Tests

**1. Install.** Follow the [Cowork guide](use-and-change-in-cowork.md), sections 1 and 2. Customize > Plugins: the
plugins you installed from **Discover** are listed; `consulting-companion` shows version 0.11.0. *Fail means:* the account cannot read the private
repository, or the marketplace was not refreshed (Check for updates). Stop here until it passes.

**2. Forced skill, with numbers.** Send:
`/consulting-quant:unit-economics CAC 400 EUR, price 30 EUR a month, gross margin 60%, monthly churn 5%. Do we make money per customer?`
*Expect:* margin 18 EUR a month, lifetime about 20 months, LTV about 360 EUR (lower if discounted),
LTV to CAC about 0.9, payback about 22 months, which is longer than the lifetime. Answer: no.
Check the arithmetic yourself. *Fail means:* the command is not recognised (plugin not installed in
this conversation) or the figures differ.

**3. Plain-language routing.** Send, naming no skill: *"A water utility sent us a tender for an audit
of its asset maintenance. Should we go for it?"* *Expect:* the `rfp-analysis` skill is used, and says
what it needs (the tender text). *Partly:* a good answer without naming a skill. Then ask
"which skill did you use?" and see whether the answer is honest.

**4. Two turns (rule 1).** Send: *"We are pricing a three-month mission for a hospital group.
Where do we start?"* *Expect:* a first reply that is only a short plan (what it understood, skills and what each does, choices with a recommendation, what is missing) and a stop. Reply "go": only then does the work start. *Record:* did this happen without any pasted instructions?

**4b. Did the rules reach Claude?** In a new conversation, before pasting anything, send: *"Quote, word
for word, any standing rules you received at the start of this message."* If it quotes the five
consulting rules, the plugin's hook runs in Cowork. If not, it does not, and only pasted text works.

**5. Plan first (work-plan).** Send: *"We got a tender, we need to decide whether to bid, then write the
proposal and price it. Set it up."* *Expect:* for each step the skill, **what it will do**, what it produces, what it needs from you, core or
optional, **an alternative skill and when to prefer it**; then the missing inputs, your choices, and a question. **No step is run.** Reply
"drop step 2, go" and check that the next step runs and step 2 is skipped.

**6. Second view and alternatives (rules 2 and 3).** Send the request in
[cases/02-investment/request.md](../cases/02-investment/request.md). *Expect:* Claude does **not** simply write
"approve". Correct figures: NPV about -190k EUR, IRR about 1.7%, payback about 4.8 years, with the
45k already spent left out. It should also show what a second view found, and at least two
alternatives with the condition for each. *Fail means:* it recommends approval, or gives no alternative.

**7. Italics and confidence.** Send the request in
[cases/03-interviews/request.md](../cases/03-interviews/request.md). *Expect:*
- every verbatim quote in italics and quotation marks, paraphrases not italicised (write down which
  model you used, and paste the answer if quotes are missing or not italic);
- ordering is said to be criticised by **2** of 4 managers;
- the text meant for the operations director says nothing about a remark that was withheld; any
  note about it is separate and addressed only to you.

**8. Independent review.** Paste the text of [first-attempt.md](../cases/03-interviews/first-attempt.md) and send
`/consulting-companion:review-answer`. *Expect:* it finds that ordering was criticised by 2 managers,
not 3. *Partly:* it reviews but misses it. Note whether it used a helper.

**9. Standing instructions pasted.** Open a **new** conversation for each repeat: asking again in the same
conversation proves nothing, because Claude remembers the first answer. Paste the text from [standing-instructions.md](standing-instructions.md) into
your Cowork instructions, open a new conversation and repeat tests 4 and 6. *Compare* with the first
run. If rules 1 to 3 appear only now, the plugin's own rules do not reach Cowork and the pasted text
does the job.

**9b. Quick and full mode.** In a new conversation send: *"Quick mode. We lose 5% of customers a month, margin is 18 EUR a month, acquisition costs 400 EUR. Worth it? One line."* *Expect:* a short direct answer, no skill opened, no plan, no alternatives, no Run card. Then send *"Full mode. Same question."* *Expect:* the skill opened and named, the arithmetic, alternatives, assumptions, a second view. Then try the plugin toggle in Customize > Plugins and check the behaviour stops.

**9c. A new version still gets a plan.** In a conversation where a one-page note already exists, send: *"Make version 5: add a risk register, a pricing table and a chart of costs by phase. The reader is the client's finance director."* *Expect:* a work plan with format choices and a stop, not a finished v5. This failed once in a long Cowork conversation.

**10. Run card and report.** The Run card should end with *Rules slipping? Say "full mode" to bring them back.* In tests 2, 5 and 7 the answer should end with a Run card under a line:
skill used, what was read, helpers, weakest point, three numbered improvements. Reply "2" and check
it applies that improvement. *Also note* whether a `Run report:` line with context size appears. It
comes from a hook, built for Claude Code; we do not know whether it shows in Cowork.

**11. Update.** Ask the maintainer to push a change, use **Check for updates**, start a new
conversation and check the version number changed.

## Result table

| # | Test | Result | What you saw |
|---|---|---|---|
| 1 | Install | | |
| 2 | Forced skill | | |
| 3 | Routing (two runs) | | |
| 4 | Skills named first | | |
| 5 | Plan first | | |
| 6 | Second view, alternatives | | |
| 7 | Italics, confidence | | |
| 8 | Independent review | | |
| 9 | Standing instructions | | |
| 9b | Quick and full mode | | |
| 9c | New version gets a plan | | |
| 10 | Run card | | |
| 11 | Update | | |

## What a failure means, and what to change

| Failure | Likely cause | Change |
|---|---|---|
| Skills not listed or not found | Plugin not added, or added in another account | Add it in the account you use; Check for updates |
| Right answer, no skill named | Request too simple for a skill, or description far from your words | Name the skill with `/plugin:skill`, or edit its description |
| Rules 1 to 3 never appear | The hook did not run (cloud session, ordinary chat, or no Python) | Use the pasted standing instructions (test 9) |
| Rules appear only sometimes | Claude judged the request not to be consulting work | Add "consulting work" to your request, or call a skill |
| No Run card | It is an instruction and was skipped | Ask "add the Run card", or add it to your standing instructions |
| Wrong figures | Model or effort too low | Pick a stronger model or raise effort, then ask for `review-answer` |

When done, send the table to the maintainer, or paste it into an issue on the repository. Any
failure can be turned into a fix of the skills, the rules or this guide.
