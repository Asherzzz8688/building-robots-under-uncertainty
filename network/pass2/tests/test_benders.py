import pytest

from network.pass2.benders import solve_benders
from network.pass2.data import Settings2
from network.pass2.extensive import solve_ef
from network.pass2.sampler import draw_sample, typical_sample
from network.pass2.scenario import build_scenario
from network.pass2.tests.toy2 import chain, toy_sample, toy_world_tables

CASES = [dict(psi=p) for p in (0.0, 5.0, 50.0, 500.0)] + [
    dict(psi=50.0, deadline_mode="hard"), dict(psi=5.0, deadline_mode="chance", eps=0.25),
    dict(psi=50.0, duty_mode="every_import"), dict(psi=50.0, promise_rows="hard"),
    dict(psi=50.0, avg_blocks=False), dict(psi=50.0, path_cuts=False), dict(psi=50.0, expedite="straight"),
    dict(psi=50.0, growth=1.0), dict(psi=50.0, surge=False),
    dict(psi=5.0, risk="cvar", cvar_lambda=1.0, cvar_alpha=0.5),
    dict(psi=50.0, late_cap=150.0), dict(psi=500.0, late_cap=500.0),             # the late ceiling (D-058)
    dict(psi=500.0, late_cap=500.0, avg_blocks=False), dict(psi=500.0, late_cap=500.0, path_cuts=False),
    dict(psi=50.0, late_cap=150.0, growth=1.65), dict(psi=500.0, late_cap=500.0, surge=False),
    dict(psi=50.0, late_cap=100.0, risk="cvar", cvar_lambda=1.0, cvar_alpha=0.5)]


@pytest.mark.parametrize("kw", CASES)
def test_benders_equals_extensive_form(kw):
    t, inst = chain(deadline=50, budget=2_000.0)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(**kw))
    smp = toy_sample(s)
    assert solve_benders(s, smp).objective == pytest.approx(solve_ef(s, smp).objective, rel=1e-6)


def test_benders_on_drawn_worlds():
    t, inst = chain(deadline=50, budget=2_000.0)
    wt = toy_world_tables()
    s = build_scenario(inst, t, wt, Settings2(psi=20.0))
    smp = draw_sample(s, wt, 30, 3)
    assert solve_benders(s, smp).objective == pytest.approx(solve_ef(s, smp).objective, rel=1e-6)


@pytest.mark.parametrize("cap_days", [1.0, 5.0])
def test_benders_on_drawn_worlds_with_a_late_ceiling(cap_days):
    t, inst = chain(deadline=45, budget=2_000.0)
    wt = toy_world_tables()
    s = build_scenario(inst, t, wt, Settings2(psi=200.0, late_cap=200.0 * cap_days))
    smp = draw_sample(s, wt, 30, 3)
    ef = solve_ef(s, smp)
    assert any(v > 0.5 for v in ef.extra["zc"].values())
    assert solve_benders(s, smp).objective == pytest.approx(ef.objective, rel=1e-6)


def test_psi_zero_adds_no_path_cut():                          # Review Focus 5 (no duties: no promise to keep)
    t, inst = chain(deadline=50)
    s = build_scenario(inst, t, toy_world_tables(duties=False), Settings2(psi=0.0))
    plan = solve_benders(s, toy_sample(s))
    assert plan.cuts["path"] == 0 and all(w.e == {} or max(w.e.values()) <= 1e-9 for w in plan.worlds)


def test_one_world_needs_no_cut():                              # F§9 item 4: one world is its own average
    t, inst = chain(deadline=50)
    s = build_scenario(inst, t, toy_world_tables(duties=False), Settings2(psi=50.0), today=True)
    smp = typical_sample(s)
    assert solve_benders(s, smp, cuts_off=True).objective == pytest.approx(solve_ef(s, smp).objective)


@pytest.mark.parametrize("kw", CASES)
def test_benders_equals_extensive_form_when_the_budget_binds(kw):
    """B = $1,060: air is over the budget, ocean's expediting is capped, and the hard, chance, every-import and
    hard-promise cases have no plan; Benders must agree with the extensive form on each, including "infeasible"."""
    t, inst = chain(deadline=50, budget=1_060.0)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(**kw))
    smp = toy_sample(s)
    b, ef = solve_benders(s, smp), solve_ef(s, smp)
    assert b.status == ef.status
    if ef.status == "optimal":
        assert b.objective == pytest.approx(ef.objective, rel=1e-6)
