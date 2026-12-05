import pytest
from network.pass1.load import build_instance
from network.pass1.model import solve
from network.pass1.recompute import recompute
from network.pass1.checks import reality_checks
from network.pass1.tests.toy import toy_tables, site

def flags_for(sites, n=10, ranges=None, lanes=None):
    t = toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)], sites=sites, lanes=lanes)
    inst = build_instance(t, "TOY", n)
    sol = solve(inst)
    return {f.kind: f for f in reality_checks(inst, sol, recompute(inst, sol), ranges or {})}

def test_a_planted_too_good_option_raises_a_flag():
    f = flags_for([site("A.CN", "A", "CN", price=10), site("A.US", "A", price=100)])["cheaper"]
    assert f.part == "A" and f.numbers["chosen"] < 0.7 * f.numbers["alternative"] and f.status == "unreviewed"

def test_much_faster_option_is_flagged():
    assert "faster" in flags_for([site("A.US", "A", price=99, lead_weeks=1), site("A.CN", "A", "CN", price=100, lead_weeks=20)])

def test_range_simulated_flat_and_capacity_flags():
    f = flags_for([site("A.X", "A", price=10, conf="synthetic", capacity=5)], n=100, ranges={"TOY": (1000, 2000, "toy")})
    assert {"range", "simulated", "flat price", "capacity"} <= set(f)
    assert all(x.numbers for x in f.values())
