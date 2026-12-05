"""The pass-2 world tables (data/network/inputs/worlds/, README "Pass-2 world data"), read as strings like
pass 1's Tables, with the checks the code relies on (plan Task 3)."""
from __future__ import annotations

import csv
from dataclasses import dataclass, field, fields
from fnmatch import fnmatch
from pathlib import Path

from network.pass1.load import DATA, DataError

WORLDS = DATA / "inputs" / "worlds"

# D-053 call 2: what each expediting service is to the model. sw rows are not priced from this table:
# the switch is priced on the straight line between the two modes' lanes.csv rates (F§2).
SERVICE_ROLE = {
    "priority_drayage_prepull": "dest",
    "customs_prefiling_broker_rush": "dest",
    "ocean_premium_matson_clx": "prem",
    "ocean_premium_second_tier": "prem",
    "sea_air_via_singapore_or_dubai": "prem",
    "air_express_integrator": "prem",
    "truck_team_drivers": "prem",
    "truck_team_plus_fast_precleared": "prem",
    "air_standard": "sw",
    "truck_solo_ftl": "sw",
}


@dataclass
class WorldTables:
    tariff_states: list = field(default_factory=list)
    tariff_events: list = field(default_factory=list)
    lane_spread: list = field(default_factory=list)
    lane_events: list = field(default_factory=list)
    quote_delay: list = field(default_factory=list)
    quote_events: list = field(default_factory=list)
    quote_event_hits: list = field(default_factory=list)
    correlations: list = field(default_factory=list)
    expedite_lanes: list = field(default_factory=list)
    lateness: list = field(default_factory=list)
    expedite_surge: list = field(default_factory=list)


def read_world_tables(root: Path = WORLDS) -> WorldTables:
    out = {}
    for f in fields(WorldTables):
        with open(Path(root) / f"{f.name}.csv", newline="", encoding="utf-8") as fh:
            out[f.name] = list(csv.DictReader(fh))
    wt = WorldTables(**out)
    errs = check(wt)
    if errs:
        raise DataError("world tables: " + "; ".join(errs))
    return wt


def parse_rates(s: str) -> dict[str, tuple[float, float]]:
    """`event:rate:day;...` -> {event: (rate, day)}; "none" -> {}."""
    s = (s or "").strip()
    if not s or s.lower() == "none":
        return {}
    out = {}
    for item in s.split(";"):
        e, rate, day = item.strip().split(":")
        out[e] = (float(rate), float(day))
    return out


def lane_match(pattern: str, origin: str, dest: str, mode: str) -> bool:
    """`origin>dest>mode` patterns joined by `;`; `*` (or any fnmatch pattern) per field."""
    for p in (pattern or "").split(";"):
        p = p.strip()
        if not p:
            continue
        o, d, m = p.split(">")
        if fnmatch(origin, o) and fnmatch(dest, d) and fnmatch(mode, m):
            return True
    return False


def split(v: str) -> list[str]:
    return [t.strip() for t in (v or "").split(";") if t.strip()]


def check(wt: WorldTables) -> list[str]:
    errs = []
    total = sum(float(r["probability"]) for r in wt.tariff_states)
    if abs(total - 1.0) > 1e-9:
        errs.append(f"tariff state probabilities sum to {total}")
    ev = {r["event_id"] for r in wt.tariff_events}
    for r in wt.tariff_states:
        for e in parse_rates(r["event_rates"]):
            if e not in ev:
                errs.append(f"state {r['state_id']}: unknown tariff event {e}")
    for r in wt.expedite_lanes:
        if r["service"] not in SERVICE_ROLE:
            errs.append(f"expediting service {r['service']} has no role (D-053 call 2)")
    for r in wt.lane_spread:
        # D-059: every lane's base days stop at a researched worst case, past its P99
        name = f"lane_spread {r['origin']}>{r['dest']}>{r['mode']}"
        try:
            p99, mx = float(r["p99_days"]), float(r["max_days"])
        except (KeyError, TypeError, ValueError):
            errs.append(f"{name}: max_days is needed (D-059)")
            continue
        if mx < p99:
            errs.append(f"{name}: max_days {mx:g} is below the P99 {p99:g}")
    for r in wt.quote_delay:
        # D-059: every row says how late a quote can run before the buyer has the part from elsewhere
        name = f"quote_delay {r['region']}/{r['family']}"
        try:
            p90, mx, mx_all = (float(r[c]) for c in ("late_days_p90", "late_days_max", "late_days_max_all"))
        except (KeyError, TypeError, ValueError):
            errs.append(f"{name}: late_days_max and late_days_max_all are needed (D-059)")
            continue
        if mx < p90:
            errs.append(f"{name}: late_days_max {mx:g} is below the P90 {p90:g}")
        if mx_all < mx:
            errs.append(f"{name}: late_days_max_all {mx_all:g} is below late_days_max {mx:g}")
        for sfx, top in (("", mx), ("_all", mx_all)):
            fl, k = ((r.get(c + sfx) or "").strip() for c in ("late_days_floor", "late_days_quote_mult"))
            if bool(fl) != bool(k):
                errs.append(f"{name}: late_days_floor{sfx} and late_days_quote_mult{sfx} come together or not at all")
            elif fl and not (0 <= float(fl) <= top and float(k) > 0):
                errs.append(f"{name}: late_days_floor{sfx} {fl} must lie in [0, {top:g}] and its mult {k} above 0")
    ids = {r["event_id"] for r in wt.quote_events} | {r["event_id"] for r in wt.lane_events}
    for r in [*wt.quote_events, *wt.lane_events]:
        for t in (r.get("trigger") or "").split("|"):
            if t.strip() and t.strip() not in ids:
                errs.append(f"event {r['event_id']}: trigger {t} is in neither event table")
    return errs
