#!/usr/bin/env python3
"""NPV, every IRR, simple and discounted payback, and PV ratio for a cash-flow series.

Python 3 standard library only. The first flow is period 0 (today, never discounted).

Timing conventions:
  end  flow of period t is discounted by (1+r)^-t           (default; what Excel NPV/IRR
       assume, except that Excel NPV() also discounts the first value: a classic error)
  mid  flow of period t>=1 is discounted by (1+r)^-(t-0.5)  (operating flows earned evenly)

Examples:
  python cashflow_metrics.py --flows=-100,50,60 --rate 0.10
  python cashflow_metrics.py --flows=-1200,40,40,40 --rate 0.08 --periods-per-year 12
  python cashflow_metrics.py --file flows.csv --rate 0.09 --timing mid --json
Write --flows=... with the equals sign when the first flow is negative.
"""
import argparse
import json
import math
import sys


def per_period_rate(annual, ppy):
    return (1.0 + annual) ** (1.0 / ppy) - 1.0


def exponent(t, timing):
    if t == 0:
        return 0.0
    return t - 0.5 if timing == "mid" else float(t)


def npv(flows, rate, timing):
    return sum(f * (1.0 + rate) ** (-exponent(t, timing)) for t, f in enumerate(flows))


def safe_npv(flows, rate, timing):
    try:
        value = npv(flows, rate, timing)
    except OverflowError:
        return None
    return value if math.isfinite(value) else None


def all_irrs(flows, timing):
    """Scan rates from -99% to +10,000% per period and bisect every sign change."""
    grid = [-0.99 + 0.0005 * k for k in range(3981)]          # -99% .. +100%
    grid += [1.0 + 0.05 * k for k in range(1, 1981)]           # +100% .. +10,000%
    roots, prev_r, prev_v = [], None, None
    for r in grid:
        v = safe_npv(flows, r, timing)
        if v is None:
            prev_r, prev_v = None, None
            continue
        if v == 0.0:
            roots.append(r)
        elif prev_v is not None and prev_v != 0.0 and (prev_v < 0) != (v < 0):
            lo, hi, flo = prev_r, r, prev_v
            for _ in range(200):
                mid = (lo + hi) / 2.0
                fm = npv(flows, mid, timing)
                if (fm < 0) == (flo < 0):
                    lo, flo = mid, fm
                else:
                    hi = mid
                if hi - lo < 1e-13:
                    break
            roots.append((lo + hi) / 2.0)
        prev_r, prev_v = r, v
    return roots


def payback(values):
    """First period, counted from period 0, at which cumulative value turns non-negative
    after having been negative, interpolated linearly inside the period (assumes the
    period's flow arrives evenly). The outlay may start after period 0. Also reports
    whether the cumulative goes negative again afterwards."""
    cum, was_negative, reached = 0.0, False, None
    for t, v in enumerate(values):
        before = cum
        cum += v
        if cum < 0:
            if reached is not None:
                return reached, t
            was_negative = True
        elif was_negative and reached is None:
            reached = (t - 1) + (-before / v)
    if not was_negative:
        return "n/a", None          # cumulative never negative: payback is undefined
    return reached, None


def sign_changes(flows):
    signs = [f > 0 for f in flows if f != 0]
    return sum(1 for a, b in zip(signs, signs[1:]) if a != b)


def read_flows(args):
    if args.flows is not None:
        raw = args.flows
    else:
        with open(args.file, encoding="utf-8") as handle:
            raw = handle.read()
    parts = [p.strip() for p in raw.replace(";", ",").replace("\n", ",").split(",")]
    try:
        flows = [float(p) for p in parts if p]
    except ValueError as err:
        sys.exit(f"non-numeric flow: {err}")
    if not all(math.isfinite(f) for f in flows):
        sys.exit("flows must be finite numbers")
    return flows


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--flows", help="comma-separated flows, period 0 first")
    src.add_argument("--file", help="text or CSV file of flows, period 0 first")
    parser.add_argument("--rate", type=float, required=True,
                        help="ANNUAL discount rate as a decimal (0.10 = 10%%)")
    parser.add_argument("--periods-per-year", type=int, default=1,
                        help="1 = annual flows (default), 4 = quarterly, 12 = monthly")
    parser.add_argument("--timing", choices=["end", "mid"], default="end")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    flows = read_flows(args)
    if len(flows) < 2:
        sys.exit("need at least two flows (period 0 and one more)")
    if not (math.isfinite(args.rate) and args.rate > -1):
        sys.exit("--rate must be a finite decimal above -1 (-100%)")
    if args.periods_per_year < 1:
        sys.exit("--periods-per-year must be 1 or more")
    ppy = args.periods_per_year
    r = per_period_rate(args.rate, ppy)
    dfs = [(1.0 + r) ** (-exponent(t, args.timing)) for t in range(len(flows))]
    disc = [f * d for f, d in zip(flows, dfs)]
    value = sum(disc)
    irrs = all_irrs(flows, args.timing)
    pb, pb_lost = payback(flows)
    dpb, dpb_lost = payback(disc)
    pv_in = sum(v for v in disc if v > 0)
    pv_out = -sum(v for v in disc if v < 0)

    warnings = []
    if flows[0] >= 0:
        warnings.append("period-0 flow is not an outflow: check the sign convention")
    if len(irrs) == 0:
        warnings.append("no IRR between -99% and +10,000% per period: report NPV only")
    if len(irrs) > 1:
        warnings.append(f"{len(irrs)} IRRs (cash flows change sign {sign_changes(flows)} "
                        "times): IRR is not meaningful, decide on NPV")
    if pb is None:
        warnings.append("simple payback never reached within the horizon")
    if pb_lost:
        warnings.append(f"cumulative cash turns negative again in period {pb_lost}")
    if dpb is None:
        warnings.append("discounted payback never reached within the horizon")
    if dpb_lost:
        warnings.append(f"cumulative discounted cash turns negative again in period {dpb_lost}")

    def annual(x):
        return (1.0 + x) ** ppy - 1.0

    result = {
        "periods_per_year": ppy,
        "timing": args.timing,
        "rate_annual": args.rate,
        "rate_per_period": r,
        "npv": value,
        "irr_per_period": irrs,
        "irr_annualised": [annual(x) for x in irrs],
        "payback_periods": pb,
        "discounted_payback_periods": dpb,
        "pv_inflows_over_pv_outflows": (pv_in / pv_out) if pv_out else None,
        "undiscounted_total": sum(flows),
        "warnings": warnings,
        "table": [{"t": t, "flow": f, "discount_factor": d, "pv": v,
                   "cum_flow": sum(flows[:t + 1]), "cum_pv": sum(disc[:t + 1])}
                  for t, (f, d, v) in enumerate(zip(flows, dfs, disc))],
    }
    if args.json:
        print(json.dumps(result, indent=2))
        return

    print(f"{'t':>4} {'flow':>14} {'DF':>9} {'PV':>14} {'cum flow':>14} {'cum PV':>14}")
    for row in result["table"]:
        print(f"{row['t']:>4} {row['flow']:>14,.2f} {row['discount_factor']:>9.5f} "
              f"{row['pv']:>14,.2f} {row['cum_flow']:>14,.2f} {row['cum_pv']:>14,.2f}")
    unit = "years" if ppy == 1 else "periods"

    def show(x):
        if x is None:
            return "not reached"
        return x if isinstance(x, str) else f"{x:.2f} {unit}"

    print(f"\nRate {args.rate:.4%} per year = {r:.6%} per period; timing {args.timing}")
    print(f"NPV                     {value:,.2f}")
    if irrs:
        print("IRR                     " + ", ".join(
            f"{x:.4%}/period ({annual(x):.4%}/yr)" if ppy > 1 else f"{x:.4%}" for x in irrs))
    else:
        print("IRR                     none")
    print(f"Payback                 {show(pb)}")
    print(f"Discounted payback      {show(dpb)}")
    ratio = result["pv_inflows_over_pv_outflows"]
    print(f"PV inflows / outflows   {'n/a' if ratio is None else f'{ratio:.3f}'}")
    print(f"Undiscounted total      {sum(flows):,.2f}")
    for w in warnings:
        print(f"WARNING: {w}")


if __name__ == "__main__":
    main()
