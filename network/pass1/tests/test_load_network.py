import pytest
from network.pass1.data import Settings
from network.pass1.load import build_instance, DataError
from network.pass1.tests.toy import toy_tables, site

OWN_M, OWN_R = "M.OWN.BAY-AREA|C", "ROBOT-TOY.OWN.BAY-AREA|C"

def test_options_run_into_consigned_choices_by_each_mode():
    t = toy_tables(parts={"M": (1, 1.0), "B": (3, 2.0)}, bom=[("ROBOT-TOY", "M", 1), ("M", "B", 3)], own={"M": {}},
                   sites=[site("B.CN", "B", "CN"), site("B.US", "B")],
                   lanes=[("CN", "US", "ocean", 30, 1.0), ("CN", "US", "air", 5, 6.0), ("US", "US", "truck", 2, 0.5)])
    inst = build_instance(t, "TOY", 1)
    assert set(inst.options) == {f"B.CN|T>{OWN_M}:ocean", f"B.CN|T>{OWN_M}:air", f"B.US|T>{OWN_M}:truck", f"{OWN_M}>{OWN_R}:internal"}
    internal = inst.options[f"{OWN_M}>{OWN_R}:internal"]
    assert internal.days == 0 and internal.lam == 0 and not internal.imp
    ocean = inst.options[f"B.CN|T>{OWN_M}:ocean"]
    assert ocean.imp and ocean.cross and ocean.lam_parts["freight"] == pytest.approx(2.0)
    assert not inst.options[f"B.US|T>{OWN_M}:truck"].imp

def test_two_own_plant_buyers_share_one_customs_entry():
    t = toy_tables(parts={"M1": (1, 1.0), "M2": (1, 1.0), "C": (3, 1.0)},
                   bom=[("ROBOT-TOY", "M1", 1), ("ROBOT-TOY", "M2", 1), ("M1", "C", 1), ("M2", "C", 1)],
                   own={"M1": {}, "M2": {}}, sites=[site("C.CN", "C", "CN", price=1000)],
                   fees={"broker_fee": 275, "drayage": 1000})
    inst = build_instance(t, "TOY", 1)
    assert set(inst.entries) == {"C.CN>OWN:ocean"} and inst.entries["C.CN>OWN:ocean"].fixed == 1275
    assert {o.entry for o in inst.options.values() if o.imp} == {"C.CN>OWN:ocean"}

def test_choices_nobody_can_use_are_pruned():
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 1)],
                   sites=[site("A.T", "A", offers="turnkey"), site("B.X", "B")])
    inst = build_instance(t, "TOY", 1)
    assert not any(c.part == "B" for c in inst.choices.values())

def test_exclusions_that_leave_a_part_without_makers_stop_with_its_name():
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)], sites=[site("A.CN", "A", "CN")])
    with pytest.raises(DataError, match="A"):
        build_instance(t, "TOY", 1, settings=Settings(exclude_regions=frozenset({"CN"})))

def test_earliest_and_slowest_forward_pass():
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.FAST", "A", lead_weeks=1), site("A.SLOW", "A", lead_weeks=10)])
    inst = build_instance(t, "TOY", 1)
    assert inst.earliest[inst.robot_choice] == 9 and inst.slowest == 72


def test_exclusion_codes_ignore_case_and_unknown_codes_are_refused():
    """Review finding: --exclude-regions cn excluded nothing, and an unknown code was ignored without a word."""
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)], sites=[site("A.CN", "A", "CN"), site("A.US", "A")])
    inst = build_instance(t, "TOY", 1, settings=Settings(exclude_regions=frozenset({"cn"})))
    assert {c.region for c in inst.choices.values()} == {"US"}
    with pytest.raises(DataError, match="XX"):
        build_instance(t, "TOY", 1, settings=Settings(exclude_regions=frozenset({"XX"})))
    with pytest.raises(DataError, match="Nobody Inc"):
        build_instance(t, "TOY", 1, settings=Settings(exclude_companies=frozenset({"Nobody Inc"})))


def test_no_maker_message_names_only_the_parts_that_block_the_robot_and_why():
    """Review finding: the message named B, though its parent A is bought turnkey, and gave no reason."""
    t = toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0), "C": (3, 1.0)},
                   bom=[("ROBOT-TOY", "A", 1), ("ROBOT-TOY", "C", 1), ("A", "B", 1)],
                   sites=[site("A.JP", "A", "JP", offers="turnkey"), site("B.X", "B", moq=5), site("C.X", "C", moq=5)])
    with pytest.raises(DataError) as e:
        build_instance(t, "TOY", 1, settings=Settings(spares=False))
    msg = str(e.value)
    assert "no maker left for C" in msg and "B" not in msg.replace("ROBOT", "")
    assert "minimum order 5 above the need 1" in msg
