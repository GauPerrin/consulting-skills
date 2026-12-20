#!/usr/bin/env python3
"""One-at-a-time sensitivity (tornado table) and break-even values for a formula model.

Python 3 standard library only. The model is one arithmetic expression over named
drivers: + - * / ** ( ), numbers, and min() max() abs(). Nothing else is evaluated.

Each driver is given as name=base:low:high (low and high are the values tested, not
percentages). Every driver except the one being moved stays at its base value.

Examples:
  python tornado.py --model "price*volume - unit_cost*volume - fixed" \\
      --driver price=10:9:11 --driver volume=1000:800:1200 \\
      --driver unit_cost=6:5:7 --driver fixed=3000:2500:3500
  python tornado.py --model "..." --driver ... --target 500 --json

Break-even: the value of each driver, others at base, at which the output equals
--target (default 0). Searched outward from the base value up to 1000x its size.
"""
import argparse
import ast
import json
import math
import operator
import sys

BINOPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
          ast.Div: operator.truediv, ast.Pow: operator.pow}
UNOPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}
FUNCS = {"min": min, "max": max, "abs": abs}


def compile_model(text):
    tree = ast.parse(text, mode="eval")

    def check(node):
        if isinstance(node, ast.Expression):
            check(node.body)
        elif isinstance(node, ast.BinOp) and type(node.op) in BINOPS:
            check(node.left)
            check(node.right)
        elif isinstance(node, ast.UnaryOp) and type(node.op) in UNOPS:
            check(node.operand)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            pass
        elif isinstance(node, ast.Name):
            pass
        elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
              and node.func.id in FUNCS and not node.keywords):
            n_args = len(node.args)
            if n_args == 0 or (node.func.id == "abs" and n_args != 1):
                raise ValueError(f"{node.func.id}() given {n_args} arguments")
            for arg in node.args:
                check(arg)
        else:
            raise ValueError(f"unsupported element in model: {ast.dump(node)[:60]}")

    check(tree)
    return tree.body


def evaluate(node, env):
    if isinstance(node, ast.BinOp):
        return BINOPS[type(node.op)](evaluate(node.left, env), evaluate(node.right, env))
    if isinstance(node, ast.UnaryOp):
        return UNOPS[type(node.op)](evaluate(node.operand, env))
    if isinstance(node, ast.Constant):
        return float(node.value)
    if isinstance(node, ast.Name):
        if node.id not in env:
            raise KeyError(f"model uses '{node.id}' but no --driver gives it")
        return env[node.id]
    return FUNCS[node.func.id](*(evaluate(a, env) for a in node.args))


def run(model, env):
    try:
        value = evaluate(model, env)
    except (ZeroDivisionError, OverflowError, ValueError):
        return None
    if isinstance(value, complex) or not math.isfinite(value):
        return None
    return value


def break_even(model, base_env, name, target):
    """Bisection on the first bracket found stepping outward from the base value."""
    base = base_env[name]
    f0 = run(model, base_env)
    if f0 is None:
        return None
    if f0 == target:
        return base
    scale = abs(base) if base != 0 else 1.0
    found = []
    for direction in (+1, -1):
        prev_x, prev_f = base, f0 - target
        step = scale * 0.001
        while step <= scale * 1000:
            x = base + direction * step
            env = dict(base_env, **{name: x})
            fx = run(model, env)
            if fx is None:
                break
            fx -= target
            if fx == 0 or (fx < 0) != (prev_f < 0):
                lo, hi, flo = prev_x, x, prev_f
                for _ in range(200):
                    mid = (lo + hi) / 2.0
                    fm = run(model, dict(base_env, **{name: mid}))
                    if fm is None:
                        break
                    fm -= target
                    if fm == 0:
                        lo = hi = mid
                        break
                    if (fm < 0) == (flo < 0):
                        lo, flo = mid, fm
                    else:
                        hi = mid
                root = (lo + hi) / 2.0
                check = run(model, dict(base_env, **{name: root}))
                # a sign change across a pole (division by zero) is not a break-even
                if check is not None and abs(check - target) <= 1e-6 * max(1.0, abs(f0 - target)):
                    found.append(root)
                break
            prev_x, prev_f = x, fx
            step *= 1.05
    if not found:
        return None
    return min(found, key=lambda v: abs(v - base))


def parse_driver(text):
    try:
        name, values = text.split("=", 1)
        base, low, high = (float(v) for v in values.split(":"))
    except ValueError:
        sys.exit(f"bad --driver '{text}': use name=base:low:high")
    if not all(math.isfinite(v) for v in (base, low, high)):
        sys.exit(f"bad --driver '{text}': values must be finite numbers")
    return name.strip(), base, low, high


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True, help="arithmetic expression")
    parser.add_argument("--driver", action="append", required=True,
                        help="name=base:low:high (repeat for each driver)")
    parser.add_argument("--target", type=float, default=0.0,
                        help="output value for break-even (default 0)")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    try:
        model = compile_model(args.model)
    except (SyntaxError, ValueError) as err:
        sys.exit(f"bad --model: {err}")
    drivers = [parse_driver(d) for d in args.driver]
    base_env = {name: base for name, base, _, _ in drivers}
    try:
        evaluate(model, base_env)
    except KeyError as err:
        sys.exit(str(err.args[0]))
    except (ZeroDivisionError, OverflowError, ValueError):
        pass
    base_out = run(model, base_env)
    if base_out is None:
        sys.exit("model is undefined at the base values (division by zero or overflow)")

    rows = []
    for name, base, low, high in drivers:
        out_low = run(model, dict(base_env, **{name: low}))
        out_high = run(model, dict(base_env, **{name: high}))
        flags = []
        if out_low is None or out_high is None:
            flags.append("model undefined at low or high value")
            swing = None
        else:
            swing = abs(out_high - out_low)
            if not (min(out_low, out_high) - 1e-9 <= base_out <= max(out_low, out_high) + 1e-9):
                flags.append("non-monotonic: base output lies outside the low-high bar; "
                             "the bar understates the risk")
        if not (min(low, high) <= base <= max(low, high)):
            flags.append("base value is outside the low-high range")
        be = break_even(model, base_env, name, args.target)
        be_pct = None if be is None or base == 0 else (be - base) / abs(base)
        rows.append({"driver": name, "base": base, "low": low, "high": high,
                     "output_at_low": out_low, "output_at_high": out_high, "swing": swing,
                     "break_even": be, "break_even_change_vs_base": be_pct, "flags": flags})
    rows.sort(key=lambda r: -1 if r["swing"] is None else r["swing"], reverse=True)

    result = {"model": args.model, "base_output": base_out, "target": args.target, "rows": rows}
    if args.json:
        print(json.dumps(result, indent=2))
        return

    print(f"Base output: {base_out:,.4f}   (break-even target {args.target:,.4f})\n")
    print(f"{'driver':<16} {'low':>11} {'high':>11} {'out@low':>13} {'out@high':>13} "
          f"{'swing':>13} {'break-even':>13} {'vs base':>9}")
    for r in rows:
        def num(x, width=13):
            if x is None:
                return f"{'n/a':>{width}}"
            return f"{x:>{width},.4f}" if abs(x) < 10 else f"{x:>{width},.2f}"
        pct = "n/a" if r["break_even_change_vs_base"] is None else \
            f"{r['break_even_change_vs_base']:+.1%}"
        be = f"{'none found':>13}" if r["break_even"] is None else num(r["break_even"])
        print(f"{r['driver']:<16} {num(r['low'], 11)} {num(r['high'], 11)} "
              f"{num(r['output_at_low'])} {num(r['output_at_high'])} {num(r['swing'])} "
              f"{be} {pct:>9}")
        for flag in r["flags"]:
            print(f"   WARNING ({r['driver']}): {flag}")


if __name__ == "__main__":
    main()
