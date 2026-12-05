"""Branch-and-Benders-cut: the first stage in one branch-and-bound tree, each world's cost estimated by a variable
qhat and raised by lazy cuts from the world LPs at every incumbent (formulation F§6.2–F§6.3, F§8; plan Task 9).

Master: the first stage, qhat[w] >= 0, min sum P Z + sum p qhat (plus CVaR on Z + qhat), and one average-world
block per tariff state (Jensen, F§6.3 item 1). At each incumbent, per world: the LP on the plan's used options; an
optimality cut when qhat is below the LP's value, a feasibility cut when the LP has no solution (hard or chance
mode, hard promises), and a critical-path cut Phi * (sum_P y - |P| + 1) once per world and path (F§6.3 item 2).
"""
from __future__ import annotations

import time

import gurobipy as gp
from gurobipy import GRB

from network.pass2.data import Plan2, Sample, Scenario
from network.pass2.extensive import add_world, hard_promises
from network.pass2.first_stage import add_first_stage, ceiling_paid, first_values, plan_from
from network.pass2.rows import objective, world_rows
from network.pass2.sampler import average_world
from network.pass2.world_lp import critical_path, cut, feas_cut, phi, plan_scope, solve_rows, solve_world

BINARY_KEYS = ("z", "y", "w", "zl", "zc")
# Task 15 pilot: on HUM N10 D144 at growth 1.65 (cut scale ~1.5e10) the lazy-cut master closed above the true SAA
# optimum while every cut held there. Final review check (results/pass2/pilot/benders_scale_check.jsonl): at growth 1
# with psi x1, x10, x100 (scale 3e6 to 4e8) Benders matched the extensive form in 6 of 6 solves; at x1000 (3e9) it
# missed once. Benders runs only up to the largest scale checked.
BENDERS_SCALE_MAX = 4e8


def cut_scale(scn: Scenario, smp: Sample) -> float:
    """The largest coefficient a cut can carry: the dearest late day's price times the largest big-M of S2 (a
    critical option's y carries v_a M_a, F§6.2), and the soft-promise price times S5's big-M."""
    s = max(smp.late, default=0.0) * max(smp.M.values(), default=0.0) if scn.settings.deadline_mode != "hard" else 0.0
    if smp.psi_p and not hard_promises(scn, smp):
        s = max(s, smp.psi_p * max(smp.Mp.values(), default=0.0))
    return s


def cvar_of(costs: list[float], p: list[float], alpha: float) -> float:
    """Rockafellar–Uryasev: min over zeta of zeta + sum p (c - zeta)+ / (1 - alpha), read at the costs."""
    return min(z + sum(q * max(0.0, c - z) for c, q in zip(costs, p)) / (1 - alpha) for z in costs)


def solve_benders(scn: Scenario, smp: Sample, *, cuts_off: bool = False) -> Plan2:
    """cuts_off: the master alone (first stage and average-world blocks), as the EV problem uses it; the plan's
    objective is then the master's value. Otherwise it is the plan's value recomputed from the world LPs."""
    st = scn.settings
    t0 = time.perf_counter()
    st1 = add_first_stage(scn, smp)
    m = st1.b.m
    hp = hard_promises(scn, smp)
    m.setObjective(st1.first_cost + st1.cap_cost, GRB.MINIMIZE)
    qhat = {w.id: m.addVar(lb=0.0, obj=p, name=f"qhat[{w.id}]") for w, p in zip(smp.worlds, smp.p)}
    C = st.ceiling
    cvar = st.risk == "cvar"
    if cvar:
        lam, alpha = st.cvar_lambda, st.cvar_alpha
        zeta = m.addVar(lb=-GRB.INFINITY, obj=lam, name="zeta")
        for w, p in zip(smp.worlds, smp.p):
            zp = m.addVar(lb=0.0, obj=lam * p / (1 - alpha), name=f"zeta+[{w.id}]")
            cap = C * st1.zc[w.id] if C is not None else 0.0
            m.addConstr(zp >= st1.keys[("Z", w.state)] + qhat[w.id] + cap - zeta, name=f"cvar[{w.id}]")
    if st.avg_blocks:
        _add_blocks(m, st1, scn, smp, qhat, hp)

    counts = {"optimality": 0, "feasibility": 0, "path": 0}
    fkeys = list(st1.keys)
    fvars = [st1.keys[k] for k in fkeys]
    wids = [w.id for w in smp.worlds]
    qvars = [qhat[i] for i in wids]
    use_path = st.path_cuts and smp.late[0] > 0 and st.deadline_mode != "hard"
    seen: set = set()

    def expr(c0: float, cf: dict) -> gp.LinExpr:
        e = gp.LinExpr(list(cf.values()), [st1.keys[k] for k in cf])
        e.addConstant(c0)
        return e

    def callback(model, where):
        if where != GRB.Callback.MIPSOL:
            return
        first = {k: (float(round(v)) if k[0] in BINARY_KEYS else v)
                 for k, v in zip(fkeys, model.cbGetSolution(fvars))}
        qv = dict(zip(wids, model.cbGetSolution(qvars)))
        used, promised = plan_scope(first)
        for w in smp.worlds:
            rows = world_rows(scn, smp, w, used=used, promised=promised, hard_promises=hp)
            sol = solve_rows(scn, smp, w, rows, first)
            if sol.status == "infeasible":
                model.cbLazy(expr(*feas_cut(rows, sol.farkas)) <= 0)
                counts["feasibility"] += 1
                continue
            if qv[w.id] < sol.value - 1e-6 * max(1.0, abs(sol.value)):
                model.cbLazy(qhat[w.id] >= expr(*cut(rows, sol.duals)))
                counts["optimality"] += 1
            if use_path:
                path = critical_path(scn, w, sol, rows)
                if path and (w.id, tuple(path)) not in seen:
                    seen.add((w.id, tuple(path)))
                    ph = phi(scn, smp, w, path)
                    if ph > 1e-9:
                        ys = gp.quicksum(st1.keys[("y", a)] for a in path)
                        if C is not None:        # D-058: a world at its ceiling owes nothing for lateness here
                            ys = ys - st1.zc[w.id]
                        model.cbLazy(qhat[w.id] >= ph * (ys - len(path) + 1))
                        counts["path"] += 1

    m.Params.TimeLimit = st.time_limit
    m.Params.MIPGap = st.mip_gap
    if cuts_off:
        m.optimize()
    else:
        m.Params.LazyConstraints = 1
        m.optimize(callback)
    plan = plan_from(st1, scn, smp, m)
    plan.method, plan.cuts = "benders", dict(counts)
    plan.seconds = time.perf_counter() - t0
    if plan.base is None:
        return plan
    first = first_values(plan, scn, smp)
    plan.worlds = [solve_world(scn, smp, w, first, hard_promises=hp) for w in smp.worlds]
    for w, ws in zip(smp.worlds, plan.worlds):
        ws.value += ceiling_paid(plan, scn, w.id)
    master = m.ObjVal
    plan.extra["master_objective"] = master
    if cuts_off:
        plan.recourse = sum(p * (qhat[w.id].X + ceiling_paid(plan, scn, w.id)) for w, p in zip(smp.worlds, smp.p))
        return plan
    plan.recourse = sum(p * ws.value for p, ws in zip(smp.p, plan.worlds))
    plan.objective = plan.first_cost + plan.recourse
    if cvar:
        costs = [plan.z_state[w.state] + ws.value for w, ws in zip(smp.worlds, plan.worlds)]
        plan.objective += st.cvar_lambda * cvar_of(costs, smp.p, st.cvar_alpha)
    plan.gap = abs(plan.objective - plan.bound) / max(1.0, abs(plan.objective))
    return plan


def _add_blocks(m, st1, scn: Scenario, smp: Sample, qhat: dict, hp: bool) -> None:
    """F§6.3 item 1: per tariff state, the average world's copy (no surge: the lowest prices any world has) and
    sum_{w in state} p qhat >= (the state's weight) x (the block's cost). Chance mode: the block drops its
    late-or-not row, which only lowers the block's cost, so the bound stays valid."""
    for xi in scn.states:
        ws = [(w, p) for w, p in zip(smp.worlds, smp.p) if w.state == xi]
        if not ws:
            continue
        wa = average_world(smp, xi)
        rows = [r for r in world_rows(scn, smp, wa, hard_promises=hp) if r.kind != "CH"]
        tot = sum(p for _, p in ws)
        for r in rows:
            # D-058: the block's late row frees the state's weighted share of worlds at their ceiling; the value of
            # an LP is convex in its right-hand side, so the block stays below the state's mean cost (Jensen)
            c = r.first.pop(("zc", wa.id), None)
            if c is not None:
                r.first.update({("zc", w.id): c * p / tot for w, p in ws})
        _, q = add_world(m, st1, rows, objective(scn, smp, wa), 0.0, f"avg[{xi}]")
        m.addConstr(gp.quicksum(p * qhat[w.id] for w, p in ws) >= sum(p for _, p in ws) * q, name=f"jensen[{xi}]")
