"""Check the network data files against each other and write network.json.

Usage: python3 network/check_network.py   (run from the project folder)

Checks:
  - every BOM parent and child is a known part, and a child sits one or more tiers below its parent
  - every part a robot needs (tier 1-5) has at least one supplier, or is made in-house by recipe
  - every supplier's part and region exist
  - every supplier region can reach the Bay Area (US) by some chain of lanes
  - every source_ref used is listed in sources.csv
Writes data/network/network.json (all tables, plus per-robot part lists) and prints a summary.
"""
import csv
import json
import os
import sys
from collections import defaultdict, deque

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "network")
ROBOTS = {"HUM": "Humanoid", "COB": "Collaborative arm", "AMR": "Mobile robot"}


def load(name):
    path = os.path.join(ROOT, name)
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def main():
    regions = load("regions.csv")
    parts = load("parts.csv")
    bom = load("bom.csv")
    suppliers = load("suppliers.csv")
    lanes = load("lanes.csv")
    sources = load("sources.csv")

    errors, warnings = [], []
    region_ids = {r["region"] for r in regions}
    part = {p["part_id"]: p for p in parts}
    source_ids = {s["source_ref"] for s in sources}

    # BOM
    children = defaultdict(list)
    for b in bom:
        for key in ("parent", "child"):
            if b[key] not in part:
                errors.append(f"bom: unknown {key} {b[key]!r} ({b['robot']})")
        if b["parent"] in part and b["child"] in part:
            if int(part[b["child"]]["tier"]) <= int(part[b["parent"]]["tier"]):
                errors.append(f"bom: {b['child']} (tier {part[b['child']]['tier']}) is not below {b['parent']} (tier {part[b['parent']]['tier']})")
        if b["robot"] not in ROBOTS:
            errors.append(f"bom: unknown robot {b['robot']!r}")
        children[(b["robot"], b["parent"])].append(b["child"])

    # Parts each robot needs (walk the BOM from the robot)
    needs = {}
    for r in ROBOTS:
        seen, queue = set(), deque([f"ROBOT-{r}"])
        while queue:
            p = queue.popleft()
            for c in children.get((r, p), []):
                if c not in seen:
                    seen.add(c)
                    queue.append(c)
        needs[r] = sorted(seen, key=lambda p: (int(part[p]["tier"]) if p in part else 9, p))
        if not seen:
            warnings.append(f"bom: robot {r} has no recipe yet")

    # Suppliers
    made_by = defaultdict(list)
    for s in suppliers:
        if s["part_id"] not in part:
            errors.append(f"suppliers: {s['node_id']} makes unknown part {s['part_id']!r}")
        if s["region"] not in region_ids:
            errors.append(f"suppliers: {s['node_id']} has unknown region {s['region']!r}")
        made_by[s["part_id"]].append(s)
    for r, plist in needs.items():
        for p in plist:
            in_house = bool(children.get((r, p)))
            if not made_by.get(p) and not in_house:
                errors.append(f"{ROBOTS[r]} needs {p} but no supplier makes it")
            elif not made_by.get(p) and in_house:
                warnings.append(f"{ROBOTS[r]}: {p} has a recipe but no assembler site yet")

    # Lanes: can every supplier region reach the US?
    adj = defaultdict(set)
    for l in lanes:
        for key in ("origin", "dest"):
            if l[key] not in region_ids:
                errors.append(f"lanes: unknown {key} {l[key]!r}")
        adj[l["origin"]].add(l["dest"])
    for reg in sorted({s["region"] for s in suppliers}):
        seen, queue = {reg}, deque([reg])
        while queue:
            x = queue.popleft()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
        if "US" not in seen:
            errors.append(f"lanes: suppliers in {reg} have no route to the US")

    # Sources
    for table, rows in (("bom", bom), ("suppliers", suppliers), ("lanes", lanes), ("parts", parts)):
        for row in rows:
            for ref in filter(None, (x.strip() for x in row.get("source_ref", "").split(";"))):
                if ref not in source_ids:
                    errors.append(f"{table}: source_ref {ref!r} not in sources.csv")

    out = {
        "regions": regions, "parts": parts, "bom": bom, "suppliers": suppliers,
        "lanes": lanes, "sources": sources, "needs": needs,
    }
    with open(os.path.join(ROOT, "network.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)

    print(f"regions {len(regions)}, parts {len(parts)}, bom lines {len(bom)}, "
          f"supplier sites {len(suppliers)}, lanes {len(lanes)}, sources {len(sources)}")
    for r, plist in needs.items():
        by_tier = defaultdict(int)
        for p in plist:
            by_tier[part[p]["tier"] if p in part else "?"] += 1
        sites = sum(len(made_by.get(p, [])) for p in plist)
        print(f"  {ROBOTS[r]}: {len(plist)} parts needed "
              f"(by tier {dict(sorted(by_tier.items()))}), {sites} candidate supplier sites")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
