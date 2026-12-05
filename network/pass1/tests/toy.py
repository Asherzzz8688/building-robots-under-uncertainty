"""Toy tables for the pass-1 tests: the same row formats as data/network/, built in memory."""
from __future__ import annotations

from network.pass1.load import Tables

SUPPLIER_COLS = ["node_id", "company", "part_id", "region", "country", "city", "lat", "lon", "unit_price_usd",
                 "price_low_usd", "price_high_usd", "price_year", "lead_time_weeks", "capacity", "us_made",
                 "robot_customers", "notes", "confidence", "source_ref", "offers", "make_weeks", "make_price_usd",
                 "price_qty", "price_basis", "price_terms", "moq", "setup_usd", "spec_class"]
FEE_ITEMS = ["mpf_rate", "mpf_min", "mpf_max", "mpf_informal", "hmf_rate", "broker_fee", "bond_single_rate",
             "bond_single_min", "bond_continuous", "drayage", "cargo_insurance", "in_transit_carrying", "de_minimis"]


def _s(v) -> str:
    return "" if v is None else str(v)


def site(node, part, region="US", *, price=10.0, qty=1, lead_weeks=1.0, offers="", moq=None, setup=None,
         make_weeks=None, make_price=None, spec_class="", country=None, terms="exw", capacity=None, us_made=None,
         conf="high") -> dict:
    row = {c: "" for c in SUPPLIER_COLS}
    row.update(node_id=node, company=node, part_id=part, region=region, country=country or region, city="toy",
               lat="0", lon="0", unit_price_usd=_s(price), lead_time_weeks=_s(lead_weeks), capacity=_s(capacity),
               us_made=("yes" if region == "US" else "no") if us_made is None else ("yes" if us_made else "no"),
               confidence=conf, offers=offers, make_weeks=_s(make_weeks), make_price_usd=_s(make_price),
               price_qty=_s(qty), price_terms=terms, moq=_s(moq), setup_usd=_s(setup), spec_class=spec_class)
    return row


def pv(part, region, field, value, qty=1) -> tuple:
    return (part, region, field, value, qty)


def toy_tables(*, parts, bom, sites=(), own=None, lanes=None, breaks=(), curves=None, part_values=(), tariffs=(),
               required_class=(), fees=None, robot="TOY") -> Tables:
    rp = f"ROBOT-{robot}"
    part_rows = [dict(part_id=rp, tier="0", kg_per_unit="10", confidence="high")]
    part_rows += [dict(part_id=p, tier=str(tier), kg_per_unit=str(kg), confidence="high") for p, (tier, kg) in parts.items()]
    bom_rows = [dict(robot=robot, parent=a, child=b, qty=str(q), confidence="high") for a, b, q in bom]
    own = dict(own or {})
    own.setdefault(rp, {})
    own_rows, sup = [], list(sites)
    for p, ov in own.items():
        d = dict(cost_per_unit_usd=0, batch_days=0, batch_units=1, setup_usd=0, spec_class="")
        d.update(ov)
        own_rows.append(dict(part_id=p, cost_per_unit_usd=str(d["cost_per_unit_usd"]), batch_days=str(d["batch_days"]),
                             batch_units=str(d["batch_units"]), setup_usd=str(d["setup_usd"]), confidence="high"))
        s = site(f"{p}.OWN.BAY-AREA", p, "US", price=None, lead_weeks=None, spec_class=d["spec_class"])
        s["company"] = "Own plant"
        sup.append(s)
    if lanes is None:
        regions = sorted({s["region"] for s in sites} - {"US"})
        lanes = [("US", "US", "truck", 2, 0.0)]
        lanes += [(r, "US", "ocean", 30, 0.0) for r in regions] + [(r, r, "truck", 2, 0.0) for r in regions]
    lane_rows = [dict(origin=o, dest=d, mode=m, days_typ=str(days), usd_per_kg=str(c), confidence="high",
                      data_kind_time="sourced", data_kind_cost="sourced") for o, d, m, days, c in lanes]
    by_node = {s["node_id"]: s for s in sup}
    break_rows = [dict(part_id=by_node[n]["part_id"], node_id=n, company=by_node[n]["company"], region=by_node[n]["region"],
                       product="toy", qty=str(q), unit_price_usd=str(p), price_terms="", data_kind="sourced",
                       confidence="high") for n, q, p in breaks]
    curve_rows = [dict(part_id=p, qty=str(q), ratio=str(r), data_kind="sourced", confidence="high")
                  for p, pts in (curves or {}).items() for q, r in pts]
    pv_rows = [dict(part_id=p, region=r, field=f, value=str(v), qty=str(q), volume="", data_kind="sourced",
                    confidence="high") for p, r, f, v, q in part_values]
    fee = {k: 0.0 for k in FEE_ITEMS}
    fee["mpf_max"] = 1e9
    fee.update(fees or {})
    fee_rows = [dict(item=k, value=str(v), data_kind="sourced", confidence="high") for k, v in fee.items()]
    rc_rows = [dict(robot=r, part_id=p, spec_class=c, role=role, data_kind="sourced", confidence="high")
               for r, p, c, role in required_class]
    return Tables(parts=part_rows, bom=bom_rows, suppliers=sup, lanes=lane_rows, price_breaks=break_rows,
                  volume_curves=curve_rows, part_values=pv_rows, own_plant=own_rows, tariffs=[dict(r) for r in tariffs],
                  import_costs=fee_rows,
                  lead_times=[dict(tier=str(k), lead_time_weeks="4", confidence="high") for k in (1, 2, 3, 5)],
                  make_times=[dict(tier=str(k), make_weeks="2", confidence="high") for k in (1, 2, 3)],
                  required_class=rc_rows, provenance=[])


def two_path(b_weeks=12) -> Tables:
    """R <- 1 A; A <- 2 B. A.X (US): $100 turnkey in 10 weeks, or $30 to make (1 week) from 2 B. B.Y (US): $20."""
    return toy_tables(parts={"A": (2, 1.0), "B": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1), ("A", "B", 2)],
                      sites=[site("A.X", "A", price=100, lead_weeks=10, make_price=30, make_weeks=1),
                             site("B.Y", "B", price=20, lead_weeks=b_weeks)])


def one_part(setup=None) -> Tables:
    """R <- 1 A. A.X (US) at $10 @1 with breaks 10 -> $8 and 100 -> $6."""
    return toy_tables(parts={"A": (3, 1.0)}, bom=[("ROBOT-TOY", "A", 1)],
                      sites=[site("A.X", "A", price=10, setup=setup)],
                      breaks=[("A.X", 1, 10), ("A.X", 10, 8), ("A.X", 100, 6)])
