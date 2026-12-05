"""The pass-1 MILP (formulation §3-§5, C1-C20; approach B, D-015), built from an Instance alone.

Course pieces only: min-cost flow with recipe balances, big-M links, "at most one of" rules, fixed charges,
all-units tiered prices, a knapsack budget and MTZ-style ready times. Solved by branch and bound in Gurobi.
"""
from __future__ import annotations

import dataclasses
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

import gurobipy as gp
from gurobipy import GRB

from network.pass1.data import Instance, Solution

DROP_KEYS = frozenset({"deadline", "budget", "us_floor"})
_ENV = None


def env() -> gp.Env:
    global _ENV
    if _ENV is None:
        _ENV = gp.Env(empty=True)
        _ENV.setParam("OutputFlag", 0)
        _ENV.start()
    return _ENV


def min_build(inst: Instance, i: str) -> float:
    """The least a used choice builds (C6b): 0.1% of one unit, or of the part's whole need when that is smaller."""
    return 1e-3 * min(1.0, inst.parts[inst.choices[i].part].need)


@dataclass
class Built:
    m: gp.Model
    v: dict
    cost: gp.LinExpr
    cons: dict = field(default_factory=dict)
    horizon: float = 0.0
    bigm: dict = field(default_factory=dict)


def build(inst: Instance, *, objective: str = "cost", drop: frozenset = frozenset(), fix: Solution | None = None,
          widen: bool = False, stage1: bool = False) -> Built:
    """widen: caps that came from the need (not from a break or a minimum order) are raised to 10 x, so the
    fixed-choice LP's duals can price one more unit (what-if values).
    stage1: pass 2's first stage (formulation F§4, D-053): no bond (C16), no budget (C13) and no timeline
    (C9, C10, C12); `cost` is Z^base. Pass 2 adds the bond, the budget and the timeline per world."""
    if objective not in ("cost", "time") or (stage1 and objective != "cost"):
        raise ValueError(objective)
    if not set(drop) <= DROP_KEYS:
        raise ValueError(f"drop must be within {sorted(DROP_KEYS)}")
    s = inst.settings
    ch, op, en = inst.choices, inst.options, inst.entries
    r = inst.robot_choice
    m = gp.Model(env=env())

    def cap(c):
        return 10 * c.ubar if widen and not c.ubar_from_break else c.ubar

    q = {i: m.addVar(lb=0.0) for i in ch}
    z = {i: m.addVar(vtype=GRB.BINARY) for i in ch}
    x = {a: m.addVar(lb=0.0) for a in op}
    y = {a: m.addVar(vtype=GRB.BINARY) for a in op}
    e = {k: m.addVar(vtype=GRB.BINARY) for k in en}
    mpf = {k: m.addVar(lb=0.0) for k in en}
    bond = {k: m.addVar(lb=0.0) for k in en} if not stage1 else {}
    tiered = [i for i, c in ch.items() if len(c.tiers) > 1 or c.moq > 0]
    qt, sig = {}, {}
    for i in tiered:
        for t in range(len(ch[i].tiers)):
            qt[i, t] = m.addVar(lb=0.0)
            sig[i, t] = m.addVar(vtype=GRB.BINARY)
    cons: dict[str, Any] = {"C2": {}, "C3": {}, "C4": {}, "C15a": {}, "C16a": {}, "deadline": None, "budget": None,
                            "us_floor": None}

    # flow and recipe
    cons["C1"] = m.addConstr(q[r] == inst.n, name="C1")
    for i in ch:
        if i != r:
            cons["C2"][i] = m.addConstr(q[i] == gp.quicksum(x[a] for a in inst.opts_out(i)), name=f"C2[{i}]")
    for j, c in ch.items():
        if c.path != "C":
            continue
        for part, b in inst.parts[c.part].children.items():
            inflow = gp.quicksum(x[a] for a in inst.opts_in(j, part))
            name = f"C3[{j}][{part}]"
            cons["C3"][(j, part)] = m.addConstr(inflow >= b * q[j] if s.spares else inflow == b * q[j], name=name)
            if s.one_supplier:
                m.addConstr(gp.quicksum(y[a] for a in inst.opts_in(j, part)) <= 1, name=f"C8[{j}][{part}]")
    # yes/no links
    for a, o in op.items():
        cons["C4"][a] = m.addConstr(x[a] <= cap(ch[o.src]) * y[a], name=f"C4[{a}]")
        m.addConstr(y[a] <= z[o.src], name=f"C5[{a}]")
        # C5b: an option feeds only a maker that is used, so spares travel with a real order (review finding)
        m.addConstr(y[a] <= z[o.dst], name=f"C5b[{a}]")
    for i, c in ch.items():
        m.addConstr(q[i] <= cap(c) * z[i], name=f"C6[{i}]")
        if i != r:
            # C6b: a used maker builds something (a token amount, well above the solver's tolerances)
            m.addConstr(q[i] >= min_build(inst, i) * z[i], name=f"C6b[{i}]")
    by_site = defaultdict(list)
    for i, c in ch.items():
        by_site[c.site].append(i)
    for site, ids in by_site.items():
        if len(ids) > 1:
            m.addConstr(gp.quicksum(z[i] for i in ids) <= 1, name=f"C7[{site}]")
    # price tiers
    for i in tiered:
        c = ch[i]
        k = len(c.tiers)
        m.addConstr(q[i] == gp.quicksum(qt[i, t] for t in range(k)), name=f"C18[{i}]")
        for t, tr in enumerate(c.tiers):
            end = cap(c) if t == k - 1 else tr.end
            m.addConstr(qt[i, t] >= tr.start * sig[i, t], name=f"C19lo[{i}][{t}]")
            m.addConstr(qt[i, t] <= end * sig[i, t], name=f"C19hi[{i}][{t}]")
        m.addConstr(gp.quicksum(sig[i, t] for t in range(k)) == z[i], name=f"C20[{i}]")
    # customs entries
    fees = inst.fees
    by_entry = defaultdict(list)
    for a, o in op.items():
        if o.entry:
            by_entry[o.entry].append(a)
            m.addConstr(y[a] <= e[o.entry], name=f"C14[{a}]")
    for k in en:
        val = gp.quicksum(ch[op[a].src].vhat * x[a] for a in by_entry[k])
        duty = gp.quicksum((1 + op[a].theta) * ch[op[a].src].vhat * x[a] for a in by_entry[k])
        cons["C15a"][k] = m.addConstr(mpf[k] >= fees.mpf_rate * val, name=f"C15a[{k}]")
        m.addConstr(mpf[k] >= fees.mpf_min * e[k], name=f"C15b[{k}]")
        if not stage1:
            cons["C16a"][k] = m.addConstr(bond[k] >= fees.bond_rate * duty, name=f"C16a[{k}]")
            m.addConstr(bond[k] >= fees.bond_min * e[k], name=f"C16b[{k}]")

    # objective: total landed cost
    making = gp.LinExpr()
    for i, c in ch.items():
        if (i, 0) in qt:
            making += gp.quicksum(c.tiers[t].kappa * qt[i, t] for t in range(len(c.tiers)))
        else:
            making += c.tiers[0].kappa * q[i]
    cost = (making + gp.quicksum(c.setup * z[i] for i, c in ch.items() if c.setup)
            + gp.quicksum(o.lam * x[a] for a, o in op.items() if o.lam)
            + gp.quicksum((mpf[k] + bond[k] + en[k].fixed * e[k]) if not stage1 else (mpf[k] + en[k].fixed * e[k])
                          for k in en))

    if inst.budget is not None and "budget" not in drop and not stage1:
        cons["budget"] = m.addConstr(cost <= inst.budget, name="C13")
    if s.us_floor and "us_floor" not in drop:
        if s.us_level == "full":
            L = list(ch)
            nu = lambda i, t: ch[i].tiers[t].kappa
        else:
            L = sorted({op[a].src for a in inst.opts_into(r)})
            nu = lambda i, t: ch[i].tiers[t].price

        def valued(i):
            if (i, 0) in qt:
                return gp.quicksum(nu(i, t) * qt[i, t] for t in range(len(ch[i].tiers)))
            return nu(i, 0) * q[i]
        cons["us_floor"] = m.addConstr(
            gp.quicksum(((1.0 if ch[i].us_made else 0.0) - s.us_floor) * valued(i) for i in L) >= 0, name="C17")

    # timing (MTZ style)
    H, tv, bigm = 0.0, {}, {}
    if not stage1:
        H = inst.deadline if inst.deadline is not None and "deadline" not in drop else inst.slowest
        tv = {i: m.addVar(lb=0.0, ub=H) for i in ch}
        for i, c in ch.items():
            if c.path == "T":
                m.addConstr(tv[i] >= c.ready * z[i], name=f"C9[{i}]")
        for a, o in op.items():
            mj = ch[o.dst].ready
            M = H + o.days + mj
            bigm[a] = M
            m.addConstr(tv[o.dst] >= tv[o.src] + o.days + mj - M * (1 - y[a]), name=f"C10[{a}]")
        if inst.deadline is not None and "deadline" not in drop:
            cons["deadline"] = m.addConstr(tv[r] <= inst.deadline, name="C12")

    v = {"q": q, "qt": qt, "sig": sig, "x": x, "y": y, "z": z, "t": tv, "e": e, "mpf": mpf, "bond": bond}
    if fix is not None:
        used = set(fix.used_choices)
        vals = [(z[i], 1.0 if i in used else 0.0) for i in ch]
        vals += [(y[a], 1.0 if a in fix.used_options else 0.0) for a in op]
        vals += [(e[k], 1.0 if k in fix.entries else 0.0) for k in en]
        vals += [(var, 1.0 if i in used and fix.tier.get(i, 0) == t else 0.0) for (i, t), var in sig.items()]
        for var, val in vals:
            var.vtype = GRB.CONTINUOUS
            var.lb = var.ub = val
    m.setObjective(cost if objective == "cost" else tv[r], GRB.MINIMIZE)
    m.update()
    return Built(m=m, v=v, cost=cost, cons=cons, horizon=H, bigm=bigm)


def extract(b: Built, inst: Instance) -> Solution:
    m = b.m
    st = m.Status
    size = {"vars": m.NumVars, "binaries": m.NumBinVars, "constraints": m.NumConstrs}
    common = dict(nodes=int(getattr(m, "NodeCount", 0) or 0), seconds=m.Runtime, size=size)
    if st in (GRB.INFEASIBLE, GRB.INF_OR_UNBD, GRB.UNBOUNDED):
        return Solution(status="infeasible", **common)
    if m.SolCount == 0:
        return Solution(status="time_limit", **common)
    v = b.v
    clean = lambda val: val if abs(val) > 1e-9 else 0.0
    q = {i: clean(var.X) for i, var in v["q"].items()}
    x = {a: clean(var.X) for a, var in v["x"].items()}
    tier = {}
    for i, c in inst.choices.items():
        if (i, 0) in v["sig"]:
            tier[i] = max(range(len(c.tiers)), key=lambda t: v["sig"][i, t].X)
        else:
            tier[i] = 0
    r = inst.robot_choice
    # Within the solver's gap a plan may keep a fixed charge on with nothing flowing: a customs entry with no
    # shipment, or a setup on a choice that buys nothing. They change no shipment; the plan's cost leaves them out.
    flowing = {inst.options[a].entry for a, val in x.items() if val > 1e-9 and inst.options[a].entry}
    idle_entries = {k for k, var in v["e"].items() if var.X > 0.5 and k not in flowing}
    idle = sum(inst.entries[k].fixed + v["mpf"][k].X + (v["bond"][k].X if k in v["bond"] else 0.0)
               for k in idle_entries)
    idle += sum(inst.choices[i].setup for i, var in v["z"].items() if var.X > 0.5 and q[i] <= 1e-9)
    try:
        gap, bound = m.MIPGap, m.ObjBound
    except (gp.GurobiError, AttributeError):
        gap, bound = 0.0, m.ObjVal
    return Solution(status="optimal" if st == GRB.OPTIMAL else "time_limit", cost=b.cost.getValue() - idle, idle=idle,
                    ready=v["t"][r].X if v["t"] else None, bound=bound, gap=gap, q=q, tier=tier, x=x,
                    used_options={a for a, val in x.items() if val > 1e-9},
                    used_choices={i for i, val in q.items() if val > 1e-9} | {r},
                    t={i: var.X for i, var in v["t"].items()},
                    entries={k for k, var in v["e"].items() if var.X > 0.5 and k not in idle_entries},
                    mpf={k: var.X for k, var in v["mpf"].items() if var.X > 1e-9 and k not in idle_entries},
                    bond={k: var.X for k, var in v["bond"].items() if var.X > 1e-9 and k not in idle_entries}, **common)


TIE_REL, TIE_ABS = 1e-9, 1e-6


def _earliest_of_cheapest(b: Built, inst: Instance, first: Solution) -> Solution:
    """D-043 (P-014): hold the cost at the cheapest value and minimize the ready day, on the same model. Then hold
    that ready day and minimize the cost again: under the time objective, fee variables with only a ">=" floor (a
    bond on an unused entry) may float inside the tie window (found: COB N = 10, $0.00017)."""
    m = b.m
    z = m.ObjVal
    tr = b.v["t"][inst.robot_choice]
    work = [0, 0.0]

    def resolve():
        for var in m.getVars():
            var.Start = var.X
        m.optimize()
        work[0] += int(getattr(m, "NodeCount", 0) or 0)
        work[1] += m.Runtime
        return m.SolCount > 0

    m.addConstr(b.cost <= z + TIE_REL * abs(z) + TIE_ABS, name="tie")
    m.setObjective(tr, GRB.MINIMIZE)
    if not resolve():
        return first
    t_star = m.ObjVal
    m.addConstr(tr <= t_star + 1e-6 * max(1.0, t_star), name="tie_ready")
    m.setObjective(b.cost, GRB.MINIMIZE)
    if not resolve():
        return first
    second = extract(b, inst)
    second.t[inst.robot_choice] = t_star     # the cost objective leaves the ready variable anywhere up to the cap
    # the cost is the first solve's proven best: keep its bound, gap and status; count the work of all solves
    return dataclasses.replace(second, status=first.status, ready=t_star, bound=first.bound, gap=first.gap,
                               nodes=first.nodes + work[0], seconds=first.seconds + work[1])


def solve(inst: Instance, *, objective: str = "cost", drop: frozenset = frozenset(),
          fix: Solution | None = None) -> Solution:
    b = build(inst, objective=objective, drop=drop, fix=fix)
    b.m.Params.TimeLimit = inst.settings.time_limit
    b.m.Params.MIPGap = inst.settings.mip_gap
    b.m.optimize()
    sol = extract(b, inst)
    if objective == "cost" and fix is None and inst.settings.tie_break and sol.status == "optimal":
        sol = _earliest_of_cheapest(b, inst, sol)
    return sol
