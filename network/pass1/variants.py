"""Variants solved from the same model (formulation §6): the LP bound, what-if values from the fixed-choice LP,
the fastest plan, the cost-vs-deadline curve, "no plan fits" and other order sizes."""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from gurobipy import GRB

from network.pass1.data import Instance, Solution
from network.pass1.load import DataError, Tables, build_instance
from network.pass1.model import build, solve
from network.pass1.prices import tier_at
from network.pass1.recompute import plan_ready


def lp_bound(inst: Instance) -> float | None:
    """The LP relaxation's optimum: the starting bound of branch and bound (approach A)."""
    b = build(inst)
    rel = b.m.relax()
    rel.Params.OutputFlag = 0
    rel.optimize()
    return rel.ObjVal if rel.Status == GRB.OPTIMAL else None


@dataclass
class WhatIf:
    robot: float
    inputs: dict
    reduced: dict
    note: str


def what_if(inst: Instance, sol: Solution) -> WhatIf:
    """Shadow prices and reduced costs of the fixed-choice LP (L7, L16)."""
    b = build(inst, drop=frozenset({"budget"}), fix=sol, widen=True)
    b.m.optimize()
    note = ("valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed "
            "charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at "
            "their reference values")
    if b.m.Status != GRB.OPTIMAL:
        return WhatIf(float("nan"), {}, {}, note + f" (fixed-choice LP status {b.m.Status})")
    r = inst.robot_choice
    inputs = {c: con.Pi for (j, c), con in b.cons["C3"].items() if j == r}
    return WhatIf(b.cons["C1"].Pi, inputs, _reduced(inst, sol, b), note)


def _reduced(inst: Instance, sol: Solution, b) -> dict:
    """How much cheaper one unit on an unused option must get before it pays (L16), for options into makers the plan
    uses. The fixed-choice LP's own reduced costs can't be used as they are: at a maker or customs entry the plan
    doesn't use, the duals are undetermined (Gurobi returns 0), which drops the maker's price or the entry's fees.
    So a unit is costed directly: the maker's marginal cost (its dual if used, else its price at the tier the need
    falls in, plus, on the consigned path, its inputs at their reference values), plus the shipping cost per unit, plus the entry's rate-based fees, less the input's value where it
    lands."""
    used = sol.used_choices
    fees = inst.fees
    out = {}
    for a, o in inst.options.items():
        if a in sol.used_options or o.dst not in used or (o.dst, o.part) not in b.cons["C3"]:
            continue
        c = inst.choices[o.src]
        if o.src in used and o.src in b.cons["C2"]:
            unit = b.cons["C2"][o.src].Pi
        else:
            unit = c.tiers[tier_at([t.start for t in c.tiers], inst.parts[c.part].need)].kappa
            if c.path == "C":       # an unused consigned maker also needs its inputs: at their reference values
                unit += sum(b_ * (inst.parts[k].ref_value or inst.parts[k].rollup)
                            for k, b_ in inst.parts[c.part].children.items())
        fee = 0.0
        if o.entry:
            open_ = o.entry in sol.entries
            w15 = b.cons["C15a"][o.entry].Pi if open_ else 1.0
            w16 = b.cons["C16a"][o.entry].Pi if open_ else 1.0
            fee = c.vhat * (fees.mpf_rate * w15 + fees.bond_rate * (1 + o.theta) * w16)
        out[a] = unit + o.lam + fee - b.cons["C3"][(o.dst, o.part)].Pi
    return out


def fastest(inst: Instance) -> Solution:
    """The earliest possible ready day t* (deadline and budget dropped), then the cheapest plan that meets it."""
    r = inst.robot_choice
    s1 = solve(inst, objective="time", drop=frozenset({"deadline", "budget"}))
    if s1.cost is None:
        return s1
    t_star = s1.t[r]
    s2 = solve(inst.with_(deadline=t_star + 1e-6 * max(1.0, t_star)), drop=frozenset({"budget"}))
    if s2.cost is None:
        return s1
    s2.t[r] = t_star
    return s2


@dataclass
class CurvePoint:
    deadline: float
    status: str
    cost: float | None
    ready: float | None
    changes: list = field(default_factory=list)


def curve(inst: Instance, points: int = 12) -> list[CurvePoint]:
    """Cost against deadline, from the fastest plan's day to the cheapest plan's day."""
    r = inst.robot_choice
    f = fastest(inst)
    cheap = solve(inst, drop=frozenset({"deadline", "budget"}))
    if f.cost is None or cheap.cost is None:
        return []
    t_fast, t_cheap = f.t[r], plan_ready(inst, cheap)
    ds = []
    for k in range(points):
        v = t_cheap if k == points - 1 else t_fast + k * (t_cheap - t_fast) / (points - 1)
        d = math.ceil(v - 1e-9)
        if d not in ds:
            ds.append(d)
    out, prev = [], None
    for d in ds:
        s = solve(inst.with_(deadline=d), drop=frozenset({"budget"}))
        used = s.used_choices if s.cost is not None else set()
        changes = [] if prev is None else sorted(f"+{i}" for i in used - prev) + sorted(f"-{i}" for i in prev - used)
        out.append(CurvePoint(d, s.status, s.cost, plan_ready(inst, s) if s.cost is not None else None, changes))
        prev = used
    return out


@dataclass
class Diagnosis:
    fails: list
    rows: list


def no_plan_fits(inst: Instance) -> Diagnosis:
    """Which limit fails, and by how much: re-solve with the deadline, the budget or the US floor removed (L15)."""
    r = inst.robot_choice
    rows = []

    def row(name, s, short=None):
        rows.append({"name": name, "status": s.status, "cost": s.cost,
                     "ready": (s.t.get(r) if s.cost is not None else None), "short_by": short})
        return s

    f = fastest(inst)
    t_min = f.t[r] if f.cost is not None else None
    D, B = inst.deadline, inst.budget
    row("fastest possible", f, (t_min - D) if t_min is not None and D is not None and t_min > D + 1e-9 else None)
    c = solve(inst, drop=frozenset({"deadline", "budget"}))
    z_min = c.cost
    if c.cost is not None:
        c.t[r] = plan_ready(inst, c)
    row("cheapest", c, (z_min - B) if z_min is not None and B is not None and z_min > B + 1e-9 else None)
    cd = cb = None
    if D is not None:
        cd = solve(inst, drop=frozenset({"budget"}))
        if cd.cost is not None:
            cd.t[r] = plan_ready(inst, cd)
        row("cheapest meeting the deadline", cd)
    if B is not None:
        cb = solve(inst, objective="time", drop=frozenset({"deadline"}))
        if cb.cost is not None:          # the time objective leaves the cost arbitrary: the cheapest plan at that day
            t_b = cb.t[r]
            c2 = solve(inst.with_(deadline=t_b + 1e-6 * max(1.0, t_b)))
            if c2.cost is not None:
                c2.t[r] = plan_ready(inst, c2)
                cb = c2
        row("fastest within the budget", cb)
    fails = []
    if t_min is None:
        fails.append("no plan without the deadline and the budget")
    else:
        if D is not None and t_min > D + 1e-9:
            fails.append("deadline")
        if B is not None and z_min is not None and z_min > B + 1e-9:
            fails.append("budget")
        if not fails and (D is not None or B is not None):
            fails.append("deadline and budget together")
    if inst.settings.us_floor:
        w = solve(inst, drop=frozenset({"us_floor"}))
        if w.cost is not None:           # the cost objective leaves the model's ready day arbitrary
            w.t[r] = plan_ready(inst, w)
        row("without the US-content floor", w)
        if w.cost is not None:
            if t_min is None:
                fails = ["us_floor"]
            else:
                fails.append("us_floor")
    return Diagnosis(fails, rows)


def sizes(t: Tables, inst: Instance, ns: list[int], base: Solution | None = None) -> list[dict]:
    """Rebuild and re-solve at other order sizes; report cost per robot and the parts whose maker changes."""
    base = base or solve(inst)

    def sites_by_part(i: Instance, s: Solution) -> dict:
        out: dict = {}
        for c in s.used_choices:
            ch = i.choices[c]
            if c != i.robot_choice:
                out.setdefault(ch.part, set()).add(ch.site)
        return out

    b_sites = sites_by_part(inst, base) if base.cost is not None else {}
    rows = []
    for n in ns:
        try:
            i2 = build_instance(t, inst.robot, n, inst.deadline, inst.budget, inst.settings)
        except DataError as e:           # one size the data can't build must not lose the main run
            rows.append({"n": n, "status": f"no model: {e}", "cost": None, "per_robot": None, "ready": None,
                         "changed": []})
            continue
        s = solve(i2)
        if s.cost is None:
            rows.append({"n": n, "status": s.status, "cost": None, "per_robot": None, "ready": None, "changed": []})
            continue
        sp = sites_by_part(i2, s)
        changed = sorted(p for p in set(sp) | set(b_sites) if sp.get(p) != b_sites.get(p))
        rows.append({"n": n, "status": s.status, "cost": s.cost, "per_robot": s.cost / n, "ready": plan_ready(i2, s),
                     "changed": changed})
    return rows
