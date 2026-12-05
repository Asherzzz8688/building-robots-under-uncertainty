"""Each world's timeline rebuilt independently of rows.py (formulation F§9 item 5; plan Task 7).

A forward pass over the plan's used options with the world's lane days and quotes, less the expediting the LP
chose, gives each choice's ready day, each option's arrival, the days late and each promise's miss. The cost is
priced from those, and `verify_world` compares them with the world's LP solution.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from network.pass2.data import Plan2, Sample, Scenario, World


@dataclass
class Walk:
    ready: dict
    arrive: dict
    late: float
    promise_miss: dict
    lines: list = field(default_factory=list)


def _late_usd(prices: tuple, late: float) -> float:
    """Day k costs prices[min(k, K) - 1]; the last price holds for every later day (D-054)."""
    usd, left, k, K = 0.0, late, 1, len(prices)
    while left > 1e-12:
        take = left if k >= K else min(1.0, left)
        usd += prices[min(k, K) - 1] * take
        left -= take
        k += 1
    return usd


def _price(scn: Scenario, world: World, a: str, kind: str) -> float:
    seg = next(g for g in scn.segments.get(a, ()) if g.kind == kind)
    p = seg.chi
    if kind != "dest" and scn.settings.surge and world.surge:
        oc = scn.ocean_of.get(a)
        if oc is not None and world.tau.get(oc, scn.inst.options[oc].days) > scn.tau_bad[oc]:
            p *= world.surge.get(scn.route_of[a], 1.0)
    return p


def walk(scn: Scenario, smp: Sample, plan: Plan2, world: World, e: dict, *, at_ceiling: bool = False) -> Walk:
    """at_ceiling (D-058): the world pays the order's late ceiling instead of its late days."""
    inst = scn.inst
    used = set(plan.base.used_options)
    into: dict = {}
    for a in used:
        into.setdefault(inst.options[a].dst, []).append(a)
    ready, arrive = {}, {}

    def go(i):
        if i in ready:
            return ready[i]
        c = inst.choices[i]
        if c.path == "T":
            ready[i] = world.quote.get(i, c.ready)
            return ready[i]
        best = 0.0
        for a in into.get(i, ()):
            o = inst.options[a]
            days = sum(v for (b, _), v in e.items() if b == a)
            arrive[a] = go(o.src) + world.tau.get(a, o.days) - days
            best = max(best, arrive[a] + c.ready)
        ready[i] = best
        return best

    go(inst.robot_choice)
    late = max(0.0, ready[inst.robot_choice] - inst.deadline) if inst.deadline is not None else 0.0
    miss = {}
    for k, n in plan.w:
        T = scn.t_eff.get((n, world.state))
        if T is None or (k, n, world.state) not in scn.theta_new:
            continue
        for a in used:
            if inst.options[a].entry == k and a in arrive:
                miss[(k, n)] = max(miss.get((k, n), 0.0), arrive[a] - T)
    miss = {kn: v for kn, v in miss.items() if v > 1e-9}    # D-064: below 1e-9 days is floating-point noise, as in evaluate
    lines = [dict(line="expedite", option=a, segment=kind, days=v, usd=_price(scn, world, a, kind) * v,
                  kind=scn.labels.get("expedite", "simulated")) for (a, kind), v in sorted(e.items()) if v > 0]
    if at_ceiling:
        lines.append(dict(line="lateness", days=late, usd=scn.settings.ceiling, at_ceiling=True,
                          kind=scn.labels.get("lateness", "simulated")))
    elif late > 0 and scn.settings.deadline_mode != "hard":
        lines.append(dict(line="lateness", days=late, usd=_late_usd(smp.late, late),
                          kind=scn.labels.get("lateness", "simulated")))
    for kn, v in sorted(miss.items()):
        lines.append(dict(line="promise", entry=kn[0], duty=kn[1], days=v, usd=smp.psi_p * v,
                          kind=scn.labels.get("new_duty", "simulated")))
    return Walk(ready=ready, arrive=arrive, late=late, promise_miss=miss, lines=lines)


def verify_world(scn: Scenario, smp: Sample, plan: Plan2, world: World, sol, tol: float = 1e-6) -> list[str]:
    inst = scn.inst
    out = []
    wk = walk(scn, smp, plan, world, sol.e, at_ceiling=plan.extra.get("zc", {}).get(world.id, 0.0) > 0.5)
    r = inst.robot_choice
    used = set(plan.base.used_options)
    for (a, kind), v in sol.e.items():
        kinds = {g.kind for g in scn.segments.get(a, ())}
        if a not in used or kind not in kinds:
            out.append(f"bound: {v:.6g} days bought on {a} {kind}, which the plan cannot expedite")
            continue
        cap = world.ebar.get((a, kind), 0.0)
        if v < -tol or v > cap + tol:
            out.append(f"bound: {a} {kind} bought {v:.6g} days, bound {cap:.6g}")
    if r in sol.t and sol.t[r] < wk.ready[r] - tol:
        out.append(f"ready: the LP has the robots ready on day {sol.t[r]:.6g}, the walk on day {wk.ready[r]:.6g}")
    if abs(sol.late - wk.late) > tol:
        out.append(f"late: the LP says {sol.late:.6g} days late, the walk {wk.late:.6g}")
    for kn, v in wk.promise_miss.items():
        if abs(sol.late_promise.get(kn, 0.0) - v) > tol:
            out.append(f"promise: {kn[0]} misses {kn[1]} by {v:.6g} days; the LP reports {sol.late_promise.get(kn, 0.0):.6g}")
    usd = sum(line["usd"] for line in wk.lines)
    if abs(usd - sol.value) > tol * max(1.0, abs(sol.value)):
        out.append(f"cost: recomputed {usd:.6f}, the LP {sol.value:.6f}")
    if inst.budget is not None:
        spent = sum(line["usd"] for line in wk.lines if line["line"] == "expedite")
        left = inst.budget - plan.z_state.get(world.state, 0.0)
        if spent > left + tol * max(1.0, abs(left)):
            out.append(f"budget: expediting costs {spent:.2f}, the budget leaves {left:.2f} in {world.state}")
    return out
