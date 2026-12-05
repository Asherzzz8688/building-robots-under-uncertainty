import pytest
from network.pass1.data import Settings
from network.pass1.load import read_tables, build_instance
from network.pass1.tariffs import combined_rate
pytestmark = pytest.mark.real

@pytest.fixture(scope="module")
def tables():
    return read_tables()

def rows(t):
    return [dict(r, kind="sourced") for r in t.tariffs]

@pytest.mark.parametrize("country,region,part,rate", [
    ("CN", "CN", "FRAME", 0.775), ("JP", "JP", "ACT-ROT", 0.125), ("MX", "MX", "PCBA", 0.0),
    ("CN", "CN", "CHIP", 0.5), ("BR", "ROW", "BATT-PACK", 0.409), ("KR", "KR", "FRAME", 0.5)])
def test_combined_tariffs_on_the_real_table(tables, country, region, part, rate):
    assert combined_rate(rows(tables), country, region, part)[0] == pytest.approx(rate)

@pytest.mark.parametrize("robot", ["HUM", "COB", "AMR"])
@pytest.mark.parametrize("n", [1, 10, 10_000])
def test_real_instance_builds(tables, robot, n):
    inst = build_instance(tables, robot, n)
    accepted = {(r["part_id"], r["spec_class"]) for r in tables.required_class if r["robot"] == robot}
    graded = {p for p, _ in accepted}
    for c in inst.choices.values():
        assert c.tiers and all(x.kappa >= 0 and x.price > 0 for x in c.tiers if not c.own)
        assert c.ubar >= inst.parts[c.part].need * (1 - 1e-9) and c.ubar >= c.moq and c.ready >= 0
        if c.part in graded:
            assert (c.part, c.spec_class) in accepted
    assert ("FRAME.OWN.BAY-AREA|C" in inst.choices) == (robot != "AMR")
    print(robot, n, len(inst.choices), "choices", len(inst.options), "options", len(inst.entries), "entries")

@pytest.mark.parametrize("robot", ["HUM", "COB"])
def test_job_shop_structure_is_read_per_robot_set(tables, robot):
    assert build_instance(tables, robot, 10).choices["STRUCT.RJC.SHENZHEN|T"].vhat == pytest.approx(208.3)

def test_duty_paid_and_delivered_sites_are_converted_or_noted(tables):
    inst = build_instance(tables, "HUM", 10)
    for s in tables.suppliers:
        if s["price_terms"] in ("duty-paid", "delivered") and s["region"] != "US" and f"{s['node_id']}|T" in inst.choices:
            assert inst.choices[f"{s['node_id']}|T"].prov["price"][1].startswith("factory gate")


def test_us_content_floor_defaults_by_robot(tables):
    """D-041: the FCC rule covers humanoids and mobile robots, not fixed arms; 65% at the modules level by default,
    0 turns it off, and a resolved setting survives a rebuild at another order size."""
    assert build_instance(tables, "HUM", 10).settings.us_floor == 0.65
    assert build_instance(tables, "AMR", 10).settings.us_floor == 0.65
    assert not build_instance(tables, "COB", 10).settings.us_floor
    assert build_instance(tables, "HUM", 10).settings.us_level == "modules"
    off = build_instance(tables, "HUM", 10, settings=Settings(us_floor=0.0))
    assert not off.settings.us_floor
    assert not build_instance(tables, "HUM", 20, settings=off.settings).settings.us_floor
    assert build_instance(tables, "COB", 10, settings=Settings(us_floor=0.75)).settings.us_floor == 0.75
