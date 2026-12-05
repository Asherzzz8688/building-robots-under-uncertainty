"""Reality check on supplier prices (D-023): scale every site's price to common quantities and flag the outliers.

Usage: python3 network/check_prices.py   (after merge_research.py)

Each site price is placed at its quoted quantity (price_qty) and moved along its part's volume curve
(inputs/volume_curves.csv): ratio at the target quantity / ratio at the quoted quantity, interpolated in log-log
between curve points and held flat past the first and last points. A site with its own breaks
(inputs/price_breaks.csv, matched by node_id) uses them instead (design 5.6, price rule 1): of the tables attached to
the site, one per product, the one whose price at the site's quoted quantity is closest to the site's price, within
1/2 to 2 times; the site's quoted price joins it as a break at its quantity. The price at a target is that of the highest
break at or below it; below the first break, the curve scales the first break. A part with no curve has a flat price.

Writes data/network/price_check.csv: part, site, quoted price and quantity, price at each target quantity, the ratio
to the median of its part and product class there (a site is left out below its minimum order), the robots whose
required grade it meets (open_to, inputs/required_class.csv, D-035), and a flag when a site is below 1/3 or above 3 times
its class median, or its quoted quantity lies outside the curve.
"""
import collections
import csv
import math
import os
import statistics

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "network")
TARGETS = [10, 100, 1000]
LOW, HIGH = 1 / 3, 3


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ratio_at(points, q):
    if not points:
        return 1.0
    if q <= points[0][0]:
        return points[0][1]
    if q >= points[-1][0]:
        return points[-1][1]
    for (q1, r1), (q2, r2) in zip(points, points[1:]):
        if q1 <= q <= q2:
            return r1 * math.exp(math.log(r2 / r1) * math.log(q / q1) / math.log(q2 / q1))


def main():
    curves = collections.defaultdict(list)
    for r in read(os.path.join(ROOT, "inputs", "volume_curves.csv")):
        curves[r["part_id"]].append((float(r["qty"]), float(r["ratio"])))
    for p in curves:
        curves[p].sort()
    tables = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in read(os.path.join(ROOT, "inputs", "price_breaks.csv")):
        if r["node_id"]:
            tables[r["node_id"]][(r["product"], r["company"])].append((float(r["qty"]), float(r["unit_price_usd"])))
    rows = []
    for s in read(os.path.join(ROOT, "suppliers.csv")):
        if ".OWN." in s["node_id"] or not s["unit_price_usd"]:
            continue
        price, qty = float(s["unit_price_usd"]), float(s["price_qty"] or 1)
        pts = curves.get(s["part_id"], [])
        row = {"part_id": s["part_id"], "node_id": s["node_id"], "price": price, "price_qty": qty,
               "basis": s["price_basis"], "terms": s["price_terms"], "spec_class": s["spec_class"],
               "outside_curve": bool(pts) and not (pts[0][0] <= qty <= pts[-1][0])}
        own, best = None, None
        for key, tab in tables.get(s["node_id"], {}).items():
            tab = sorted(tab)
            at = [p for q, p in tab if q <= qty] or [tab[0][1]]
            gap = abs(math.log(at[-1] / price))
            if gap <= math.log(2) and (best is None or gap < best):
                own, best = tab, gap
        if own:
            own = sorted([(q, p) for q, p in own if q != qty] + [(qty, price)])
        row["own_breaks"] = bool(own)
        moq = float(s["moq"] or 0)
        for t in TARGETS:
            if t < moq:
                row[f"at_{t}"] = None  # not offered below the minimum order
            elif own and own[0][0] <= t:
                row[f"at_{t}"] = [p for q, p in own if q <= t][-1]
            elif own:
                row[f"at_{t}"] = own[0][1] * ratio_at(pts, t) / ratio_at(pts, own[0][0])
            else:
                row[f"at_{t}"] = price * ratio_at(pts, t) / ratio_at(pts, qty)
        rows.append(row)
    # medians within a product class (D-035): a robot only compares sites of the classes it accepts
    by_part = collections.defaultdict(list)
    for r in rows:
        by_part[(r["part_id"], r["spec_class"])].append(r)
    accepts = collections.defaultdict(set)
    for g in read(os.path.join(ROOT, "inputs", "required_class.csv")):
        accepts[(g["part_id"], g["spec_class"])].add(g["robot"])
    graded = {p for p, _ in accepts}
    for r in rows:
        r["open_to"] = (";".join(sorted(accepts[(r["part_id"], r["spec_class"])])) or "none"
                        if r["part_id"] in graded else "all")
    for part, rs in by_part.items():
        for t in TARGETS:
            vals = [r[f"at_{t}"] for r in rs if r[f"at_{t}"] is not None]
            med = statistics.median(vals) if vals else None
            for r in rs:
                r[f"vs_median_{t}"] = r[f"at_{t}"] / med if med and r[f"at_{t}"] is not None else ""
    for r in rows:
        flags = []
        v = r["vs_median_100"]
        if v != "" and v < LOW:
            flags.append("below 1/3 of its class median at 100")
        if v != "" and v > HIGH:
            flags.append("above 3x its class median at 100")
        if r["outside_curve"]:
            flags.append("quoted quantity outside the curve; ratio held flat past the end")
        r["flag"] = "; ".join(flags)
    cols = ["part_id", "node_id", "price", "price_qty", "basis", "terms", "spec_class", "open_to"] + \
           [f"at_{t}" for t in TARGETS] + [f"vs_median_{t}" for t in TARGETS] + ["own_breaks", "outside_curve", "flag"]
    with open(os.path.join(ROOT, "price_check.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in sorted(rows, key=lambda r: (r["part_id"], r["at_100"] or 0)):
            w.writerow({k: (f"{v:.4g}" if isinstance(v, float) else "" if v is None else v) for k, v in r.items()})
    flagged = [r for r in rows if r["flag"] and "median" in r["flag"]]
    print(f"sites priced {len(rows)}, flagged against the median {len(flagged)}, "
          f"quoted outside the curve {sum(r['outside_curve'] for r in rows)}")
    for r in sorted(flagged, key=lambda r: (r["part_id"], r["vs_median_100"])):
        print(f"  {r['part_id']:<11} {r['node_id']:<42} ${r['price']:>10.4g} @{r['price_qty']:<8g} "
              f"-> @100 ${r['at_100']:>10.4g}  x{r['vs_median_100']:.2f} median  [{r['basis']}, {r['spec_class']}, "
              f"open to {r['open_to']}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
