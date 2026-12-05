import pytest

from network.pass1.model import solve
from network.pass2.data import Settings2
from network.pass2.extensive import solve_ef
from network.pass2.recompute2 import verify_world
from network.pass2.sampler import typical_sample
from network.pass2.scenario import build_scenario
from network.pass2.tests.brute2 import brute2
from network.pass2.tests.toy2 import chain, toy_sample, toy_world_tables

# toy_sample(scn) (added to toy2.py in this task): the four hand-set worlds
#   T0: ocean 30 pre 0, Q 14 | T0: ocean 40 pre 10, Q 14 | T1: ocean 35 pre 0, Q 14 | T1: ocean 55 pre 10, Q 20,
#   the last with surge {"CN>US": 1.3} (its ocean runs past days_bad 40)
# air 5 days in each; equal weights within a state.


@pytest.mark.parametrize("psi", [0.0, 1.0, 5.0, 50.0, 500.0])
@pytest.mark.parametrize("budget", [None, 1_060.0, 1_150.0, 2_000.0])   # 1,060: expediting capped, air over B;
                                                                         # 1,150: the plan switches to air
@pytest.mark.parametrize("growth", [1.0, 1.65])
def test_extensive_form_equals_brute_force(psi, budget, growth):
    t, inst = chain(deadline=60, budget=budget)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef", growth=growth))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    value, mode, promises = brute2(s, smp)
    assert plan.objective == pytest.approx(value, rel=1e-6)
    assert all(verify_world(s, smp, plan, w, ws) == [] for w, ws in zip(smp.worlds, plan.worlds))


def test_world_costs_are_the_plans_own_when_a_binary_sits_inside_the_integrality_tolerance(monkeypatch):
    # D-064 (A-017): COB at a 5% ceiling: first-stage binaries a hair under 1, inside the solver's integrality
    # tolerance, loosened big-M timeline rows (S1, S2), so the extensive form's world copies had the robot ready
    # 0.0009 days before the plan's own timeline. Here capacities are roomy (as on the real data) and every used
    # binary may sit anywhere in [0.99, 1] after the solve, so the toy shows it in days.
    import dataclasses

    import gurobipy as gp
    from gurobipy import GRB

    from network.pass2 import extensive
    held = {}
    real_first = extensive.add_first_stage

    def spy(*a, **k):
        held["st1"] = real_first(*a, **k)
        return held["st1"]

    orig = gp.Model.optimize

    def nudged(self, *a, **k):
        orig(self, *a, **k)
        st1 = held.get("st1")
        if st1 is None or self is not st1.b.m or self.SolCount == 0:
            return
        bins = [v for v in self.getVars() if v.VType == GRB.BINARY]
        on = {v.index: round(v.X) for v in bins}
        for v in bins:
            v.VType = GRB.CONTINUOUS
            v.LB, v.UB = (0.99, 1.0) if on[v.index] == 1 else (on[v.index], on[v.index])
        orig(self, *a, **k)

    monkeypatch.setattr(extensive, "add_first_stage", spy)
    monkeypatch.setattr(gp.Model, "optimize", nudged)
    t, inst = chain(deadline=40)
    inst.choices.update({i: dataclasses.replace(c, ubar=10 * c.ubar) for i, c in inst.choices.items()})
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=500.0, method="ef"))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    assert plan.base is not None and plan.base.used_options
    assert all(verify_world(s, smp, plan, w, ws) == [] for w, ws in zip(smp.worlds, plan.worlds))
    assert plan.recourse == pytest.approx(sum(p * ws.value for p, ws in zip(smp.p, plan.worlds)))
    assert plan.objective == pytest.approx(plan.first_cost + plan.recourse)


def test_promise_only_on_a_used_entry():
    t, inst = chain(deadline=60)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=50.0, method="ef"))
    plan = solve_ef(s, toy_sample(s))
    assert all(k in plan.base.entries for k, _ in plan.w)


def test_every_import_mode_makes_no_promises():
    t, inst = chain(deadline=60)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=50.0, method="ef", duty_mode="every_import"))
    assert solve_ef(s, toy_sample(s)).w == frozenset()


def test_one_typical_world_reproduces_pass1():                 # F§9 item 1 on the toy
    t, inst = chain(deadline=60, budget=2_000.0)
    s = build_scenario(inst, t, toy_world_tables(duties=False),
                       Settings2(psi=0.0, method="ef", deadline_mode="hard", expedite="off"), today=True)
    plan, p1 = solve_ef(s, typical_sample(s), tie_break=True), solve(inst)
    assert plan.objective == pytest.approx(p1.cost) and plan.worlds[0].t[inst.robot_choice] == pytest.approx(p1.ready)


def test_hard_and_soft_promise_rows_agree():                  # Review Focus 3
    t, inst = chain(deadline=60)
    for rows in ("soft", "hard"):
        s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=50.0, method="ef", promise_rows=rows))
        assert solve_ef(s, toy_sample(s)).objective == pytest.approx(brute2(s, toy_sample(s))[0])


def late_share(deadline, psi, mode):
    t, inst = chain(deadline=deadline)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef", deadline_mode=mode,
                                                              eps=0.25 if mode == "chance" else None))
    smp = toy_sample(s)
    return sum(p for p, w in zip(smp.p, solve_ef(s, smp).worlds) if w.late > 1e-6)


@pytest.mark.parametrize("deadline, psi", [(50, 5.0), (60, 0.0)])
def test_chance_mode_limits_late_probability(deadline, psi):
    assert late_share(deadline, psi, "chance") <= 0.25 + 1e-9


def test_chance_limit_binds_where_the_penalty_plan_is_late_more_often():   # D = 60, psi 0: half the worlds late
    assert late_share(60, 0.0, "penalty") == pytest.approx(0.5) and late_share(60, 0.0, "chance") == pytest.approx(0.25)


def test_cvar_adds_the_tail():
    t, inst = chain(deadline=60)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=5.0, method="ef", risk="cvar", cvar_lambda=1.0,
                                                              cvar_alpha=0.5))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    costs = [plan.z_state[w.state] + ws.value for w, ws in zip(smp.worlds, plan.worlds)]   # growth 1.65 by default
    mean = sum(p * c for p, c in zip(smp.p, costs))
    order = sorted(zip(costs, smp.p), reverse=True)           # CVaR at 0.5: mean of the worst half by weight
    tail, left = 0.0, 0.5
    for c, p in order:
        take = min(p, left)
        tail += take * c
        left -= take
    assert plan.objective == pytest.approx(mean + tail / 0.5, rel=1e-6)


# The late ceiling (D-058): a world's late cost stops at late_cap (here psi x cap_days); past it no day is bought back.
@pytest.mark.parametrize("psi", [5.0, 50.0, 500.0])
@pytest.mark.parametrize("budget", [None, 1_150.0, 2_000.0])
@pytest.mark.parametrize("cap_days", [0.5, 3.0, 20.0])
@pytest.mark.parametrize("growth", [1.0, 1.65])
def test_extensive_form_with_a_late_ceiling_equals_brute_force(psi, budget, cap_days, growth):
    t, inst = chain(deadline=50, budget=budget)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef", growth=growth,
                                                              late_cap=psi * cap_days))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    assert plan.objective == pytest.approx(brute2(s, smp)[0], rel=1e-6)
    assert all(verify_world(s, smp, plan, w, ws) == [] for w, ws in zip(smp.worlds, plan.worlds))


def test_a_world_past_the_ceiling_costs_the_ceiling_and_buys_no_days():
    t, inst = chain(deadline=40)          # by air, worlds 0-2 are on time and world 3 is 5 days late
    s = build_scenario(inst, t, toy_world_tables(duties=False), Settings2(psi=500.0, method="ef", growth=1.0,
                                                                         late_cap=500.0))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    hit = [ws for w, ws in zip(smp.worlds, plan.worlds) if plan.extra["zc"][w.id] > 0.5]
    assert hit and all(ws.late > 1.0 and ws.e == {} and ws.value == pytest.approx(500.0) for ws in hit)
