import statistics

import pytest

from network.pass2.evaluate import Priced
from network.pass2.saa import summarize, t975
from network.pass2.sweep import psi_grid


def test_t_quantiles():
    assert t975(9) == 2.262 and t975(1) == 12.706 and t975(200) == 1.96


def priced(mean, sd, n):
    return Priced(mean, sd, n, 1.96 * sd / n ** .5, 0, 0, 0, 0, 0, {}, [])


def test_bootstrap_half_width():
    import numpy as np
    from network.pass2.saa import boot_half
    x = list(np.random.default_rng(0).normal(100, 10, 5000))
    assert boot_half(x) == pytest.approx(1.96 * 10 / 5000 ** .5, rel=0.1)


def test_summary_statistics():
    vals = [100.0, 102.0, 98.0, 101.0, 99.0, 100.0, 103.0, 97.0, 100.0, 100.0]
    r = summarize(vals, [priced(101.0, 10.0, 5000), priced(100.5, 10.0, 5000)])
    assert r.lb == pytest.approx(100.0) and r.best == 1 and r.ub == pytest.approx(100.5)
    assert r.lb_half == pytest.approx(2.262 * statistics.stdev(vals) / 10 ** .5)
    assert r.gap_hi == pytest.approx(100.5 + 1.96 * 10 / 5000 ** .5 - 100.0 + r.lb_half)
    assert r.target_met == (r.gap_hi <= 0.01 * 100.5)


@pytest.mark.real
def test_psi_grid_hum_n10():
    from network.pass2.tables import read_world_tables
    g = psi_grid("HUM", 10, read_world_tables())
    has = lambda v: any(abs(x - v) < 1e-6 for x in g)
    assert g[:3] == [0.0, 50.0, 100.0] and g == sorted(set(g))
    assert has(457.7) and has(2794.5) and has(7303.2)               # anchors 45.77, 279.45, 730.32 x 10


def toy(**kw):
    from network.pass2.data import Settings2
    from network.pass2.scenario import build_scenario
    from network.pass2.tests.toy2 import chain, toy_world_tables
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    return build_scenario(inst, t, wt, Settings2(**kw)), wt


def test_run_saa_on_the_toy():
    from network.pass2.saa import run_saa
    s, wt = toy(psi=200.0, S=12, M=3, S_out=300)
    r = run_saa(s, wt)
    assert len(r.plans) == len(r.priced) == len(r.values) == 3 and r.out_worlds == 300
    assert r.priced[r.best].mean == min(p.mean for p in r.priced) and r.lb == pytest.approx(statistics.fmean(r.values))


def test_pilot_methods_agree():
    from network.pass2.saa import pilot
    s, wt = toy(psi=200.0)
    ef, bd = pilot(s, wt, sizes=(12,))
    assert (ef["method"], bd["method"]) == ("ef", "benders") and bd["objective"] == pytest.approx(ef["objective"], rel=1e-6)
    assert bd["agrees_with_ef"] is True and bd["cut_scale"] == ef["cut_scale"] > 0


def test_pilot_times_benders_itself_past_the_scale_limit():
    from network.pass2.saa import pilot
    s, wt = toy(psi=1e9)
    ef, bd = pilot(s, wt, sizes=(12,))
    assert bd["method"] == "benders" and bd["cut_scale"] > 1e9 and isinstance(bd["agrees_with_ef"], bool)


def test_sweep_ends_on_time_or_says_so():
    from network.pass2.sampler import draw_sample
    from network.pass2.sweep import sweep
    s, wt = toy(psi=200.0)
    rows = sweep(s, wt, draw_sample(s, wt, 20, 5))
    grid = [r["psi"] for r in rows if r["kind"] == "grid"]
    assert grid[0] == 0.0 and grid == sorted(grid) and {100.0, 200.0, 400.0} <= set(grid)   # toy anchors 10/20/40 x 10
    assert rows[-1].get("on_time_everywhere") or rows[-1]["kind"] == "none_on_time"


def test_cut_scale_is_the_largest_cut_coefficient():
    from network.pass2.benders import cut_scale
    from network.pass2.extensive import hard_promises
    from network.pass2.sampler import draw_sample
    s, wt = toy(psi=200.0)
    smp = draw_sample(s, wt, 12, 5)
    want = max(smp.late) * max(smp.M.values())
    if not hard_promises(s, smp):
        want = max(want, smp.psi_p * max(smp.Mp.values()))
    assert cut_scale(s, smp) == pytest.approx(want)
    h, _ = toy(psi=200.0, deadline_mode="hard", promise_rows="hard")
    assert cut_scale(h, draw_sample(h, wt, 12, 5)) == 0.0     # no late price and no soft promise in a cut


def test_benders_gives_way_to_the_extensive_form_past_the_scale_limit():
    # pilot finding: with cut coefficients near 1e10 the lazy-cut master closed above the true optimum
    from network.pass2.benders import BENDERS_SCALE_MAX, cut_scale
    from network.pass2.sampler import draw_sample
    from network.pass2.saa import solve
    s, wt = toy(psi=1e9)
    smp = draw_sample(s, wt, 12, 5)
    assert cut_scale(s, smp) > BENDERS_SCALE_MAX
    plan = solve(s, smp)
    assert plan.method == "ef" and "benders_skipped" in plan.extra
    s2, _ = toy(psi=200.0)
    smp2 = draw_sample(s2, wt, 12, 5)
    assert cut_scale(s2, smp2) <= BENDERS_SCALE_MAX and solve(s2, smp2).method == "benders"


def test_summary_says_when_benders_gave_way_and_the_capped_days_price():
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary
    from network.pass2.sampler import draw_sample, draw_worlds
    from network.pass2.saa import solve
    s, wt = toy(psi=2e6, growth=1.65)
    smp = draw_sample(s, wt, 12, 5)
    plan = solve(s, smp)
    worlds, p = draw_worlds(s, wt, 20, 6)
    text = summary(dict(scn=s, smp=smp, plan=plan, priced=price_plan(s, plan, worlds, p), request={}))
    assert "extensive form" in text and "not numerically reliable" in text
    assert f"${smp.late[-1]:,.0f}" in text          # the first day at or past the cap sets every later day's price


def _two_rule_toy(rows="hard", psi=0.0):
    """The reviewer's toy for finding 5: toy_sample's four worlds, the last T1 world's quote slipping to day 60, so no
    promise can be kept there and the plan leaves that entry unpromised. The model charges the new duty in every T1
    world; the real step only where the goods arrive after the start day."""
    from network.pass2.data import Settings2, World
    from network.pass2.extensive import solve_ef
    from network.pass2.sampler import bind
    from network.pass2.scenario import bounds, build_scenario
    from network.pass2.tests.toy2 import chain, opt, toy_world_tables
    t, inst = chain(deadline=150)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=psi, method="ef", growth=1.0, promise_rows=rows))
    oc, air = opt(inst, "B.CN", "ocean"), opt(inst, "B.CN", "air")
    ws = []
    for wid, (xi, days, pre, q) in enumerate([("T0", 30.0, 0.0, 14.0), ("T0", 40.0, 10.0, 14.0),
                                              ("T1", 25.0, 0.0, 14.0), ("T1", 55.0, 10.0, 60.0)]):
        tau = {a: o.days for a, o in inst.options.items()} | {oc: days, air: 5.0}
        ebar = {(a, k): v for a in inst.options for k, v in bounds(s, a, pre if a == oc else 0.0).items()}
        ws.append(World(wid, xi, tau, {oc: pre} if pre else {}, {"B.CN|T": q}, ebar))
    smp = bind(s, ws, [0.25] * 4)
    return s, smp, solve_ef(s, smp)


def test_the_models_duty_rule_prices_a_plan_at_its_objective():
    from network.pass2.evaluate import price_plan
    s, smp, plan = _two_rule_toy()
    real = price_plan(s, plan, smp.worlds, smp.p)
    model = price_plan(s, plan, smp.worlds, smp.p, rule="model")
    assert real.broken == 0 and real.mean < plan.objective - 50          # $1,095 against $1,170: the step is cheaper
    assert model.mean == pytest.approx(plan.objective, rel=1e-9)


def test_saa_gap_prices_both_bounds_under_one_rule():                    # review finding 5
    """The lower bound is the model's optimum; the upper bound must price the same costs, so the gap is an optimality
    gap. The real step rule's cost of the same plan is reported beside it as the decision number."""
    from network.pass2.evaluate import price_plan
    from network.pass2.saa import run_saa
    from network.pass2.sampler import draw_worlds
    s, wt = toy(psi=200.0, S=12, M=3, S_out=300)
    r = run_saa(s, wt)
    worlds, p = draw_worlds(s, wt, 300, s.settings.seed + 2000)
    best = r.plans[r.best]
    assert r.ub == pytest.approx(price_plan(s, best, worlds, p, rule="model").mean, rel=1e-12)
    assert r.ub_real == pytest.approx(price_plan(s, best, worlds, p).mean, rel=1e-12)
    assert r.extra["ub_rule"] == "model"


def test_saa_upper_bound_is_priced_on_worlds_apart_from_those_that_chose_the_plan():       # A-017
    """The best of the M plans is the one cheapest on the shared fresh worlds (seed + 1000). Its mean there is the
    smallest of M noisy estimates, so it flatters the plan; the upper bound prices the chosen plan on a second, independent
    set of S' worlds (seed + 2000), as SAA's upper bound requires (Mak, Morton and Wood 1999)."""
    from network.pass2.evaluate import price_plan
    from network.pass2.saa import run_saa
    from network.pass2.sampler import draw_worlds
    s, wt = toy(psi=200.0, S=12, M=3, S_out=300)
    r = run_saa(s, wt)
    best = r.plans[r.best]
    chose, pc = draw_worlds(s, wt, 300, s.settings.seed + 1000)
    apart, pa = draw_worlds(s, wt, 300, s.settings.seed + 2000)
    assert r.priced[r.best].mean == pytest.approx(price_plan(s, best, chose, pc, rule="model").mean, rel=1e-12)
    on_apart = price_plan(s, best, apart, pa, rule="model")
    assert r.ub == pytest.approx(on_apart.mean, rel=1e-12) and r.ub != pytest.approx(r.priced[r.best].mean, rel=1e-9)
    assert r.ub_half == pytest.approx(on_apart.half95, rel=1e-12) and r.ub_broken == on_apart.broken
    assert r.gap == pytest.approx(r.ub - r.lb, rel=1e-12)


def test_an_upper_bound_below_the_lower_bound_is_flagged():              # review finding 5, D-023
    from network.pass2.checks2 import reality_checks2
    from network.pass2.data import Plan2
    saa = summarize([100.0, 101.0, 99.0], [Priced(mean=90.0, sd=1.0, n=1000, half95=0.06, late_mean=0, p_late=0,
                                                  expedite_mean=0, duty_new_mean=0, broken=0)])
    (f,) = [f for f in reality_checks2(95.0, None, None, None, Plan2(status="optimal"), None, saa=saa)
            if f.kind == "ub_below_lb"]
    assert f.numbers["UB"] == 90.0 and f.numbers["LB"] == 100.0
    ok = summarize([100.0, 101.0, 99.0], [Priced(mean=100.5, sd=1.0, n=1000, half95=0.06, late_mean=0, p_late=0,
                                                 expedite_mean=0, duty_new_mean=0, broken=0)])
    assert not [f for f in reality_checks2(95.0, None, None, None, Plan2(status="optimal"), None, saa=ok)
                if f.kind == "ub_below_lb"]


def test_summary_says_which_duty_rule_each_saa_number_uses(tmp_path):
    import json
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary, write_results
    from network.pass2.sampler import draw_sample, draw_worlds
    from network.pass2.saa import solve
    s, wt = toy(psi=5.0)
    smp = draw_sample(s, wt, 12, 5)
    plan = solve(s, smp)
    worlds, p = draw_worlds(s, wt, 20, 6)
    saa = summarize([1000.0, 1001.0, 999.0], [price_plan(s, plan, worlds, p, rule="model")])
    saa.ub_real, saa.ub_real_half, saa.extra["ub_rule"] = 987.0, 3.0, "model"
    run = dict(scn=s, smp=smp, plan=plan, priced=price_plan(s, plan, worlds, p), request={}, saa=saa, problems=[])
    text = summary(run)
    assert "the model's duty rule" in text and "real duty" in text and "$987" in text
    write_results(tmp_path, run)
    j = json.loads((tmp_path / "saa.json").read_text())
    assert j["ub_real"] == 987.0 and j["ub_real_half"] == 3.0 and j["ub_rule"] == "model"


def test_summary_states_the_plans_solve_status_and_gap():                # review minor raised to Important
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary
    from network.pass2.sampler import draw_sample, draw_worlds
    from network.pass2.saa import solve
    s, wt = toy(psi=5.0)
    smp = draw_sample(s, wt, 12, 5)
    plan = solve(s, smp)
    worlds, p = draw_worlds(s, wt, 20, 6)
    run = dict(scn=s, smp=smp, plan=plan, priced=price_plan(s, plan, worlds, p), request={})
    assert "**Solve:** optimal" in summary(run)
    plan.status, plan.gap, plan.bound = "time_limit", 0.59, 0.41 * plan.objective
    text = summary(run)
    assert "**Solve:** time_limit" in text and "59.0%" in text and "not proven optimal" in text


def test_a_replication_with_no_plan_is_left_out_and_said(monkeypatch):  # review minor raised to Important
    """With hard promise rows one replication's sample can have no plan; the run must keep going and say so."""
    import network.pass2.saa as saa_mod
    from network.pass2.data import Plan2
    from network.pass2.report import summary
    s, wt = toy(psi=200.0, S=12, M=3, S_out=50)
    real, calls = saa_mod.solve, []

    def fake(scn, smp):
        calls.append(1)
        return Plan2(status="infeasible", method="ef") if len(calls) == 2 else real(scn, smp)

    monkeypatch.setattr(saa_mod, "solve", fake)
    r = saa_mod.run_saa(s, wt)
    assert len(r.values) == len(r.plans) == 2
    assert r.extra["no_plan"] == [dict(replication=1, seed=s.settings.seed + 1, status="infeasible")]
    from network.pass2.evaluate import price_plan
    from network.pass2.sampler import draw_sample
    smp = draw_sample(s, wt, 12, 5)
    run = dict(scn=s, smp=smp, plan=r.plans[0], priced=r.priced[0], request={}, saa=r)
    assert "1 of the 3 replications found no plan" in summary(run)
    monkeypatch.setattr(saa_mod, "solve", lambda scn, smp: Plan2(status="infeasible", method="ef"))
    none = saa_mod.run_saa(s, wt)
    assert none.values == [] and len(none.extra["no_plan"]) == 3


def test_benders_runs_only_at_cut_scales_where_it_was_checked():         # review finding 7
    """Benders matched the extensive form at cut scales 3e6 to 4e8 (HUM growth 1, psi x1 to x100) and first missed
    at 3e9 (psi x1000, S 25; results/pass2/pilot/benders_scale_check.jsonl): between 4e8 and 1e9 nothing was checked."""
    from network.pass2.benders import cut_scale
    from network.pass2.sampler import draw_sample
    from network.pass2.saa import solve
    s, wt = toy(psi=1e4, growth=1.65)                  # the rising penalty (D-054) reaches this scale on the toy
    smp = draw_sample(s, wt, 12, 5)
    assert 4e8 < cut_scale(s, smp) < 1e9
    plan = solve(s, smp)
    assert plan.method == "ef" and "benders_skipped" in plan.extra


def test_summary_states_the_late_ceiling_and_how_often_fresh_worlds_reach_it(tmp_path):     # D-058
    import csv
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary, write_results
    from network.pass2.sampler import draw_sample, draw_worlds
    from network.pass2.saa import solve
    s, wt = toy(psi=200.0, growth=1.0, late_cap=400.0)
    smp = draw_sample(s, wt, 12, 5)
    plan = solve(s, smp)
    worlds, p = draw_worlds(s, wt, 50, 6)
    pr = price_plan(s, plan, worlds, p)
    run = dict(scn=s, smp=smp, plan=plan, priced=pr, request=dict(ceiling_basis="15% of the order's value"))
    text = summary(run)
    assert "ceiling of $400 per world (15% of the order's value)" in text and "after 2.0 days" in text
    assert "D-058" in text
    assert f"reach the ceiling in {100 * pr.at_ceiling:.1f}% of" in text
    write_results(tmp_path, run)
    rows = list(csv.DictReader(open(tmp_path / "worlds.csv")))
    assert [r["at_ceiling"] for r in rows] == [str(int(plan.extra["zc"][w.id] > 0.5)) for w in smp.worlds]


def test_summary_reads_the_gap_as_a_comparison_when_promises_broke():          # D-060 (decision 4), A-016 finding 4
    """The lower bound solves a model whose promises hold in every sampled world; out of sample a promise can break.
    When the best plan broke promises on the fresh worlds, the gap compares two models, and the summary says so."""
    import dataclasses
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary
    from network.pass2.sampler import draw_sample, draw_worlds
    from network.pass2.saa import solve
    s, wt = toy(psi=5.0)
    smp = draw_sample(s, wt, 12, 5)
    plan = solve(s, smp)
    worlds, p = draw_worlds(s, wt, 20, 6)
    pr = price_plan(s, plan, worlds, p, rule="model")
    run = dict(scn=s, smp=smp, plan=plan, priced=pr, request={}, problems=[],
               saa=summarize([1000.0, 1001.0, 999.0], [dataclasses.replace(pr, broken=0)]))
    assert "comparison, not an optimality gap" not in summary(run)
    run["saa"] = summarize([1000.0, 1001.0, 999.0], [dataclasses.replace(pr, broken=4)])
    text = summary(run)
    assert "comparison, not an optimality gap" in text and "4 promise" in text and "D-060" in text


def test_a_replication_stopped_by_the_time_limit_is_said(monkeypatch):                     # A-017
    """A replication stopped by the time limit adds its proven bound to the lower bound, not its value, which loosens
    the lower bound (COB under load: 5 of 10). The run must say which ones and by how much."""
    import dataclasses
    import network.pass2.saa as saa_mod
    from network.pass2.report import summary
    from network.pass2.sampler import draw_sample
    s, wt = toy(psi=200.0, S=12, M=3, S_out=50)
    real, calls = saa_mod.solve, []

    def fake(scn, smp):
        calls.append(1)
        plan = real(scn, smp)
        if len(calls) == 2:
            plan = dataclasses.replace(plan, status="time_limit", bound=plan.objective - 7.0)
        return plan

    monkeypatch.setattr(saa_mod, "solve", fake)
    r = saa_mod.run_saa(s, wt)
    (d,) = r.extra["time_limited"]
    assert d["replication"] == 1 and d["seed"] == s.settings.seed + 1
    assert d["bound"] == pytest.approx(r.values[1]) and d["found"] - d["bound"] == pytest.approx(7.0)
    run = dict(scn=s, smp=draw_sample(s, wt, 12, 5), plan=r.plans[0], priced=r.priced[0], request={}, saa=r)
    assert "1 of the 3 replications stopped at the time limit" in summary(run)


def test_a_replication_stopped_at_a_mip_gap_adds_its_bound(monkeypatch):                   # A-017, D-065
    """HUM's order of 100 (D-063) stops each replication at a 1% MIP gap. Gurobi calls that 'optimal', but the plan's
    value can sit up to 1% above the sample's optimum, and a mean of such values is no lower bound. The proven bound
    goes in, and the run says so."""
    import dataclasses
    import network.pass2.saa as saa_mod
    from network.pass2.report import summary
    from network.pass2.sampler import draw_sample
    s, wt = toy(psi=200.0, S=12, M=3, S_out=50, mip_gap=0.01)
    real, calls = saa_mod.solve, []

    def fake(scn, smp):
        calls.append(1)
        plan = real(scn, smp)
        if len(calls) == 2:
            plan = dataclasses.replace(plan, status="optimal", bound=plan.objective - 7.0, gap=0.008)
        return plan

    monkeypatch.setattr(saa_mod, "solve", fake)
    r = saa_mod.run_saa(s, wt)
    (d,) = r.extra["stopped_at_gap"]
    assert d["replication"] == 1 and d["seed"] == s.settings.seed + 1
    assert d["bound"] == pytest.approx(r.values[1]) and d["found"] - d["bound"] == pytest.approx(7.0)
    assert "time_limited" not in r.extra
    run = dict(scn=s, smp=draw_sample(s, wt, 12, 5), plan=r.plans[0], priced=r.priced[0], request={}, saa=r)
    text = summary(run)
    assert "1 of the 3 replications stopped at the MIP gap of 1%" in text and "D-065" in text


def test_a_replication_proven_optimal_adds_its_value():                                  # D-065: the N = 10 runs
    from network.pass2.saa import run_saa
    s, wt = toy(psi=200.0, S=12, M=3, S_out=50)
    r = run_saa(s, wt)
    assert r.values == [p.objective for p in r.plans]
    assert "stopped_at_gap" not in r.extra and "time_limited" not in r.extra


def test_summary_says_when_flows_whose_binary_was_off_were_dropped():                    # A-017, D-062
    from network.pass2.evaluate import price_plan
    from network.pass2.report import summary
    from network.pass2.sampler import draw_sample, draw_worlds
    from network.pass2.saa import solve
    s, wt = toy(psi=5.0)
    smp = draw_sample(s, wt, 12, 5)
    plan = solve(s, smp)
    worlds, p = draw_worlds(s, wt, 20, 6)
    run = dict(scn=s, smp=smp, plan=plan, priced=price_plan(s, plan, worlds, p), request={})
    assert "binary was off" not in summary(run)
    plan.extra["leaks"] = {"q": {"B.CN|T": 0.003, "C.MX|T": 0.0004}, "x": {"B.CN|T>R:ocean": 0.003}}
    text = summary(run)
    assert "binary was off" in text and "2 maker(s)" in text and "1 lane(s)" in text and "D-062" in text
