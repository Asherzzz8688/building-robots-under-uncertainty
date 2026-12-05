"""Command line for one milestone-1 request: robot, order size N, deadline and budget (D-014, D-028).

    .venv/bin/python -m network.pass1.run --robot HUM --n 10 --deadline 270 --budget 800000 --curve

Exit codes: 0 a plan was written; 1 the step-by-step recompute found problems (the results are still written);
2 no plan fits (the diagnosis is written) or the data cannot give a model.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

from network.pass1.checks import read_cost_ranges, reality_checks
from network.pass1.data import Settings
from network.pass1.load import DataError, build_instance, read_tables
from network.pass1.model import solve
from network.pass1.recompute import recompute, verify
from network.pass1.report import run_dir, write_run
from network.pass1.variants import curve, lp_bound, no_plan_fits, sizes, what_if


def _pos_int(v):
    i = int(v)
    if i < 1:
        raise argparse.ArgumentTypeError("must be a whole number of 1 or more")
    return i


def _pos(v):
    f = float(v)
    if not f > 0:
        raise argparse.ArgumentTypeError("must be above 0")
    return f


def _floor(v):
    f = float(v)
    if not 0 <= f <= 1:
        raise argparse.ArgumentTypeError("must be at least 0 and at most 1 (0 turns the floor off)")
    return f


def _gap(v):
    f = float(v)
    if not 0 <= f < 1:
        raise argparse.ArgumentTypeError("must be at least 0 and below 1, e.g. 0.0001")
    return f


def _sizes(v):
    try:
        out = [int(x) for x in v.split(",") if x.strip()]
    except ValueError:
        raise argparse.ArgumentTypeError("a comma-separated list of order sizes, e.g. 50,500")
    if not out or min(out) < 1:
        raise argparse.ArgumentTypeError("order sizes must be 1 or more")
    return out


def _codes(v):
    return frozenset(x.strip() for x in v.split(",") if x.strip())


def parse_args(argv) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="python -m network.pass1.run", description=__doc__.split("\n\n")[0])
    p.add_argument("--robot", required=True, choices=["HUM", "COB", "AMR"])
    p.add_argument("--n", required=True, type=_pos_int, help="order size N")
    p.add_argument("--deadline", type=_pos, help="days from when all orders are placed")
    p.add_argument("--budget", type=_pos, help="US$ for the whole order")
    p.add_argument("--curve", action="store_true", help="also solve the cost-vs-deadline curve")
    p.add_argument("--sizes", type=_sizes, help="other order sizes to compare, e.g. 50,500")
    p.add_argument("--lines", type=_pos_int, default=1, help="own-plant assembly lines")
    p.add_argument("--us-floor", type=_floor,
                   help="US-content floor, e.g. 0.75 (default: 0.65 for HUM and AMR, off for COB, D-041; 0 turns it off)")
    p.add_argument("--us-level", choices=["modules", "full"], default="modules")
    p.add_argument("--no-spares", action="store_true", help="never buy above the need to reach a price break")
    p.add_argument("--multi-supplier", action="store_true", help="allow several suppliers per input")
    p.add_argument("--exclude-regions", type=_codes, default=frozenset(), help="e.g. CN,US")
    p.add_argument("--exclude-companies", type=_codes, default=frozenset())
    p.add_argument("--tier4-consigned", action="store_true")
    p.add_argument("--time-limit", type=_pos, default=300.0, help="solver seconds")
    p.add_argument("--mip-gap", type=_gap, default=0.0,
                   help="relative gap at which the solver stops (default 0: the proven best plan, D-039)")
    p.add_argument("--out", default="results/pass1")
    return p.parse_args(argv)


def main(argv=None) -> int:
    a = parse_args(sys.argv[1:] if argv is None else argv)
    settings = Settings(one_supplier=not a.multi_supplier, spares=not a.no_spares, lines=a.lines, us_floor=a.us_floor,
                        us_level=a.us_level, tier4_consigned=a.tier4_consigned, exclude_regions=a.exclude_regions,
                        exclude_companies=a.exclude_companies, time_limit=a.time_limit,
                        mip_gap=a.mip_gap)
    t = read_tables()
    try:
        inst = build_instance(t, a.robot, a.n, a.deadline, a.budget, settings)
    except DataError as e:
        print(f"No plan: {e}", file=sys.stderr)
        return 2
    out = run_dir(Path(a.out), inst, datetime.now())
    sol = solve(inst)
    if sol.cost is None:
        diag = no_plan_fits(inst)
        write_run(out, inst, sol, None, [], diagnosis=diag)
        print(f"No plan fits ({', '.join(diag.fails)}). Diagnosis: {out}")
        return 2
    lp = lp_bound(inst)
    rec = recompute(inst, sol)
    problems = verify(inst, sol, rec)
    wi = what_if(inst, sol)
    pts = curve(inst) if a.curve else None
    size_rows = sizes(t, inst, a.sizes, base=sol) if a.sizes else None
    flags = reality_checks(inst, sol, rec, read_cost_ranges())
    write_run(out, inst, sol, rec, flags, lp=lp, whatif=wi, curve_pts=pts, size_rows=size_rows, problems=problems)
    print(f"${rec.total:,.0f} (${rec.total / a.n:,.0f} per robot), ready day {rec.ready[inst.robot_choice]:.1f}, "
          f"{len(flags)} flags to review. Results: {out}")
    if problems:
        print("Recompute problems: " + "; ".join(problems), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
