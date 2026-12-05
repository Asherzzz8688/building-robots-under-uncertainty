import pytest
from network.pass1.load import read_tables, build_instance
from network.pass1.model import solve
from network.pass1.recompute import recompute, verify
from network.pass1.variants import lp_bound
from network.pass1.run import main
pytestmark = pytest.mark.solve

@pytest.fixture(scope="module")
def tables():
    return read_tables()

@pytest.mark.parametrize("robot", ["HUM", "COB", "AMR"])
@pytest.mark.parametrize("n", [1, 10, 500, 10_000])
def test_real_plan_checks(tables, robot, n):
    inst = build_instance(tables, robot, n)
    sol = solve(inst)
    assert sol.status in ("optimal", "time_limit") and sol.cost is not None
    rec = recompute(inst, sol)
    assert verify(inst, sol, rec) == []
    assert lp_bound(inst) <= sol.cost + 1e-6
    accepted = {(r["part_id"], r["spec_class"]) for r in tables.required_class if r["robot"] == robot}
    graded = {p for p, _ in accepted}
    for i in sol.used_choices:
        c = inst.choices[i]
        assert c.part not in graded or (c.part, c.spec_class) in accepted
    r = inst.robot_choice
    for child, b in inst.parts[inst.choices[r].part].children.items():
        shipped = sum(sol.x.get(a, 0) for a in inst.opts_in(r, child))
        own_only = all(inst.choices[inst.options[a].src].own for a in inst.opts_in(r, child) if sol.x.get(a, 0) > 1e-9)
        assert shipped >= b * n - 1e-6                    # recipe x N; outside makers (e.g. HAND) may add spares
        if own_only:
            assert shipped == pytest.approx(b * n)        # own-plant modules: exactly recipe x N
    print(robot, n, f"${sol.cost:,.0f}", f"${sol.cost / n:,.0f}/robot", f"day {rec.ready[r]:.0f}", f"gap {sol.gap}",
          f"lp ${lp_bound(inst):,.0f}", f"{sol.seconds:.2f}s", sol.size)

def test_impossible_deadline_exits_with_a_diagnosis(tmp_path):
    assert main(["--robot", "HUM", "--n", "10", "--deadline", "30", "--out", str(tmp_path)]) == 2
    run = next(tmp_path.iterdir())
    assert "deadline" in (run / "no_plan_fits.csv").read_text()


def test_diagnosis_rows_report_their_plans_ready_day_and_cheapest_cost(tables):
    """Review findings: under a cost objective the model's ready variable is arbitrary (it showed the horizon), and
    the "fastest within the budget" row showed an arbitrary plan's cost (exactly the budget)."""
    from network.pass1.data import Settings
    from network.pass1.recompute import plan_ready
    from network.pass1.variants import no_plan_fits
    inst = build_instance(tables, "HUM", 10, settings=Settings(us_floor=1.0, us_level="full"))
    rows = {r["name"]: r for r in no_plan_fits(inst).rows}
    w = solve(inst.with_(settings=Settings()))
    assert rows["without the US-content floor"]["ready"] == pytest.approx(plan_ready(inst, w), abs=0.5)
    inst = build_instance(tables, "HUM", 10, 100, 800_000)
    rows = {r["name"]: r for r in no_plan_fits(inst).rows}
    fb = rows["fastest within the budget"]
    best = solve(inst.with_(deadline=fb["ready"] + 1e-6 * fb["ready"]))
    assert fb["cost"] == pytest.approx(best.cost, rel=1e-3)


def test_plans_are_solved_to_the_proven_best(tables):
    """D-039: the gap is 0. At Gurobi's default 1e-4, HUM N=10 stopped at a plan $38.84 above the best and 53 days
    later; a curve point came out cheaper than the cheapest plan, and adding the US floor made a plan cheaper."""
    from network.pass1.data import Settings
    from network.pass1.variants import curve
    inst = build_instance(tables, "HUM", 10)
    sol = solve(inst)
    assert inst.settings.mip_gap == 0 and sol.gap <= 1e-9
    assert all(p.cost >= sol.cost - 1e-6 * sol.cost for p in curve(inst) if p.cost is not None)
    floor = solve(build_instance(tables, "HUM", 10, settings=Settings(us_floor=0.65)))
    assert floor.cost is None or floor.cost >= sol.cost - 1e-6 * sol.cost


def test_equal_cost_plans_take_the_earliest_ready_day(tables):
    """D-043 (P-014): COB at N = 10 has two equally cheap makers of one part (Leaderdrive and Leadshine at the $720
    benchmark, 16 and 12 weeks). The plan came back on day 131.5 when day 103.5 costs the same."""
    from dataclasses import replace
    from network.pass1.recompute import plan_ready
    inst = build_instance(tables, "COB", 10)
    sol = solve(inst)
    assert sol.cost == pytest.approx(168_920.895, rel=1e-8) and sol.gap <= 1e-9
    assert plan_ready(inst, sol) == pytest.approx(103.5) and sol.ready == pytest.approx(103.5)
    off = solve(inst.with_(settings=replace(inst.settings, tie_break=False)))
    assert off.cost == pytest.approx(sol.cost, rel=1e-9) and plan_ready(inst, off) >= plan_ready(inst, sol) - 1e-9
