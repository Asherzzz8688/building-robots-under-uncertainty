"""A fixed plan priced in worlds it was not chosen on (formulation F§6.1 step 3, plan Task 10, call 11).

Per world: the world LP with the plan's promises as hard rows; a promise that cannot be kept is dropped (largest
miss first, read from a soft solve) and counted as broken. A promise still held was kept by its row and pays no new
duty. Any other entry pays it as it would really be paid (rule "real"): when its goods arrive after the duty's start
day, beyond float noise; with --duty-mode every_import, on every import in a duty state. Rule "model" charges the
model's own cautious way: every unpromised entry in every world of a duty state (the SAA gap's upper bound, F§6.1).
The bond follows the duty paid. Z_base takes the carrying cost at the world's lane days. Lateness is priced by the day
prices.
"""
from __future__ import annotations

import dataclasses
import math
from dataclasses import dataclass, field

from network.pass1.data import unit_cost
from network.pass1.recompute import recompute
from network.pass2.data import Plan2, Scenario, World
from network.pass2.first_stage import ceiling_paid, first_values
from network.pass2.recompute2 import _late_usd, _price, walk
from network.pass2.rows import world_rows
from network.pass2.sampler import bind
from network.pass2.world_lp import solve_rows, solve_world


@dataclass
class Priced:
    mean: float
    sd: float
    n: int
    half95: float
    late_mean: float
    p_late: float
    expedite_mean: float
    duty_new_mean: float
    broken: int
    by_state: dict = field(default_factory=dict)
    per_world: list = field(default_factory=list)
    weights: list = field(default_factory=list)      # each world's weight (normalized), for the bootstrap
    over_budget: dict = field(default_factory=dict)  # tariff state -> how far the plan's cost Z exceeds the budget
    at_ceiling: float = 0.0                          # D-058: weighted share of worlds whose late cost hit the ceiling


ARRIVE_TOL = 1e-6      # relative: an arrival this close to a duty's start day is on it (LP and float noise)


def pays_new_duty(arrive: float, t_eff: float, promised: bool, *, rule: str = "real",
                  duty_mode: str = "entry_date") -> bool:
    """Whether an entry pays a new duty in a world of a state that holds it (review findings 1, 2, 5)."""
    if promised:
        return False
    if rule == "model" or duty_mode == "every_import":
        return True
    return arrive > t_eff + ARRIVE_TOL * max(1.0, abs(t_eff))


def _lam(inst, a: str, days: float) -> float:
    o = inst.options[a]
    if o.mode == "internal":
        return o.lam
    lam, _ = unit_cost(usd_per_kg=o.usd_per_kg, kg=o.kg, vhat=inst.choices[o.src].vhat, days=days, imp=o.imp,
                       cross=o.cross, ocean=o.mode == "ocean", programs=o.programs, fees=inst.fees)
    return lam


def price_plan(scn: Scenario, plan: Plan2, worlds: list[World], p: list[float], *, rule: str = "real") -> Priced:
    """Out of sample, the deadline is soft in every mode: a fixed plan in an unseen world is late, not infeasible.
    Chance mode is priced as penalty mode (its late-or-not choice belongs to the sample); in hard mode the LP first
    tries to meet the deadline and is priced as penalty mode in a world where it cannot."""
    inst, st = scn.inst, scn.settings
    smp = bind(scn, worlds, p)
    soft_scn = dataclasses.replace(scn, settings=dataclasses.replace(st, deadline_mode="penalty", eps=None))
    own_scn = scn if st.deadline_mode == "hard" else soft_scn
    base = plan.base
    used = set(base.used_options)
    rec = recompute(inst, base)
    zbase = rec.total - sum(line["usd"] for line in rec.lines if line["component"] == "bond")
    lam_typ = {a: _lam(inst, a, inst.options[a].days) for a in used}
    # The sample's ceiling choices (zc) are keyed by world id, and fresh worlds reuse ids: drop them and decide the
    # ceiling per world below (D-058)
    first0 = {k: v for k, v in first_values(plan, scn, smp).items() if k[0] != "zc"}
    C = st.ceiling
    # A plan made elsewhere (pass 1's) can cost more than B in a tariff state. It then has nothing left to expedite
    # with: S6 is read with Z at most B, and the overrun is reported.
    over = {}
    if inst.budget is not None:
        for key in [k for k in first0 if k[0] == "Z"]:
            if first0[key] > inst.budget:
                over[key[1]] = first0[key] - inst.budget
                first0[key] = inst.budget
    fees = inst.fees
    costs, lates, exps, duties, by_state, capped = [], [], [], [], {}, []
    broken = 0

    def cost_of(w, sol, promised, at_ceiling):
        wk = walk(scn, smp, plan, w, sol.e)
        new = {}
        for a in used:
            o = inst.options[a]
            for n in scn.entry_duties.get(o.entry, ()):
                th = scn.theta_new.get((o.entry, n, w.state))
                if th and pays_new_duty(wk.arrive.get(a, -math.inf), scn.t_eff[(n, w.state)], (o.entry, n) in promised,
                                        rule=rule, duty_mode=st.duty_mode):
                    new[o.entry] = new.get(o.entry, 0.0) + th * inst.choices[o.src].vhat * base.x[a]
        bond = 0.0
        for k in base.entries:
            duty = sum((1 + inst.options[a].theta) * inst.choices[inst.options[a].src].vhat * base.x[a]
                       for a in used if inst.options[a].entry == k)
            bond += max(fees.bond_min, fees.bond_rate * (duty + new.get(k, 0.0)))
        carry = sum(base.x[a] * (_lam(inst, a, w.tau.get(a, inst.options[a].days)) - lam_typ[a]) for a in used)
        exp = sum(_price(scn, w, a, kind) * v for (a, kind), v in sol.e.items())
        late_usd = C if at_ceiling else _late_usd(smp.late, wk.late) if st.psi else 0.0
        return zbase + carry + bond + sum(new.values()) + exp + late_usd, wk.late, exp, sum(new.values())
    for w in worlds:
        promised = {(k, n) for k, n in plan.w if (k, n, w.state) in scn.theta_new}
        s_ = own_scn
        while True:
            first = dict(first0)
            first.update({key: (1.0 if (key[1], key[2]) in promised else 0.0) for key in first0 if key[0] == "w"})
            rows = world_rows(s_, smp, w, used=used, promised=promised, hard_promises=True)
            sol = solve_rows(s_, smp, w, rows, first)
            if sol.status == "optimal":
                break
            soft = solve_world(soft_scn, smp, w, first, hard_promises=False)
            miss = {kn: v for kn, v in soft.late_promise.items() if kn in promised and v > 1e-9}
            if miss:
                promised.discard(max(miss, key=lambda kn: (miss[kn], kn)))
                broken += 1
            elif s_ is not soft_scn:
                s_ = soft_scn                       # hard deadline out of reach in this world: price it late
            else:
                raise RuntimeError(f"world {w.id}: no recourse even with a soft deadline and no promises")
        c, late, exp, duty_new = cost_of(w, sol, promised, False)
        hit = False
        if C is not None and exp + _late_usd(smp.late, late) > C:
            # D-058: past the ceiling the world pays C and buys back only what its kept promises need. Below it the
            # ceiling cannot win: buying back less only moves arrivals later, which never lowers the duty
            first2 = dict(first)
            first2[("zc", w.id)] = 1.0
            sol2 = solve_rows(s_, smp, w, world_rows(s_, smp, w, used=used, promised=promised, hard_promises=True),
                              first2)
            if sol2.status == "optimal":
                c2, late2, exp2, duty2 = cost_of(w, sol2, promised, True)
                if c2 < c:
                    c, late, exp, duty_new, hit = c2, late2, exp2, duty2, True
        costs.append(c)
        lates.append(late)
        exps.append(exp)
        duties.append(duty_new)
        capped.append(hit)
        by_state.setdefault(w.state, []).append(c)
    tot = sum(p)
    wts = [q / tot for q in p]
    mean = sum(q * c for q, c in zip(wts, costs))
    sd = math.sqrt(sum(q * (c - mean) ** 2 for q, c in zip(wts, costs)))
    n = len(worlds)
    st_mean = {}
    for xi in by_state:
        qs = [(q, c) for q, c, w in zip(wts, costs, worlds) if w.state == xi]
        st_mean[xi] = sum(q * c for q, c in qs) / sum(q for q, _ in qs)
    return Priced(mean=mean, sd=sd, n=n, half95=1.96 * sd / math.sqrt(n), late_mean=sum(q * x for q, x in zip(wts, lates)),
                  p_late=sum(q for q, x in zip(wts, lates) if x > 1e-6),
                  expedite_mean=sum(q * x for q, x in zip(wts, exps)),
                  duty_new_mean=sum(q * x for q, x in zip(wts, duties)), broken=broken, by_state=st_mean,
                  per_world=costs, weights=wts, over_budget=over,
                  at_ceiling=sum(q for q, h in zip(wts, capped) if h))


def in_sample(scn: Scenario, smp, plan: Plan2) -> float:
    """The plan's value under the model's own rules (soft promises) on the sample: sum P Z + sum p Q."""
    first = first_values(plan, scn, smp)
    val = sum(P * plan.z_state[xi] for xi, P in scn.states.items())
    for w, p in zip(smp.worlds, smp.p):
        val += p * (solve_world(scn, smp, w, first, hard_promises=False).value + ceiling_paid(plan, scn, w.id))
    return val
