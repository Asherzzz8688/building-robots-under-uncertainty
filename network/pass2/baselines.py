"""Baselines the stochastic plan is compared with (formulation F§7; plan Task 11): the average-world plan (EV),
perfect foresight (WS), pass 1's plan, and the robust plan that stays on time through Γ bad-case slips."""
from __future__ import annotations

import dataclasses

import gurobipy as gp
from gurobipy import GRB

from network.pass1.model import solve
from network.pass2.benders import solve_benders
from network.pass2.data import Plan2, Sample, Scenario, World
from network.pass2.extensive import solve_ef
from network.pass2.first_stage import add_first_stage, plan_from
from network.pass2.sampler import _slowest, _topo, typical_sample


def solve_ev(scn: Scenario, smp: Sample) -> Plan2:
    """The master with its average-world blocks and no world estimates: EV is its objective (F§7)."""
    s = dataclasses.replace(scn, settings=dataclasses.replace(scn.settings, avg_blocks=True))
    plan = solve_benders(s, smp, cuts_off=True)
    plan.method = "ev"
    return plan


def wait_and_see(scn: Scenario, smp: Sample) -> tuple[float, list[float]]:
    """Each world with perfect foresight: its own extensive form, in its own state only (the state's cost Z and
    budget row), on a one-world sample that keeps the full sample's H, M, M^p, ψ^p, day prices and inst_bar.
    Chance mode is solved as penalty mode: one world cannot hold a share of late worlds, and dropping the chance
    row only lowers WS, so WS <= RP still holds."""
    st = scn.settings
    if st.deadline_mode == "chance":
        st = dataclasses.replace(st, deadline_mode="penalty", eps=None)
    values = []
    for w in smp.worlds:
        s = dataclasses.replace(scn, settings=st, states={w.state: 1.0})
        one = dataclasses.replace(smp, worlds=[w], p=[1.0])
        plan = solve_ef(s, one)
        values.append(plan.objective if plan.status == "optimal" else float("inf"))
    return sum(p * v for p, v in zip(smp.p, values)), values


def pass1_plan(scn: Scenario) -> Plan2:
    """Pass 1's plan held fixed, with no promises. Its cost in each tariff state follows F§4: the pass-1 cost less
    today's bond, plus the state's bond and new duty on every entry it uses (V_new = the entry's whole value)."""
    inst = scn.inst
    sol = solve(inst)
    if sol.status not in ("optimal", "time_limit") or sol.cost is None:
        return Plan2(status=sol.status, method="pass1")
    fees = inst.fees
    zbase = sol.cost - sum(sol.bond.values())
    z_state, bond = {}, {}
    for xi in scn.states:
        tot = zbase
        for k in sol.entries:
            opts = [a for a in sol.used_options if inst.options[a].entry == k]
            value = sum(inst.choices[inst.options[a].src].vhat * sol.x[a] for a in opts)
            duty = sum((1 + inst.options[a].theta) * inst.choices[inst.options[a].src].vhat * sol.x[a] for a in opts)
            new = sum(scn.theta_new.get((k, n, xi), 0.0) * value for n in scn.entry_duties.get(k, ()))
            bond[k, xi] = max(fees.bond_min, fees.bond_rate * (duty + new))
            tot += bond[k, xi] + new
        z_state[xi] = tot
    return Plan2(status=sol.status, objective=float("nan"), first_cost=sum(P * z_state[xi] for xi, P in scn.states.items()),
                 z_state=z_state, base=sol, w=frozenset(), bond=bond, method="pass1",
                 extra={"bond_today": dict(sol.bond), "ready": sol.ready})


def robust_gamma(scn: Scenario, gamma: int) -> Plan2:
    """F§7: on time whenever at most Γ lanes or quotes go to their bad case; cost Σ P Z at the mean duty, which is also
    where the budget is checked (D-060; extra["over_budget"] names the states whose cost runs past it); no promises
    and no expediting. One timeline copy per number of slips used so far, l = 0..Γ. When no plan fits, says
    whether the budget or the deadline broke it (review finding 6): extra["why"] and extra["why_text"]."""
    plan = _robust(scn, gamma)
    B, D = scn.inst.budget, scn.inst.deadline
    if plan.status != "infeasible":
        if B is not None and plan.base is not None:
            plan.extra["over_budget"] = {xi: z - B for xi, z in plan.z_state.items() if z > B + 1e-6}
        return plan
    free = _robust(dataclasses.replace(scn, inst=scn.inst.with_(budget=None)), gamma) if B is not None else None
    if free is not None and free.base is not None:
        plan.extra.update(why="budget", why_text=(
            f"the budget: plans on time with {gamma} bad case(s) exist, but none fits the budget of ${B:,.0f} at the "
            f"mean duty (D-060); the cheapest costs ${free.first_cost:,.0f} on average ("
            + ", ".join(f"${z:,.0f} in {xi}" for xi, z in free.z_state.items()) + ")"))
    else:
        plan.extra.update(why="deadline", why_text=(
            f"the deadline: no plan reaches the robot by day {D:g} when {gamma} lane(s) or quote(s) go to their bad "
            "case" + (", even without the budget" if B is not None else "")))
    return plan


def _robust(scn: Scenario, gamma: int) -> Plan2:
    inst = scn.inst
    if inst.deadline is None:
        raise ValueError("the robust model needs a deadline")
    st = dataclasses.replace(scn.settings, deadline_mode="penalty", eps=None)
    # D-060: no promises here, so the budget is checked once, at the mean duty (sum P Z <= B), not in every state
    s = dataclasses.replace(scn, settings=st, inst=inst.with_(budget=None))
    smp = typical_sample(s)
    st1 = add_first_stage(s, smp)
    m = st1.b.m
    if inst.budget is not None:
        m.addConstr(st1.first_cost <= inst.budget, name="budget_at_mean_duty")
    for key, var in st1.keys.items():
        if key[0] == "w":
            var.ub = 0.0
    bad = World(id=-2, state="BAD", tau=dict(scn.tau_bad), pre={}, quote=dict(scn.q_bad), ebar={})
    Hp = _slowest(inst, bad, _topo(inst))
    ch, op = inst.choices, inst.options
    z = {i: st1.keys[("z", i)] for i in ch}
    y = {a: st1.keys[("y", a)] for a in op}
    t = [{i: m.addVar(lb=0.0, ub=Hp, name=f"t[{l}][{i}]") for i in ch} for l in range(gamma + 1)]
    for l in range(gamma + 1):
        for i, c in ch.items():
            if c.path == "T":
                m.addConstr(t[l][i] >= c.ready * z[i])
                if l < gamma:
                    m.addConstr(t[l + 1][i] >= scn.q_bad[i] * z[i])
            if l < gamma:
                m.addConstr(t[l + 1][i] >= t[l][i])
        for a, o in op.items():
            mj = ch[o.dst].ready
            M = Hp + scn.tau_bad[a] + mj
            m.addConstr(t[l][o.dst] >= t[l][o.src] + o.days + mj - M * (1 - y[a]))
            if l < gamma:
                m.addConstr(t[l + 1][o.dst] >= t[l][o.src] + scn.tau_bad[a] + mj - M * (1 - y[a]))
    m.addConstr(t[gamma][inst.robot_choice] <= inst.deadline, name="robust_deadline")
    m.setObjective(st1.first_cost, GRB.MINIMIZE)
    m.Params.TimeLimit = st.time_limit
    m.Params.MIPGap = st.mip_gap
    m.optimize()
    plan = plan_from(st1, s, smp, m)
    plan.method = f"robust_gamma_{gamma}"
    return plan


def robust_sweep(scn: Scenario, gmax: int = 10) -> list[tuple[int, Plan2]]:
    """Γ = 0, 1, ...: stops after the first infeasible Γ (kept in the list), once the plan is unchanged for two
    steps, or at gmax."""
    out: list[tuple[int, Plan2]] = []
    same = 0
    for g in range(gmax + 1):
        plan = robust_gamma(scn, g)
        out.append((g, plan))
        if plan.base is None:
            break
        if len(out) > 1 and out[-2][1].base is not None and _key(out[-2][1]) == _key(plan):
            same += 1
            if same >= 2:
                break
        else:
            same = 0
    return out


def _key(plan: Plan2) -> tuple:
    return frozenset(plan.base.used_options), round(plan.objective, 6)
