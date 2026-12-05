import pytest
from network.pass1.load import build_instance
from network.pass1.model import solve
from network.pass1.variants import lp_bound, what_if, fastest, curve, no_plan_fits
from network.pass1.tests.toy import toy_tables, site, two_path, one_part

def test_lp_bound_is_below_the_optimum():
    inst = build_instance(one_part(setup=500), "TOY", 40)                 # MILP 820; the LP spreads the setup and the tiers
    assert lp_bound(inst) < solve(inst).cost - 1

def test_what_if_one_more_robot_and_module_inputs():
    inst = build_instance(two_path(), "TOY", 1)
    w = what_if(inst, solve(inst))
    assert w.robot == pytest.approx(70) and w.inputs["A"] == pytest.approx(70) and "valid while" in w.note

def test_fastest_plan_and_its_cost():
    inst = build_instance(two_path(), "TOY", 1, deadline=500, budget=1)
    f = fastest(inst)
    assert f.t[inst.robot_choice] == pytest.approx(72) and f.cost == pytest.approx(100)

def test_cost_vs_deadline_curve():
    pts = curve(build_instance(two_path(), "TOY", 1))
    assert len(pts) == 12 and pts[0].deadline == 72 and pts[-1].deadline == 95
    assert pts[0].cost == pytest.approx(100) and pts[-1].cost == pytest.approx(70)
    assert all(a.cost >= b.cost - 1e-9 for a, b in zip(pts, pts[1:])) and any("A.X" in c for c in pts[-1].changes)

@pytest.mark.parametrize("deadline,budget,fails,short", [
    (50, None, ["deadline"], 22), (None, 60, ["budget"], 10), (80, 80, ["deadline and budget together"], None)])
def test_no_plan_fits_names_the_limit(deadline, budget, fails, short):
    d = no_plan_fits(build_instance(two_path(), "TOY", 1, deadline=deadline, budget=budget))
    assert d.fails == fails
    if short is not None:
        assert next(r for r in d.rows if r["short_by"] is not None)["short_by"] == pytest.approx(short)


def test_reduced_cost_of_an_unused_maker_counts_its_price():
    """Review finding: an option from an unused maker was priced without the maker's own price (HUM N=10 showed
    -4,999 for an NVIDIA SoC). A.Z at $15 against the chosen A.X at $10 is $5 from being worth using."""
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.X", "A", price=10), site("A.Z", "A", price=15)])
    inst = build_instance(t, "TOY", 1)
    w = what_if(inst, solve(inst))
    assert w.reduced == {"A.Z|T>ROBOT-TOY.OWN.BAY-AREA|C:truck": pytest.approx(5)}


def test_a_size_the_data_cannot_build_is_reported_not_raised():
    """Review finding: --no-spares --sizes 1 raised a DataError and the main plan was never written."""
    from network.pass1.data import Settings
    from network.pass1.variants import sizes
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)], sites=[site("A.X", "A", price=10, moq=5)])
    inst = build_instance(t, "TOY", 10, settings=Settings(spares=False))
    rows = sizes(t, inst, [1, 20])
    assert rows[0]["cost"] is None and "no maker left for A" in rows[0]["status"]
    assert rows[1]["cost"] == pytest.approx(200)
