"""Check the required product grades (D-035) against the network.

inputs/required_class.csv lists, for each robot and graded part, the product classes (spec_class) the robot
accepts. A site of a graded part is open to a robot only if its spec_class is on that list. Own-plant sites
carry the class their recipe builds (D-036) and follow the same rule; they are priced in inputs/own_plant.csv.

Checks:
  - every graded part in a robot's recipe has at least one row, and every row's part is in that recipe;
  - every listed class exists in the part's vocabulary (some site carries it); a class no site carries is
    reported;
  - every robot keeps at least one open site for each graded part (else the model has no plan);
  - every site of a graded part carries a class, own-plant sites included;
  - every open outside site has its own price (D-035: no graded site takes its price from a market value of
    another class);
  - every row carries a valid label (D-031);
  - the smallest order size N at which some open site's minimum order fits the need without spares (C3).
Writes data/network/grade_check.csv: robot, part, allowed classes, open sites, units per robot, smallest minimum
order, that N, regions, price range.
Run after merge_research.py.
"""
import csv
import math
import os
import sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "network")
KINDS = {"sourced": {"high", "medium", "low"}, "derived": {"estimate"}, "simulated": {"synthetic"}}
ROLES = {"reference", "alternative"}


def read(name):
    with open(os.path.join(ROOT, name), newline="") as f:
        return list(csv.DictReader(f))


def main():
    errors, warnings = [], []
    sites = read("suppliers.csv")
    bom = read("bom.csv")
    refs = {r["source_ref"] for r in read("sources.csv")}
    rows = read(os.path.join("inputs", "required_class.csv"))

    graded = {s["part_id"] for s in sites if s["spec_class"]}
    vocab = defaultdict(set)
    for s in sites:
        if s["spec_class"]:
            vocab[s["part_id"]].add(s["spec_class"])
    in_recipe = defaultdict(set)
    for b in bom:
        if b["child"] in graded:
            in_recipe[b["robot"]].add(b["child"])

    for s in sites:
        if s["part_id"] in graded and not s["spec_class"]:
            errors.append(f"{s['node_id']}: site of a graded part with no spec_class")

    allowed = defaultdict(set)
    for i, r in enumerate(rows, 2):
        where = f"required_class.csv line {i} ({r['robot']} {r['part_id']} {r['spec_class']})"
        if r["role"] not in ROLES:
            errors.append(f"{where}: role must be reference or alternative")
        if r["data_kind"] not in KINDS or r["confidence"] not in KINDS[r["data_kind"]]:
            errors.append(f"{where}: bad label {r['data_kind']}/{r['confidence']}")
        if r["data_kind"] != "simulated" and not r["source_ref"].strip():
            errors.append(f"{where}: {r['data_kind']} needs a source_ref")
        for ref in filter(None, r["source_ref"].split(";")):
            if ref not in refs:
                errors.append(f"{where}: unknown source_ref {ref}")
        if r["part_id"] not in in_recipe[r["robot"]]:
            errors.append(f"{where}: part is not a graded part in this robot's recipe")
        if r["spec_class"] not in vocab[r["part_id"]]:
            warnings.append(f"{where}: no site carries this class")
        key = (r["robot"], r["part_id"])
        if r["spec_class"] in allowed[key]:
            errors.append(f"{where}: repeated")
        allowed[key].add(r["spec_class"])
    for robot, parts in sorted(in_recipe.items()):
        for part in sorted(parts):
            refs_row = [r for r in rows if r["robot"] == robot and r["part_id"] == part and r["role"] == "reference"]
            if not allowed[(robot, part)]:
                errors.append(f"{robot} {part}: graded part with no required_class row")
            elif len(refs_row) != 1:
                errors.append(f"{robot} {part}: needs exactly one reference class, has {len(refs_row)}")

    # units of each part per robot, through the whole recipe
    children = defaultdict(list)
    for b in bom:
        children[(b["robot"], b["parent"])].append((b["child"], float(b["qty"] or 0)))
    per_robot = defaultdict(float)

    def explode(robot, part, mult):
        for child, q in children[(robot, part)]:
            per_robot[(robot, child)] += mult * q
            explode(robot, child, mult * q)
    for robot in in_recipe:
        explode(robot, f"ROBOT-{robot}", 1.0)

    out = []
    for (robot, part), classes in sorted(allowed.items()):
        open_sites = [s for s in sites if s["part_id"] == part and s["spec_class"] in classes]
        for s in open_sites:
            if not s["unit_price_usd"] and ".OWN." not in s["node_id"]:
                errors.append(f"{robot} {part}: open site {s['node_id']} has no price of its own")
        if not open_sites:
            errors.append(f"{robot} {part}: no site of class {sorted(classes)}; the model would have no plan")
        prices = [float(s["unit_price_usd"]) for s in open_sites if s["unit_price_usd"]]
        own = [s["node_id"] for s in open_sites if ".OWN." in s["node_id"]]
        regions = sorted({s["region"] for s in open_sites})
        closed = sum(1 for s in sites if s["part_id"] == part) - len(open_sites)
        # smallest order size N at which some open site's minimum order fits the need without spares
        need = per_robot[(robot, part)]
        moqs = [float(s["moq"]) if s["moq"] else 0.0 for s in open_sites]
        n_min = max(1, math.ceil(min(moqs) / need)) if moqs and need else ""
        out.append({"robot": robot, "part_id": part, "classes": ";".join(sorted(classes)),
                    "open_sites": len(open_sites), "closed_sites": closed, "regions": ";".join(regions),
                    "per_robot": f"{need:g}", "min_moq": f"{min(moqs):g}" if moqs else "", "n_min": n_min,
                    "price_min": f"{min(prices):g}" if prices else "", "price_max": f"{max(prices):g}" if prices else "",
                    "own_plant": "yes" if own else "no",
                    "sites": ";".join(s["node_id"] for s in open_sites)})
        if len(open_sites) == 1:
            warnings.append(f"{robot} {part}: one open site only ({open_sites[0]['node_id']})")

    with open(os.path.join(ROOT, "grade_check.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(f"{r['robot']} {r['part_id']:<11} {r['classes']:<45} open {r['open_sites']:>2} "
              f"(closed {r['closed_sites']:>2})  N>={r['n_min']!s:<4} {r['regions']}")
        if r["n_min"] != "" and r["n_min"] > 1:
            warnings.append(f"{r['robot']} {r['part_id']}: below N = {r['n_min']} every open site's minimum order "
                            f"({r['min_moq']}) exceeds the need ({r['per_robot']} per robot); the plan must buy spares")
    for m in warnings:
        print("WARN:", m)
    for m in errors:
        print("ERROR:", m)
    print(f"{len(rows)} rows, {len(out)} robot-part pairs, {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
