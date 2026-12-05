"""Command line for one pass-2 request (plan Task 13).

    .venv/bin/python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --baselines

ψ is given per robot-day and multiplied by N. Every late day costs ψ (linear, D-058); --growth g > 1 makes each
later day cost g times the day before (D-054, kept for comparison). A world's late cost stops at a ceiling: by
default lateness.csv's late_cap_share of the order's value (N times sale_price_per_robot); --late-cap-share or
--late-cap (US$) to change it, --no-late-cap for none. Exit codes: 0 a plan was written; 1 a world's recompute found problems (the results are still
written); 2 no plan fits, the data cannot give a model, or no deadline was given.
"""
from __future__ import annotations

import argparse
import shlex
import sys
from datetime import datetime
from pathlib import Path

from network.pass1.data import Settings
from network.pass1.load import DataError, build_instance, read_tables
from network.pass1.report import _num
from network.pass2.baselines import pass1_plan, robust_sweep, solve_ev, wait_and_see
from network.pass2.checks2 import budget_on_paper, cheapest_by_state, explain_no_plan, reality_checks2
from network.pass2.data import Settings2
from network.pass2.evaluate import price_plan
from network.pass2.recompute2 import verify_world
from network.pass2.report import write_results
from network.pass2.saa import pilot, run_saa, solve
from network.pass2.sampler import draw_sample, draw_worlds
from network.pass2.scenario import build_scenario
from network.pass2.sweep import sweep
from network.pass2.tables import read_world_tables

NO_DEADLINE = ("pass 2 needs a deadline: without one, lateness costs nothing and pass 2 reduces to pass 1 on "
               "average values (A-010)")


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


def _nonneg(v):
    f = float(v)
    if not f >= 0:
        raise argparse.ArgumentTypeError("must be 0 or more")
    return f


def _share(v):
    f = float(v)
    if not 0 <= f < 1:
        raise argparse.ArgumentTypeError("must be at least 0 and below 1")
    return f


def _growth(v):
    f = float(v)
    if not f >= 1:
        raise argparse.ArgumentTypeError("must be 1 or more (1 is linear)")
    return f


def parse_args(argv) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="python -m network.pass2.run", description=__doc__.split("\n\n")[0])
    p.add_argument("--robot", required=True, choices=["HUM", "COB", "AMR"])
    p.add_argument("--n", required=True, type=_pos_int, help="order size N")
    p.add_argument("--deadline", type=_pos, help="days from when all orders are placed")
    p.add_argument("--budget", type=_pos, help="US$ for the whole order, in every tariff state")
    p.add_argument("--psi", type=_nonneg, help="US$ per robot for the first day late (default: the robot's mid anchor)")
    p.add_argument("--sweep", action="store_true", help="also solve the ψ sweep (F§8)")
    p.add_argument("--method", choices=["benders", "ef"], default="benders")
    p.add_argument("--S", type=_pos_int, default=100, help="worlds in sample")
    p.add_argument("--M", type=_pos_int, default=10, help="SAA replications")
    p.add_argument("--S-out", dest="S_out", type=_pos_int, default=5000, help="fresh worlds for the out-of-sample cost")
    p.add_argument("--seed", type=int, default=20261203)
    p.add_argument("--deadline-mode", choices=["penalty", "hard", "chance"], default="penalty")
    p.add_argument("--eps", type=_share, help="chance mode: the share of worlds allowed late")
    p.add_argument("--duty-mode", choices=["entry_date", "every_import"], default="entry_date")
    p.add_argument("--risk", choices=["mean", "cvar"], default="mean")
    p.add_argument("--cvar-lambda", type=_nonneg)
    p.add_argument("--cvar-alpha", type=_share)
    p.add_argument("--expedite", choices=["segments", "straight", "off"], default="segments")
    p.add_argument("--growth", type=_growth, default=1.0,
                   help="each late day costs this times the day before (1, the default, is linear: D-058)")
    p.add_argument("--late-cap", dest="late_cap", type=_pos, help="US$: the most a world's lateness can cost the order")
    p.add_argument("--late-cap-share", dest="late_cap_share", type=_pos,
                   help="the late ceiling as a share of the order's value (default: lateness.csv's late_cap_share)")
    p.add_argument("--no-late-cap", dest="no_late_cap", action="store_true", help="no ceiling on the late cost")
    p.add_argument("--no-surge", action="store_true", help="expediting prices do not rise in disrupted worlds")
    p.add_argument("--no-avg-blocks", action="store_true")
    p.add_argument("--no-path-cuts", action="store_true")
    p.add_argument("--pilot", action="store_true", help="time both methods at S = 25, 50, 100, 200")
    p.add_argument("--saa", action="store_true", help="M replications and the optimality gap")
    p.add_argument("--baselines", action="store_true", help="EV/EEV, WS/EVPI, pass 1's plan, robust Γ")
    p.add_argument("--time-limit", type=_pos, default=300.0, help="solver seconds")
    p.add_argument("--mip-gap", type=_share, default=0.0)
    p.add_argument("--out", default="results/pass2")
    return p.parse_args(argv)


def _mid_anchor(wt, robot: str) -> float | None:
    for r in wt.lateness:
        if r.get("robot") == robot and r.get("anchor") == "psi_mid_per_robot":
            return float(r["value"])
    return None


def _anchor(wt, name: str, robot: str) -> float | None:
    """A lateness.csv anchor for the robot, else for all robots."""
    rows = {r.get("robot"): float(r["value"]) for r in wt.lateness if r.get("anchor") == name}
    return rows.get(robot, rows.get("all"))


def ceiling_of(a: argparse.Namespace, wt) -> tuple[float | None, str | None]:
    """D-058: the late ceiling in US$ and how it was set; None in hard and chance modes or with --no-late-cap."""
    if a.deadline_mode != "penalty" or a.no_late_cap:
        return None, None
    if a.late_cap is not None:
        return a.late_cap, "given with --late-cap"
    share = a.late_cap_share if a.late_cap_share is not None else _anchor(wt, "late_cap_share", "all")
    price = _anchor(wt, "sale_price_per_robot", a.robot)
    if share is None or price is None:
        raise DataError(f"lateness.csv needs late_cap_share and sale_price_per_robot for {a.robot} to set the late "
                        "ceiling (D-058); give --late-cap or --no-late-cap")
    return share * a.n * price, f"{100 * share:g}% of the order's value, {a.n} robots at ${price:,.0f}"


def settings_from_args(a: argparse.Namespace, wt, psi_robot: float) -> Settings2:
    cap, _ = ceiling_of(a, wt)
    return Settings2(psi=psi_robot * a.n, deadline_mode=a.deadline_mode, eps=a.eps, duty_mode=a.duty_mode,
                     risk=a.risk, cvar_lambda=a.cvar_lambda, cvar_alpha=a.cvar_alpha, growth=a.growth,
                     late_cap=cap, surge=not a.no_surge, expedite=a.expedite, method=a.method,
                     avg_blocks=not a.no_avg_blocks, path_cuts=not a.no_path_cuts, S=a.S, M=a.M, S_out=a.S_out,
                     seed=a.seed, time_limit=a.time_limit, mip_gap=a.mip_gap)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    a = parse_args(argv)
    if a.deadline is None:
        print(NO_DEADLINE)
        return 2
    try:
        t, wt = read_tables(), read_world_tables()
        inst = build_instance(t, a.robot, a.n, a.deadline, a.budget,
                              Settings(time_limit=a.time_limit, mip_gap=a.mip_gap))
    except DataError as e:
        print(f"No plan: {e}")
        return 2
    psi_robot = a.psi if a.psi is not None else _mid_anchor(wt, a.robot)
    if psi_robot is None:
        print(f"No plan: no --psi given and lateness.csv has no psi_mid_per_robot for {a.robot}")
        return 2
    try:
        st = settings_from_args(a, wt, psi_robot)
        scn = build_scenario(inst, t, wt, st)
        smp = draw_sample(scn, wt, a.S, a.seed)
    except (DataError, ValueError) as e:
        print(f"No plan: {e}")
        return 2
    if inst.budget is not None:
        cheap = cheapest_by_state(scn, smp)
        over = {xi: c for xi, c in cheap.items() if c > inst.budget}
        if over:
            print(f"No plan fits the budget of ${inst.budget:,.0f} in every tariff state (C13′). The cheapest plan "
                  "in each of these states alone costs more:")
            for xi, c in over.items():
                print(f"  {xi} (chance {scn.states[xi]:.2f}): ${c:,.0f}")
            return 2
    plan = solve(scn, smp)
    if plan.base is None:
        print("\n".join(explain_no_plan(scn, smp, plan)))
        return 2
    problems = [f"world {w.id}: {msg}" for w, ws in zip(smp.worlds, plan.worlds)
                for msg in verify_world(scn, smp, plan, w, ws)]
    worlds_out, p_out = draw_worlds(scn, wt, a.S_out, a.seed + 1000)
    priced = price_plan(scn, plan, worlds_out, p_out)
    run = dict(request=dict(command="python -m network.pass2.run " + shlex.join(argv), psi_per_robot=psi_robot,
                            ceiling_basis=ceiling_of(a, wt)[1]),
               scn=scn, smp=smp, plan=plan, priced=priced, problems=problems)
    ev = eev_in = ws = None
    if a.baselines:
        ev = solve_ev(scn, smp)
        run["ev"] = ev
        if ev.base is not None:
            # in sample, both plans under one rule: priced as out of sample, so a broken promise pays the real duty
            # and not psi_p, which is a deterrent, not a cost (Task 15: COB's EEV read $389M against $190,700)
            eev_in = price_plan(scn, ev, smp.worlds, smp.p).mean
            run.update(eev_in=eev_in, rp_in=price_plan(scn, plan, smp.worlds, smp.p).mean,
                       eev_out=price_plan(scn, ev, worlds_out, p_out))
        ws, ws_values = wait_and_see(scn, smp)
        run.update(ws=ws, ws_values=ws_values)
        p1 = pass1_plan(scn)
        run.update(pass1=p1, pass1_priced=price_plan(scn, p1, worlds_out, p_out) if p1.base is not None else None)
        run["robust"] = [(g, pl, price_plan(scn, pl, worlds_out, p_out) if pl.base is not None else None)
                         for g, pl in robust_sweep(scn)]
    if a.saa:
        run["saa"] = run_saa(scn, wt)
    if a.pilot:
        run["pilot"] = pilot(scn, wt)
    if a.sweep:
        run["sweep"] = sweep(scn, wt, smp)
    run["flags"] = reality_checks2(plan.objective, ev.objective if ev is not None else None, eev_in, ws, plan, priced,
                                   eev_out=run.get("eev_out"), saa=run.get("saa")) + budget_on_paper(scn, smp, plan)
    now = datetime.now()
    out = Path(a.out) / (f"{inst.robot}-N{inst.n}-D{_num(inst.deadline)}-B{_num(inst.budget)}-psi{_num(psi_robot)}-"
                         f"{now:%Y%m%d-%H%M%S}")
    write_results(out, run)
    print(f"{_money(priced.mean)} expected out of sample (± {_money(priced.half95)}), {_money(plan.objective)} in "
          f"sample; late in {100 * priced.p_late:.1f}% of worlds; {len(run['flags'])} flags. Results: {out}")
    if problems:
        print("Recompute problems: " + "; ".join(problems[:10]), file=sys.stderr)
        return 1
    return 0


def _money(v: float) -> str:
    return f"${v:,.0f}"


if __name__ == "__main__":
    raise SystemExit(main())
