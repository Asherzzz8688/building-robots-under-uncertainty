"""F§9 item 1 on the real data: pass 2 with one world at typical days, today's duty, no expediting, a hard deadline
and ψ = 0 must reproduce every cost-minimizing solve milestone 1 recorded (plan Task 14, call 14).

    .venv/bin/python -m network.pass2.repro

Writes results/pass2/repro/repro.json (one row per case) and exits 1 on any mismatch.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from network.pass1.data import Settings
from network.pass1.load import DataError, build_instance, read_tables
from network.pass2.data import Settings2
from network.pass2.extensive import solve_ef
from network.pass2.sampler import typical_sample
from network.pass2.scenario import build_scenario
from network.pass2.tables import read_world_tables

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "results" / "pass1" / "milestone1-cases" / "cases.json"
OUT = ROOT / "results" / "pass2" / "repro" / "repro.json"
BUDGET = {"HUM": 800_000, "COB": 250_000, "AMR": 250_000}       # network/pass1/cases.py
SETTINGS = {
    "no_us_floor": Settings(us_floor=0.0),
    "us_floor_modules_65": Settings(us_floor=0.65),
    "us_floor_full_65": Settings(us_floor=0.65, us_level="full"),
    "exclude_CN": Settings(exclude_regions=frozenset({"CN"})),
    "no_spares": Settings(spares=False),
    "multi_supplier": Settings(one_supplier=False),
    "N500_lines1": Settings(lines=1),
    "N500_lines4": Settings(lines=4),
}
TOL = 1e-6
P2 = Settings2(psi=0.0, deadline_mode="hard", expedite="off", method="ef")


def cases(rec: dict) -> list[dict]:
    """Every recorded cost-minimizing solve: all runs but `fastest`, all sizes, all curve points; the no-plan runs
    (impossible, budget_low, together, and any other run recorded without a cost) must stay without a plan."""
    out = []
    for robot, runs in rec["runs"].items():
        for name, r in runs.items():
            if name == "fastest" or str(r.get("status", "")).startswith("no model"):
                continue
            if "cost" in r:
                out.append(dict(robot=robot, case=name, n=r["n"], deadline=r["deadline"], budget=r["budget"],
                                cost=r["cost"], ready=r["ready"]))
            elif name == "impossible":
                out.append(dict(robot=robot, case=name, n=10, deadline=30, budget=BUDGET[robot], cost=None, ready=None))
            else:
                out.append(dict(robot=robot, case=name, n=r.get("n") or 10, deadline=r.get("deadline"),
                                budget=r.get("budget"), cost=None, ready=None))
    for robot, rows in rec["sizes"].items():
        for r in rows:
            out.append(dict(robot=robot, case=f"size_N{r['n']}", n=r["n"], deadline=None, budget=None, cost=r["cost"],
                            ready=r["ready"]))
    for robot, pts in rec["curves"].items():
        for p in pts:
            if p["status"] == "optimal":
                out.append(dict(robot=robot, case=f"curve_D{p['deadline']}", n=10, deadline=p["deadline"],
                                budget=None, cost=p["cost"], ready=p["ready"]))
    return out


def run_case(t, wt, c: dict) -> dict:
    st = SETTINGS.get(c["case"], Settings())
    row = dict(c, pass2_cost=None, pass2_ready=None)
    t0 = time.perf_counter()
    try:
        inst = build_instance(t, c["robot"], c["n"], c["deadline"], c["budget"], st)
    except DataError as e:
        row.update(ok=c["cost"] is None, note=f"no model: {e}")
        return row
    scn = build_scenario(inst, t, wt, P2, today=True)
    plan = solve_ef(scn, typical_sample(scn), tie_break=True)
    row["seconds"] = time.perf_counter() - t0
    if plan.base is None:
        row.update(ok=c["cost"] is None, pass2_status=plan.status)
        return row
    cost, ready = plan.objective, plan.worlds[0].t[inst.robot_choice]
    row.update(pass2_cost=cost, pass2_ready=ready, pass2_status=plan.status)
    if c["cost"] is None:
        row["ok"] = False
        row["note"] = "pass 1 found no plan; pass 2 did"
    else:
        row["ok"] = (abs(cost - c["cost"]) <= TOL * max(1.0, abs(c["cost"]))
                     and abs(ready - c["ready"]) <= TOL * max(1.0, abs(c["ready"])))
    if not row["ok"]:
        row["pass2_makers"] = {p: sorted(i for i in plan.base.used_choices if inst.choices[i].part == p
                                         and plan.base.q.get(i, 0) > 1e-9)
                               for p in sorted({inst.choices[i].part for i in plan.base.used_choices})}
    return row


def main() -> int:
    rec = json.load(open(CASES))
    t, wt = read_tables(), read_world_tables()
    rows = []
    for c in cases(rec):
        row = run_case(t, wt, c)
        if not row["ok"] and c["cost"] is not None:
            row["pass1_makers"] = rec["runs"].get(c["robot"], {}).get(c["case"], {}).get("makers")
        rows.append(row)
        print(f"{'ok ' if row['ok'] else 'BAD'} {c['robot']} {c['case']}: pass 1 {c['cost']}, pass 2 {row['pass2_cost']}",
              flush=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rows, indent=1, default=str), encoding="utf-8")
    bad = [r for r in rows if not r["ok"]]
    print(f"{len(rows) - len(bad)} of {len(rows)} cases reproduced. Results: {OUT}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
