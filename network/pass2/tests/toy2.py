"""The pass-2 chain toy: pass 1's toy tables plus world tables, built in memory (plan Task 3).

R <- 1 A <- 1 B. A is made in the own plant (batch 2 days); B is bought turnkey at B.CN (CN, $100, 2 weeks),
2.0 kg a unit. B reaches the US by ocean (30 d, $1/kg) or air (5 d, $6/kg).
"""
from __future__ import annotations

import math

from network.pass1.load import Tables, build_instance
from network.pass2.tables import WorldTables
from network.pass1.tests.toy import site, toy_tables

DAYS_BAD = {"ocean": 40, "air": 8, "truck": 3}
FAMILY = {"ROBOT-TOY": "robot", "A": "module", "B": "motion"}
LANES = [("CN", "US", "ocean", 30, 1.0), ("CN", "US", "air", 5, 6.0), ("US", "US", "truck", 2, 0.0),
         ("CN", "CN", "truck", 2, 0.0)]
Z90 = 1.2815515655446006


def chain_tables() -> Tables:
    t = toy_tables(parts={"A": (1, 3.0), "B": (2, 2.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 1)],
                   sites=[site("B.CN", "B", "CN", price=100, lead_weeks=2)], own={"A": {"batch_days": 2}},
                   lanes=LANES)
    for r in t.parts:
        r["family"] = FAMILY[r["part_id"]]
    for r in t.lanes:
        r["days_bad"] = str(DAYS_BAD[r["mode"]])
    return t


def chain(n: int = 10, *, deadline=None, budget=None):
    t = chain_tables()
    return t, build_instance(t, "TOY", n, deadline, budget)


def opt(inst, src_prefix: str, mode: str) -> str:
    (a,) = [a for a, o in inst.options.items() if o.src.startswith(src_prefix) and o.mode == mode]
    return a


def _label(**row) -> dict:
    row.update(data_kind="simulated", confidence="synthetic", source_ref="", note="toy")
    return {k: str(v) for k, v in row.items()}


def toy_world_tables(*, duties: bool = True) -> WorldTables:
    if duties:
        states = [_label(state_id="T0", description="quiet", event_rates="none", probability=0.5),
                  _label(state_id="T1", description="duties", event_rates="D1:0.10:40;D2:0.20:60", probability=0.5)]
    else:
        states = [_label(state_id="T0", description="quiet", event_rates="none", probability=1.0)]
    events = [_label(event_id=e, description="toy duty", origin="CN", part_ids="B", rate_added=r, start_day=d,
                     prob=1.0) for e, r, d in (("D1", 0.10, 40), ("D2", 0.20, 60))]
    spread = []
    for o, d, m, days, _ in LANES:
        group = "TP_EB" if m == "ocean" else "AIR_US" if m == "air" else "US_TRUCK"
        mu, sg = math.log(days), 0.1
        p10, p90 = math.exp(mu - sg * Z90), math.exp(mu + sg * Z90)
        spread.append(_label(origin=o, dest=d, mode=m, p10_days=round(p10, 6), p50_days=days, p90_days=round(p90, 6),
                             p99_days=round(p90 + 5, 6), max_days=round(p90 + 25, 6), common_share=0.5, group=group,
                             fit_shift=0.0, fit_mu=mu, fit_sigma=sg))
    quote = [_label(region="CN", family="motion", p_on_time=0.8, late_days_p50=7, late_days_p90=21,
                    late_days_max=60, late_days_max_all=90, late_share_of_quote_p50=0.5, early_possible="no")]
    corr = [_label(kind="lane_group", a=a, b=b, value=v)
            for a, b, v in (("AIR_US", "TP_EB", 0.2), ("AIR_US", "US_TRUCK", 0.0), ("TP_EB", "US_TRUCK", 0.0))]
    corr += [_label(kind=k, a=a, b="", value=v) for k, a, v in (("quote_family", "*", 0.3),
                                                                 ("quote_family", "electronics", 0.4),
                                                                 ("quote_family", "silicon", 0.4),
                                                                 ("quote_region", "*", 0.15))]
    xl = [_label(origin="CN", dest="US", mode="ocean", service=s, days_saved_typ=d, extra_usd_per_kg=k,
                 extra_usd_per_entry=e)
          for s, d, k, e in (("ocean_premium_second_tier", 10, 0.5, 0.0), ("priority_drayage_prepull", 1, 0.025, 0.0),
                             ("customs_prefiling_broker_rush", 0.5, 0.0, 150.0))]
    late = [_label(anchor=f"psi_{lvl}_per_robot", value=v, unit="USD per robot per calendar day", basis="toy",
                   robot="TOY") for lvl, v in (("low", 10), ("mid", 20), ("high", 40))]
    surge = [_label(scope="route", trigger="ocean_over_days_bad", applies_to="prem;sw", mult_low=1.2, mult_high=1.5,
                    draw="uniform")]
    return WorldTables(tariff_states=states, tariff_events=events, lane_spread=spread, lane_events=[],
                       quote_delay=quote, quote_events=[], quote_event_hits=[], correlations=corr, expedite_lanes=xl,
                       lateness=late, expedite_surge=surge)


def plan_on(scn, mode: str):
    """The chain's plan on one mode for B (CN to the US), as a Plan2 with no promises."""
    from network.pass1.recompute import solution_from_plan
    from network.pass2.data import Plan2
    inst = scn.inst
    n = inst.parts["B"].need
    a, b = opt(inst, "B.CN", mode), opt(inst, "A.OWN", "internal")
    q = {"B.CN|T": n, "A.OWN.BAY-AREA|C": inst.parts["A"].need, inst.robot_choice: inst.n}
    base = solution_from_plan(inst, q, {a: n, b: inst.parts["A"].need})
    return Plan2(status="optimal", base=base, w=frozenset())


TOY_WORLDS = [("T0", 30.0, 0.0, 14.0, {}), ("T0", 40.0, 10.0, 14.0, {}), ("T1", 35.0, 0.0, 14.0, {}),
              ("T1", 55.0, 10.0, 20.0, {"CN>US": 1.3})]    # state, ocean days, of which known before departure, quote


def toy_sample(scn):
    """Task 8's four hand-set worlds (air 5 days in each), equal weights within a state, bound to the scenario.
    Without duties the scenario has one state (T0), and all four worlds belong to it."""
    from network.pass2.data import World
    from network.pass2.sampler import bind
    from network.pass2.scenario import bounds
    inst = scn.inst
    oc, air = opt(inst, "B.CN", "ocean"), opt(inst, "B.CN", "air")
    worlds = []
    for wid, (xi, days, pre, Q, surge) in enumerate(TOY_WORLDS):
        xi = xi if xi in scn.states else next(iter(scn.states))
        tau = {a: o.days for a, o in inst.options.items()}
        tau[oc], tau[air] = days, 5.0
        ebar = {(a, k): v for a in inst.options for k, v in bounds(scn, a, pre if a == oc else 0.0).items()}
        worlds.append(World(wid, xi, tau, {oc: pre} if pre else {}, {"B.CN|T": Q}, ebar, surge=dict(surge)))
    n = {xi: sum(1 for w in worlds if w.state == xi) for xi in scn.states}
    return bind(scn, worlds, [scn.states[w.state] / n[w.state] for w in worlds])
