import dataclasses

import numpy as np
import pytest

from network.pass2.data import Settings2
from network.pass2.sampler import average_world, draw_sample, draw_worlds, state_counts, typical_sample
from network.pass2.scenario import build_scenario
from network.pass2.tests.toy2 import chain, opt, toy_world_tables


def toy():
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    return build_scenario(inst, t, wt, Settings2(psi=5.0)), wt


def test_state_counts():
    P = {"W0": .08, "W1": .16, "W2": .46, "W3": .15, "W4": .08, "W5": .07}
    for S in (6, 10, 25, 100, 200):
        c = state_counts(P, S)
        assert sum(c.values()) == S and min(c.values()) >= 1
    assert state_counts(P, 100) == {"W0": 8, "W1": 16, "W2": 46, "W3": 15, "W4": 8, "W5": 7}
    with pytest.raises(ValueError):
        state_counts(P, 5)


def test_same_seed_same_worlds_and_weights_sum_to_one():
    s, wt = toy()
    w1, p1 = draw_worlds(s, wt, 20, 7)
    w2, _ = draw_worlds(s, wt, 20, 7)
    assert [w.tau for w in w1] == [w.tau for w in w2] and sum(p1) == pytest.approx(1.0)


def test_bind_big_m_covers_every_world():
    s, wt = toy()
    smp = draw_sample(s, wt, 20, 7)
    for a, o in s.inst.options.items():
        assert smp.M[a] >= smp.H + max(w.tau[a] for w in smp.worlds) - 1e-9
    k = s.inst.options[opt(s.inst, "B.CN", "ocean")].entry
    assert smp.psi_p == pytest.approx(max(s.theta_new[(k, n, "T1")] for n in ("D1", "D2")) * s.vbar[k] / min(smp.p))


def test_surge_only_where_ocean_runs_past_its_bad_case():      # D-055
    s, wt = toy()
    ws, _ = draw_worlds(s, wt, 200, 5)
    oc = opt(s.inst, "B.CN", "ocean")
    for w in ws:
        late = w.tau[oc] > s.tau_bad[oc]
        assert ("CN>US" in w.surge) == late and (not late or 1.2 <= w.surge["CN>US"] <= 1.5)
        assert set(w.surge) <= {"CN>US"}                 # only routes with an ocean lane can surge


def test_typical_sample_is_pass1_days():
    s, _ = toy()
    (w,) = typical_sample(s).worlds
    assert all(w.tau[a] == o.days for a, o in s.inst.options.items())


def test_average_world_is_the_weighted_mean():
    s, wt = toy()
    smp = draw_sample(s, wt, 20, 7)
    a = opt(s.inst, "B.CN", "ocean")
    ws = [(w, q) for w, q in zip(smp.worlds, smp.p) if w.state == "T1"]
    avg = average_world(smp, "T1")
    assert avg.tau[a] == pytest.approx(sum(q * w.tau[a] for w, q in ws) / sum(q for _, q in ws))


@pytest.mark.real
def test_base_days_pass_through_all_four_quantiles():           # D-055
    from network.pass2.sampler import base_days
    from network.pass2.tables import read_world_tables
    for r in read_world_tables().lane_spread:
        for z, col in ((-1.2815515655446006, "p10_days"), (0.0, "p50_days"), (1.2815515655446006, "p90_days"),
                       (2.3263478740408408, "p99_days")):
            assert base_days(r, z) == pytest.approx(float(r[col]), abs=1e-9)


@pytest.mark.real
def test_real_sampler_matches_the_tables():
    from network.pass1.load import build_instance, read_tables
    from network.pass2.tables import read_world_tables
    t, wt = read_tables(), read_world_tables()
    s = build_scenario(build_instance(t, "HUM", 10, 144, 800_000), t, wt, Settings2(psi=1.0))
    ws, p = draw_worlds(s, wt, 4000, 1)
    lapse = sum(q for w, q in zip(ws, p) if {"WQ-E01", "WQ-E01e"} & set(w.events))
    assert lapse == pytest.approx(0.239, abs=0.02)                       # R1: China lapse within the year
    assert not any({"WQ-E01", "WQ-E01e"} <= set(w.events) for w in ws)   # exclusive group CN-LAPSE
    assert all("WQ-E01" in w.events or "WQ-E01e" in w.events for w in ws if "WQ-E01a" in w.events)
    quiet = dataclasses.replace(wt, quote_events=[], quote_event_hits=[], lane_events=[])
    qs, _ = draw_worlds(s, quiet, 4000, 2)
    turnkey = sorted(s.p_on)
    on_time = np.mean([w.quote.get(i, s.inst.choices[i].ready) == s.inst.choices[i].ready for w in qs for i in turnkey])
    assert on_time == pytest.approx(np.mean([s.p_on[i] for i in turnkey]), abs=0.01)   # baseline, before events


def _quote_event(high=60.0):
    from network.pass2.tests.toy2 import _label
    ev = _label(event_id="QE1", description="toy stoppage", regions="CN", part_ids_or_families="B", start_day=0,
                prob=1.0, delay_days_low=high - 10, delay_days_mode=high - 5, delay_days_high=high, delay_draw="common",
                occurrence="per_world", trigger="", prob_by_state="", exclusive_group="", prob_given_trigger="",
                start_day_high="", start_lag_days="")
    hit = _label(event_id="QE1", regions="CN", countries="", targets="B", hit_share=1.0, due_day_low="",
                 due_day_high="")
    return ev, hit


def test_quote_slips_stop_at_the_rows_maximum():                                           # D-059
    """A late quote's ordinary slip is clamped at late_days_max: by then the buyer has the part from elsewhere. The
    clamp leaves the fit's body (median, P90) as researched; the mass past the cap sits on it."""
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    wt.quote_delay[0].update(late_days_max="30", late_days_max_all="40")
    s = build_scenario(inst, t, wt, Settings2(psi=5.0))
    ws, _ = draw_worlds(s, wt, 4000, 7)
    d = np.array([w.quote["B.CN|T"] - s.inst.choices["B.CN|T"].ready for w in ws])
    late = d[d > 1e-9]
    assert d.max() == pytest.approx(30.0) and np.sum(np.isclose(d, 30.0)) >= 10    # P(slip > 30 | late) ~ 4.5%
    assert np.median(late) == pytest.approx(7.0, rel=0.15)


def test_slip_plus_events_stop_at_the_total_maximum():                                     # D-059
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    wt.quote_delay[0].update(late_days_max="30", late_days_max_all="40")
    ev, hit = _quote_event(high=60.0)                         # every world: a 50-60 day stoppage on top of the slip
    wt = dataclasses.replace(wt, quote_events=[ev], quote_event_hits=[hit])
    s = build_scenario(inst, t, wt, Settings2(psi=5.0))
    ws, _ = draw_worlds(s, wt, 200, 7)
    d = np.array([w.quote["B.CN|T"] - s.inst.choices["B.CN|T"].ready for w in ws])
    assert np.allclose(d, 40.0)


def test_quote_caps_scale_with_the_sites_quote_length():                                    # D-059
    """cap = min(maximum, max(floor, mult x quote days)): a 14-day quote may not slip 60 days, a buyer re-sources first.
    Toy site B.CN|T is ready on day 14: ordinary cap min(180, max(10, 1.5 x 14)) = 21; with events min(365, max(20,
    2 x 14)) = 28."""
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    wt.quote_delay[0].update(late_days_max="180", late_days_floor="10", late_days_quote_mult="1.5",
                             late_days_max_all="365", late_days_floor_all="20", late_days_quote_mult_all="2.0")
    s = build_scenario(inst, t, wt, Settings2(psi=5.0))
    ws, _ = draw_worlds(s, wt, 4000, 7)
    d = np.array([w.quote["B.CN|T"] - 14.0 for w in ws])
    assert d.max() == pytest.approx(21.0) and np.sum(np.isclose(d, 21.0)) >= 10
    ev, hit = _quote_event(high=60.0)
    wt2 = dataclasses.replace(wt, quote_events=[ev], quote_event_hits=[hit])
    s2 = build_scenario(inst, t, wt2, Settings2(psi=5.0))
    ws2, _ = draw_worlds(s2, wt2, 200, 7)
    assert np.allclose([w.quote["B.CN|T"] - 14.0 for w in ws2], 28.0)


def test_lane_days_stop_at_the_lanes_worst_case():                                         # D-059
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    for r in wt.lane_spread:
        if r["mode"] == "ocean":
            r["max_days"] = str(float(r["p99_days"]) + 0.5)       # just past P99: many draws reach it
    s = build_scenario(inst, t, wt, Settings2(psi=5.0))
    ws, _ = draw_worlds(s, wt, 3000, 11)
    oc = opt(s.inst, "B.CN", "ocean")
    cap = float(next(r["max_days"] for r in wt.lane_spread if r["mode"] == "ocean"))
    d = np.array([w.tau[oc] for w in ws])
    assert d.max() == pytest.approx(cap) and np.sum(np.isclose(d, cap)) >= 3


def test_lane_events_stop_at_the_lanes_worst_case_too():                                   # D-059
    """The cap is on the lane's total days (base plus events, the worst real case by mode); the part known before
    departure shrinks with it, so it never exceeds the days actually added."""
    from network.pass2.tests.toy2 import _label
    t, inst = chain(deadline=60)
    wt = toy_world_tables()
    ev = _label(event_id="LE1", description="toy closure", lanes="CN>US>ocean", window_start_day=0,
                window_end_day=365, prob=1.0, add_days_low=50, add_days_mode=50, add_days_high=50, prob_track="",
                prob_by_state="", exclusive_group="", trigger="", prob_given_trigger="", ruling="",
                known_before_departure="True")
    s = build_scenario(inst, t, wt, Settings2(psi=5.0))
    oc = opt(s.inst, "B.CN", "ocean")
    base = [w.tau[oc] for w in draw_worlds(s, wt, 300, 13)[0]]
    wt2 = dataclasses.replace(wt, lane_events=[ev])
    s2 = build_scenario(inst, t, wt2, Settings2(psi=5.0))
    ws = draw_worlds(s2, wt2, 300, 13)[0]
    cap = float(next(r["max_days"] for r in wt.lane_spread if r["mode"] == "ocean"))
    assert [w.tau[oc] for w in ws] == pytest.approx([min(b + 50.0, cap) for b in base])
    assert [w.pre[oc] for w in ws] == pytest.approx([min(50.0, min(b + 50.0, cap) - b) for b in base])
