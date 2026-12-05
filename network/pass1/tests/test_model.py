import pytest
from network.pass1.data import Settings
from network.pass1.load import build_instance
from network.pass1.model import solve, build
from network.pass1.tests.toy import toy_tables, site, two_path, one_part
from network.pass1.tests.brute import brute

def check(inst, cost):
    sol = solve(inst)
    assert sol.status == "optimal" and sol.cost == pytest.approx(cost) and brute(inst)[0] == pytest.approx(cost)
    return sol

def test_consigned_cost_is_counted_once():                     # turnkey 100 vs make 30 + 2 x 20
    sol = check(build_instance(two_path(), "TOY", 1), 70)
    assert "A.X|C" in sol.used_choices and "A.X|T" not in sol.used_choices

def test_one_path_per_maker():
    b = build(build_instance(two_path(), "TOY", 1))
    b.v["z"]["A.X|T"].lb = b.v["z"]["A.X|C"].lb = 1
    b.m.optimize()
    assert b.m.Status == 3                                       # GRB.INFEASIBLE

@pytest.mark.parametrize("n,spares,cost,bought", [(40, True, 320, 40), (90, True, 600, 100), (90, False, 720, 90)])
def test_pays_its_tier_and_buys_up_to_a_cheaper_break(n, spares, cost, bought):
    sol = check(build_instance(one_part(), "TOY", n, settings=Settings(spares=spares)), cost)
    assert sol.q["A.X|T"] == pytest.approx(bought)

def test_consolidation_is_rewarded():
    t = toy_tables(parts={"M1": (1, 1.0), "M2": (1, 1.0), "A": (3, 1.0)},
                   bom=[("ROBOT-TOY", "M1", 1), ("ROBOT-TOY", "M2", 1), ("M1", "A", 1), ("M2", "A", 1)], own={"M1": {}, "M2": {}},
                   sites=[site("A.X", "A", price=10), site("A.Y", "A", price=10)],
                   breaks=[("A.X", 1, 10), ("A.X", 100, 6), ("A.Y", 1, 10), ("A.Y", 100, 6)])
    sol = check(build_instance(t, "TOY", 50), 600)
    assert len({i for i in sol.used_choices if i.startswith("A.")}) == 1

@pytest.mark.parametrize("n,cost,maker", [(10, 100, "A.X|T"), (100, 700, "A.Y|T")])
def test_order_size_changes_the_maker(n, cost, maker):
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.X", "A", price=10), site("A.Y", "A", price=15)], breaks=[("A.Y", 1, 15), ("A.Y", 100, 7)])
    assert maker in check(build_instance(t, "TOY", n), cost).used_choices

@pytest.mark.parametrize("n,cost,maker,bought", [(10, 90, "A.Y|T", 10), (30, 250, "A.X|T", 50)])
def test_minimum_order_forces_the_minimum_or_another_maker(n, cost, maker, bought):
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.X", "A", price=5, moq=50), site("A.Y", "A", price=9)])
    sol = check(build_instance(t, "TOY", n), cost)
    assert sol.q[maker] == pytest.approx(bought)

@pytest.mark.parametrize("us_price,cost,maker", [(110, 110, "A.US|T"), (130, 125, "A.CN|T")])
def test_tariff_only_on_the_import_option(us_price, cost, maker):
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.CN", "A", "CN", price=100), site("A.US", "A", price=us_price)],
                   tariffs=[dict(program="S301-CN", origin="CN", part_ids="A", rate="0.25", excludes="", use="default", kind="sourced")])
    assert maker in check(build_instance(t, "TOY", 1), cost).used_choices

def test_customs_fees_once_for_two_own_plant_buyers():
    t = toy_tables(parts={"M1": (1, 1.0), "M2": (1, 1.0), "C": (3, 1.0)},
                   bom=[("ROBOT-TOY", "M1", 1), ("ROBOT-TOY", "M2", 1), ("M1", "C", 1), ("M2", "C", 1)],
                   own={"M1": {}, "M2": {}}, sites=[site("C.CN", "C", "CN", price=1000)],
                   fees={"mpf_rate": 0.003464, "mpf_min": 34.58, "hmf_rate": 0.00125, "broker_fee": 275,
                         "bond_single_rate": 0.0075, "bond_single_min": 50, "drayage": 1000})
    assert check(build_instance(t, "TOY", 1), 3362.08).entries == {"C.CN>OWN:ocean"}

def test_budget_and_us_content():
    inst = build_instance(two_path(), "TOY", 1)
    assert solve(inst.with_(budget=60)).status == "infeasible" and solve(inst.with_(budget=80)).cost == pytest.approx(70)
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.CN", "A", "CN", price=50), site("A.US", "A", price=100)])
    assert check(build_instance(t, "TOY", 1), 50)
    assert solve(build_instance(t, "TOY", 1, settings=Settings(us_floor=0.65))).cost == pytest.approx(100)


def test_idle_fixed_charges_are_not_counted():
    """Within Gurobi's gap a plan may keep a customs entry open with nothing shipped through it; the plan's cost is
    what it ships (found at N = 10,000 on the real data: $359.58 = broker + MPF minimum + bond minimum)."""
    from network.pass1.model import extract
    from network.pass1.recompute import recompute
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.CN", "A", "CN", price=100), site("A.US", "A", price=50)],
                   fees={"broker_fee": 275, "mpf_min": 34.58, "bond_single_min": 50})
    inst = build_instance(t, "TOY", 1)
    b = build(inst)
    b.v["e"]["A.CN>OWN:ocean"].lb = 1
    b.m.optimize()
    sol = extract(b, inst)
    assert sol.cost == pytest.approx(recompute(inst, sol).total) == pytest.approx(50)
    assert sol.entries == set() and sol.idle == pytest.approx(359.58)


def spare_dump_toy():
    """R <- 1 A and 1 P; P <- 1 A. A.CN sells only 100 or more ($100, 25% duty); the robot needs 10 A directly.
    P.US sells P turnkey at $50; P.CN could build P from A but charges $500 to make it, so it is not worth using."""
    cn_a = dict(program="S301-CN", origin="CN", part_ids="A", rate="0.25", excludes="", use="default", kind="sourced")
    return toy_tables(parts={"A": (3, 1.0), "P": (2, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("ROBOT-TOY", "P", 1), ("P", "A", 1)],
                      sites=[site("A.CN", "A", "CN", price=100, moq=100),
                             site("P.US", "P", price=50, offers="turnkey"),
                             site("P.CN", "P", "CN", price=600, offers="consigned", make_price=500, make_weeks=1)],
                      tariffs=[cn_a])


def test_spares_ship_only_to_makers_that_build():
    """Review finding: spares bought to reach a minimum order were sent by truck to P.CN, which builds nothing, so
    they paid no duty ($10,750). Spares travel with the order (design §5.4): all 100 A go to the robot and pay duty."""
    inst = build_instance(spare_dump_toy(), "TOY", 10)
    sol = solve(inst)
    assert sol.cost == pytest.approx(brute(inst)[0]) == pytest.approx(13_000)
    for a, xa in sol.x.items():
        if xa > 1e-9:
            assert sol.q.get(inst.options[a].dst, 0) > 1e-9 or inst.options[a].dst == inst.robot_choice


def test_us_floor_of_zero_adds_no_constraint():
    """D-041: --us-floor 0 turns the US-content floor off (no C17 row), whatever the robot's default."""
    from network.pass1.model import build
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                   sites=[site("A.CN", "A", "CN", price=50), site("A.US", "A", price=100)])
    assert build(build_instance(t, "TOY", 1, settings=Settings(us_floor=0.0))).cons["us_floor"] is None
    assert build(build_instance(t, "TOY", 1, settings=Settings(us_floor=0.65))).cons["us_floor"] is not None


def test_equal_cost_makers_tie_break_to_the_earlier_one():
    """D-043: two makers at the same price; the plan names the one that is ready first, at the same cost."""
    for weeks in ((9, 2), (2, 9)):
        t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                       sites=[site("A.P", "A", price=50, lead_weeks=weeks[0]),
                              site("A.Q", "A", price=50, lead_weeks=weeks[1])])
        inst = build_instance(t, "TOY", 1)
        sol = check(inst, 50 + inst.choices[inst.robot_choice].tiers[0].kappa)
        cost, ready = brute(inst)            # the referee keeps the cheapest plan, then the earliest
        assert sol.ready == pytest.approx(ready, abs=1e-6)
        assert {inst.choices[i].site for i in sol.used_choices if i != inst.robot_choice} == \
            {"A.Q" if weeks[1] < weeks[0] else "A.P"}
