import math, pytest
from network.pass1.prices import (ratio_at, make_schedule, pick_table, build_tiers, tier_at, set_scale)

CURVE = [(1, 1.0), (10, 0.8), (100, 0.6)]
TABLE = [(1, 95.0), (10, 80.0), (100, 60.0)]

def table_s():
    return make_schedule(100.0, 1, "sourced", "site", tables=[(TABLE, "sourced")], curve=None)

def curve_s():
    return make_schedule(50.0, 10, "sourced", "site", tables=[], curve=(CURVE, "derived"))

def test_ratio_at_interpolates_log_log_and_holds_flat():
    assert ratio_at(CURVE, 0.5) == 1.0 and ratio_at(CURVE, 1000) == 0.6
    assert ratio_at(CURVE, math.sqrt(1000)) == pytest.approx(math.sqrt(0.8 * 0.6))

def test_curve_schedule_moves_the_quoted_price_along_the_curve():
    s = curve_s()
    assert s.shape == "curve" and s.kind == "derived"
    assert s.price(1) == pytest.approx(62.5)
    assert s.price(40) == pytest.approx(42.0484, abs=1e-4)
    assert s.price(5000) == pytest.approx(37.5)
    assert s.breaks() == [1, 10, 100]

def test_pick_table_closest_within_half_to_double():
    assert pick_table(100.0, 1, [[(1, 300.0)], TABLE, [(1, 120.0)]]) == 1
    assert pick_table(100.0, 1, [[(1, 300.0)]]) is None

def test_table_schedule_site_price_joins_at_its_quantity():
    s = table_s()
    assert s.shape == "table" and s.points[0] == (1, 100.0)
    assert s.price(40) == 80.0 and s.price(100) == 60.0 and s.price(0.5) == 100.0

def test_tiers_with_spares_reach_the_next_break():
    assert build_tiers(table_s(), need=40, moq=0, spares=True) == ([(0, 10, 100.0), (10, 100, 80.0), (100, 100, 60.0)], 100)

def test_tiers_without_spares_stop_at_the_need():
    assert build_tiers(table_s(), need=40, moq=0, spares=False) == ([(0, 10, 100.0), (10, 40, 80.0)], 40)

def test_curve_tiers_add_a_break_at_the_need():
    tiers, ubar = build_tiers(curve_s(), need=40, moq=0, spares=True)
    assert ubar == 100 and [t[0] for t in tiers] == [0, 10, 40, 100]
    assert tiers[2][2] == pytest.approx(42.0484, abs=1e-4)

def test_curve_tiers_without_spares_still_price_the_need_at_the_need():
    # milestone-1 finding: with spares off U-bar is the need, and buying exactly the need paid the price at the
    # break below it (Keli FT-SENS: $1,300 at 0 instead of $1,057.60 at 40)
    s = curve_s()
    tiers, ubar = build_tiers(s, need=40, moq=0, spares=False)
    assert ubar == 40 and [t[0] for t in tiers] == [0, 10, 40]
    assert tiers[tier_at([t[0] for t in tiers], 40)][2] == pytest.approx(s.price(40)) == pytest.approx(42.0484, abs=1e-4)

def test_minimum_order_above_the_need():
    assert build_tiers(table_s(), need=40, moq=50, spares=True) == ([(50, 100, 80.0), (100, 100, 60.0)], 100)
    assert build_tiers(table_s(), need=40, moq=50, spares=False) is None

def test_flat_price_is_one_tier():
    s = make_schedule(10.0, 1, "sourced", "site", tables=[], curve=None)
    assert s.shape == "flat" and build_tiers(s, 40, 0, True) == ([(0, 40, 10.0)], 40)

def test_per_robot_set_scale_and_scaled_tables():
    assert set_scale("FRAME", "machined-al", 7.0) == 3.0
    assert set_scale("FRAME", "welded-steel", 195.5) == 1.0
    assert set_scale("STRUCT", "", 11.6) == pytest.approx(21 / 11.6)
    assert set_scale("MOTOR-FL", "", 28.0) == 1.0
    s = make_schedule(208.3, 210, "sourced", "site", tables=[([(21, 787.0), (210, 208.3)], "sourced")], curve=None).scaled(3.0)
    assert s.breaks() == [7, 70] and s.price(70) == 208.3

def test_scaled_breaks_match_the_need_despite_float_error():
    s = make_schedule(208.3, 210, "sourced", "site", tables=[([(21, 787.0), (210, 208.3)], "sourced")], curve=None)
    s = s.scaled(set_scale("STRUCT", "", 21.6))
    tiers, ubar = build_tiers(s, need=216.0, moq=0, spares=True)
    assert tiers[tier_at([t[0] for t in tiers], 216.0)][2] == 208.3

def test_tier_at_and_converted():
    assert tier_at([0, 10, 100], 40) == 1 and tier_at([50, 100], 40) == 0 and tier_at([0, 10, 100], 100) == 2
    assert table_s().converted(lambda p: (p - 2) / 1.12).price(1) == pytest.approx(87.5)
