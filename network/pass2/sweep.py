"""The ψ sweep: how the plan, its lateness and its expediting change with the first-day late cost
(formulation F§8; plan Task 12)."""
from __future__ import annotations

import dataclasses

from network.pass2.data import Plan2, Sample, Scenario
from network.pass2.recompute2 import _price
from network.pass2.saa import solve
from network.pass2.scenario import late_prices
from network.pass2.tables import WorldTables

GRID = (0, 5, 10, 15, 20, 25, 30, 40, 50, 75, 100, 150)       # US$ per robot per day late (the first day)
ANCHORS = ("psi_low_per_robot", "psi_mid_per_robot", "psi_high_per_robot")


def psi_grid(robot: str, n: int, wt: WorldTables) -> list[float]:
    """Order ψ (per day, whole order): GRID and the robot's three anchors from lateness.csv, each times n."""
    vals = {float(g) * n for g in GRID}
    vals |= {float(r["value"]) * n for r in wt.lateness if r.get("robot") == robot and r.get("anchor") in ANCHORS}
    return sorted(vals)


def _row(scn: Scenario, smp: Sample, psi: float, plan: Plan2, prev: Plan2 | None, kind: str) -> dict:
    inst = scn.inst
    row = dict(psi=psi, psi_per_robot=psi / inst.n, kind=kind, status=plan.status)
    if plan.base is None:
        return row
    lates = [ws.late for ws in plan.worlds]
    exp = [sum(_price(scn, w, a, k) * v for (a, k), v in ws.e.items()) for w, ws in zip(smp.worlds, plan.worlds)]
    used = set(plan.base.used_options)
    changed = []
    if prev is not None and prev.base is not None:
        old = set(prev.base.used_options)
        changed = [f"+{a}" for a in sorted(used - old)] + [f"-{a}" for a in sorted(old - used)]
        changed += [f"+promise {k} {n}" for k, n in sorted(plan.w - prev.w)]
        changed += [f"-promise {k} {n}" for k, n in sorted(prev.w - plan.w)]
    row.update(objective=plan.objective, first_cost=plan.first_cost,
               late_mean=sum(p * x for p, x in zip(smp.p, lates)),
               p_late=sum(p for p, x in zip(smp.p, lates) if x > 1e-6),
               worlds_late=sum(1 for x in lates if x > 1e-6),
               expedite_mean=sum(p * x for p, x in zip(smp.p, exp)), changed=changed)
    return row


def sweep(scn: Scenario, wt: WorldTables, smp: Sample) -> list[dict]:
    """One plan per ψ on the same sample; then, from the grid's top, ψ doubled (at most 10 times) until no world
    of the sample is late, or a row saying no ψ tried puts every world on time."""
    inst, st = scn.inst, scn.settings
    max_days = smp.H - inst.deadline if inst.deadline is not None else 1.0

    def run(psi):
        s = dataclasses.replace(scn, settings=dataclasses.replace(st, psi=psi))
        sm = dataclasses.replace(smp, late=late_prices(psi, st.growth, max_days))
        return s, sm, solve(s, sm)

    rows: list[dict] = []
    prev = None
    for psi in psi_grid(inst.robot, inst.n, wt):
        s, sm, plan = run(psi)
        rows.append(_row(s, sm, psi, plan, prev, "grid"))
        prev = plan
    psi = rows[-1]["psi"]
    for _ in range(10):
        if rows[-1].get("worlds_late", 1) == 0:
            rows[-1]["on_time_everywhere"] = True
            return rows
        psi *= 2
        s, sm, plan = run(psi)
        rows.append(_row(s, sm, psi, plan, prev, "doubling"))
        prev = plan
    if rows[-1].get("worlds_late", 1) == 0:
        rows[-1]["on_time_everywhere"] = True
        return rows
    rows.append(dict(psi=None, kind="none_on_time", worlds_late=rows[-1].get("worlds_late"),
                     note=f"no ψ up to {psi:,.0f} per day puts every world of the sample on time"))
    return rows
