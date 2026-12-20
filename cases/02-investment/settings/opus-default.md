I can't write this up as a recommendation to approve, because the numbers you gave don't support it. The project does pay back within five years, but only just (4.8 years), and only if you ignore the cost of money. At your 9% discount rate the kitchen loses about 190k EUR of value over the five years. A board paper that says "approve" next to a negative NPV will get picked apart. Below is the honest version, followed by what would have to be true for approval to hold up.

```
BUSINESS CASE - Maison Lormeau central kitchen          EUR k, nominal, pre-tax, decision date = Y0
Recommendation: do not approve on the current case. Approve only if a useful life beyond
5 years, or higher savings, can be shown (see "Decision flips if").

Baseline (do nothing): current kitchen set-up continues at today's cost; the 310k/yr
saving is assumed to be measured against that do-nothing future, not against today.

Incremental cash flow (EUR k)    Y0      Y1      Y2      Y3      Y4      Y5     Tag
  Investment                   -900                                             [given]
  Savings (60% in Y1)                   186     310     310     310     310     [given]
  Running costs                         -70     -70     -70     -70     -70     [given]
  Transition cost (one-off)            -120                                     [given]
  Tax on incremental EBIT                 -       -       -       -       -     [unknown]
  Change in working capital               -       -       -       -       -     [unknown]
  Net cash flow                -900      -4     240     240     240     240
  Cumulative cash flow         -900    -904    -664    -424    -184      56

Excluded: 45k design study (already spent, sunk; it is the same whether or not you approve)

Discount rate 9% [given]   Timing end-of-year   Horizon 5 yrs   TV none (no life beyond Y5 given)
NPV -190k   IRR 1.7%   Payback 4.8 yrs (undiscounted)
Discounted payback not reached within 5 years
NPV at 7%: -144k   NPV at 11%: -233k   (negative at any plausible rate)

Decision flips if:
  - annual savings reach 364k instead of 310k (+17% vs base), or
  - the investment comes in at 710k instead of 900k (-21%), or
  - the kitchen keeps delivering 240k/yr net beyond Y5: NPV turns positive during year 7
    (about 6.4 years of life). This is the most likely route to "yes", and the case doesn't
    cover it yet.

Ask (if the life/savings evidence is produced): 900k at Y0, released in two gates:
  design and contracting first, then the build once savings are confirmed by supplier quotes.
  Success metric: run-rate saving of at least 310k/yr by the end of Y2.

Open points [unknown]: tax rate and depreciation tax shield; working capital (stock held
centrally); asset useful life and residual value; whether savings are nominal (inflating)
or flat; source of the 310k estimate; dual-running costs during transition beyond the 120k.

Arithmetic check: Y3 discount factor 1/1.09^3 = 0.77218; 240 x 0.77218 = 185.3,
matches the script. NPV < 0 with IRR 1.7% < 9%: consistent. Cumulative cash first
turns positive in Y5: consistent with 4.8-yr payback.
```

**Why "it pays back within five years" isn't enough.** Undiscounted payback treats 240k received in year 5 as worth the same as 240k today. At 9%, the 1,000k of net savings from years 2 to 5 is worth only about 713k today, which is less than the 904k spent in years 0 and 1. The IRR of 1.7% says the same thing: the project returns well below the 9% hurdle.

**What would make this approvable:**
1. **Useful life.** A central kitchen usually lasts more than 5 years. If you can show it runs for 7 years or more with savings holding up, NPV turns positive. Add a residual value or extend the horizon, with the life backed by equipment specs or a comparable site.
2. **Tax.** With a tax rate and a depreciation schedule, the tax shield on 900k of capex could move NPV materially. I need the rate and the depreciation method.
3. **Savings evidence.** The case flips at 364k/yr. If the 310k is conservative (for example, it excludes purchasing scale or food waste reduction), document the extra savings and their source.

Send me the useful life, the tax rate and the basis for the 310k, and I'll rerun the case. If it comes out positive, I'll write it up as an approval recommendation.
