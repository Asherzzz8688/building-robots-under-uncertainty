"""Loader: the data/network tables -> an Instance of the pass-1 model.

Every fill rule lives here (design §5.2, §5.5-§5.7): the recipe walk, the required grade (D-035), the turnkey or
consigned paths (D-021, D-022), quote and make-time fills, price schedules and tiers (D-029, D-033), the per-robot-set
reading of per-kg structure and frame tables (D-036), the factory-gate conversion of duty-paid and delivered prices,
the own plant (D-030), options, customs entries and pruning. Every number keeps its label (D-031) and fill rule.
"""
from __future__ import annotations

import csv
import math
import statistics
from collections import defaultdict
from dataclasses import dataclass, field, replace
from pathlib import Path

from network.pass1.data import (US_FLOOR_DEFAULT, Choice, Entry, Fees, Instance, Option, Part, Settings, Tier,
                                kind_from_confidence, unit_cost, weakest)
from network.pass1.prices import Schedule, build_tiers, close, make_schedule, ratio_at, set_scale, tier_at
from network.pass1.tariffs import combined_rate

DATA = Path(__file__).resolve().parents[2] / "data" / "network"
KINDS = ("sourced", "derived", "simulated")


class DataError(Exception):
    """The tables cannot give a model for this request; the message names what is missing."""


@dataclass
class Tables:
    parts: list = field(default_factory=list)
    bom: list = field(default_factory=list)
    suppliers: list = field(default_factory=list)
    lanes: list = field(default_factory=list)
    price_breaks: list = field(default_factory=list)
    volume_curves: list = field(default_factory=list)
    part_values: list = field(default_factory=list)
    own_plant: list = field(default_factory=list)
    tariffs: list = field(default_factory=list)
    import_costs: list = field(default_factory=list)
    lead_times: list = field(default_factory=list)
    make_times: list = field(default_factory=list)
    required_class: list = field(default_factory=list)
    provenance: list = field(default_factory=list)


FILES = {"parts": "parts.csv", "bom": "bom.csv", "suppliers": "suppliers.csv", "lanes": "lanes.csv",
         "price_breaks": "inputs/price_breaks.csv", "volume_curves": "inputs/volume_curves.csv",
         "part_values": "inputs/part_values.csv", "own_plant": "inputs/own_plant.csv", "tariffs": "inputs/tariffs.csv",
         "import_costs": "inputs/import_costs.csv", "lead_times": "inputs/lead_times.csv",
         "make_times": "inputs/make_times.csv", "required_class": "inputs/required_class.csv",
         "provenance": "provenance.csv"}


def read_tables(root: Path = DATA) -> Tables:
    out = {}
    for name, rel in FILES.items():
        with open(Path(root) / rel, newline="", encoding="utf-8") as f:
            out[name] = list(csv.DictReader(f))
    return Tables(**out)


class Labels:
    """Labels (D-031) from provenance.csv; a missing entry falls back to the row's own data_kind, then to its
    confidence."""

    def __init__(self, provenance):
        self.m = {(r["table"], r["key"], r["field"]): r["data_kind"] for r in provenance}

    def kind(self, table: str, key: str, field_: str, confidence: str = "") -> str:
        k = self.m.get((table, key, field_))
        return k if k in KINDS else kind_from_confidence(confidence)

    def row(self, table: str, key: str, field_: str, row: dict) -> str:
        k = self.m.get((table, key, field_))
        if k in KINDS:
            return k
        if row.get("data_kind") in KINDS:
            return row["data_kind"]
        return kind_from_confidence(row.get("confidence", ""))


def fill_kind(base: str) -> str:
    """A filled value is derived unless its base is simulated."""
    return "simulated" if base == "simulated" else "derived"


def _f(x, default=None):
    x = (x or "").strip() if isinstance(x, str) else x
    if x in ("", None):
        return default
    return float(x)


def _r12(x: float) -> float:
    return float(f"{x:.12g}")


def fees_from_rows(rows, labels: Labels) -> Fees:
    v = {r["item"]: _f(r["value"], 0.0) for r in rows}
    kinds = {r["item"]: labels.row("import_costs", r["item"], "value", r) for r in rows}
    return Fees(mpf_rate=v.get("mpf_rate", 0.0), mpf_min=v.get("mpf_min", 0.0), mpf_max=v.get("mpf_max", 1e18),
                hmf_rate=v.get("hmf_rate", 0.0), broker=v.get("broker_fee", 0.0), bond_rate=v.get("bond_single_rate", 0.0),
                bond_min=v.get("bond_single_min", 0.0), drayage=v.get("drayage", 0.0),
                insurance=v.get("cargo_insurance", 0.0), carrying=v.get("in_transit_carrying", 0.0), kinds=kinds)


def tariff_rows(t: Tables, labels: Labels) -> list[dict]:
    out = []
    for r in t.tariffs:
        r = dict(r)
        if r.get("kind") not in KINDS:
            r["kind"] = labels.row("tariffs", f"{r['program']}:{r['origin']}:{r['part_ids']}", "rate", r)
        out.append(r)
    return out


# ---------------------------------------------------------------- recipe walk

def walk(t: Tables, robot: str, n: int, settings: Settings) -> dict[str, Part]:
    """Units of each part per robot through the recipe; a tier-4 part's own inputs are not expanded unless
    tier4_consigned is set (D-022)."""
    prow = {r["part_id"]: r for r in t.parts}
    root = f"ROBOT-{robot}"
    if root not in prow:
        raise DataError(f"unknown robot {robot}: no part {root} in parts.csv")
    kids: dict = defaultdict(lambda: defaultdict(float))
    for b in t.bom:
        if b["robot"] == robot:
            kids[b["parent"]][b["child"]] += _f(b["qty"], 0.0)

    def tier(p):
        if p not in prow:
            raise DataError(f"{p}: in the {robot} recipe but not in parts.csv")
        return int(prow[p]["tier"])

    def expands(p):
        return bool(kids.get(p)) and (tier(p) != 4 or settings.tier4_consigned)

    per: dict = defaultdict(float)
    per[root] = 1.0

    def explode(p, mult):
        if not expands(p):
            return
        for c, q in kids[p].items():
            if q > 0:
                per[c] += mult * q
                explode(c, mult * q)

    explode(root, 1.0)
    parts = {}
    for p, pr in per.items():
        ch = {c: q for c, q in kids[p].items() if q > 0} if expands(p) else {}
        parts[p] = Part(id=p, tier=tier(p), kg=_f(prow[p].get("kg_per_unit"), 0.0), per_robot=_r12(pr),
                        need=_r12(n * pr), children=ch)
    return parts


# ---------------------------------------------------------------- choices

def _median(xs):
    return statistics.median(xs) if xs else None


def build_choices(t: Tables, robot: str, n: int, settings: Settings):
    """Choices (site + path) with their times, minimum orders, setups and price tiers."""
    labels = Labels(t.provenance)
    parts = walk(t, robot, n, settings)
    notes: list[str] = []
    trows = tariff_rows(t, labels)

    req: dict = defaultdict(dict)
    for r in t.required_class:
        if r["robot"] == robot:
            req[r["part_id"]][r["spec_class"]] = r["role"]
    pvx: dict = defaultdict(list)
    for r in t.part_values:
        pvx[(r["part_id"], r["field"])].append(r)
    sites = defaultdict(list)
    for s in t.suppliers:
        if s["part_id"] in parts:
            sites[s["part_id"]].append(s)
    own_rows = {r["part_id"]: r for r in t.own_plant}
    lead_rows = {int(r["tier"]): r for r in t.lead_times}
    make_rows = {int(r["tier"]): r for r in t.make_times}
    lanes = defaultdict(list)
    for ln in t.lanes:
        lanes[(ln["origin"], ln["dest"])].append(ln)
    ex_co = {c.strip().lower() for c in settings.exclude_companies}
    ex_rg = {r.strip().upper() for r in settings.exclude_regions}
    known_rg = {s["region"].strip().upper() for s in t.suppliers}
    known_co = {s["company"].strip().lower() for s in t.suppliers}
    bad = sorted(r for r in ex_rg if r not in known_rg) + sorted(c for c in settings.exclude_companies
                                                                    if c.strip().lower() not in known_co)
    if bad:
        raise DataError(f"unknown region or company to exclude: {', '.join(bad)} (regions in the data: "
                        f"{', '.join(sorted(known_rg))})")

    def slab(s, fld):
        return labels.kind("suppliers", s["node_id"], fld, s.get("confidence", ""))

    def pvlab(r):
        return labels.row("part_values", f"{r['part_id']}:{r['region']}:{r.get('volume', '')}", r["field"], r)

    def pv_pick(part, fld, region):
        """part_values row for the site's region, then the '*' row."""
        rows = pvx.get((part, fld), [])
        for want in (region, "*"):
            hit = [r for r in rows if r["region"] == want and _f(r["value"]) is not None]
            if hit:
                return hit[0], want
        return None, None

    def peers(s):
        """Other outside sites of the same part and product class (a fill never crosses a product class)."""
        return [x for x in sites[s["part_id"]] if ".OWN." not in x["node_id"] and x["spec_class"] == s["spec_class"]]

    # -- turnkey quote Q and make time m (days)
    def quote(s):
        p, reg = s["part_id"], s["region"]
        v = _f(s["lead_time_weeks"])
        if v is not None:
            return v * 7, slab(s, "lead_time_weeks"), "site"
        r, where = pv_pick(p, "lead_time_weeks", reg)
        if r is not None and where == reg:
            return _f(r["value"]) * 7, fill_kind(pvlab(r)), f"part_values:{reg}"
        quoted = [(x, _f(x["lead_time_weeks"])) for x in peers(s) if _f(x["lead_time_weeks"]) is not None]
        here = [(x, v) for x, v in quoted if x["region"] == reg]
        if here:
            return (statistics.median(v for _, v in here) * 7, fill_kind(weakest(*(slab(x, "lead_time_weeks") for x, _ in here))),
                    f"median:{reg}")
        if r is not None:
            return _f(r["value"]) * 7, fill_kind(pvlab(r)), "part_values:*"
        if quoted:
            return (statistics.median(v for _, v in quoted) * 7,
                    fill_kind(weakest(*(slab(x, "lead_time_weeks") for x, _ in quoted))), "median:*")
        tier = parts[p].tier
        if tier == 4:
            return settings.stock_days, "simulated", "stock"
        row = lead_rows.get(tier)
        if row is None:
            raise DataError(f"{s['node_id']}: no lead time anywhere and no lead_times.csv row for tier {tier}")
        return _f(row["lead_time_weeks"]) * 7, labels.row("lead_times", f"tier {tier}", "lead_time_weeks", row), f"fallback:tier{tier}"

    def make_time(s, q_days):
        p, reg = s["part_id"], s["region"]
        v = _f(s["make_weeks"])
        if v is not None:
            m, k, rule = v * 7, slab(s, "make_weeks"), "site"
        else:
            r, where = pv_pick(p, "make_weeks", reg)
            if r is not None:
                m, k, rule = _f(r["value"]) * 7, fill_kind(pvlab(r)), f"part_values:{where}"
            else:
                tier = parts[p].tier
                row = make_rows.get(tier) or make_rows.get(max(make_rows)) if make_rows else None
                if row is None:
                    raise DataError(f"{s['node_id']}: no make time anywhere")
                m, k, rule = _f(row["make_weeks"]) * 7, labels.row("make_times", f"tier {row['tier']}", "make_weeks", row), \
                    f"fallback:tier{row['tier']}"
        if m > q_days:
            m, rule = q_days, rule + "; capped at the turnkey quote"
        return m, k, rule

    def site_value(s, fld):
        """moq or setup: the site's value, else part_values (region, then '*'), else 0."""
        v = _f(s[fld])
        if v is not None:
            return v, slab(s, fld), "site"
        r, where = pv_pick(s["part_id"], fld, s["region"])
        if r is not None:
            return _f(r["value"]), fill_kind(pvlab(r)), f"part_values:{where}"
        return 0.0, "simulated", "none"

    # -- price schedules
    curves: dict = defaultdict(list)
    ckind: dict = defaultdict(list)
    for r in t.volume_curves:
        curves[r["part_id"]].append((float(r["qty"]), float(r["ratio"])))
        ckind[r["part_id"]].append(labels.row("volume_curves", f"{r['part_id']}:{r['qty']}", "ratio", r))
    curve_of = {p: (sorted(v), weakest(*ckind[p])) for p, v in curves.items()}
    tabs: dict = defaultdict(lambda: defaultdict(list))
    tkind: dict = defaultdict(lambda: defaultdict(list))
    for r in t.price_breaks:
        if r.get("node_id"):
            key = (r.get("product", ""), r.get("company", ""))
            tabs[r["node_id"]][key].append((float(r["qty"]), float(r["unit_price_usd"])))
            tkind[r["node_id"]][key].append(labels.row(
                "price_breaks", f"{r['part_id']}:{r.get('node_id') or r.get('company')}:{r['product']}:{r['qty']}",
                "unit_price_usd", r))

    def tables_of(node):
        return [(sorted(pts), weakest(*tkind[node][k])) for k, pts in tabs.get(node, {}).items()]

    def scale_of(s):
        return set_scale(s["part_id"], s["spec_class"], parts[s["part_id"]].per_robot)

    def lane_to_us(region):
        rows = lanes.get((region, "US"), [])
        if not rows:
            return None
        if region == "US":
            tr = [r for r in rows if r["mode"] == "truck"]
            return (tr or rows)[0]
        air = [r for r in rows if r["mode"] == "air"]
        return air[0] if air else min(rows, key=lambda r: _f(r["usd_per_kg"], 0.0))

    def to_gate(s, sch: Schedule) -> Schedule:
        """Duty-paid and delivered prices back to factory gate (design §5.6)."""
        terms = (s.get("price_terms") or "").strip().lower()
        if terms not in ("duty-paid", "delivered") or (terms == "duty-paid" and s["region"] == "US"):
            return sch
        ln = lane_to_us(s["region"])
        if ln is None:
            notes.append(f"{s['node_id']}: {terms} price kept as quoted (no lane to the US to take freight off)")
            return sch
        fr = _f(ln["usd_per_kg"], 0.0) * parts[s["part_id"]].kg
        if terms == "duty-paid":
            theta = combined_rate(trows, s["country"], s["region"], s["part_id"])[0]
            fn = lambda x, fr=fr, th=theta: (x - fr) / (1 + th)
            rule = f"factory gate: duty-paid price less {ln['mode']} freight ${fr:.2f}, over 1 + duty {theta:.3g}"
        else:
            fn = lambda x, fr=fr: x - fr
            rule = f"factory gate: delivered price less {ln['mode']} freight ${fr:.2f}"
        return replace(sch.converted(fn), kind=weakest(sch.kind, "derived"), rule=rule)

    def own_schedule(s):
        price, qty = float(s["unit_price_usd"]), _f(s["price_qty"], 1.0)
        sch = make_schedule(price, qty, slab(s, "unit_price_usd"), "site", tables_of(s["node_id"]), curve_of.get(s["part_id"]))
        return to_gate(s, sch.scaled(scale_of(s)))

    def positive(sch: Schedule) -> bool:
        return sch.base_price > 0 and all(p > 0 for _, p in sch.points)

    priced: dict = {}            # node -> final schedule, outside sites with their own price
    bad: set = set()
    for p, ss in sites.items():
        for s in ss:
            if ".OWN." in s["node_id"] or _f(s["unit_price_usd"]) is None:
                continue
            sch = own_schedule(s)
            if positive(sch):
                priced[s["node_id"]] = sch
            else:
                bad.add(s["node_id"])

    def at_need(node):
        sch = priced[node]
        return sch.price(parts[sch_part[node]].need)

    sch_part = {s["node_id"]: s["part_id"] for ss in sites.values() for s in ss}

    def fill_schedule(s) -> Schedule:
        p, reg, node = s["part_id"], s["region"], s["node_id"]
        if p in req:
            raise DataError(f"{node}: graded site with no price of its own (D-035)")
        k = scale_of(s)
        need_raw = parts[p].need * k
        curve = curve_of.get(p)
        r, where = pv_pick(p, "price_usd", reg)
        if r is not None:
            sch = make_schedule(_f(r["value"]), _f(r.get("qty"), 1.0), fill_kind(pvlab(r)), f"part_values:{where}", [], curve)
            return sch.scaled(k)
        rows = [r for r in pvx.get((p, "price_usd"), []) if _f(r["value"]) is not None]
        if rows:
            cp = curve[0] if curve else []
            vals = [_f(r["value"]) * ratio_at(cp, need_raw) / ratio_at(cp, _f(r.get("qty"), 1.0)) for r in rows]
            sch = make_schedule(statistics.median(vals), need_raw, fill_kind(weakest(*(pvlab(r) for r in rows))),
                                "part_values:median", [], curve)
            return sch.scaled(k)
        mk = [x for x in peers(s) if x["node_id"] in priced]
        for scope, group in ((reg, [x for x in mk if x["region"] == reg]), ("*", mk)):
            if group:
                med = statistics.median(at_need(x["node_id"]) for x in group)
                kind = fill_kind(weakest(*(priced[x["node_id"]].kind for x in group)))
                return make_schedule(med, need_raw, kind, f"median:{scope}", [], curve).scaled(k)
        raise DataError(f"{p}: no price anywhere (D-033); site {node} cannot be priced")

    # -- open sites and their paths
    open_sites = []
    for p, ss in sites.items():
        part = parts[p]
        for s in ss:
            node = s["node_id"]
            own = ".OWN." in node
            if not own and (s["region"].strip().upper() in ex_rg or s["company"].strip().lower() in ex_co):
                continue
            role = ""
            if p in req:
                if s["spec_class"] not in req[p]:
                    continue
                role = req[p][s["spec_class"]]
            if own:
                if p not in own_rows:
                    notes.append(f"{node}: own-plant site with no own_plant.csv row; left out")
                    continue
                paths = ["C"]
            elif not part.children:
                paths = ["T"]
            else:
                offers = (s.get("offers") or "").strip().lower()
                paths = {"turnkey": ["T"], "consigned": ["C"]}.get(offers, ["T", "C"])
            open_sites.append((s, role, paths))

    # -- final schedule and tiers of each open outside site
    info: dict = {}
    for s, role, paths in open_sites:
        node, p = s["node_id"], s["part_id"]
        if ".OWN." in node:
            continue
        if node in bad:
            notes.append(f"{node}: price not positive after the factory-gate conversion; left out")
            continue
        sch = priced.get(node) or fill_schedule(s)
        moq, moq_k, moq_r = site_value(s, "moq")
        res = build_tiers(sch, parts[p].need, moq, settings.spares)
        if res is None:
            notes.append(f"{node}: minimum order {moq:g} above the need {parts[p].need:g} and spares are off; left out")
            continue
        tiers, ubar = res
        starts = [x[0] for x in tiers]
        vhat = tiers[tier_at(starts, parts[p].need)][2]
        info[node] = dict(sch=sch, tiers=tiers, ubar=ubar, vhat=vhat, moq=(moq, moq_k, moq_r))

    # -- reference values (median price at the need of outside makers) and own-plant roll-ups
    for p, part in parts.items():
        vals = [info[s["node_id"]]["vhat"] for s, _, paths in open_sites if s["part_id"] == p and s["node_id"] in info
                and "T" in paths]
        vals = vals or [info[s["node_id"]]["vhat"] for s, _, _ in open_sites if s["part_id"] == p and s["node_id"] in info]
        if vals:
            part.ref_value = statistics.median(vals)

    done: set = set()

    def roll(p):
        part = parts[p]
        if p in done:
            return part.ref_value or part.rollup
        done.add(p)
        part.rollup = (1 + settings.rollup_markup) * sum(b * roll(c) for c, b in part.children.items())
        if not part.ref_value:
            part.ref_value = part.rollup
        return part.ref_value

    for p in sorted(parts, key=lambda q: -parts[q].tier):
        roll(p)

    def value(c):
        return parts[c].ref_value or parts[c].rollup

    # -- choices
    choices: dict = {}
    for s, role, paths in open_sites:
        node, p = s["node_id"], s["part_id"]
        part = parts[p]
        own = ".OWN." in node
        base = dict(site=node, part=p, own=own, company=s["company"], region=s["region"], country=s["country"],
                    lat=_f(s.get("lat"), 0.0), lon=_f(s.get("lon"), 0.0),
                    us_made=own or (s.get("us_made") or "").strip().lower() == "yes",
                    spec_class=s["spec_class"], class_role=role, capacity=_f(s.get("capacity")))
        if own:
            o = own_rows[p]
            bu, bd = _f(o["batch_units"], 1.0) or 1.0, _f(o["batch_days"], 0.0)
            ready = bd * max(1.0, part.need / (bu * max(1, settings.lines)))
            setup = _f(o["setup_usd"], 0.0) * math.ceil(part.need / bu - 1e-9)
            cpu = _f(o["cost_per_unit_usd"], 0.0)
            ok = lambda fld: labels.row("own_plant", p, fld, o)
            tier = Tier(0.0, part.need, part.rollup, cpu, ok("cost_per_unit_usd"), "own plant")
            choices[f"{node}|C"] = Choice(
                id=f"{node}|C", path="C", tiers=[tier], ubar=part.need, ubar_from_break=False, moq=0.0, setup=setup,
                vhat=part.rollup, ready=ready, flat=True, quoted_qty=part.need, make_cost=cpu,
                prov={"price": ("simulated", f"own plant: roll-up of input values x (1 + {settings.rollup_markup:.0%} markup, "
                                             "a simulated best guess)"),
                      "vhat": ("simulated", "roll-up with the guessed markup"),
                      "ready": (ok("batch_days"), "own plant: batch days x batches per line"),
                      "setup": (ok("setup_usd"), "own plant: per batch"),
                      "moq": ("derived", "own plant: no minimum order (design rule: it builds what the order needs)"),
                      "make": (ok("cost_per_unit_usd"), "own plant: cost per unit")}, **base)
            continue
        if node not in info:
            continue
        d = info[node]
        sch, (moq, moq_k, moq_r) = d["sch"], d["moq"]
        setup, setup_k, setup_r = site_value(s, "setup_usd")
        q_days, q_k, q_r = quote(s)
        common = dict(ubar=d["ubar"], ubar_from_break=not close(d["ubar"], part.need), moq=moq, setup=setup,
                      vhat=d["vhat"], flat=sch.shape == "flat", quoted_qty=sch.base_qty, **base)
        prov = {"price": (sch.kind, sch.rule), "vhat": (sch.kind, sch.rule), "moq": (moq_k, moq_r),
                "setup": (setup_k, setup_r)}
        if "T" in paths:
            tiers = [Tier(st, en, pr, pr, sch.kind, sch.rule) for st, en, pr in d["tiers"]]
            choices[f"{node}|T"] = Choice(id=f"{node}|T", path="T", tiers=tiers, ready=q_days,
                                          prov=dict(prov, ready=(q_k, q_r), make=(sch.kind, "turnkey price")), **common)
        if "C" in paths:
            m, m_k, m_r = make_time(s, q_days)
            mp = _f(s.get("make_price_usd"))
            if mp is not None:
                mq, mk, mr = _f(s["price_qty"], 1.0), slab(s, "make_price_usd"), "site"
            else:
                r, where = pv_pick(p, "make_price_usd", s["region"])
                if r is not None:
                    mp, mq, mk, mr = _f(r["value"]), _f(r.get("qty"), 1.0), fill_kind(pvlab(r)), f"part_values:{where}"
            tiers = []
            if mp is not None:
                ref = sch.price(_r12(mq / scale_of(s)))
                for st, en, pr in d["tiers"]:
                    tiers.append(Tier(st, en, pr, mp * pr / ref, weakest(sch.kind, mk), f"{sch.rule}; make price {mr}"))
                make = (mk, f"make price: {mr}")
            else:
                inputs = sum(b * value(c) for c, b in part.children.items())
                for st, en, pr in d["tiers"]:
                    if pr - inputs >= settings.phi * pr:
                        tiers.append(Tier(st, en, pr, pr - inputs, weakest(sch.kind, "derived"), f"{sch.rule}; value added"))
                    else:                    # the floor is a simulated best guess (A-007)
                        tiers.append(Tier(st, en, pr, settings.phi * pr, "simulated",
                                          f"{sch.rule}; value added at the {settings.phi:.0%} floor (a simulated best guess)"))
                make = (weakest(*(tr.kind for tr in tiers)), "value added: price less inputs at reference value, "
                        f"at least {settings.phi:.0%} of the price")
            choices[f"{node}|C"] = Choice(id=f"{node}|C", path="C", tiers=tiers, ready=m,
                                          prov=dict(prov, ready=(m_k, m_r), make=make), **common)
    return parts, choices, notes


# ---------------------------------------------------------------- instance

def build_instance(t: Tables, robot: str, n: int, deadline: float | None = None, budget: float | None = None,
                   settings: Settings = Settings()) -> Instance:
    if settings.us_floor is None:        # D-041: the robot's default; a resolved 0 stays off on rebuilds
        settings = replace(settings, us_floor=US_FLOOR_DEFAULT.get(robot, 0.0))
    labels = Labels(t.provenance)
    parts, choices, notes = build_choices(t, robot, n, settings)
    fees = fees_from_rows(t.import_costs, labels)
    trows = tariff_rows(t, labels)
    root = f"ROBOT-{robot}"
    robot_choice = next((c.id for c in choices.values() if c.part == root and c.own), None)
    if robot_choice is None:
        raise DataError(f"{root}: no own-plant site to build the robot")
    lanes = defaultdict(list)
    for ln in t.lanes:
        lanes[(ln["origin"], ln["dest"])].append(ln)
    by_part = defaultdict(list)
    for i, c in choices.items():
        by_part[c.part].append(i)

    options: dict = {}
    entries: dict = {}
    for j, cj in choices.items():
        if cj.path != "C":
            continue
        for c, b in parts[cj.part].children.items():
            if b <= 0:
                continue
            for i in by_part.get(c, []):
                ci = choices[i]
                if ci.own and cj.own:
                    a = f"{i}>{j}:internal"
                    options[a] = Option(id=a, src=i, dst=j, part=c, mode="internal", days=0.0, usd_per_kg=0.0,
                                        kg=parts[c].kg, imp=False, cross=False,
                                        kinds={"freight": "derived", "days": "derived", "tariff": "derived"})
                    continue
                imp = ci.region != "US" and cj.region == "US"
                cross = ci.region != cj.region
                if imp:
                    theta, progs, tk = combined_rate(trows, ci.country, ci.region, c)
                else:
                    theta, progs, tk = 0.0, {}, "derived"
                for ln in lanes.get((ci.region, cj.region), []):
                    mode = ln["mode"]
                    days, upk = _f(ln.get("days_typ"), 0.0), _f(ln.get("usd_per_kg"), 0.0)
                    lam, lp = unit_cost(usd_per_kg=upk, kg=parts[c].kg, vhat=ci.vhat, days=days, imp=imp, cross=cross,
                                        ocean=mode == "ocean", programs=progs, fees=fees)
                    a = f"{i}>{j}:{mode}"
                    ent = None
                    if imp:
                        place = "OWN" if cj.own else cj.site
                        ent = f"{ci.site}>{place}:{mode}"
                        if ent not in entries:
                            entries[ent] = Entry(ent, ci.site, place, mode,
                                                 fees.broker + (fees.drayage if mode == "ocean" else 0.0))
                    kinds = {"freight": ln.get("data_kind_cost") if ln.get("data_kind_cost") in KINDS
                             else kind_from_confidence(ln.get("confidence", "")),
                             "days": ln.get("data_kind_time") if ln.get("data_kind_time") in KINDS
                             else kind_from_confidence(ln.get("confidence", "")),
                             "tariff": tk}
                    options[a] = Option(id=a, src=i, dst=j, part=c, mode=mode, days=days, usd_per_kg=upk, kg=parts[c].kg,
                                        imp=imp, cross=cross, theta=theta, programs=progs, lam=lam, lam_parts=lp,
                                        entry=ent, kinds=kinds)

    # -- what can be built at all, bottom-up (a consigned choice needs every input), to name what is missing
    def feasible_set():
        ok = {i for i, c in choices.items() if c.path == "T"}
        while True:
            add = set()
            for j, cj in choices.items():
                if j in ok or cj.path != "C":
                    continue
                if all(any(o.src in ok for o in (options[a] for a in opts_into.get((j, c), [])))
                       for c in parts[cj.part].children):
                    add.add(j)
            if not add:
                return ok
            ok |= add

    opts_into = defaultdict(list)
    for a, o in options.items():
        opts_into[(o.dst, o.part)].append(a)

    # -- pruning: choices nobody can use, and options whose ends were dropped
    alive = set(choices)
    while True:
        live_opts = [a for a, o in options.items() if o.src in alive and o.dst in alive]
        has_in, has_out = set(), set()
        for a in live_opts:
            o = options[a]
            has_in.add((o.dst, o.part))
            has_out.add(o.src)
        drop = {j for j in alive
                if (choices[j].path == "C" and any((j, c) not in has_in for c in parts[choices[j].part].children))
                or (j != robot_choice and j not in has_out)}
        if not drop:
            break
        alive -= drop
    if robot_choice not in alive:
        ok = feasible_set()
        blocked = {p for p in parts if not any(choices[i].part == p for i in ok)}
        # walk down from the robot through blocked parts only: a blocked part under a buildable parent is not a cause
        reached, stack = [], [choices[robot_choice].part]
        while stack:
            p = stack.pop()
            if p in reached:
                continue
            reached.append(p)
            stack += [c for c in parts[p].children if c in blocked]
        roots = sorted(p for p in reached if p in blocked and not any(c in blocked for c in parts[p].children))
        above = sorted(p for p in reached if p in blocked and p not in roots)
        why = [nt for nt in notes if any(nt.startswith(f"{p}.") for p in roots)]
        raise DataError("no plan can be built: no maker left for " + ", ".join(roots or above)
                        + (f" (also blocked above them: {', '.join(above)})" if roots and above else "")
                        + (". " + "; ".join(why) if why else ""))
    choices = {i: c for i, c in choices.items() if i in alive}
    options = {a: o for a, o in options.items() if o.src in alive and o.dst in alive}
    entries = {k: e for k, e in entries.items() if any(o.entry == k for o in options.values())}
    for p in parts:
        if not any(c.part == p for c in choices.values()):
            notes.append(f"{p}: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)")

    inst = Instance(robot=robot, n=n, deadline=deadline, budget=budget, settings=settings, fees=fees, parts=parts,
                    choices=choices, options=options, entries=entries, robot_choice=robot_choice, notes=notes)
    inst.earliest, slow = horizons(inst)
    inst.slowest = slow[robot_choice]
    return inst


def horizons(inst: Instance) -> tuple[dict, dict]:
    """Earliest and slowest ready day of every choice: a forward pass over the inputs."""
    early: dict = {}
    late: dict = {}

    def go(i):
        if i in early:
            return
        c = inst.choices[i]
        if c.path == "T":
            early[i] = late[i] = c.ready
            return
        e = s = 0.0
        for part in inst.parts[c.part].children:
            ins = inst.opts_in(i, part)
            for a in ins:
                go(inst.options[a].src)
            if ins:
                e = max(e, min(early[inst.options[a].src] + inst.options[a].days for a in ins))
                s = max(s, max(late[inst.options[a].src] + inst.options[a].days for a in ins))
        early[i], late[i] = c.ready + e, c.ready + s

    for i in inst.choices:
        go(i)
    return early, late


def load(robot: str, n: int, deadline: float | None = None, budget: float | None = None,
         settings: Settings = Settings(), root: Path = DATA) -> Instance:
    return build_instance(read_tables(root), robot, n, deadline, budget, settings)
