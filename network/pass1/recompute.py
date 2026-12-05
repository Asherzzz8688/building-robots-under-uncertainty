"""Step-by-step cost and timeline of a plan, independent of the solver (design §7 "Recompute").

The model's cost and ready day are checked against this: every cost line is rebuilt from the instance and the
plan's quantities, each with its label (D-031), and the timeline is walked input by input.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

from network.pass1.data import Instance, Solution, weakest
from network.pass1.prices import ge, le

EPS = 1e-9


@dataclass
class Recomputed:
    total: float
    total_capped: float
    lines: list = field(default_factory=list)       # component, detail, usd, kind
    arrive: dict = field(default_factory=dict)
    start: dict = field(default_factory=dict)
    ready: dict = field(default_factory=dict)
    critical: list = field(default_factory=list)
    shares: dict = field(default_factory=dict)
    mpf_cap_difference: float = 0.0


def _used(sol: Solution) -> tuple[dict, dict]:
    q = {i: v for i, v in sol.q.items() if v > EPS}
    x = {a: v for a, v in sol.x.items() if v > EPS}
    return q, x


def recompute(inst: Instance, sol: Solution) -> Recomputed:
    fees = inst.fees
    q, x = _used(sol)
    agg: dict = {}

    def add(component, detail, usd, kind):
        # one line per label: a duty summed over many parts keeps each part's label, so one guessed customs value
        # does not mark the whole program's duty simulated (milestone-1 follow-up, D-045)
        if abs(usd) < 1e-12:
            return
        k = (component, detail, kind)
        if k in agg:
            agg[k]["usd"] += usd
        else:
            agg[k] = {"component": component, "detail": detail, "usd": usd, "kind": kind}

    for i, qi in q.items():
        c = inst.choices[i]
        t = c.tiers[sol.tier.get(i, 0)]
        add("making", i, t.kappa * qi, t.kind)
        if c.setup > 0:
            add("setup", i, c.setup, c.prov.get("setup", ("simulated", ""))[0])
    fee_kind = {"hmf": fees.kinds.get("hmf_rate", "sourced"), "insurance": fees.kinds.get("cargo_insurance", "sourced"),
                "carrying": fees.kinds.get("in_transit_carrying", "sourced")}
    ent_value: dict = defaultdict(float)
    ent_duty: dict = defaultdict(float)
    for a, xa in x.items():
        o = inst.options[a]
        vk = inst.choices[o.src].prov.get("vhat", ("simulated", ""))[0]
        for key, per in o.lam_parts.items():
            if key == "freight":
                add("freight", o.part, per * xa, o.kinds.get("freight", "simulated"))
            elif key.startswith("tariff:"):
                add("tariff", key.split(":", 1)[1], per * xa, weakest(o.kinds.get("tariff", "derived"), vk))
            elif key == "carrying":
                add("carrying", o.part, per * xa, weakest(fee_kind["carrying"], vk, o.kinds.get("days", "simulated")))
            else:
                add(key, o.part, per * xa, weakest(fee_kind.get(key, "simulated"), vk))
        if o.entry:
            v = inst.choices[o.src].vhat
            ent_value[o.entry] += v * xa
            ent_duty[o.entry] += (1 + o.theta) * v * xa
    cap_diff = 0.0
    for k in sorted(ent_value):
        e = inst.entries[k]
        mpf = max(fees.mpf_rate * ent_value[k], fees.mpf_min)
        cap_diff += max(0.0, mpf - fees.mpf_max)
        add("mpf", k, mpf, weakest(fees.kinds.get("mpf_rate", "sourced"), fees.kinds.get("mpf_min", "sourced")))
        add("bond", k, max(fees.bond_rate * ent_duty[k], fees.bond_min),
            weakest(fees.kinds.get("bond_single_rate", "sourced"), fees.kinds.get("bond_single_min", "sourced")))
        add("broker", k, fees.broker, fees.kinds.get("broker_fee", "sourced"))
        if e.mode == "ocean":
            add("drayage", k, fees.drayage, fees.kinds.get("drayage", "sourced"))
    lines = list(agg.values())
    total = sum(l["usd"] for l in lines)
    shares: dict = defaultdict(float)
    for l in lines:
        shares[l["kind"]] += l["usd"]
    shares = {k: v / total for k, v in shares.items()} if total else {}

    # timeline: turnkey ready at its quote; consigned starts when its last input arrives
    into: dict = defaultdict(list)
    for a in x:
        into[inst.options[a].dst].append(a)
    arrive, start, ready, setter = {}, {}, {}, {}

    def go(i):
        if i in ready:
            return
        c = inst.choices[i]
        if c.path == "T":
            arrive[i] = start[i] = 0.0
            ready[i] = c.ready
            return
        best, best_a = 0.0, None
        for a in into.get(i, []):
            o = inst.options[a]
            go(o.src)
            t = ready[o.src] + o.days
            if best_a is None or t > best:
                best, best_a = t, a
        arrive[i] = start[i] = best
        ready[i] = best + c.ready
        setter[i] = best_a

    used = set(q) | {inst.robot_choice}
    for i in used:
        go(i)
    crit, i = [inst.robot_choice], inst.robot_choice
    while setter.get(i):
        i = inst.options[setter[i]].src
        crit.append(i)
    return Recomputed(total=total, total_capped=total - cap_diff, lines=lines, arrive=arrive, start=start, ready=ready,
                      critical=crit, shares=shares, mpf_cap_difference=cap_diff)


def plan_ready(inst: Instance, sol: Solution) -> float:
    return recompute(inst, sol).ready[inst.robot_choice]


def verify(inst: Instance, sol: Solution, rec: Recomputed, tol: float = 1e-6) -> list[str]:
    """Problems found when the plan is rebuilt step by step; an empty list means the model's plan checks out."""
    probs = []
    r = inst.robot_choice
    if sol.cost is not None and abs(rec.total - sol.cost) > tol * max(1.0, abs(sol.cost)):
        probs.append(f"cost mismatch: model {sol.cost:.6f}, recomputed {rec.total:.6f}")
    if r in sol.t and rec.ready[r] > sol.t[r] + tol * max(1.0, abs(sol.t[r])):
        probs.append(f"model ready earlier than the recomputed timeline: model day {sol.t[r]:.4f}, "
                     f"recomputed day {rec.ready[r]:.4f}")
    if inst.deadline is not None and rec.ready[r] > inst.deadline + tol:
        probs.append(f"late: ready day {rec.ready[r]:.2f} after the deadline {inst.deadline:g}")
    q, x = _used(sol)
    for a, xa in x.items():
        dst = inst.options[a].dst
        if dst != r and dst not in q:
            probs.append(f"shipment to a maker that builds nothing: {a} carries {xa:g}")
    if abs(sol.q.get(r, 0.0) - inst.n) > tol * max(1.0, inst.n):
        probs.append(f"robot count: {sol.q.get(r, 0.0):g} built, {inst.n} ordered")
    for j, qj in q.items():
        c = inst.choices[j]
        if c.path == "C":
            for part, b in inst.parts[c.part].children.items():
                inflow = sum(x.get(a, 0.0) for a in inst.opts_in(j, part))
                if inflow < b * qj - tol * max(1.0, b * qj):
                    probs.append(f"recipe shortfall: {j} needs {b * qj:g} {part}, gets {inflow:g}")
        if j != r:
            out = sum(x.get(a, 0.0) for a in inst.opts_out(j))
            if abs(out - qj) > tol * max(1.0, qj):
                probs.append(f"flow: {j} buys {qj:g} but ships {out:g}")
        t = c.tiers[sol.tier.get(j, 0)]
        if not (ge(qj, t.start) or qj >= t.start - tol) or not (le(qj, t.end) or qj <= t.end + tol):
            probs.append(f"tier: {j} buys {qj:g} outside its tier [{t.start:g}, {t.end:g}]")
        if c.moq > 0 and qj < c.moq - tol * max(1.0, c.moq):
            probs.append(f"minimum order: {j} buys {qj:g} below its minimum {c.moq:g}")
    return probs


def solution_from_plan(inst: Instance, q: dict, x: dict) -> Solution:
    """A Solution from quantities alone (tests and brute force): the cheapest tier that holds each quantity."""
    tier = {}
    for i, qi in q.items():
        c = inst.choices[i]
        ok = [k for k, t in enumerate(c.tiers) if (ge(qi, t.start) and le(qi, t.end))]
        tier[i] = min(ok, key=lambda k: c.tiers[k].kappa) if ok else 0
    used_x = {a: v for a, v in x.items() if v > EPS}
    return Solution(status="optimal", q=dict(q), tier=tier, x=dict(x), used_options=set(used_x),
                    used_choices={i for i, v in q.items() if v > EPS} | {inst.robot_choice},
                    entries={inst.options[a].entry for a in used_x if inst.options[a].entry})
