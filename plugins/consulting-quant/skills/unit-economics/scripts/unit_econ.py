#!/usr/bin/env python3
"""Customer lifetime value on gross margin, LTV/CAC and CAC payback, with churn,
discounting and optional revenue expansion. Python 3 standard library only.

Conventions (state them in the output):
  - a cohort of 1 customer is acquired at time 0 for CAC;
  - each period, surviving customers pay ARPU and yield ARPU x gross margin,
    received at the END of the period; the first period is collected in full;
  - churn c is the share of customers lost each period (constant);
  - expansion g grows the revenue of surviving customers each period;
  - the discount rate is ANNUAL and converted to the period: (1+D)^(1/p) - 1.
Closed form with no horizon: LTV = GM x ARPU / ((1+d) - (1-c)(1+g)); with g=0 this is
GM x ARPU / (c+d). It is infinite when (1-c)(1+g) >= 1+d: then give --horizon.

Examples:
  python unit_econ.py --arpu 100 --gross-margin 0.70 --churn 0.02 --cac 1500
  python unit_econ.py --arpu 100 --gross-margin 0.70 --annual-churn 0.20 --cac 1500 \\
      --discount-rate 0.10 --horizon 60
  python unit_econ.py --arpu 1200 --gross-margin 0.6 --churn 0.1 --cac 2000 --period year
"""
import argparse
import json
import math
import sys

PERIODS = {"month": 12, "quarter": 4, "year": 1}


def ltv(gp, c, g, d, horizon):
    """Present value of gross profit from one acquired customer."""
    q = (1 - c) * (1 + g) / (1 + d)
    first = gp / (1 + d)
    if horizon is None:
        if q >= 1:
            return None
        return first / (1 - q)
    if abs(1 - q) < 1e-15:
        return first * horizon
    return first * (1 - q ** horizon) / (1 - q)


def payback(gp, c, g, d, cac, limit):
    """Periods until cumulative (survival-weighted, discounted) gross profit covers CAC,
    interpolated inside the period. None if never within the limit."""
    cum = 0.0
    for t in range(1, limit + 1):
        survivors = (1 - c) ** (t - 1)
        add = survivors * gp * (1 + g) ** (t - 1) / (1 + d) ** t
        if cum + add >= cac:
            return (t - 1) + (cac - cum) / add if add > 0 else None
        cum += add
    return None


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--arpu", type=float, required=True,
                        help="revenue per customer per period")
    parser.add_argument("--gross-margin", type=float, required=True,
                        help="gross (contribution) margin as a decimal, after cost to serve")
    churn = parser.add_mutually_exclusive_group(required=True)
    churn.add_argument("--churn", type=float, help="churn per period, decimal")
    churn.add_argument("--annual-churn", type=float,
                       help="annual churn, decimal; converted to the period")
    parser.add_argument("--cac", type=float, required=True,
                        help="fully loaded acquisition cost per NEW customer")
    parser.add_argument("--discount-rate", type=float, default=0.0,
                        help="ANNUAL discount rate, decimal (default 0)")
    parser.add_argument("--expansion", type=float, default=0.0,
                        help="revenue growth per period of surviving customers (default 0)")
    parser.add_argument("--period", choices=PERIODS, default="month")
    parser.add_argument("--horizon", type=int, default=None,
                        help="cap the customer life at this many periods")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    numbers = [args.arpu, args.gross_margin, args.cac, args.discount_rate, args.expansion,
               args.churn if args.churn is not None else args.annual_churn]
    if not all(math.isfinite(x) for x in numbers):
        sys.exit("all numeric inputs must be finite")
    if not 0 <= args.gross_margin <= 1:
        sys.exit("--gross-margin must be between 0 and 1 (a decimal, not a percentage)")
    if args.cac <= 0:
        sys.exit("--cac must be positive")
    if args.discount_rate <= -1 or args.expansion <= -1:
        sys.exit("--discount-rate and --expansion must be above -1 (-100%)")
    if args.horizon is not None and args.horizon < 1:
        sys.exit("--horizon must be 1 period or more")
    p = PERIODS[args.period]
    raw_churn = args.churn if args.churn is not None else args.annual_churn
    if not 0 <= raw_churn < 1:
        sys.exit("churn must be in [0, 1)")
    c = raw_churn if args.churn is not None else 1 - (1 - raw_churn) ** (1 / p)
    d = (1 + args.discount_rate) ** (1 / p) - 1
    g = args.expansion
    gp = args.arpu * args.gross_margin
    if gp <= 0:
        sys.exit("gross profit per customer per period must be positive")

    warnings = []
    disc_ltv = ltv(gp, c, g, d, args.horizon)
    undisc_ltv = ltv(gp, c, g, 0.0, args.horizon)
    if disc_ltv is None:
        warnings.append("discounted LTV is infinite (retention x expansion outgrows the "
                        "discount rate): rerun with --horizon")
    if undisc_ltv is None:
        warnings.append("undiscounted LTV is infinite: zero churn or expansion at least "
                        "offsetting churn; quote a horizon-capped figure")
    if c == 0:
        warnings.append("zero churn assumed: lifetime is unbounded, an LTV without a "
                        "horizon rests entirely on the discount rate")
    if args.horizon is None and c > 0 and 1 / c > 10 * p:
        warnings.append(f"expected lifetime {1 / c / p:.1f} years exceeds 10 years: "
                        "consider a horizon cap")
    limit = args.horizon if args.horizon else 100 * p
    simple_pb = args.cac / gp
    adj_pb = payback(gp, c, g, d, args.cac, limit)
    if adj_pb is None:
        warnings.append("CAC is never recovered from the cohort within "
                        f"{limit} periods once churn{' and discounting are' if d else ' is'} "
                        "counted")
    ratio = None if disc_ltv is None else disc_ltv / args.cac
    if ratio is not None and ratio < 1:
        warnings.append("LTV/CAC below 1: each new customer destroys value")

    result = {
        "period": args.period,
        "churn_per_period": c,
        "discount_rate_per_period": d,
        "expansion_per_period": g,
        "gross_profit_per_customer_per_period": gp,
        "expected_lifetime_periods": None if c == 0 else 1 / c,
        "ltv_gross_margin_discounted": disc_ltv,
        "ltv_gross_margin_undiscounted": undisc_ltv,
        "ltv_revenue_basis_DO_NOT_USE": None if c == 0 else args.arpu / c,
        "cac": args.cac,
        "ltv_to_cac_discounted": ratio,
        "cac_payback_simple_periods": simple_pb,
        "cac_payback_churn_adjusted_periods": adj_pb,
        "horizon_periods": args.horizon,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(result, indent=2))
        return

    def show(x, fmt="{:,.2f}"):
        return "infinite / not defined" if x is None else fmt.format(x)

    unit = args.period + "s"
    print(f"Period: {args.period}   churn {c:.4%}/period   discount {d:.4%}/period   "
          f"expansion {g:.2%}/period   horizon {args.horizon or 'none'}")
    print(f"Gross profit per customer per period   {gp:,.2f}")
    print(f"Expected lifetime                      {show(result['expected_lifetime_periods'], '{:,.1f} ' + unit)}")
    print(f"LTV, gross margin, discounted          {show(disc_ltv)}")
    print(f"LTV, gross margin, undiscounted        {show(undisc_ltv)}")
    print(f"(revenue-based LTV, never quote it)    {show(result['ltv_revenue_basis_DO_NOT_USE'])}")
    print(f"CAC                                    {args.cac:,.2f}")
    print(f"LTV / CAC (discounted)                 {show(ratio, '{:.2f}x')}")
    print(f"CAC payback, simple (CAC / GP)         {simple_pb:,.1f} {unit}")
    print(f"CAC payback, churn-adjusted cohort     {show(adj_pb, '{:,.1f} ' + unit)}"
          .replace("infinite / not defined", "never"))
    for w in warnings:
        print(f"WARNING: {w}")


if __name__ == "__main__":
    main()
