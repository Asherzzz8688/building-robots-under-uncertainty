import pytest

from network.pass2.data import Settings2, World
from network.pass2.evaluate import in_sample, price_plan
from network.pass2.extensive import solve_ef
from network.pass2.scenario import bounds, build_scenario
from network.pass2.tests.toy2 import chain, opt, plan_on, toy_sample, toy_world_tables


def scn(psi=5.0):
    t, inst = chain(deadline=60)
    return build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef"))


def world(s, state, tau_ocean, pre, q=14.0):
    oc = opt(s.inst, "B.CN", "ocean")
    tau = {a: o.days for a, o in s.inst.options.items()} | {oc: tau_ocean}
    return World(0, state, tau, {oc: pre}, {"B.CN|T": q}, {(oc, k): v for k, v in bounds(s, oc, pre).items()})


def test_unpromised_entry_that_arrives_in_time_pays_no_new_duty():
    s = scn()
    pr = price_plan(s, plan_on(s, "air"), [world(s, "T1", 30, 0)], [1.0])   # air arrives day 19 < 40
    assert pr.duty_new_mean == 0.0


def test_late_arrival_pays_the_real_duty():
    s = scn(psi=0.0)        # at psi 5 the LP buys back the 4 late days and the goods arrive on day 40, not after it
    pr = price_plan(s, plan_on(s, "ocean"), [world(s, "T1", 30, 0)], [1.0])  # ocean arrives day 44: D1 yes, D2 no
    vx = s.inst.choices["B.CN|T"].vhat * 10
    assert pr.duty_new_mean == pytest.approx(0.10 * vx)


def test_unkeepable_promise_is_dropped_and_charged():
    s = scn()
    k = s.inst.options[opt(s.inst, "B.CN", "ocean")].entry
    plan = plan_on(s, "ocean")
    plan.w = frozenset({(k, "D1")})
    pr = price_plan(s, plan, [world(s, "T1", 80, 0)], [1.0])              # arrival 94: needs 54 days, at most 26.5 can be bought
    assert pr.broken == 1 and pr.duty_new_mean > 0


def test_in_sample_value_of_the_optimum_is_its_objective():
    s = scn()
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    assert in_sample(s, smp, plan) == pytest.approx(plan.objective, rel=1e-6)


@pytest.mark.parametrize("psi, growth", [(0.0, 1.65), (5.0, 1.65), (50.0, 1.0)])
def test_priced_on_its_own_worlds_the_optimum_costs_its_objective(psi, growth):
    """Every promise of the toy optimum is kept, so the duty the model counts is the duty really paid (A-013)."""
    t, inst = chain(deadline=60)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef", growth=growth))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    pr = price_plan(s, plan, smp.worlds, smp.p)
    assert pr.broken == 0 and pr.mean == pytest.approx(plan.objective, rel=1e-9)


def test_a_plan_over_budget_in_a_state_is_priced_without_expediting_and_says_so():
    # Task 15: pass 1's HUM plan costs more than B in four tariff states; pricing it crashed (S6's right side < 0)
    t, inst = chain(deadline=60, budget=1e6)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=1e4, method="ef"))
    plan = plan_on(s, "ocean")
    plan.z_state = {xi: 1e5 for xi in s.states}
    ok = price_plan(s, plan, [world(s, "T1", 80, 0)], [1.0])
    assert ok.expedite_mean > 0 and ok.over_budget == {}
    plan.z_state = {xi: (2e6 if xi == "T1" else 1e5) for xi in s.states}
    over = price_plan(s, plan, [world(s, "T1", 80, 0)], [1.0])
    assert over.expedite_mean == 0.0 and over.over_budget == {"T1": pytest.approx(1e6)}
    assert over.late_mean > ok.late_mean


def test_report_says_where_pass1s_plan_breaks_the_budget(tmp_path):
    import json
    from network.pass2.report import summary, write_results
    t, inst = chain(deadline=60, budget=1e6)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=1e4, method="ef"))
    smp = toy_sample(s)
    rp = solve_ef(s, smp)
    p1 = plan_on(s, "ocean")
    p1.z_state = {xi: (2e6 if xi == "T1" else 1e5) for xi in s.states}
    worlds = [world(s, "T1", 80, 0)]
    run = dict(scn=s, smp=smp, plan=rp, priced=price_plan(s, rp, worlds, [1.0]), request={}, pass1=p1,
               pass1_priced=price_plan(s, p1, worlds, [1.0]))
    text = summary(run)
    assert "over the budget" in text and "T1" in text and "$1,000,000" in text
    write_results(tmp_path, run)
    assert json.loads((tmp_path / "comparisons.json").read_text())["pass1"]["over_budget"] == {"T1": 1e6}


def test_summary_prices_both_plans_in_sample_under_one_rule():
    from network.pass2.report import summary
    s = scn(psi=5.0)
    smp = toy_sample(s)
    rp = solve_ef(s, smp)
    worlds = [world(s, "T1", 30, 0)]
    pr = price_plan(s, rp, worlds, [1.0])
    run = dict(scn=s, smp=smp, plan=rp, priced=pr, request={}, ev=rp, eev_in=123_456.0, rp_in=120_000.0, eev_out=pr)
    text = summary(run)
    assert "$120,000" in text and "$123,456" in text and "a broken promise pays the real new duty" in text


def test_a_promise_kept_on_the_duty_start_day_pays_no_new_duty():
    """Review finding 1: the LP expedites a promised entry to arrive on the start day itself; float noise put it 1e-14
    days past it and the whole entry's duty was charged although the promise held (chain, D 80, psi 5, seed 7)."""
    from network.pass2.recompute2 import walk
    from network.pass2.sampler import draw_sample
    wt = toy_world_tables()
    t, inst = chain(deadline=80)
    s = build_scenario(inst, t, wt, Settings2(psi=5.0, method="ef", growth=1.0, promise_rows="hard"))
    smp = draw_sample(s, wt, 30, 7)
    plan = solve_ef(s, smp)
    assert plan.w and not plan.vnew                       # everything promised: the model counts no new duty
    on_day = [w for w, ws in zip(smp.worlds, plan.worlds) if w.state == "T1"
              and any(abs(v - s.t_eff[("D1", "T1")]) < 1e-6 for v in walk(s, smp, plan, w, ws.e).arrive.values())]
    assert on_day                                         # the promise binds in some world
    pr = price_plan(s, plan, smp.worlds, smp.p)
    assert pr.broken == 0 and pr.duty_new_mean == 0.0


@pytest.mark.parametrize("arrive, promised, rule, mode, pays", [
    (40.0 + 1e-9, False, "real", "entry_date", False),    # on the start day within float noise: no duty
    (40.01, False, "real", "entry_date", True),
    (55.0, True, "real", "entry_date", False),            # a promise still held after the loop was kept by its row
    (20.0, False, "real", "every_import", True),          # every import pays in a duty state (finding 2)
    (20.0, False, "model", "entry_date", True),           # the model's rule: unpromised pays in every world (finding 5)
    (55.0, True, "model", "entry_date", False),
])
def test_who_pays_the_new_duty(arrive, promised, rule, mode, pays):
    from network.pass2.evaluate import pays_new_duty
    assert pays_new_duty(arrive, 40.0, promised, rule=rule, duty_mode=mode) is pays


def test_every_import_pricing_charges_the_new_duty_on_every_import():
    """Review finding 2: with --duty-mode every_import the model pays the new duty on every import in a duty state;
    priced on its own worlds the optimum must cost its objective (it read $1,120 against the model's $1,170)."""
    t, inst = chain(deadline=50)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=0.0, method="ef", duty_mode="every_import",
                                                              growth=1.0))
    smp = toy_sample(s)
    plan = solve_ef(s, smp)
    pr = price_plan(s, plan, smp.worlds, smp.p)
    assert pr.mean == pytest.approx(plan.objective, rel=1e-9)


def _ceiling_toy(cap_days):
    t, inst = chain(deadline=40)          # by air, world 3 is 5 days late: at a 1- or 3-day ceiling it pays C
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=500.0, method="ef", growth=1.0,
                                                              late_cap=500.0 * cap_days))
    smp = toy_sample(s)
    return s, smp, solve_ef(s, smp)


@pytest.mark.parametrize("cap_days", [1.0, 3.0])
def test_with_a_ceiling_the_optimum_costs_its_objective_on_its_own_worlds(cap_days):      # D-058
    s, smp, plan = _ceiling_toy(cap_days)
    assert any(v > 0.5 for v in plan.extra["zc"].values())
    pr = price_plan(s, plan, smp.worlds, smp.p, rule="model")
    assert pr.mean == pytest.approx(plan.objective, rel=1e-9)
    assert pr.at_ceiling == pytest.approx(sum(p for w, p in zip(smp.worlds, smp.p) if plan.extra["zc"][w.id] > 0.5))
    assert in_sample(s, smp, plan) == pytest.approx(plan.objective, rel=1e-6)


def test_pricing_reads_no_ceiling_choice_from_the_sample_by_world_id():                    # D-058
    """Fresh worlds reuse ids 0..S-1; the sample's ceiling choices must not follow the id to another world."""
    import dataclasses
    s, smp, plan = _ceiling_toy(1.0)
    n = len(smp.worlds)
    renamed = [dataclasses.replace(w, id=n - 1 - w.id) for w in smp.worlds]
    a = price_plan(s, plan, smp.worlds, smp.p, rule="model")
    b = price_plan(s, plan, renamed, smp.p, rule="model")
    assert b.mean == pytest.approx(a.mean, rel=1e-12) and b.at_ceiling == pytest.approx(a.at_ceiling)
