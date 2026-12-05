import pytest

from network.pass2.recompute2 import verify_world, walk
from network.pass2.tests.test_world_lp import one_world
from network.pass2.tests.toy2 import plan_on            # Plan2 for the chain on one mode (added in this task)
from network.pass2.world_lp import solve_world


def test_walk_matches_the_lp():
    s, smp, w, first, oc, _ = one_world(5.0)
    sol = solve_world(s, smp, w, first)
    plan = plan_on(s, "ocean")
    wk = walk(s, smp, plan, w, sol.e)
    assert wk.late == pytest.approx(2.0)
    assert verify_world(s, smp, plan, w, sol) == []


def test_tampered_expediting_is_reported():
    s, smp, w, first, oc, _ = one_world(5.0)
    sol = solve_world(s, smp, w, first)
    sol.e[(oc, "prem")] = 11.0                           # above its bound of 10
    assert any("bound" in p for p in verify_world(s, smp, plan_on(s, "ocean"), w, sol))


@pytest.mark.parametrize("kw", [dict(psi=7.0), dict(psi=1.0, growth=2.0), dict(psi=1.0, growth=7.0),
                                dict(psi=5.0, surge={"CN>US": 1.5}), dict(psi=7.0, budget=8.0),
                                dict(psi=7.0, growth=1.65, budget=40.0, state="T1", surge={"CN>US": 1.3})])
def test_every_toy_world_checks_out(kw):
    import dataclasses
    s, smp, w, first, oc, Q = one_world(**kw)
    plan = plan_on(s, "ocean")
    if kw.get("state") == "T1":                          # promise both duties; the budget makes one miss
        k = s.inst.options[oc].entry
        first |= {("w", k, "D1"): 1.0, ("w", k, "D2"): 1.0, ("Z", "T1"): 5.0}
        plan = dataclasses.replace(plan, w=frozenset({(k, "D1"), (k, "D2")}), z_state={"T1": 5.0})
    sol = solve_world(s, smp, w, first)
    assert verify_world(s, smp, plan, w, sol) == []


def test_a_promise_kept_to_floating_point_noise_is_kept():
    # D-064 (A-017): in a small AMR run the walk summed an arrival to 9.9e-14 days past a new duty's start, and a
    # promise price of $2.3e8 a day made that $2.3e-5 the LP never paid. A miss below 1e-9 days is noise, as in the
    # out-of-sample pricing (evaluate.price_plan).
    import dataclasses
    s, smp, w, first, oc, _ = one_world(7.0, state="T1")
    k = s.inst.options[oc].entry
    plan = dataclasses.replace(plan_on(s, "ocean"), w=frozenset({(k, "D1")}))
    T = s.t_eff[("D1", "T1")]
    arrive = walk(s, smp, plan, w, {}).arrive[oc]
    w2 = dataclasses.replace(w, tau={**w.tau, oc: w.tau[oc] + (T - arrive) + 1e-13})
    assert walk(s, smp, plan, w2, {}).arrive[oc] > T
    assert walk(s, smp, plan, w2, {}).promise_miss == {}
    w3 = dataclasses.replace(w, tau={**w.tau, oc: w.tau[oc] + (T - arrive) + 1e-6})
    assert walk(s, smp, plan, w3, {}).promise_miss == {(k, "D1"): pytest.approx(1e-6, rel=1e-3)}
