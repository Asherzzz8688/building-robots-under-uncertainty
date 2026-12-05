import json

import pytest

from network.pass2.checks2 import reality_checks2
from network.pass2.run import main


def test_no_deadline_exits_2(capsys):                          # Review Focus 2
    assert main(["--robot", "AMR", "--n", "10", "--psi", "66", "--S", "6"]) == 2
    assert "needs a deadline" in capsys.readouterr().out


def test_vss_flag():
    from network.pass2.data import Plan2
    from network.pass2.tests.test_saa_sweep import priced
    fl = reality_checks2(100.0, 90.0, 110.0, 95.0, Plan2(status="optimal"), priced(100, 1, 10))
    assert [f.kind for f in fl] == ["vss_large"]


def test_vss_flag_reads_both_plans_on_the_same_fresh_worlds():
    # Task 15: in sample, the average-world plan's broken promises cost psi_p ($70.4M a promise-day on COB), which made
    # EEV $389M against a $197,846 plan; on fresh worlds, under one rule, the two plans cost $191,600 and $191,601
    from network.pass2.data import Plan2
    from network.pass2.tests.test_saa_sweep import priced
    rp_out, eev_out = priced(191_601, 1, 10), priced(191_600, 1, 10)
    fl = reality_checks2(197_846.0, 175_506.0, 389e6, 175_918.0, Plan2(status="optimal"), rp_out, eev_out=eev_out)
    assert fl == []
    fl = reality_checks2(197_846.0, 175_506.0, 389e6, 175_918.0, Plan2(status="optimal"), rp_out,
                         eev_out=priced(230_000, 1, 10))
    assert [f.kind for f in fl] == ["vss_large"] and fl[0].numbers["EEV_out"] == 230_000


@pytest.mark.solve
def test_budget_broken_in_a_duty_state_names_the_state(capsys):   # Review Focus 1
    cases = json.load(open("results/pass1/milestone1-cases/cases.json"))
    B = round(1.01 * cases["runs"]["HUM"]["cheapest"]["cost"])     # fits today's duties, not China at 40%
    # Under the default entry-date rule, every new duty starts on day 112 or later and a promise to clear before it
    # is free in the first stage, so the cheapest plan costs $641,260 in all six states and no state breaks B.
    # On every import the duties bind: W0 $641,260 and W1 $645,289 fit B = $647,139; W2-W5 do not (W4 $720,085).
    assert main(["--robot", "HUM", "--n", "10", "--deadline", "144", "--budget", str(B), "--psi", "279",
                 "--S", "6", "--method", "ef", "--duty-mode", "every_import"]) == 2
    out = capsys.readouterr().out
    assert "W4" in out and "W0" not in out


@pytest.mark.solve
def test_small_real_run_writes_results(tmp_path):
    assert main(["--robot", "AMR", "--n", "10", "--deadline", "144", "--budget", "250000", "--psi", "66",
                 "--S", "6", "--S-out", "50", "--method", "ef", "--baselines", "--out", str(tmp_path)]) == 0
    (run,) = tmp_path.iterdir()
    names = {p.name for p in run.iterdir()}
    assert {"plan.json", "worlds.csv", "comparisons.json", "flags.json", "summary.md"} <= names
    c = json.loads((run / "comparisons.json").read_text())
    assert c["EV"] <= c["RP"] + 1e-6 and c["WS"] <= c["RP"] + 1e-6
    # in sample, both plans are priced under one rule (a broken promise pays the real duty, not psi_p)
    assert c["VSS_in"] == pytest.approx(c["EEV_in"] - c["RP_in"]) and c["EEV_in"] < 10 * c["RP_out"]


def _budget_toy(rows: str, budget=1_060.0):
    from network.pass2.data import Settings2
    from network.pass2.saa import solve
    from network.pass2.scenario import build_scenario
    from network.pass2.tests.toy2 import chain, toy_sample, toy_world_tables
    t, inst = chain(deadline=50, budget=budget)
    s = build_scenario(inst, t, toy_world_tables(), Settings2(psi=50.0, promise_rows=rows, method="ef"))
    smp = toy_sample(s)
    return s, smp, solve(s, smp)


def test_no_plan_in_the_default_mode_says_which_states_need_a_promise():   # review finding 3, Review Focus 1
    """Free promises fit B in every state ($1,020 each), so the up-front check passes; with hard promise rows a
    promise must hold in every sampled world and no plan manages it. Without promises T1 alone costs $1,320."""
    from network.pass2.checks2 import explain_no_plan
    s, smp, plan = _budget_toy("hard")
    assert plan.status == "infeasible"
    text = "\n".join(explain_no_plan(s, smp, plan))
    assert "T1" in text and "$1,320" in text and "every sampled world" in text and "T0" not in text


def test_a_budget_met_only_through_a_missed_promise_is_flagged():          # review finding 4, Review Focus 3
    """Soft promise rows: the plan promises D1 and D2 to fit B, and sample world 3 misses both (by 21.5 and 1.5
    days); there the new duty is really paid and the plan costs more than B."""
    from network.pass2.checks2 import budget_on_paper
    s, smp, plan = _budget_toy("soft")
    (f,) = budget_on_paper(s, smp, plan)
    assert f.kind == "budget_on_paper" and f.numbers["worlds"] == 1 and f.numbers["Z_max"] > 1_060.0
    s2, smp2, plan2 = _budget_toy("soft", budget=None)
    assert budget_on_paper(s2, smp2, plan2) == []


def _wt_with_cap(share="0.15", price="100000", robot="HUM"):
    from network.pass2.tests.toy2 import toy_world_tables
    wt = toy_world_tables()
    for name, value, who in (("late_cap_share", share, "all"), ("sale_price_per_robot", price, robot)):
        wt.lateness.append(dict(anchor=name, value=value, unit="", basis="toy", robot=who, data_kind="simulated",
                                confidence="synthetic", source_ref="", note="toy"))
    return wt


BASE = ["--robot", "HUM", "--n", "10", "--deadline", "144", "--psi", "279.45"]


def test_the_late_ceiling_defaults_to_a_share_of_the_order_value_and_the_penalty_is_linear():   # D-058
    from network.pass2.run import ceiling_of, parse_args, settings_from_args
    st = settings_from_args(parse_args(BASE), _wt_with_cap(), 279.45)
    assert st.late_cap == pytest.approx(0.15 * 10 * 100_000) and st.growth == 1.0
    assert ceiling_of(parse_args(BASE), _wt_with_cap())[1] == "15% of the order's value, 10 robots at $100,000"
    assert settings_from_args(parse_args(BASE + ["--late-cap-share", "0.05"]), _wt_with_cap(),
                              279.45).late_cap == pytest.approx(50_000)
    assert settings_from_args(parse_args(BASE + ["--late-cap", "70000"]), _wt_with_cap(), 279.45).late_cap == 70_000
    assert settings_from_args(parse_args(BASE + ["--no-late-cap"]), _wt_with_cap(), 279.45).ceiling is None
    hard = settings_from_args(parse_args(BASE + ["--deadline-mode", "hard"]), _wt_with_cap(), 279.45)
    assert hard.late_cap is None                              # no lateness is priced in hard mode, so no ceiling


def test_a_missing_ceiling_anchor_is_an_error_unless_turned_off():                        # D-058
    from network.pass1.load import DataError
    from network.pass2.run import parse_args, settings_from_args
    from network.pass2.tests.toy2 import toy_world_tables
    with pytest.raises(DataError):
        settings_from_args(parse_args(BASE), toy_world_tables(), 279.45)
    with pytest.raises(DataError):
        settings_from_args(parse_args(BASE), _wt_with_cap(robot="COB"), 279.45)     # no HUM sale price
    assert settings_from_args(parse_args(BASE + ["--no-late-cap"]), toy_world_tables(), 279.45).ceiling is None
