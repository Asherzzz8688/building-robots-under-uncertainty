import pytest

from network.pass1.load import DataError
from network.pass2.data import Settings2
from network.pass2.scenario import bounds, build_scenario
from network.pass2.tests.toy2 import chain, opt, toy_world_tables


def scn_of(expedite="segments", duties=True):
    t, inst = chain()
    return build_scenario(inst, t, toy_world_tables(duties=duties), Settings2(psi=5.0, expedite=expedite))


def test_duties_per_entry_and_state():
    s = scn_of()
    k = s.inst.options[opt(s.inst, "B.CN", "ocean")].entry
    assert s.entry_duties[k] == ("D1", "D2")
    assert s.theta_new[(k, "D1", "T1")] == pytest.approx(0.10) and (k, "D1", "T0") not in s.theta_new
    assert s.t_eff[("D2", "T1")] == 60.0


def test_segment_prices_on_the_chain():                       # N = 10, B is 2 kg: need 10 units, 20 kg
    s = scn_of()
    seg = {g.kind: g for g in s.segments[opt(s.inst, "B.CN", "ocean")]}
    assert seg["prem"].chi == pytest.approx(0.5 * 2 * 10 / 10)                   # 1.0 per day
    assert seg["sw"].chi == pytest.approx((6 - 1 - 0.5) * 2 * 10 / (30 - 5 - 10))  # 6.0 per day
    assert seg["dest"].chi == pytest.approx((0.025 * 10_000 * 1 + 150) / 1.5)
    assert s.segments[opt(s.inst, "B.CN", "air")] == ()                        # fastest, no premium on the toy


def test_bounds_follow_known_delay():
    s = scn_of()
    a = opt(s.inst, "B.CN", "ocean")
    assert bounds(s, a, 10.0) == {"dest": 1.5, "prem": 10.0, "sw": 25.0}
    assert bounds(s, a, 0.0) == {"dest": 1.5, "prem": 10.0, "sw": 15.0}


def test_late_prices_rise_and_stop_at_the_cap():              # D-054
    from network.pass2.scenario import late_prices
    c = late_prices(20.0, 1.65, 60)
    assert c[:3] == pytest.approx((20.0, 33.0, 54.45)) and sum(c[:10]) == pytest.approx(20 * (1.65 ** 10 - 1) / 0.65)
    hum = late_prices(2794.5, 1.65, 60)                       # HUM, N = 10, middle anchor
    assert len(hum) == 18 and hum[-2] < 1e7 <= hum[-1]
    assert late_prices(5.0, 1.0, 60) == (5.0,) and late_prices(0.0, 1.65, 60) == (0.0,)
    assert len(late_prices(20.0, 1.65, 3.5)) == 4


def test_surge_scales_premium_and_switch_only():               # D-055
    from network.pass2.data import World
    from network.pass2.scenario import chi
    s = scn_of()
    a = opt(s.inst, "B.CN", "ocean")
    w = World(0, "T0", {a: 45.0}, {}, {}, {}, surge={"CN>US": 1.5, "CN>CN": 9.0})
    seg = {g.kind: g for g in s.segments[a]}
    assert chi(s, w, a, seg["prem"]) == pytest.approx(1.5) and chi(s, w, a, seg["dest"]) == pytest.approx(seg["dest"].chi)
    calm = World(0, "T0", {a: 35.0}, {}, {}, {}, surge={"CN>US": 1.5})   # this departure's ocean is within its bad case
    assert chi(s, calm, a, seg["prem"]) == pytest.approx(1.0)


def test_straight_line_and_off():
    s = scn_of("straight")
    (g,) = s.segments[opt(s.inst, "B.CN", "ocean")]
    assert g.kind == "sw" and g.chi == pytest.approx((6 - 1) * 2 * 10 / 25)
    assert all(v == () for v in scn_of("off").segments.values())


def test_missing_lane_spread_names_the_lane():                 # Review Focus 4
    t, inst = chain()
    wt = toy_world_tables()
    wt.lane_spread = [r for r in wt.lane_spread if r["mode"] != "air"]
    with pytest.raises(DataError, match="CN>US>air"):
        build_scenario(inst, t, wt, Settings2(psi=5.0))


def test_missing_quote_delay_names_the_pair():                 # Review Focus 4
    t, inst = chain()
    wt = toy_world_tables()
    wt.quote_delay = []
    with pytest.raises(DataError, match="CN.*motion"):
        build_scenario(inst, t, wt, Settings2(psi=5.0))


@pytest.mark.real
def test_real_scenario_builds_for_each_robot():
    from network.pass1.load import build_instance, read_tables
    from network.pass2.tables import read_world_tables
    t, wt = read_tables(), read_world_tables()
    for robot in ("HUM", "COB", "AMR"):
        s = build_scenario(build_instance(t, robot, 10, 144, 800_000), t, wt, Settings2(psi=1.0))
        assert set(s.states) == {"W0", "W1", "W2", "W3", "W4", "W5"}
        assert all(len(v) <= 3 for v in s.entry_duties.values())    # F§5.1: at most three per entry
        assert all(g.chi >= 0 for gs in s.segments.values() for g in gs)
        prem = [g for gs in s.segments.values() for g in gs if g.kind == "prem"]
        sw = {g.option: g.chi for gs in s.segments.values() for g in gs if g.kind == "sw"}
        assert all(g.chi < sw[g.option] for g in prem if g.option in sw)    # convex: premium first


def test_a_late_ceiling_needs_penalty_mode_and_an_amount_above_zero():                         # D-058
    with pytest.raises(ValueError):
        Settings2(psi=5.0, late_cap=0.0)
    with pytest.raises(ValueError):
        Settings2(psi=5.0, late_cap=15.0, deadline_mode="hard")
    with pytest.raises(ValueError):
        Settings2(psi=5.0, late_cap=15.0, deadline_mode="chance", eps=0.1)
    assert Settings2(psi=5.0, late_cap=15.0).ceiling == 15.0 and Settings2(psi=0.0, late_cap=15.0).ceiling is None
