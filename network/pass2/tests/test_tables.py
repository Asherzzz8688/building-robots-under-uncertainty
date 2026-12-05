import csv
import math
from pathlib import Path

import pytest

WORLDS = Path("data/network/inputs/worlds")


@pytest.mark.real
def test_lane_spread_has_group_and_fit():
    rows = list(csv.DictReader(open(WORLDS / "lane_spread.csv")))
    cor = [r for r in csv.DictReader(open(WORLDS / "correlations.csv")) if r["kind"] == "lane_group"]
    groups = {r["a"] for r in cor} | {r["b"] for r in cor}
    assert len(rows) == 157
    for r in rows:
        assert r["group"] in groups
        s, mu, sg = float(r["fit_shift"]), float(r["fit_mu"]), float(r["fit_sigma"])
        q = lambda z: s + math.exp(mu + sg * z)
        for z, col in ((-1.2815515655446006, "p10_days"), (0.0, "p50_days"), (1.2815515655446006, "p90_days")):
            assert abs(q(z) - float(r[col])) <= 0.3
        assert float(r["p10_days"]) - s >= 1.0            # the four-quantile curve needs days above the shift


@pytest.mark.real
def test_expedite_surge_row():
    (r,) = list(csv.DictReader(open(WORLDS / "expedite_surge.csv")))
    assert (r["trigger"], r["applies_to"], float(r["mult_low"]), float(r["mult_high"])) == ("ocean_over_days_bad", "prem;sw", 1.2, 1.5)
    assert r["scope"] == "route"                       # the option's own route, not the whole origin (Task 5 ruling)
    assert r["data_kind"] == "simulated" and r["note"]


from network.pass2.data import Settings2  # noqa: E402
from network.pass2.tables import check, lane_match, parse_rates, read_world_tables  # noqa: E402
from network.pass2.tests.toy2 import toy_world_tables  # noqa: E402


def test_parse_rates():
    assert parse_rates("D1:0.10:40;D2:0.20:60") == {"D1": (0.10, 40.0), "D2": (0.20, 60.0)}
    assert parse_rates("none") == {}


def test_lane_match():
    assert lane_match("CN>*>ocean;JP>US>ocean", "CN", "EU", "ocean")
    assert not lane_match("CN>*>ocean", "CN", "US", "air")


def test_settings_refuse_bad_modes():
    with pytest.raises(ValueError):
        Settings2(deadline_mode="chance")
    with pytest.raises(ValueError):
        Settings2(expedite="teleport")


def test_toy_tables_check_clean():
    assert check(toy_world_tables()) == []


def test_unknown_service_is_an_error():
    wt = toy_world_tables()
    wt.expedite_lanes.append(dict(wt.expedite_lanes[0], service="ocean_rocket"))
    assert any("ocean_rocket" in e for e in check(wt))


@pytest.mark.real
def test_real_world_tables():
    wt = read_world_tables()
    assert [r["state_id"] for r in wt.tariff_states] == ["W0", "W1", "W2", "W3", "W4", "W5"]
    assert sum(float(r["probability"]) for r in wt.tariff_states) == pytest.approx(1.0)
    assert len(wt.tariff_events) == 24 and len(wt.quote_events) == 23 and len(wt.lane_events) == 24   # D-059: Taiwan blockade rows, E16 rail, E18 air


def test_every_quote_row_needs_its_maximums_in_order():                                   # D-059
    wt = toy_world_tables()
    assert check(wt) == []
    for bad in (dict(late_days_max=""), dict(late_days_max="15"), dict(late_days_max_all="50")):
        wt = toy_world_tables()
        wt.quote_delay[0].update(bad)                     # missing; below P90 (21); total below the slip's (60)
        errs = check(wt)
        assert errs and "CN/motion" in errs[0]


def test_a_quote_rows_floor_and_mult_come_together_below_its_maximum():                    # D-059
    for bad in (dict(late_days_floor="70", late_days_quote_mult="1.5"),        # floor above the maximum (60)
                dict(late_days_floor="30"),                                   # floor without its mult
                dict(late_days_floor_all="30", late_days_quote_mult_all="0")):  # a mult that is not positive
        wt = toy_world_tables()
        wt.quote_delay[0].update(bad)
        errs = check(wt)
        assert errs and "CN/motion" in errs[0]


def test_every_lane_needs_a_worst_case_past_its_p99():                                    # D-059
    for bad in ("", "1.0"):
        wt = toy_world_tables()
        wt.lane_spread[0]["max_days"] = bad
        errs = check(wt)
        assert errs and "lane_spread CN>US>ocean" in errs[0]
