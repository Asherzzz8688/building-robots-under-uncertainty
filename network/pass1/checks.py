"""Reality checks on every run (D-023, design §6 "Reality checks"). A flag is a question to resolve before a result
is reported: an artifact of the data or a real opportunity. Flags start "unreviewed"."""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from pathlib import Path

from network.pass1.data import Instance, Solution
from network.pass1.load import DATA, Labels
from network.pass1.prices import tier_at
from network.pass1.recompute import Recomputed


@dataclass
class Flag:
    kind: str            # cheaper | faster | range | simulated | flat price | capacity
    part: str
    choice: str
    message: str
    numbers: dict = field(default_factory=dict)
    status: str = "unreviewed"


def read_cost_ranges(root: Path = DATA) -> dict:
    """Researched cost per robot: {robot: (low, high, label)} from inputs/cost_ranges.csv."""
    p = Path(root) / "inputs" / "cost_ranges.csv"
    if not p.exists():
        return {}
    with open(p, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    lab = Labels([])
    return {r["robot"]: (float(r["low_usd"]), float(r["high_usd"]), lab.row("cost_ranges", r["robot"], "low_usd", r))
            for r in rows}


def _landed(inst: Instance, k: str, j: str, Q: float, a: str | None = None):
    """Unit landed cost and time of choice k delivering into buyer j at quantity Q (via option a, else its cheapest)."""
    c = inst.choices[k]
    opts = [a] if a else [o for o in inst.opts_in(j, c.part) if inst.options[o].src == k]
    if not opts:
        return None
    best = min(opts, key=lambda o: inst.options[o].lam)
    o = inst.options[best]
    qe = min(max(Q, c.moq), c.ubar) if c.ubar else max(Q, c.moq)
    t = c.tiers[tier_at([x.start for x in c.tiers], qe)]
    if c.path == "T":
        unit = t.price
    else:   # consigned: making cost plus the inputs at their reference value
        unit = t.kappa + sum(b * (inst.parts[ch].ref_value or inst.parts[ch].rollup)
                             for ch, b in inst.parts[c.part].children.items())
    cost = unit + o.lam + (c.setup / Q if Q > 0 else 0.0)
    return cost, inst.earliest.get(k, c.ready) + o.days


def reality_checks(inst: Instance, sol: Solution, rec: Recomputed, ranges: dict) -> list[Flag]:
    s = inst.settings
    flags: list[Flag] = []
    seen = set()
    if sol.cost is None:
        return flags
    for a in sorted(sol.used_options):
        o = inst.options[a]
        i, j = o.src, o.dst
        ci = inst.choices[i]
        if ci.own:
            continue
        Q = sol.q.get(i, 0.0)
        mine = _landed(inst, i, j, Q, a)
        if mine is None:
            continue
        alts = []
        for k, ck in inst.choices.items():
            if k == i or ck.part != o.part or ck.own:
                continue
            groups = (["other path"] if ck.path != ci.path else []) + (["other region"] if ck.region != ci.region else [])
            got = _landed(inst, k, j, Q) if groups else None
            if got:
                alts += [(g, k, got) for g in groups]
        for label in ("other path", "other region"):
            group = [x for x in alts if x[0] == label]
            if not group:
                continue
            _, k, (cost, days) = min(group, key=lambda x: x[2][0])
            if mine[0] < (1 - s.flag_cost) * cost and ("cheaper", i, k) not in seen:
                seen.add(("cheaper", i, k))
                flags.append(Flag("cheaper", o.part, i,
                                  f"{i} lands at ${mine[0]:,.2f} a unit, under {1 - s.flag_cost:.0%} of the best "
                                  f"{label} alternative {k} at ${cost:,.2f}: artifact or real opportunity?",
                                  {"chosen": mine[0], "alternative": cost, "quantity": Q}))
            if mine[1] > 0 and days > s.flag_time * mine[1] and ("faster", i, k) not in seen:
                seen.add(("faster", i, k))
                flags.append(Flag("faster", o.part, i,
                                  f"{i} is ready in {mine[1]:.0f} days; the best {label} alternative {k} needs "
                                  f"{days:.0f}, more than {s.flag_time:g}x: check the quote",
                                  {"chosen_days": mine[1], "alternative_days": days}))
    rng = ranges.get(inst.robot)
    per = rec.total / inst.n if inst.n else 0.0
    if rng and not (rng[0] <= per <= rng[1]):
        flags.append(Flag("range", inst.parts[inst.choices[inst.robot_choice].part].id, inst.robot_choice,
                          f"cost per robot ${per:,.0f} is outside the researched range ${rng[0]:,.0f}-${rng[1]:,.0f} "
                          f"({rng[2]})", {"per_robot": per, "low": rng[0], "high": rng[1]}))
    sim = rec.shares.get("simulated", 0.0)
    if sim > 0.5:
        flags.append(Flag("simulated", "", "", f"{sim:.0%} of the cost rests on simulated numbers",
                          {"simulated_share": sim}))
    for i in sorted(sol.used_choices):
        c = inst.choices[i]
        q = sol.q.get(i, 0.0)
        if c.own or q <= 0:
            continue
        if c.flat and c.quoted_qty and (q / c.quoted_qty > 10 or q / c.quoted_qty < 0.1):
            flags.append(Flag("flat price", c.part, i, f"{i} has one price quoted at {c.quoted_qty:g} units, used for "
                              f"{q:g} units, with no curve or break table", {"quantity": q, "quoted_qty": c.quoted_qty}))
        if c.capacity is not None and q > c.capacity:
            flags.append(Flag("capacity", c.part, i, f"{i} supplies {q:g} units, above its listed capacity "
                              f"{c.capacity:g} (capacity is a warning only, D-013)", {"quantity": q, "capacity": c.capacity}))
    return flags
