"""The extensive form: the first stage and one copy of the second stage per world in one MILP (formulation F§4,
F§6.1; plan Task 8). It is the referee the decomposition is checked against, on samples small enough to hold."""
from __future__ import annotations

import gurobipy as gp
from gurobipy import GRB

from network.pass1.model import TIE_ABS, TIE_REL
from network.pass2.data import PSI_P_HARD, Plan2, Sample, Scenario
from network.pass2.first_stage import Stage1, add_first_stage, ceiling_paid, first_values, plan_from
from network.pass2.rows import Row, objective, world_rows
from network.pass2.world_lp import solve_world


def hard_promises(scn: Scenario, smp: Sample) -> bool:
    """D-053 call 9: promises are hard rows when asked, or when their price would be too large for soft rows."""
    rows = scn.settings.promise_rows
    return rows == "hard" or (rows == "auto" and smp.psi_p > PSI_P_HARD)


def add_world(m: gp.Model, st1: Stage1, rows: list[Row], obj: dict, weight: float, tag: str):
    """One world's copy, its rows tied to the first-stage variables. Its variables carry weight x their price in
    the model's objective; returns the variables and the world's cost Q as an expression."""
    xs: dict = {}
    for r in rows:
        for k in r.terms:
            if k not in xs:
                xs[k] = m.addVar(lb=0.0, obj=weight * obj.get(k, 0.0), name=f"{tag}{k}")
    for r in rows:
        lhs = gp.LinExpr(list(r.terms.values()), [xs[k] for k in r.terms])
        rhs = gp.LinExpr([c for c in r.first.values()], [st1.keys[fk] for fk in r.first])
        rhs.addConstant(r.const)
        m.addLConstr(lhs, GRB.GREATER_EQUAL, rhs, name=f"{tag}{r.key}")
    q = gp.LinExpr([obj[k] for k in xs if obj.get(k, 0.0)], [xs[k] for k in xs if obj.get(k, 0.0)])
    return xs, q


def solve_ef(scn: Scenario, smp: Sample, *, tie_break: bool = False) -> Plan2:
    st = scn.settings
    st1 = add_first_stage(scn, smp)
    m = st1.b.m
    hp = hard_promises(scn, smp)
    m.setObjective(st1.first_cost + st1.cap_cost, GRB.MINIMIZE)
    cvar = st.risk == "cvar"
    if cvar:
        lam, alpha = st.cvar_lambda, st.cvar_alpha
        zeta = m.addVar(lb=-GRB.INFINITY, obj=lam, name="zeta")
    copies = []
    C = st.ceiling
    for w, p in zip(smp.worlds, smp.p):
        rows = world_rows(scn, smp, w, hard_promises=hp)
        xs, q = add_world(m, st1, rows, objective(scn, smp, w), p, f"w{w.id}")
        copies.append((xs, q))
        if cvar:
            zp = m.addVar(lb=0.0, obj=lam * p / (1 - alpha), name=f"zeta+[{w.id}]")
            cap = C * st1.zc[w.id] if C is not None else 0.0
            m.addConstr(zp >= st1.keys[("Z", w.state)] + q + cap - zeta, name=f"cvar[{w.id}]")
    m.Params.TimeLimit = st.time_limit
    m.Params.MIPGap = st.mip_gap
    m.optimize()
    plan = plan_from(st1, scn, smp, m)
    t_star = None
    if plan.status == "optimal" and tie_break and len(smp.worlds) == 1:
        t_star = _earliest(m, scn, copies[0][0])
        plan = _keep_proof(plan_from(st1, scn, smp, m), plan)
    if plan.status == "infeasible" or plan.base is None:
        plan.method = "ef"
        return plan
    plan.method = "ef"
    # D-064: each world's solution is the plan's own LP at the rounded first stage, as Benders' is. The copies above
    # read the binaries as the solver left them, which may sit inside its integrality tolerance (1 - 1e-5) and loosen
    # big-M rows (S1, S2): COB's copies had the robot ready 0.0009 days before the plan's own timeline (A-017).
    plan.extra["mip_objective"] = m.ObjVal
    first = first_values(plan, scn, smp)
    plan.worlds = [solve_world(scn, smp, w, first, hard_promises=hp) for w in smp.worlds]
    for w, ws in zip(smp.worlds, plan.worlds):
        ws.value += ceiling_paid(plan, scn, w.id)
    plan.recourse = sum(p * ws.value for p, ws in zip(smp.p, plan.worlds))
    plan.objective = plan.first_cost + plan.recourse
    if cvar:
        from network.pass2.benders import cvar_of          # benders imports this module
        costs = [plan.z_state[w.state] + ws.value for w, ws in zip(smp.worlds, plan.worlds)]
        plan.objective += lam * cvar_of(costs, smp.p, alpha)
    if t_star is not None:      # the cost objective leaves the ready day anywhere in the tie window (as pass 1)
        plan.worlds[0].t[scn.inst.robot_choice] = t_star
    plan.size = {"vars": m.NumVars, "binaries": m.NumBinVars, "constraints": m.NumConstrs, "worlds": len(smp.worlds)}
    return plan


def _earliest(m: gp.Model, scn: Scenario, xs: dict) -> float:
    """D-043 in the only world: hold the cost at its least, take the earliest robot ready day, then hold that day
    and take the least cost again (as pass 1's tie-break)."""
    tr = xs[("t", scn.inst.robot_choice)]
    z = m.ObjVal
    obj = m.getObjective()
    m.addConstr(obj <= z + TIE_REL * abs(z) + TIE_ABS, name="tie")
    m.setObjective(tr, GRB.MINIMIZE)
    m.optimize()
    t_star = tr.X
    m.addConstr(tr <= t_star + 1e-6 * max(1.0, t_star), name="tie_ready")
    m.setObjective(obj, GRB.MINIMIZE)
    m.optimize()
    return t_star


def _keep_proof(after: Plan2, first: Plan2) -> Plan2:
    """The tie-break's plan with the first solve's proven bound, gap and status, and the work of all solves."""
    after.bound, after.gap, after.status = first.bound, first.gap, first.status
    after.nodes += first.nodes
    after.seconds += first.seconds
    return after
