import pytest
from network.pass1.load import build_instance
from network.pass1.recompute import recompute, verify, solution_from_plan
from network.pass1.tests.toy import toy_tables, site

FEES = {"mpf_rate": 0.003464, "mpf_min": 34.58, "mpf_max": 670.86, "hmf_rate": 0.00125, "broker_fee": 275,
        "bond_single_rate": 0.0075, "bond_single_min": 50, "drayage": 1000, "cargo_insurance": 0.005,
        "in_transit_carrying": 0.15}
CN_A = dict(program="S301-CN", origin="CN", part_ids="A", rate="0.25", excludes="", use="default", kind="sourced")

def one_import(price):
    t = toy_tables(parts={"A": (3, 1.5)}, bom=[("ROBOT-TOY", "A", 2)],
                   sites=[site("A.CN", "A", "CN", price=price, lead_weeks=5)],
                   lanes=[("CN", "US", "ocean", 30, 2.0), ("US", "US", "truck", 2, 0.0)], tariffs=[CN_A], fees=FEES)
    inst = build_instance(t, "TOY", 10)
    a = next(iter(inst.options))
    return inst, solution_from_plan(inst, {"A.CN|T": 20, inst.robot_choice: 10}, {a: 20})

def test_every_cost_line_of_an_import():
    inst, sol = one_import(100)
    rec = recompute(inst, sol)
    by = {(l["component"], l["detail"]): l["usd"] for l in rec.lines}
    assert by[("making", "A.CN|T")] == 2000 and by[("freight", "A")] == pytest.approx(60)
    assert by[("tariff", "S301-CN")] == 500 and by[("hmf", "A")] == pytest.approx(2.5)
    assert by[("insurance", "A")] == pytest.approx(10) and by[("carrying", "A")] == pytest.approx(9000 / 365)
    assert by[("mpf", "A.CN>OWN:ocean")] == 34.58 and by[("bond", "A.CN>OWN:ocean")] == 50
    assert by[("broker", "A.CN>OWN:ocean")] == 275 and by[("drayage", "A.CN>OWN:ocean")] == 1000
    assert rec.total == pytest.approx(3956.737534, abs=1e-5)
    assert rec.ready[inst.robot_choice] == 65 and rec.critical == [inst.robot_choice, "A.CN|T"]

def test_mpf_cap_is_reported_not_hidden():
    inst, sol = one_import(100_000)
    rec = recompute(inst, sol)
    assert rec.total - rec.total_capped == pytest.approx(0.003464 * 2_000_000 - 670.86)

def test_verify_catches_a_late_plan_and_a_wrong_cost():
    inst, sol = one_import(100)
    rec = recompute(inst, sol)
    sol.cost, sol.t = rec.total, {inst.robot_choice: 65}
    assert verify(inst, sol, rec) == []
    sol.t = {inst.robot_choice: 60}
    assert any("timeline" in p for p in verify(inst, sol, rec))
    sol.t, sol.cost = {inst.robot_choice: 65}, rec.total + 5
    assert any("cost" in p for p in verify(inst.with_(deadline=64), sol, rec))
    assert any("late" in p for p in verify(inst.with_(deadline=64), sol, rec))


def test_label_shares_count_each_cost_under_its_own_label():
    # milestone-1 follow-up: duty lines sum over every part under one program, and the summed line took the weakest
    # label, so one simulated customs value marked the whole program's duty simulated (COB: 41% or 60% simulated,
    # depending on which of two equally good force-sensor makers was named)
    cn_ab = dict(CN_A, part_ids="A;B")
    t = toy_tables(parts={"A": (3, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 2), ("ROBOT-TOY", "B", 1)],
                   sites=[site("A.CN", "A", "CN", price=100), site("B.CN", "B", "CN", price=50)],
                   lanes=[("CN", "US", "ocean", 30, 0.0), ("US", "US", "truck", 2, 0.0)], tariffs=[cn_ab])
    inst = build_instance(t, "TOY", 10)
    inst.choices["B.CN|T"].prov["vhat"] = ("simulated", "test: a guessed customs value")
    x = {a: (20 if o.src == "A.CN|T" else 10) for a, o in inst.options.items()
         if o.dst == inst.robot_choice and o.src in ("A.CN|T", "B.CN|T")}
    assert len(x) == 2, sorted(inst.options)
    rec = recompute(inst, solution_from_plan(inst, {"A.CN|T": 20, "B.CN|T": 10, inst.robot_choice: 10}, x))
    assert rec.total == pytest.approx(2000 + 500 + 0.25 * 2500)
    assert rec.shares["simulated"] * rec.total == pytest.approx(0.25 * 500)      # only B's duty
    by_kind = {}
    for l in rec.lines:
        by_kind[l["kind"]] = by_kind.get(l["kind"], 0.0) + l["usd"]
    assert by_kind == pytest.approx({k: v * rec.total for k, v in rec.shares.items()})   # the cost file agrees


def test_verify_flags_inputs_sent_to_a_maker_that_builds_nothing():
    from network.pass1.recompute import solution_from_plan
    from network.pass1.tests.test_model import spare_dump_toy
    inst = build_instance(spare_dump_toy(), "TOY", 10)
    r = inst.robot_choice
    q = {r: 10, "A.CN|T": 100, "P.US|T": 10}
    own = "ROBOT-TOY.OWN.BAY-AREA|C"
    x = {f"A.CN|T>{own}:ocean": 10, "A.CN|T>P.CN|C:truck": 90, f"P.US|T>{own}:truck": 10}
    assert all(a in inst.options for a in x), sorted(inst.options)
    sol = solution_from_plan(inst, q, x)
    probs = verify(inst, sol, recompute(inst, sol))
    assert any("builds nothing" in p for p in probs), probs
