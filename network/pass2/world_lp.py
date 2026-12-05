"""One world's second stage as an LP, its Benders cuts, its critical path and the path cut's Φ
(formulation F§6.2, F§6.3 item 2, F§8; plan Task 6)."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

import gurobipy as gp
from gurobipy import GRB

from network.pass1.model import env
from network.pass2.data import Sample, Scenario, World
from network.pass2.rows import Row, objective, world_rows
from network.pass2.sampler import _topo, ebar_of, quote_of, tau_of
from network.pass2.scenario import chi


@dataclass
class WorldSol:
    status: str                       # "optimal" | "infeasible"
    value: float
    t: dict = field(default_factory=dict)            # choice -> the LP's ready day
    e: dict = field(default_factory=dict)            # (option, kind) -> days bought back (non-zero)
    late: float = 0.0                                # days the robots are late (forward pass with the LP's e)
    late_promise: dict = field(default_factory=dict) # (entry, duty) -> days the promise is missed (non-zero)
    duals: dict = field(default_factory=dict)        # row key -> dual (>= 0)
    farkas: dict | None = None                       # row key -> Farkas ray (>= 0) when infeasible


def plan_scope(first: dict) -> tuple[set, set]:
    used = {k[1] for k, v in first.items() if k[0] == "y" and v > 0.5}
    promised = {(k[1], k[2]) for k, v in first.items() if k[0] == "w" and v > 0.5}
    return used, promised


def solve_world(scn: Scenario, smp: Sample, world: World, first: dict, *, hard_promises: bool = False) -> WorldSol:
    """The world's LP on the plan's used options (rows of unused options are slack, F§6.2)."""
    used, promised = plan_scope(first)
    rows = world_rows(scn, smp, world, used=used, promised=promised, hard_promises=hard_promises)
    return solve_rows(scn, smp, world, rows, first)


def solve_rows(scn: Scenario, smp: Sample, world: World, rows: list[Row], first: dict) -> WorldSol:
    obj = objective(scn, smp, world)
    m = gp.Model(env=env())
    m.Params.InfUnbdInfo = 1
    m.Params.Threads = 1
    keys = {}
    for r in rows:
        for k in r.terms:
            if k not in keys:
                keys[k] = m.addVar(lb=0.0, obj=obj.get(k, 0.0))
    cons = []
    for r in rows:
        rhs = r.const + sum(c * first.get(fk, 0.0) for fk, c in r.first.items())
        expr = gp.LinExpr(list(r.terms.values()), [keys[k] for k in r.terms])
        cons.append(m.addLConstr(expr, GRB.GREATER_EQUAL, rhs))
    m.optimize()
    if m.Status == GRB.INFEASIBLE:
        far = {r.key: -c.FarkasDual for r, c in zip(rows, cons)}
        return WorldSol("infeasible", float("inf"), farkas=far)
    if m.Status != GRB.OPTIMAL:
        raise RuntimeError(f"world {world.id}: LP status {m.Status}")
    duals = {r.key: c.Pi for r, c in zip(rows, cons)}
    t = {k[1]: v.X for k, v in keys.items() if k[0] == "t"}
    e = {(k[1], k[2]): v.X for k, v in keys.items() if k[0] == "e" and v.X > 1e-9}
    lp = {(k[1], k[2]): v.X for k, v in keys.items() if k[0] == "lp" and v.X > 1e-9}
    used, _ = plan_scope(first)
    late = _late(scn, world, used, first, e)
    return WorldSol("optimal", m.ObjVal, t=t, e=e, late=late, late_promise=lp, duals=duals)


def _late(scn: Scenario, world: World, used: set, first: dict, e: dict) -> float:
    """Days late from a forward pass over the used options with the LP's expediting (the LP's own t may float up
    where nothing prices it)."""
    inst = scn.inst
    if inst.deadline is None:
        return 0.0
    into = defaultdict(list)
    for a in used:
        into[inst.options[a].dst].append(a)
    t = {}
    for i in _topo(inst):
        c = inst.choices[i]
        if c.path == "T":
            t[i] = quote_of(inst, world, i) * first.get(("z", i), 0.0)
            continue
        best = 0.0
        for a in into.get(i, ()):
            o = inst.options[a]
            ea = sum(v for (b, _), v in e.items() if b == a)
            best = max(best, t[o.src] + tau_of(inst, world, a) - ea + c.ready)
        t[i] = best
    return max(0.0, t[inst.robot_choice] - inst.deadline)


def cut(rows: list[Row], duals: dict) -> tuple[float, dict]:
    """The dual objective with the first stage left free: Q >= c0 + sum(coef * x) (F§6.2)."""
    c0 = 0.0
    cf: dict = defaultdict(float)
    for r in rows:
        pi = duals.get(r.key, 0.0)
        if pi == 0.0:
            continue
        c0 += pi * r.const
        for fk, c in r.first.items():
            cf[fk] += pi * c
    return c0, dict(cf)


def feas_cut(rows: list[Row], farkas: dict) -> tuple[float, dict]:
    """From a Farkas ray y >= 0 with y'A <= 0: every feasible first stage has 0 >= c0 + sum(coef * x) (F§8)."""
    return cut(rows, farkas)


def critical_path(scn: Scenario, world: World, sol: WorldSol, rows: list[Row]) -> list[str]:
    """From the robot backwards along the S2 row with the largest positive dual, to a turnkey choice;
    option ids from source to robot; [] when no dual is positive."""
    inst = scn.inst
    into = defaultdict(list)
    for r in rows:
        if r.kind == "S2":
            into[inst.options[r.key[1]].dst].append(r.key[1])
    path, j, seen = [], inst.robot_choice, set()
    while inst.choices[j].path != "T" and j not in seen:
        seen.add(j)
        cand = [(sol.duals.get(("S2", a), 0.0), a) for a in into.get(j, ())]
        cand = [(d, a) for d, a in cand if d > 1e-9]
        if not cand:
            break
        d, a = max(cand, key=lambda x: (x[0], x[1]))
        path.append(a)
        j = inst.options[a].src
    return path[::-1]


def _late_cost(late: tuple, ell: float) -> float:
    """f(ell): the one-day pieces priced c_1..c_K, the last open (D-054)."""
    K, tot = len(late), 0.0
    for k, c in enumerate(late, start=1):
        if k < K:
            tot += c * min(1.0, max(0.0, ell - (k - 1)))
        else:
            tot += c * max(0.0, ell - (k - 1))
    return tot


def phi(scn: Scenario, smp: Sample, world: World, path: list[str]) -> float:
    """F§6.3 item 2: the least cost of bringing the path within D in this world, expediting cheapest first up to
    each bound, the rest paid as lateness. A 1-D convex piecewise-linear minimum, read at its breakpoints."""
    inst = scn.inst
    if not path or inst.deadline is None or scn.settings.deadline_mode == "hard" or not smp.late[0] > 0:
        return 0.0
    i0 = inst.options[path[0]].src
    d = quote_of(inst, world, i0) if inst.choices[i0].path == "T" else 0.0
    for a in path:
        d += tau_of(inst, world, a) + inst.choices[inst.options[a].dst].ready
    L = d - inst.deadline
    if L <= 0:
        return 0.0
    segs = sorted((chi(scn, world, a, g), ebar_of(world, a, g.kind)) for a in path for g in scn.segments.get(a, ()))
    segs = [(p, b) for p, b in segs if b > 0]
    cap = min(L, sum(b for _, b in segs))

    def buy(e):
        tot, left = 0.0, e
        for p, b in segs:
            take = min(b, left)
            tot += p * take
            left -= take
            if left <= 0:
                break
        return tot

    pts = {0.0, cap}
    acc = 0.0
    for _, b in segs:
        acc += b
        pts.add(min(acc, cap))
    for k in range(len(smp.late)):
        if 0.0 <= L - k <= cap:
            pts.add(L - k)
    return min(buy(e) + _late_cost(smp.late, L - e) for e in pts)
