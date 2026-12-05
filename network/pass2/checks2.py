"""Pass 2's reality checks (D-023, F§9 item 7; plan call 12) and the budget check per tariff state (Review Focus 1)."""
from __future__ import annotations

import dataclasses
import statistics

from gurobipy import GRB

from network.pass1.checks import Flag
from network.pass2.data import Plan2, Sample, Scenario
from network.pass2.evaluate import Priced
from network.pass2.extensive import PSI_P_HARD, hard_promises
from network.pass2.first_stage import add_first_stage
from network.pass2.recompute2 import _price

VSS_LARGE = 0.079        # A-010's largest spread between plans (HUM, N = 100, 25% duty)
EVPI_ZERO = 1e-6
EXPEDITE_ALL = 0.9


def reality_checks2(rp: float, ev: float | None, eev: float | None, ws: float | None, plan: Plan2,
                    priced: Priced, *, eev_out: Priced | None = None, saa=None) -> list[Flag]:
    """With eev_out, the VSS check reads both plans on the same fresh worlds under one rule; else in sample. With an
    SAA result, an upper bound below the lower bound beyond both intervals is flagged (D-023)."""
    out = []
    if saa is not None:
        ub_hi, lb_lo = saa.ub + max(saa.ub_half, saa.ub_boot_half), saa.lb - saa.lb_half
        if ub_hi < lb_lo:
            out.append(Flag("ub_below_lb", "", "", f"the SAA upper bound {saa.ub:,.0f} (up to {ub_hi:,.0f}) is below the "
                            f"lower bound {saa.lb:,.0f} (down to {lb_lo:,.0f}) beyond both intervals: the two bounds do "
                            "not price the same costs, or a replication's optimum is wrong (D-023)",
                            {"UB": saa.ub, "UB_hi": ub_hi, "LB": saa.lb, "LB_lo": lb_lo}))
    if eev_out is not None and priced is not None:
        if priced.mean and (eev_out.mean - priced.mean) / abs(priced.mean) > VSS_LARGE:
            out.append(Flag("vss_large", "", "", f"on the same {priced.n:,} fresh worlds the average-world plan costs "
                            f"{100 * (eev_out.mean - priced.mean) / abs(priced.mean):.1f}% more than the stochastic plan "
                            f"(above {100 * VSS_LARGE:.1f}%, A-010's largest spread): check that the gap comes from real "
                            "tails and not from a modeling artifact (D-023)",
                            {"EEV_out": eev_out.mean, "RP_out": priced.mean, "EV": ev}))
    elif eev is not None and rp and (eev - rp) / abs(rp) > VSS_LARGE:
        out.append(Flag("vss_large", "", "", f"the average-world plan costs {100 * (eev - rp) / abs(rp):.1f}% more "
                        f"than the stochastic plan (above {100 * VSS_LARGE:.1f}%, A-010's largest spread): check "
                        "that the gap comes from real tails and not from a modeling artifact (D-023)",
                        {"EEV": eev, "RP": rp, "EV": ev}))
    if ws is not None and rp - ws <= EVPI_ZERO * abs(rp):
        out.append(Flag("evpi_zero", "", "", "perfect forecasts would be worth nothing: the worlds may not differ in "
                        "anything the plan can act on", {"RP": rp, "WS": ws}))
    if plan.worlds and plan.base is not None:
        idx = sorted(range(len(plan.worlds)), key=lambda i: plan.worlds[i].value)[len(plan.worlds) // 2]
        ws_ = plan.worlds[idx]
        lanes = [a for a in plan.base.used_options if not a.endswith(":internal")]
        sped = {a for (a, _), v in ws_.e.items() if v > 1e-9}
        if lanes and len(sped & set(lanes)) >= EXPEDITE_ALL * len(lanes):
            out.append(Flag("expedites_all", "", "", f"in the median world the plan expedites {len(sped & set(lanes))} "
                            f"of its {len(lanes)} lanes: the deadline may be too tight for the plan to be a plan",
                            {"expedited": len(sped & set(lanes)), "lanes": len(lanes)}))
    if priced is not None and priced.broken > 0:
        out.append(Flag("promise_broken", "", "", f"{priced.broken} promise(s) to clear customs before a new duty "
                        "were broken in the out-of-sample worlds", {"broken": priced.broken}))
    return out


def cheapest_by_state(scn: Scenario, smp: Sample) -> dict[str, float]:
    """The cheapest first stage in each tariff state alone, with no budget row (one MILP per state: min Z_xi).
    Promises are free here: a state whose new duties can be promised away costs no more than today."""
    inst = scn.inst.with_(budget=None)
    out = {}
    for xi in scn.states:
        s = dataclasses.replace(scn, inst=inst, states={xi: 1.0},
                                settings=dataclasses.replace(scn.settings, deadline_mode="penalty", eps=None))
        st1 = add_first_stage(s, dataclasses.replace(smp, inst_bar=smp.inst_bar.with_(budget=None)))
        m = st1.b.m
        m.setObjective(st1.first_cost, GRB.MINIMIZE)
        m.Params.TimeLimit = scn.settings.time_limit
        m.Params.MIPGap = scn.settings.mip_gap
        m.optimize()
        out[xi] = m.ObjVal if m.SolCount else float("inf")
    return out


def explain_no_plan(scn: Scenario, smp: Sample, plan: Plan2) -> list[str]:
    """Why a solve found no plan (review finding 3). The up-front check lets promises fit every state for free, so an
    infeasible solve with a budget can mean the promises cannot all be kept: name the states that need one."""
    st, inst = scn.settings, scn.inst
    out = [f"No plan fits: the {plan.method or st.method} solve ended {plan.status} ({st.deadline_mode} deadline, "
           f"{st.duty_mode} duties)."]
    if plan.status != "infeasible" or inst.budget is None or st.duty_mode == "every_import":
        return out
    no_promise = dataclasses.replace(scn, settings=dataclasses.replace(st, duty_mode="every_import"))
    need = {xi: c for xi, c in cheapest_by_state(no_promise, smp).items() if c > inst.budget}
    if not need:
        return out
    out.append(f"Without a promise to clear customs before the new duty, the cheapest plan in each of these tariff "
               f"states alone costs more than the budget of ${inst.budget:,.0f}:")
    out += [f"  {xi} (chance {scn.states[xi]:.2f}): ${c:,.0f}" for xi, c in need.items()]
    if hard_promises(scn, smp):
        why = (f"ψᵖ = ${smp.psi_p:,.0f} a promise-day is above ${PSI_P_HARD:,.0f}" if st.promise_rows == "auto"
               else "asked for")
        out.append(f"So a plan must promise there, and a promise must hold in every sampled world (promise rows are "
                   f"hard: {why}). No plan within the budget keeps its promises in all {len(smp.worlds)} sampled "
                   "worlds.")
    return out


def budget_on_paper(scn: Scenario, smp: Sample, plan: Plan2) -> list[Flag]:
    """Review finding 4: with soft promise rows the model can fit the budget through a promise it misses in some
    sampled worlds. There the new duty (and the bond on it) is really paid: flag the worlds whose spend toward the
    budget, Z plus that duty plus the world's expediting, then exceeds B."""
    inst = scn.inst
    if inst.budget is None or plan.base is None or not plan.worlds:
        return []
    base, fees = plan.base, inst.fees
    used = set(base.used_options)
    val = lambda k, f: sum(f(a) * inst.choices[inst.options[a].src].vhat * base.x[a] for a in used
                           if inst.options[a].entry == k)
    worlds, zmax, dmax = 0, 0.0, 0.0
    for w, ws in zip(smp.worlds, plan.worlds):
        missed = {kn: d for kn, d in ws.late_promise.items() if d > 1e-6}
        if not missed:
            continue
        xi = w.state
        extra: dict = {}
        for k, n in missed:
            th = scn.theta_new.get((k, n, xi))
            if th:
                extra[k] = extra.get(k, 0.0) + th * val(k, lambda a: 1.0)
        z = plan.z_state[xi] + sum(_price(scn, w, a, kind) * v for (a, kind), v in ws.e.items())
        for k, x in extra.items():
            new_model = sum(scn.theta_new.get((k, n, xi), 0.0) * plan.vnew.get((k, n), 0.0)
                            for n in scn.entry_duties.get(k, ()))
            bond_need = fees.bond_rate * (val(k, lambda a: 1 + inst.options[a].theta) + new_model + x)
            z += x + max(0.0, bond_need - plan.bond.get((k, xi), 0.0))
        if z > inst.budget * (1 + 1e-9):
            worlds += 1
            zmax, dmax = max(zmax, z), max(dmax, max(missed.values()))
    if not worlds:
        return []
    return [Flag("budget_on_paper", "", "", f"in {worlds} of the {len(smp.worlds)} sampled worlds the plan misses a "
                 f"promise it fits the budget with (by up to {dmax:.1f} days); there the new duty is really paid and "
                 f"the plan spends up to ${zmax:,.0f} against the budget of ${inst.budget:,.0f}: in those worlds the "
                 f"budget holds only on paper (promise rows are soft at ψᵖ = ${smp.psi_p:,.0f} a promise-day)",
                 {"worlds": worlds, "Z_max": zmax, "days_max": dmax, "B": inst.budget})]


def median(xs):
    return statistics.median(xs) if xs else float("nan")
