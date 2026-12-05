"""Pass 2's first stage: pass 1's model without the timeline, with the bond, the budget and the new duties per
tariff state (formulation F§4, F§5.1; plan Task 8).

Z_xi = Z_base + sum_k bond_{k,xi} + sum_{k,n} theta_new_{k,n,xi} V_new_{k,n}, with
  C16'  bond_{k,xi} >= beta (sum (1+theta) V-hat x + sum_n theta_new V_new),  bond_{k,xi} >= bond_min delta_k
  C21   w_{k,n} <= delta_k                     (dropped, and w fixed at 0, when the duty is paid on every import)
  C22   V_new_{k,n} >= sum V-hat x - V-bar_k w_{k,n}
  C13'  Z_xi <= B
and, in chance mode, binary zl per world with sum p zl <= eps; with a late ceiling C (D-058), binary zc per world,
priced sum p C zc: zc = 1 frees the world's late days in S4 and pays C instead, so a world's late cost is min(f(L), C).
"""
from __future__ import annotations

import dataclasses
from collections import defaultdict
from dataclasses import dataclass

import gurobipy as gp
from gurobipy import GRB

from network.pass1.data import Solution
from network.pass1.model import Built, build, extract
from network.pass2.data import Plan2, Sample, Scenario


@dataclass
class Stage1:
    b: Built
    keys: dict          # first-stage key -> gp.Var: ("z", i), ("y", a), ("w", k, n), ("Z", xi), ("zl", world id)
    bond: dict          # (entry, state) -> gp.Var
    vnew: dict          # (entry, duty) -> gp.Var
    zbase: gp.LinExpr
    first_cost: gp.LinExpr
    cap_cost: gp.LinExpr     # D-058: sum p C zc (0 without a ceiling)
    zc: dict                 # world id -> gp.Var


def add_first_stage(scn: Scenario, smp: Sample) -> Stage1:
    inst, st = smp.inst_bar, scn.settings
    b = build(inst, stage1=True)
    m, v = b.m, b.v
    fees = inst.fees
    keys: dict = {("z", i): v["z"][i] for i in inst.choices}
    keys.update({("y", a): v["y"][a] for a in inst.options})
    by_entry = defaultdict(list)
    for a, o in inst.options.items():
        if o.entry:
            by_entry[o.entry].append(a)
    vhat = lambda a: inst.choices[inst.options[a].src].vhat

    vnew = {}
    for k, ns in scn.entry_duties.items():
        val = gp.quicksum(vhat(a) * v["x"][a] for a in by_entry[k])
        for n in ns:
            w = m.addVar(vtype=GRB.BINARY, name=f"w[{k}][{n}]")
            vnew[k, n] = m.addVar(lb=0.0, name=f"vnew[{k}][{n}]")
            keys[("w", k, n)] = w
            if st.duty_mode == "every_import":
                w.ub = 0.0
            else:
                m.addConstr(w <= v["e"][k], name=f"C21[{k}][{n}]")
            m.addConstr(vnew[k, n] >= val - scn.vbar[k] * w, name=f"C22[{k}][{n}]")

    def new_duty(k, xi):
        return gp.quicksum(scn.theta_new[k, n, xi] * vnew[k, n] for n in scn.entry_duties.get(k, ())
                           if (k, n, xi) in scn.theta_new)

    bond, Z = {}, {}
    for xi in scn.states:
        for k in inst.entries:
            duty = gp.quicksum((1 + inst.options[a].theta) * vhat(a) * v["x"][a] for a in by_entry[k])
            bond[k, xi] = m.addVar(lb=0.0, name=f"bond[{k}][{xi}]")
            m.addConstr(bond[k, xi] >= fees.bond_rate * (duty + new_duty(k, xi)), name=f"C16a'[{k}][{xi}]")
            m.addConstr(bond[k, xi] >= fees.bond_min * v["e"][k], name=f"C16b'[{k}][{xi}]")
        Z[xi] = m.addVar(lb=-GRB.INFINITY, name=f"Z[{xi}]")
        keys[("Z", xi)] = Z[xi]
        m.addConstr(Z[xi] == b.cost + gp.quicksum(bond[k, xi] for k in inst.entries)
                    + gp.quicksum(new_duty(k, xi) for k in scn.entry_duties), name=f"Zdef[{xi}]")
        if inst.budget is not None:
            m.addConstr(Z[xi] <= inst.budget, name=f"C13'[{xi}]")
    if st.deadline_mode == "chance":
        zl = {w.id: m.addVar(vtype=GRB.BINARY, name=f"zl[{w.id}]") for w in smp.worlds}
        keys.update({("zl", wid): var for wid, var in zl.items()})
        m.addConstr(gp.quicksum(p * zl[w.id] for w, p in zip(smp.worlds, smp.p)) <= st.eps, name="chance")
    zc, cap_cost = {}, gp.LinExpr()
    C = st.ceiling
    if C is not None:
        zc = {w.id: m.addVar(vtype=GRB.BINARY, name=f"zc[{w.id}]") for w in smp.worlds}
        keys.update({("zc", wid): var for wid, var in zc.items()})
        cap_cost = gp.quicksum(p * C * zc[w.id] for w, p in zip(smp.worlds, smp.p))
    first_cost = gp.quicksum(P * Z[xi] for xi, P in scn.states.items())
    m.update()
    return Stage1(b=b, keys=keys, bond=bond, vnew=vnew, zbase=b.cost, first_cost=first_cost, cap_cost=cap_cost, zc=zc)


_STATUS = {GRB.OPTIMAL: "optimal", GRB.TIME_LIMIT: "time_limit", GRB.NUMERIC: "numeric",
           GRB.SUBOPTIMAL: "suboptimal", GRB.INTERRUPTED: "interrupted", GRB.MEM_LIMIT: "mem_limit",
           GRB.NODE_LIMIT: "node_limit", GRB.WORK_LIMIT: "work_limit", GRB.SOLUTION_LIMIT: "solution_limit"}


def status_name(code: int) -> str:
    """Gurobi's stop reason in words: a stop short of optimal is reported as what it was, not as the time limit."""
    return _STATUS.get(code, f"stopped (Gurobi status {code})")


def drop_leaks(base: Solution, b) -> tuple[Solution, dict]:
    """A flow whose binary is off is no flow (A-017, D-062). Within its integrality tolerance the solver can leave a
    quantity in a big-M row whose binary is off (q <= cap z, x <= cap y, with z or y at 1e-9): HUM N100's time-limited
    incumbent bought 0.0002-0.005 units at four makers it had not opened. The model charged no setup for them; pass 1's
    recompute would charge each one's whole setup, and the pricing would put their quotes on the timeline. Returns the
    cleaned plan and what was dropped."""
    v = b.v
    leak_q = {i: val for i, val in base.q.items() if val > 0 and i in v["z"] and v["z"][i].X < 0.5}
    leak_x = {a: val for a, val in base.x.items() if val > 0 and a in v["y"] and v["y"][a].X < 0.5}
    if not leak_q and not leak_x:
        return base, {}
    q = {i: (0.0 if i in leak_q else val) for i, val in base.q.items()}
    x = {a: (0.0 if a in leak_x else val) for a, val in base.x.items()}
    out = dataclasses.replace(base, q=q, x=x, used_options=set(base.used_options) - set(leak_x),
                              used_choices=set(base.used_choices) - set(leak_q))
    return out, {k: d for k, d in (("q", leak_q), ("x", leak_x)) if d}


def plan_from(st1: Stage1, scn: Scenario, smp: Sample, m: gp.Model) -> Plan2:
    """The plan in the first stage's current solution. Worlds, the recourse and the objective are the caller's.
    A promise on an entry with nothing flowing changes nothing and is left out, as pass 1 leaves out idle entries."""
    st = m.Status
    size = {"vars": m.NumVars, "binaries": m.NumBinVars, "constraints": m.NumConstrs}
    if st in (GRB.INFEASIBLE, GRB.INF_OR_UNBD, GRB.UNBOUNDED):
        return Plan2(status="infeasible", size=size, seconds=m.Runtime)
    if m.SolCount == 0:
        return Plan2(status=status_name(st), size=size, seconds=m.Runtime)
    base, leaks = drop_leaks(extract(st1.b, smp.inst_bar), st1.b)
    w = frozenset((key[1], key[2]) for key, var in st1.keys.items()
                  if key[0] == "w" and var.X > 0.5 and key[1] in base.entries)
    try:
        bound, gap = m.ObjBound, m.MIPGap
    except (gp.GurobiError, AttributeError):
        bound, gap = m.ObjVal, 0.0
    extra = {"leaks": leaks} if leaks else {}
    for tag in ("zl", "zc"):
        vals = {key[1]: float(round(var.X)) for key, var in st1.keys.items() if key[0] == tag}
        if vals:
            extra[tag] = vals
    return Plan2(status=status_name(st), objective=m.ObjVal,
                 first_cost=st1.first_cost.getValue(),
                 z_state={key[1]: var.X for key, var in st1.keys.items() if key[0] == "Z"},
                 base=base, w=w,
                 bond={kx: var.X for kx, var in st1.bond.items() if var.X > 1e-9},
                 vnew={kn: var.X for kn, var in st1.vnew.items() if var.X > 1e-9},
                 bound=bound, gap=gap, nodes=float(getattr(m, "NodeCount", 0) or 0), seconds=m.Runtime,
                 size=size, extra=extra)


def first_values(plan: Plan2, scn: Scenario, smp: Sample) -> dict:
    """The plan as first-stage values for the rows: z and y from what the plan uses, w, Z per state, zl."""
    inst = scn.inst
    used_c, used_o = set(plan.base.used_choices), set(plan.base.used_options)
    out = {("z", i): 1.0 if i in used_c else 0.0 for i in inst.choices}
    out.update({("y", a): 1.0 if a in used_o else 0.0 for a in inst.options})
    out.update({("w", k, n): 1.0 if (k, n) in plan.w else 0.0 for k, ns in scn.entry_duties.items() for n in ns})
    out.update({("Z", xi): z for xi, z in plan.z_state.items()})
    out.update({("zl", wid): v for wid, v in plan.extra.get("zl", {}).items()})
    out.update({("zc", wid): v for wid, v in plan.extra.get("zc", {}).items()})
    return out


def ceiling_paid(plan: Plan2, scn: Scenario, wid: int) -> float:
    """D-058: the ceiling a sample world pays (C when its zc is 1, else 0). Sample worlds only: fresh worlds reuse
    ids, so out-of-sample pricing decides the ceiling itself (evaluate.price_plan)."""
    C = scn.settings.ceiling
    return C if C is not None and plan.extra.get("zc", {}).get(wid, 0.0) > 0.5 else 0.0
