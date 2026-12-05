import pytest
from network.pass1.data import Settings
from network.pass1.load import walk, build_choices, DataError
from network.pass1.tests.toy import toy_tables, site, pv

def test_walk_needs_and_stop_at_tier4():
    t = toy_tables(parts={"M": (1, 2.0), "B": (3, 0.5), "RAW": (4, 1.0), "ORE": (5, 1.0)},
                   bom=[("ROBOT-TOY", "M", 2), ("M", "B", 3), ("B", "RAW", 0.1), ("RAW", "ORE", 2)],
                   own={"M": {}}, sites=[site("B.X", "B"), site("RAW.X", "RAW"), site("ORE.X", "ORE")])
    parts = walk(t, "TOY", 10, Settings())
    assert parts["M"].need == 20 and parts["B"].need == 60 and parts["RAW"].need == pytest.approx(6)
    assert parts["B"].per_robot == 6 and parts["RAW"].children == {} and "ORE" not in parts
    assert "ORE" in walk(t, "TOY", 10, Settings(tier4_consigned=True))

def test_grade_filter_keeps_only_accepted_classes():
    t = toy_tables(parts={"G": (3, 0.1)}, bom=[("ROBOT-TOY", "G", 1)],
                   sites=[site("G.X", "G", spec_class="x"), site("G.Y", "G", spec_class="y")],
                   required_class=[("TOY", "G", "x", "reference")])
    _, ch, _ = build_choices(t, "TOY", 10, Settings())
    assert {c.site for c in ch.values() if c.part == "G"} == {"G.X"} and ch["G.X|T"].class_role == "reference"

def test_paths_offered():
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0), "W": (3, 1.0), "RAW": (4, 1.0), "ORE": (5, 1.0)},
                   bom=[("ROBOT-TOY", "A", 1), ("A", "B", 1), ("ROBOT-TOY", "W", 1), ("B", "RAW", 1), ("RAW", "ORE", 1)],
                   sites=[site("A.BOTH", "A"), site("A.TK", "A", offers="turnkey"), site("B.X", "B"),
                          site("W.X", "W"), site("RAW.X", "RAW"), site("ORE.X", "ORE")])
    _, ch, _ = build_choices(t, "TOY", 1, Settings())
    assert {"A.BOTH|T", "A.BOTH|C", "A.TK|T", "B.X|C"} <= set(ch) and "A.TK|C" not in ch
    assert "W.X|C" not in ch and "RAW.X|C" not in ch
    assert ch["ROBOT-TOY.OWN.BAY-AREA|C"].own and "ROBOT-TOY.OWN.BAY-AREA|T" not in ch
    assert "RAW.X|C" in build_choices(t, "TOY", 1, Settings(tier4_consigned=True))[1]

def test_exclusions_drop_sites_never_the_own_plant():
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.CN", "A", "CN"), site("A.US", "A")])
    _, ch, _ = build_choices(t, "TOY", 1, Settings(exclude_regions=frozenset({"CN"})))
    assert "A.CN|T" not in ch and "A.US|T" in ch and "ROBOT-TOY.OWN.BAY-AREA|C" in ch

def test_turnkey_quote_fill_order():
    t = toy_tables(parts={"A": (3, 1.0), "Z": (3, 1.0), "R4": (4, 1.0)},
                   bom=[("ROBOT-TOY", "A", 1), ("ROBOT-TOY", "Z", 1), ("ROBOT-TOY", "R4", 1)],
                   sites=[site("A.1", "A", "CN", lead_weeks=5), site("A.2", "A", "CN", lead_weeks=None),
                          site("A.3", "A", "JP", lead_weeks=None), site("A.4", "A", "KR", lead_weeks=None),
                          site("Z.1", "Z", lead_weeks=None), site("R4.X", "R4", lead_weeks=None)],
                   part_values=[pv("A", "JP", "lead_time_weeks", 8)])
    _, ch, _ = build_choices(t, "TOY", 1, Settings())
    assert ch["A.1|T"].ready == 35 and ch["A.2|T"].ready == 35 and ch["A.3|T"].ready == 56
    assert ch["A.4|T"].ready == 35                       # no KR data: median of all quotes
    assert ch["Z.1|T"].ready == 28                       # lead_times.csv, tier 3
    assert ch["R4.X|T"].ready == 7                       # tier 4 without a quote ships from stock
    assert ch["A.2|T"].prov["ready"][1].startswith("median")

def test_make_time_fill_and_cap():
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 1)],
                   sites=[site("A.1", "A", "CN", lead_weeks=2, make_weeks=1), site("A.2", "A", "CN", lead_weeks=1),
                          site("A.3", "A", "JP", lead_weeks=10), site("B.X", "B")],
                   part_values=[pv("A", "CN", "make_weeks", 3)])
    _, ch, _ = build_choices(t, "TOY", 1, Settings())
    assert ch["A.1|C"].ready == 7 and ch["A.2|C"].ready == 7 and ch["A.3|C"].ready == 14

def test_own_plant_time_and_setup_grow_with_units_and_lines():
    t = toy_tables(parts={"M": (1, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "M", 1), ("M", "B", 1)],
                   own={"M": dict(cost_per_unit_usd=50, batch_days=14, batch_units=10, setup_usd=322.36)},
                   sites=[site("B.X", "B")])
    for n, lines, days, setup in [(10, 1, 14, 322.36), (20, 1, 28, 644.72), (20, 2, 14, 644.72), (5, 1, 14, 322.36)]:
        _, ch, _ = build_choices(t, "TOY", n, Settings(lines=lines))
        c = ch["M.OWN.BAY-AREA|C"]
        assert c.ready == days and c.setup == pytest.approx(setup)


@pytest.mark.parametrize("b_price,kappa,kind", [(60.0, 15.0, "simulated"), (20.0, 60.0, "derived")])
def test_labels_of_design_rules_and_guessed_settings(b_price, kappa, kind):
    """A-007: the own plant's 'no minimum order' is a design rule (derived). The 25% roll-up markup and the 15%
    value-added floor are guesses, so the values they set are simulated; price less inputs stays derived."""
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 2)],
                   sites=[site("A.X", "A", price=100, lead_weeks=10, make_weeks=1), site("B.Y", "B", price=b_price)])
    _, ch, _ = build_choices(t, "TOY", 1, Settings())
    own = ch["ROBOT-TOY.OWN.BAY-AREA|C"]
    assert own.prov["moq"][0] == "derived" and own.prov["price"][0] == "simulated"
    c = ch["A.X|C"]
    assert c.tiers[0].kappa == pytest.approx(kappa) and c.tiers[0].kind == kind and c.prov["make"][0] == kind
