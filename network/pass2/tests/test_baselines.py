import pytest

from network.pass2.baselines import pass1_plan, robust_gamma, solve_ev, wait_and_see
from network.pass2.data import Settings2
from network.pass2.evaluate import in_sample
from network.pass2.extensive import solve_ef
from network.pass2.scenario import build_scenario
from network.pass2.tests.toy2 import chain, opt, toy_sample, toy_world_tables


@pytest.mark.parametrize("psi", [5.0, 50.0, 500.0])
def test_bounds_in_order(psi):                                  # F§9 item 4
    t, inst = chain(deadline=50)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef"))
    smp = toy_sample(s)
    rp = solve_ef(s, smp).objective
    ev_plan = solve_ev(s, smp)
    ws, _ = wait_and_see(s, smp)
    assert ev_plan.objective <= rp + 1e-6 <= in_sample(s, smp, ev_plan) + 2e-6
    assert ws <= rp + 1e-6


def test_robust_gamma_moves_to_air():
    t, inst = chain()
    Q, mA, mr = (inst.choices[i].ready for i in ("B.CN|T", "A.OWN.BAY-AREA|C", inst.robot_choice))
    s = build_scenario(inst.with_(deadline=Q + 35 + mA + mr), t, toy_world_tables(), Settings2(psi=0.0))
    assert opt(s.inst, "B.CN", "ocean") in robust_gamma(s, 0).base.used_options   # 30 days fit
    assert opt(s.inst, "B.CN", "air") in robust_gamma(s, 1).base.used_options     # one slip (quote +21 or ocean +10) does not


def test_pass1_plan_is_pass1():
    from network.pass1.model import solve
    t, inst = chain(deadline=60)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=5.0))
    assert pass1_plan(s).base.cost == pytest.approx(solve(inst).cost) and pass1_plan(s).w == frozenset()


def test_robust_gamma_checks_the_budget_at_the_mean_duty():                 # D-060 (decision 5)
    """The robust model makes no promises, so it checks B against its cost at the mean duty, sum P Z: the cheapest
    on-time plan costs $1,020 in T0 and $1,320 in T1, $1,170 on average, which fits B = $1,200. It says where the
    state's cost runs past B."""
    t, inst = chain(deadline=150, budget=1_200.0)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=0.0))
    plan = robust_gamma(s, 0)
    assert plan.status == "optimal" and plan.first_cost == pytest.approx(1_170.0)
    assert plan.extra["over_budget"] == {"T1": pytest.approx(120.0)}


def test_robust_gamma_says_the_budget_broke_it():                       # review finding 6, D-060
    """B = $1,060 is below the cheapest on-time plan's mean cost ($1,170), though a plan is on time at the bad-case
    days without the budget."""
    t, inst = chain(deadline=150, budget=1_060.0)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=0.0))
    plan = robust_gamma(s, 0)
    assert plan.status == "infeasible" and plan.extra["why"] == "budget"
    assert "$1,170" in plan.extra["why_text"] and "$1,060" in plan.extra["why_text"]
    assert "mean duty" in plan.extra["why_text"]


def test_robust_gamma_says_the_deadline_broke_it():
    t, inst = chain(deadline=10, budget=1e6)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=0.0))
    plan = robust_gamma(s, 0)
    assert plan.status == "infeasible" and plan.extra["why"] == "deadline" and "day 10" in plan.extra["why_text"]


def test_report_says_why_a_robust_gamma_has_no_plan(tmp_path):
    import json
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary, write_results
    t, inst = chain(deadline=150, budget=1_060.0)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=5.0, method="ef"))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    r0 = robust_gamma(s, 0)
    run = dict(scn=s, smp=smp, plan=plan, priced=price_plan(s, plan, smp.worlds, smp.p), request={}, problems=[],
               robust=[(0, r0, None)])
    assert r0.extra["why_text"] in summary(run)
    write_results(tmp_path, run)
    assert json.loads((tmp_path / "comparisons.json").read_text())["robust"][0]["why"] == "budget"
