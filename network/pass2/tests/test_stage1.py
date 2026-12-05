import pytest

from network.pass1.load import build_instance
from network.pass1.model import build
from network.pass1.tests.toy import two_path


def test_stage1_has_no_timeline_no_bond_no_budget():
    inst = build_instance(two_path(), "TOY", 1, deadline=5, budget=10.0)
    b = build(inst, stage1=True)
    names = {c.ConstrName.split("[")[0] for c in b.m.getConstrs()}
    assert not names & {"C9", "C10", "C12", "C13", "C16a", "C16b"}
    assert b.v["t"] == {} and b.v["bond"] == {}
    b.m.optimize()
    assert b.m.ObjVal == pytest.approx(70.0)          # deadline and budget gone; bond is 0 on the US-only toy


def test_a_stop_that_is_not_the_time_limit_says_what_it_was():
    # Task 15 pilot: AMR's S = 200 extensive form stopped after 124 s of a 300 s limit and was reported "time_limit"
    from gurobipy import GRB
    from network.pass2.first_stage import plan_from, status_name

    class Stopped:
        NumVars = NumBinVars = NumConstrs = SolCount = 0
        Runtime = 1.0

        def __init__(self, status):
            self.Status = status

    assert status_name(GRB.OPTIMAL) == "optimal" and status_name(GRB.TIME_LIMIT) == "time_limit"
    assert status_name(GRB.NUMERIC) == "numeric" and status_name(GRB.SUBOPTIMAL) == "suboptimal"
    assert status_name(GRB.INTERRUPTED) == "interrupted" and status_name(GRB.MEM_LIMIT) == "mem_limit"
    assert plan_from(None, None, None, Stopped(GRB.NUMERIC)).status == "numeric"
    assert plan_from(None, None, None, Stopped(GRB.TIME_LIMIT)).status == "time_limit"


def test_a_flow_whose_binary_is_off_is_no_flow():                                          # A-017, D-062
    """Within its integrality tolerance the solver can leave a quantity flowing through a big-M row whose binary is
    off: q <= cap * z with z at 1e-9. HUM N100's time-limited incumbent bought 0.0002-0.005 units at four makers whose
    z was 0. The model charged no setup for them; pass 1's recompute charged each one's whole setup ($972k), and the
    pricing put their quotes on the timeline. The plan drops such flows."""
    from types import SimpleNamespace as NS
    from network.pass1.data import Solution
    from network.pass2.first_stage import drop_leaks
    on, off = NS(X=1.0), NS(X=1e-9)
    b = NS(v={"z": {"A": on, "B": off, "R": on}, "y": {"A>R": on, "B>R": off}})
    sol = Solution(status="time_limit", q={"A": 10.0, "B": 0.003, "R": 1.0}, x={"A>R": 10.0, "B>R": 0.003},
                   used_options={"A>R", "B>R"}, used_choices={"A", "B", "R"})
    out, leaks = drop_leaks(sol, b)
    assert out.q == {"A": 10.0, "B": 0.0, "R": 1.0} and out.x == {"A>R": 10.0, "B>R": 0.0}
    assert out.used_options == {"A>R"} and out.used_choices == {"A", "R"}
    assert leaks == {"q": {"B": 0.003}, "x": {"B>R": 0.003}}
    same, none = drop_leaks(out, b)
    assert same.q == out.q and none == {}
