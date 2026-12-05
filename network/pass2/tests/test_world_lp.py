import random

import pytest

from network.pass2.data import Settings2, World
from network.pass2.rows import world_rows
from network.pass2.sampler import bind
from network.pass2.scenario import bounds, build_scenario
from network.pass2.tests.toy2 import chain, opt, toy_world_tables
from network.pass2.world_lp import critical_path, cut, phi, solve_world


def one_world(psi, budget=None, state="T0", duties=True, growth=1.0, surge=None):
    t, inst = chain()
    oc = opt(inst, "B.CN", "ocean")
    Q, mA, mr = (inst.choices[i].ready for i in ("B.CN|T", "A.OWN.BAY-AREA|C", inst.robot_choice))
    inst = inst.with_(deadline=Q + 30 + mA + mr, budget=budget)
    s = build_scenario(inst, t, toy_world_tables(duties=duties), Settings2(psi=psi, growth=growth))
    tau = {a: o.days for a, o in inst.options.items()} | {oc: 42.0}
    w = World(0, state, tau, {oc: 12.0}, {"B.CN|T": Q}, {(oc, k): v for k, v in bounds(s, oc, 12.0).items()},
              surge=surge or {})
    smp = bind(s, [w], [1.0])
    used = {oc, opt(inst, "A.OWN", "internal")}
    first = {("z", i): 1.0 for i in ("B.CN|T", "A.OWN.BAY-AREA|C", inst.robot_choice)}
    first |= {("y", a): 1.0 for a in used} | {("Z", state): 0.0}
    return s, smp, w, first, oc, Q


@pytest.mark.parametrize("psi,value,late,e_sw", [(0.0, 0.0, 12.0, 0.0), (5.0, 20.0, 2.0, 0.0), (7.0, 22.0, 0.0, 2.0)])
def test_premium_first_then_switch_or_lateness(psi, value, late, e_sw):
    s, smp, w, first, oc, _ = one_world(psi)
    sol = solve_world(s, smp, w, first)
    assert sol.value == pytest.approx(value) and sol.late == pytest.approx(late)
    assert sol.e.get((oc, "sw"), 0.0) == pytest.approx(e_sw)


@pytest.mark.parametrize("growth,value,late", [(2.0, 13.0, 2.0), (7.0, 17.0, 1.0)])
def test_rising_penalty(growth, value, late):           # D-054, psi = 1: day k costs growth**(k-1)
    s, smp, w, first, oc, _ = one_world(1.0, growth=growth)
    sol = solve_world(s, smp, w, first)                 # 10 premium days at 1, then a switch day at 6 only if
    assert sol.value == pytest.approx(value) and sol.late == pytest.approx(late)   # the 2nd late day costs more


def test_surge_raises_the_premium_price():              # D-055: 10 premium days at 1.5, 2 days late at 5
    s, smp, w, first, oc, _ = one_world(5.0, surge={"CN>US": 1.5})
    assert solve_world(s, smp, w, first).value == pytest.approx(25.0)


def test_budget_caps_expediting():                     # S6: B - Z = 8 buys 8 premium days, 4 days late at 7
    s, smp, w, first, oc, _ = one_world(7.0, budget=8.0)
    assert solve_world(s, smp, w, first).value == pytest.approx(8.0 + 4 * 7.0)


def test_promise_forces_expediting_even_at_psi_zero():
    s, smp, w, first, oc, Q = one_world(0.0, state="T1")
    k = s.inst.options[oc].entry
    s.t_eff[("D1", "T1")] = Q + 35                     # arrival Q + 42: the promise needs 7 days
    first |= {("w", k, "D1"): 1.0, ("Z", "T1"): 0.0}
    sol = solve_world(s, smp, w, first)
    assert sol.value == pytest.approx(7.0) and sol.late == pytest.approx(5.0)


def test_cut_exact_at_candidate_and_valid_elsewhere():       # A-011 repeated with two duties and segments
    s, smp, w, first, oc, Q = one_world(7.0, budget=40.0, state="T1", growth=1.65, surge={"CN>US": 1.3})
    k = s.inst.options[oc].entry
    first |= {("w", k, "D1"): 1.0, ("w", k, "D2"): 1.0, ("Z", "T1"): 5.0}
    rows = world_rows(s, smp, w)                               # all options: the cut must hold for any plan
    sol = solve_world(s, smp, w, first)
    c0, cf = cut(rows, sol.duals)
    val = lambda x: c0 + sum(v * x.get(key, 0.0) for key, v in cf.items())
    assert val(first) == pytest.approx(sol.value)
    rng = random.Random(0)
    for _ in range(1000):
        x = {key: float(rng.random() < .5) for key in first if key[0] in "zyw"} | {("Z", "T1"): rng.uniform(0, 40)}
        x[("z", s.inst.robot_choice)] = 1.0
        lp = solve_world(s, smp, w, x)
        if lp.status == "optimal":
            assert val(x) <= lp.value + 1e-6


def test_critical_path_and_phi():
    s, smp, w, first, oc, _ = one_world(5.0)
    sol = solve_world(s, smp, w, first)
    path = critical_path(s, w, sol, world_rows(s, smp, w))
    assert path[0] == oc and path[-1].endswith(":internal")
    assert phi(s, smp, w, path) == pytest.approx(20.0)        # 10 premium days at 1 + 2 days late at 5
    s2, smp2, w2, _, _, _ = one_world(1.0, growth=7.0)
    assert phi(s2, smp2, w2, path) == pytest.approx(17.0)     # as test_rising_penalty
    s0, smp0, w0, first0, _, _ = one_world(0.0)
    assert phi(s0, smp0, w0, path) == 0.0
