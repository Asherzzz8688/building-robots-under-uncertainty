"""What does not change between worlds (formulation F§2, plan Task 4): tariff states, new duties per customs
entry, lanes, expediting segments and their prices, earliest departures, bad-case days."""
from __future__ import annotations

import math
from fnmatch import fnmatch

from network.pass1.data import Instance, weakest
from network.pass1.load import DataError, Tables
from network.pass2.data import PAYLOAD_KG, PENALTY_DAY_CAP, Duty, Scenario, Segment, Settings2, World
from network.pass2.tables import SERVICE_ROLE, WorldTables, parse_rates, split

DEST_DAYS = 1.5          # F§2: the destination levers buy back at most 1.5 days


def _specific(row: dict, keys: tuple) -> int:
    return sum(row[k] != "*" for k in keys)


def lane_row(rows: list[dict], origin: str, dest: str, mode: str) -> dict | None:
    """The most specific lane_spread row for a lane (`*` patterns allowed)."""
    hits = [r for r in rows if fnmatch(origin, r["origin"]) and fnmatch(dest, r["dest"]) and fnmatch(mode, r["mode"])]
    return max(hits, key=lambda r: _specific(r, ("origin", "dest", "mode"))) if hits else None


def quote_row(rows: list[dict], region: str, family: str) -> dict | None:
    hits = [r for r in rows if r["region"] in (region, "*") and r["family"] in (family, "*")]
    return max(hits, key=lambda r: _specific(r, ("region", "family"))) if hits else None


def hit_matches(h: dict, region: str, country: str, part: str, family: str) -> bool:
    """Does a quote_event_hits row name this site? (regions, an optional country list, parts or families)"""
    regions = split(h["regions"])
    if regions and "*" not in regions and region not in regions:
        return False
    countries = split(h.get("countries", ""))
    if countries and country not in countries:
        return False
    targets = split(h["targets"])
    return "*" in targets or part in targets or family in targets


def first_hit(hits: list[dict], event: str, region: str, country: str, part: str, family: str) -> dict | None:
    """First matching row of the event wins (R10)."""
    for h in hits:
        if h["event_id"] == event and hit_matches(h, region, country, part, family):
            return h
    return None


def late_prices(psi: float, growth: float, max_days: float) -> tuple[float, ...]:
    """D-054: day k costs psi * growth**(k-1). K is the first day whose price reaches PENALTY_DAY_CAP, or
    ceil(max_days), whichever comes first (at least 1); the last piece is open."""
    psi = psi or 0.0
    if growth == 1.0 or psi == 0.0:
        return (psi,)
    out = []
    kmax = max(1, math.ceil(max_days))
    for k in range(1, kmax + 1):
        c = psi * growth ** (k - 1)
        out.append(c)
        if c >= PENALTY_DAY_CAP:
            break
    return tuple(out)


def chi(scn: Scenario, world: World, a: str, seg: Segment) -> float:
    """The segment's price per day in the world (D-055): premium and switch prices take the route's surge when
    the ocean option with the same ends (this shipment's departure) runs past its bad case."""
    if seg.kind == "dest" or not scn.settings.surge or not world.surge:
        return seg.chi
    oc = scn.ocean_of.get(a)
    if oc is None or world.tau.get(oc, scn.inst.options[oc].days) <= scn.tau_bad[oc]:
        return seg.chi
    return seg.chi * world.surge.get(scn.route_of.get(a, ""), 1.0)


def bounds(scn: Scenario, a: str, pre: float) -> dict[str, float]:
    """e-bar by segment kind in a world where `pre` days of the option's delay are known before departure (F§2)."""
    segs = {g.kind: g for g in scn.segments.get(a, ())}
    out = {}
    if "dest" in segs:
        out["dest"] = DEST_DAYS
    f = scn.fastest.get(a)
    if f is None:
        if "prem" in segs:
            out["prem"] = segs["prem"].days
        return out
    o, of = scn.inst.options[a], scn.inst.options[f]
    tot = max(0.0, o.days + pre - of.days)
    d_prem = segs["prem"].days if "prem" in segs else 0.0
    prem = min(d_prem, tot)
    if "prem" in segs:
        out["prem"] = prem
    if "sw" in segs:
        out["sw"] = tot - prem
    return out


def build_scenario(inst: Instance, t: Tables, wt: WorldTables, settings: Settings2, *, today: bool = False) -> Scenario:
    ch, op = inst.choices, inst.options
    family = {r["part_id"]: r.get("family", "") for r in t.parts}
    lanes = {(r["origin"], r["dest"], r["mode"]): r for r in t.lanes}
    errs = []

    # lanes: the lane_spread row of each option (Review Focus 4), bad-case days, route
    lane_of, tau_bad, route_of = {}, {}, {}
    for a, o in op.items():
        src, dst = ch[o.src], ch[o.dst]
        route_of[a] = f"{src.region}>{dst.region}"
        if o.mode == "internal":
            lane_of[a], tau_bad[a] = None, 0.0
            continue
        r = lane_row(wt.lane_spread, src.region, dst.region, o.mode)
        if r is None:
            errs.append(f"no lane_spread row for lane {src.region}>{dst.region}>{o.mode} (option {a})")
        else:
            lane_of[a] = (r["origin"], r["dest"], r["mode"])
        ln = lanes.get((src.region, dst.region, o.mode))
        tau_bad[a] = float(ln["days_bad"]) if ln and ln.get("days_bad") not in (None, "") else o.days

    # quotes: every turnkey choice needs its region x family (Review Focus 4)
    p_on, q_bad = {}, {}
    qprob = {r["event_id"]: float(r["prob"]) for r in wt.quote_events}
    qmode = {r["event_id"]: float(r["delay_days_mode"]) for r in wt.quote_events}
    for i, c in ch.items():
        if c.path != "T":
            continue
        fam = family.get(c.part, "")
        r = quote_row(wt.quote_delay, c.region, fam)
        if r is None:
            errs.append(f"no quote_delay row for {c.region} x {fam} (turnkey choice {i})")
            continue
        p_on[i] = float(r["p_on_time"])
        ev = [qmode[e] for e in qmode if qprob[e] >= 0.2
              and first_hit(wt.quote_event_hits, e, c.region, c.country, c.part, fam)]
        q_bad[i] = c.ready + float(r["late_days_p90"]) + max(ev, default=0.0)
    if errs:
        raise DataError("; ".join(errs))

    # tariff states and new duties (F§2, F§5.1)
    ev_rows = {r["event_id"]: r for r in wt.tariff_events}
    if today:
        states, duties = {"TODAY": 1.0}, {}
    else:
        states = {r["state_id"]: float(r["probability"]) for r in wt.tariff_states}
        rate, start = {}, {}
        for r in wt.tariff_states:
            for e, (th, day) in parse_rates(r["event_rates"]).items():
                rate.setdefault(e, {})[r["state_id"]] = th
                start.setdefault(e, {})[r["state_id"]] = day
        duties = {e: Duty(e, frozenset(split(ev_rows[e]["origin"])), frozenset(split(ev_rows[e]["part_ids"])), rate[e],
                           start[e])
                  for e in sorted(rate)}
    entry_part = {}
    for a, o in op.items():
        if o.entry:
            entry_part[o.entry] = (o.part, ch[o.src].country)
    entry_duties, theta_new, t_eff, vbar = {}, {}, {}, {}
    for n, d in duties.items():
        for xi in d.rate:
            t_eff[(n, xi)] = d.start[xi]
    for k, (part, country) in entry_part.items():
        hits = tuple(sorted(n for n, d in duties.items() if country in d.origins and ("*" in d.parts or part in d.parts)))
        if not hits:
            continue
        entry_duties[k] = hits
        for n in hits:
            for xi, th in duties[n].rate.items():
                if th > 0:
                    theta_new[(k, n, xi)] = th
        site = inst.entries[k].site
        vbar[k] = max(c.vhat * c.ubar for c in ch.values() if c.site == site)

    # fastest option on the same route, the ocean option on it, earliest departure
    fastest, depart, ocean_of = {}, {}, {}
    ends: dict = {}
    for b, p in op.items():
        ends.setdefault((p.src, p.dst), []).append(b)
    for a, o in op.items():
        depart[a] = inst.earliest.get(o.src, 0.0)
        same = ends[(o.src, o.dst)]
        ocean_of[a] = next((b for b in same if op[b].mode == "ocean"), None)
        best = min(same, key=lambda b: (op[b].days, op[b].usd_per_kg, b))
        fastest[a] = None if op[best].days >= o.days else best

    segments, used_rows = _segments(inst, wt, settings, fastest)
    labels = {
        "new_duty": weakest(*[ev_rows[n]["data_kind"] for n in duties], *[r["data_kind"] for r in wt.tariff_states])
        if duties else "sourced",
        "expedite": weakest(*[r["data_kind"] for r in used_rows], *[r["data_kind"] for r in wt.lane_spread]),
        "lateness": weakest(*[r["data_kind"] for r in wt.lateness if r.get("robot") in (inst.robot, "all")],
                            *[r["data_kind"] for r in wt.lane_spread], *[r["data_kind"] for r in wt.quote_delay]),
    }
    return Scenario(inst=inst, settings=settings, states=states, duties=duties, entry_duties=entry_duties,
                    theta_new=theta_new, t_eff=t_eff, vbar=vbar, lane_of=lane_of, fastest=fastest,
                    segments=segments, depart=depart, family=family, p_on=p_on, tau_bad=tau_bad, q_bad=q_bad,
                    labels=labels, route_of=route_of, ocean_of=ocean_of)


def _segments(inst: Instance, wt: WorldTables, settings: Settings2, fastest: dict):
    """F§2 segment rules: dest (US-bound ocean), prem (cheapest per day saved, kept below the straight line),
    sw (the rest of the straight line to the fastest mode)."""
    ch, op = inst.choices, inst.options
    used_rows = []
    out = {}
    for a, o in op.items():
        if settings.expedite == "off" or o.mode == "internal":
            out[a] = ()
            continue
        orig, dest = ch[o.src].region, ch[o.dst].region
        load = o.kg * inst.parts[o.part].need
        rows = [r for r in wt.expedite_lanes
                if fnmatch(orig, r["origin"]) and fnmatch(dest, r["dest"]) and fnmatch(o.mode, r["mode"])]
        f = fastest[a]
        segs = []
        if settings.expedite == "straight":
            if f is not None:
                d = o.days - op[f].days
                pi = max(0.0, op[f].usd_per_kg - o.usd_per_kg)
                if d > 0:
                    segs.append(Segment(a, "sw", pi * load / d, d, "straight_line"))
            out[a] = tuple(segs)
            continue
        if dest == "US" and o.mode == "ocean":
            pre = [r for r in rows if r["service"] == "priority_drayage_prepull"]
            rush = [r for r in rows if r["service"] == "customs_prefiling_broker_rush"]
            if pre or rush:
                usd = sum(float(r["extra_usd_per_kg"]) * PAYLOAD_KG * math.ceil(load / PAYLOAD_KG) for r in pre[:1])
                usd += sum(float(r["extra_usd_per_entry"]) for r in rush[:1])
                segs.append(Segment(a, "dest", usd / DEST_DAYS, DEST_DAYS, "+".join(r["service"] for r in pre[:1] + rush[:1])))
                used_rows += pre[:1] + rush[:1]
        prem_rows = [r for r in rows if SERVICE_ROLE[r["service"]] == "prem" and float(r["days_saved_typ"]) > 0]
        prem = min(prem_rows, key=lambda r: (float(r["extra_usd_per_kg"]) / float(r["days_saved_typ"]), r["service"]),
                   default=None)
        pi_p, d_p = 0.0, 0.0
        if prem is not None:
            pi, d = float(prem["extra_usd_per_kg"]), float(prem["days_saved_typ"])
            keep = f is None
            if f is not None and o.days > op[f].days:
                keep = pi / d < (op[f].usd_per_kg - o.usd_per_kg) / (o.days - op[f].days)
            if keep:
                segs.append(Segment(a, "prem", pi * load / d, d, prem["service"]))
                used_rows.append(prem)
                pi_p, d_p = pi, d
        if f is not None:
            d = o.days - op[f].days - d_p
            pi = max(0.0, op[f].usd_per_kg - o.usd_per_kg - pi_p)
            if d > 0:
                segs.append(Segment(a, "sw", pi * load / d, d, f"switch_to_{op[f].mode}"))
        out[a] = tuple(segs)
    return out, used_rows
