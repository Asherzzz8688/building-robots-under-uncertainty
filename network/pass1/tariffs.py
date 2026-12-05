"""Combined tariff rate theta for an origin and a part (design §5.6, "Combining rows into theta"; D-027, D-037)."""
from __future__ import annotations

from network.pass1.data import weakest


def _specificity(origin: str, country: str, region: str) -> int | None:
    codes = [o.strip() for o in origin.split(";")]
    if country in codes:
        return 2
    if region in codes:
        return 1
    if "*" in codes:
        return 0
    return None


def combined_rate(rows: list[dict], country: str, region: str, part: str) -> tuple[float, dict, str]:
    """Only use=default rows count. Per program the most specific origin wins (country, then region, then '*').
    Programs that a kept row excludes drop out; the rest add up. No row means free, labelled derived."""
    best: dict[str, int] = {}
    cands: list[tuple[int, dict]] = []
    for r in rows:
        if r.get("use", "default") != "default":
            continue
        if part not in [p.strip() for p in r["part_ids"].split(";")]:
            continue
        s = _specificity(r["origin"], country, region)
        if s is None:
            continue
        cands.append((s, r))
        best[r["program"]] = max(best.get(r["program"], -1), s)
    kept = [r for s, r in cands if s == best[r["program"]]]
    excluded = set()
    for r in kept:
        excluded |= {e.strip() for e in (r.get("excludes") or "").split(";") if e.strip()}
    applied = [r for r in kept if r["program"] not in excluded]
    if not applied:
        return 0.0, {}, "derived"
    programs: dict[str, float] = {}
    for r in applied:
        programs[r["program"]] = programs.get(r["program"], 0.0) + float(r["rate"] or 0)
    return sum(programs.values()), programs, weakest(*(r.get("kind", "") for r in applied))
