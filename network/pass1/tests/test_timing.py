import pytest
from network.pass1.data import Settings
from network.pass1.load import build_instance
from network.pass1.model import solve
from network.pass1.recompute import plan_ready
from network.pass1.tests.toy import toy_tables, site, two_path
from network.pass1.tests.brute import brute

@pytest.mark.parametrize("deadline,cost,ready", [(200, 70, 95), (80, 100, 72), (None, 70, 95)])
def test_deadline_picks_the_cheapest_plan_that_is_on_time(deadline, cost, ready):
    inst = build_instance(two_path(), "TOY", 1, deadline=deadline)
    sol = solve(inst)
    assert sol.cost == pytest.approx(cost) and plan_ready(inst, sol) == ready and brute(inst) == (pytest.approx(cost), ready)

def test_impossible_deadline_has_no_plan():
    assert solve(build_instance(two_path(), "TOY", 1, deadline=50)).status == "infeasible"

def test_consigned_is_ready_after_its_last_input_plus_make_time():
    t = toy_tables(parts={"A": (2, 1.0), "B1": (3, 1.0), "B2": (3, 1.0)},
                   bom=[("ROBOT-TOY", "A", 1), ("A", "B1", 1), ("A", "B2", 1)],
                   sites=[site("A.X", "A", offers="consigned", make_weeks=1),
                          site("B1.X", "B1", lead_weeks=2), site("B2.X", "B2", lead_weeks=4)])
    inst = build_instance(t, "TOY", 1)
    assert plan_ready(inst, solve(inst)) == 39 and solve(inst, objective="time").t[inst.robot_choice] == pytest.approx(39)

@pytest.mark.parametrize("n,lines,ready", [(10, 1, 23), (20, 1, 37), (20, 2, 23)])
def test_own_plant_time_doubles_with_units_and_halves_with_lines(n, lines, ready):
    t = toy_tables(parts={"M": (1, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "M", 1), ("M", "B", 1)],
                   own={"M": dict(batch_days=14, batch_units=10)}, sites=[site("B.X", "B", lead_weeks=1)])
    inst = build_instance(t, "TOY", n, settings=Settings(lines=lines))
    assert plan_ready(inst, solve(inst)) == ready
