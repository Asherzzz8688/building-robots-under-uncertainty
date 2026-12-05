"""Brute force on the chain toy (plan Task 8): every plan (B by ocean or by air) times every promise subset of its
entry's duties, each world priced by an exact 1-D recourse. Independent of rows.py and the solvers: the first
stage comes from pass 1's recompute plus the formulas of F§4/F§5.1, the recourse from a scan of breakpoints."""
from __future__ import annotations

import math
from itertools import combinations

from network.pass1.recompute import recompute, solution_from_plan
from network.pass2.data import PSI_P_HARD
from network.pass2.tests.toy2 import opt

INF = float("inf")


def _late_usd(prices: tuple, days: float) -> float:
    if days <= 0:
        return 0.0
    K = len(prices)
    whole = int(math.floor(days))
    usd = sum(prices[min(k, K) - 1] for k in range(1, whole + 1))
    return usd + (days - whole) * prices[min(whole + 1, K) - 1]


def _price(scn, world, a, g) -> float:
    if g.kind == "dest" or not scn.settings.surge:
        return g.chi
    oc = scn.ocean_of.get(a)
    if oc is not None and world.tau.get(oc, scn.inst.options[oc].days) > scn.tau_bad[oc]:
        return g.chi * world.surge.get(scn.route_of[a], 1.0)
    return g.chi


def _world(scn, smp, world, a, k, prom, Zxi, hard_prom) -> float:
    inst = scn.inst
    o = inst.options[a]
    tB = world.quote.get(o.src, inst.choices[o.src].ready)
    arrive = tB + world.tau.get(a, o.days)
    ready = arrive + inst.choices[o.dst].ready
    for b, ob in inst.options.items():                     # the rest of the chain: A to the robot (no segments)
        if ob.src == o.dst:
            ready += world.tau.get(b, ob.days) + inst.choices[ob.dst].ready
    L = ready - inst.deadline
    segs = sorted((_price(scn, world, a, g), world.ebar.get((a, g.kind), 0.0)) for g in scn.segments.get(a, ()))
    segs = [(c, b) for c, b in segs if b > 0]

    def buy(e):
        tot, left = 0.0, e
        for c, b in segs:
            take = min(b, left)
            tot, left = tot + c * take, left - take
        return tot

    emax = sum(b for _, b in segs)
    if inst.budget is not None:                            # S6: expediting within B - Z
        left, cap = inst.budget - Zxi, 0.0
        for c, b in segs:
            take = b if c * b <= left else max(0.0, left / c)
            cap, left = cap + take, left - c * take
            if take < b:
                break
        emax = min(emax, cap)
    P = [arrive - scn.t_eff[(n, world.state)] for n in prom if (k, n, world.state) in scn.theta_new]
    lo = 0.0
    if hard_prom:
        lo = max([lo] + P)
    if scn.settings.deadline_mode == "hard":
        lo = max(lo, L)
    if lo > emax + 1e-9:
        return INF
    pts = {lo, emax, L} | set(P) | {L - j for j in range(len(smp.late) + 1)}
    acc = 0.0
    for _, b in segs:
        acc += b
        pts.add(acc)
    pts = {min(max(e, lo), emax) for e in pts}

    st = scn.settings
    ceiling = st.late_cap if st.late_cap is not None else INF

    def cost(e):
        c = buy(e)
        if st.deadline_mode != "hard":
            c += min(_late_usd(smp.late, L - e), ceiling)      # the order's late cost stops at its ceiling
        if not hard_prom:
            c += smp.psi_p * sum(max(0.0, p - e) for p in P)
        return c

    return min(cost(e) for e in pts)


def brute2(scn, smp) -> tuple[float, str, frozenset]:
    inst, ib, st = scn.inst, smp.inst_bar, scn.settings
    fees = ib.fees
    hard_prom = st.promise_rows == "hard" or (st.promise_rows == "auto" and smp.psi_p > PSI_P_HARD)
    best = (INF, "", frozenset())
    nB, nA = inst.parts["B"].need, inst.parts["A"].need
    for mode in ("ocean", "air"):
        a, ai = opt(inst, "B.CN", mode), opt(inst, "A.OWN", "internal")
        q = {"B.CN|T": nB, "A.OWN.BAY-AREA|C": nA, inst.robot_choice: inst.n}
        rec = recompute(ib, solution_from_plan(ib, q, {a: nB, ai: nA}))
        zbase = rec.total - sum(line["usd"] for line in rec.lines if line["component"] == "bond")
        k = inst.options[a].entry
        o = ib.options[a]
        value = ib.choices[o.src].vhat * nB
        duty = (1 + o.theta) * value
        duties = scn.entry_duties.get(k, ())
        allowed = duties if st.duty_mode == "entry_date" else ()
        for r in range(len(allowed) + 1):
            for prom in combinations(allowed, r):
                vnew = {n: (max(0.0, value - scn.vbar[k]) if n in prom else value) for n in duties}
                Z = {}
                for xi in scn.states:
                    new = sum(scn.theta_new.get((k, n, xi), 0.0) * vnew[n] for n in duties)
                    bond = max(fees.bond_min, fees.bond_rate * (duty + new))
                    Z[xi] = zbase + bond + new
                if inst.budget is not None and any(z > inst.budget + 1e-9 for z in Z.values()):
                    continue
                tot = sum(P * Z[xi] for xi, P in scn.states.items())
                for w, p in zip(smp.worlds, smp.p):
                    tot += p * _world(scn, smp, w, a, k, prom, Z[w.state], hard_prom)
                if tot < best[0]:
                    best = (tot, mode, frozenset((k, n) for n in prom))
    return best
