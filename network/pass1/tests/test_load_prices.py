import pytest
from network.pass1.data import Settings
from network.pass1.load import build_choices, DataError
from network.pass1.tests.toy import toy_tables, site, pv

def test_price_fill_order_for_unpriced_ungraded_sites():
    t = toy_tables(parts={"A": (3, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("ROBOT-TOY", "B", 1)],
                   sites=[site("A.P", "A", "CN", price=10), site("A.Q", "A", "CN", price=None),
                          site("A.R", "A", "JP", price=None), site("B.P", "B", "CN", price=10),
                          site("B.Q", "B", "CN", price=30), site("B.R", "B", "CN", price=None),
                          site("B.S", "B", "JP", price=None)],
                   part_values=[pv("A", "JP", "price_usd", 12), pv("A", "*", "price_usd", 14)])
    _, ch, _ = build_choices(t, "TOY", 1, Settings())
    assert ch["A.P|T"].vhat == 10 and ch["A.Q|T"].vhat == 14 and ch["A.R|T"].vhat == 12
    assert ch["B.R|T"].vhat == 20 and ch["B.S|T"].vhat == 20            # makers' median, region then anywhere
    assert ch["A.Q|T"].prov["price"] == ("derived", "part_values:*")

def test_graded_site_without_its_own_price_stops():
    t = toy_tables(parts={"G": (3, 1.0)}, bom=[("ROBOT-TOY", "G", 1)],
                   sites=[site("G.X", "G", spec_class="x", price=None)], required_class=[("TOY", "G", "x", "reference")])
    with pytest.raises(DataError, match="G.X"):
        build_choices(t, "TOY", 1, Settings())

def test_bought_part_without_any_price_stops():
    t = toy_tables(parts={"Z": (3, 1.0)}, bom=[("ROBOT-TOY", "Z", 1)], sites=[site("Z.X", "Z", price=None)])
    with pytest.raises(DataError, match="Z"):
        build_choices(t, "TOY", 1, Settings())

def test_duty_paid_and_delivered_prices_go_back_to_factory_gate():
    t = toy_tables(parts={"A": (3, 0.4)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.JP", "A", "JP", price=112, terms="duty-paid"), site("A.CN", "A", "CN", price=100, terms="delivered"),
                          site("A.US", "A", price=50, terms="delivered"), site("A.ZZ", "A", "CN", price=1.0, terms="delivered")],
                   lanes=[("JP", "US", "air", 5, 5.0), ("CN", "US", "air", 5, 5.0), ("US", "US", "truck", 2, 1.0)],
                   tariffs=[dict(program="S301-FL", origin="JP", part_ids="A", rate="0.12", excludes="", use="default", kind="sourced")])
    _, ch, notes = build_choices(t, "TOY", 1, Settings())
    assert ch["A.JP|T"].vhat == pytest.approx((112 - 2.0) / 1.12)
    assert ch["A.CN|T"].vhat == pytest.approx(98.0) and ch["A.US|T"].vhat == pytest.approx(49.6)
    assert ch["A.JP|T"].prov["price"][0] == "derived" and "factory gate" in ch["A.JP|T"].prov["price"][1]
    assert "A.ZZ|T" not in ch and any("A.ZZ" in n for n in notes)

def test_consigned_cost_is_make_price_or_value_added():
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 2)],
                   sites=[site("A.MP", "A", price=100, make_price=30), site("A.VA", "A", price=100),
                          site("A.LOW", "A", price=50), site("B.X", "B", price=20), site("B.Y", "B", price=40)])
    parts, ch, _ = build_choices(t, "TOY", 1, Settings())
    assert parts["B"].ref_value == 30                                     # median price at the need
    assert ch["A.MP|C"].tiers[0].kappa == 30
    assert ch["A.VA|C"].tiers[0].kappa == 40                              # 100 - 2 x 30
    assert ch["A.LOW|C"].tiers[0].kappa == 7.5                            # floor: 15% of 50
    assert ch["A.VA|T"].tiers[0].kappa == 100 and ch["A.VA|C"].vhat == 100  # customs value is the full price on both paths

def test_make_price_follows_the_sites_own_schedule():
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 1)],
                   sites=[site("A.MP", "A", price=100, make_price=30), site("B.X", "B")],
                   curves={"A": [(1, 1.0), (10, 0.8)]})
    _, ch, _ = build_choices(t, "TOY", 10, Settings())
    assert [(x.start, x.kappa) for x in ch["A.MP|C"].tiers] == [(0, 30), (10, 24)]

def test_per_kg_frame_tables_read_per_robot_set():
    t = toy_tables(parts={"FRAME": (2, 1.0)}, bom=[("ROBOT-TOY", "FRAME", 7)],
                   sites=[site("FRAME.J", "FRAME", price=208.3, qty=210, spec_class="machined-al")],
                   breaks=[("FRAME.J", 21, 787.0), ("FRAME.J", 210, 208.3)],
                   required_class=[("TOY", "FRAME", "machined-al", "reference")])
    _, ch, _ = build_choices(t, "TOY", 10, Settings())
    c = ch["FRAME.J|T"]
    assert [x.start for x in c.tiers] == [0, 70] and c.vhat == 208.3 and c.quoted_qty == 70
