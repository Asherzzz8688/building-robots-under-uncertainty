"""Apply the pass-1 data research on top of the network tables.

Usage: python3 network/merge_research.py [--tracks mt,op,...]
       (then network/label_data.py and network/check_network.py)
       --tracks limits round 2 to the named tracks (default: all). If the merge fails, the tables are
       put back as they were before the run.

Runs merge_staging.py first, and rebuilds parts.csv and bom.csv from their snapshots in staging/base/,
so the result is the same however often it is run.

Round 1 (data/network/staging/research2/):
- sources_*.csv      -> appended to sources.csv
- suppliers_*.csv    -> new supplier sites appended to suppliers.csv
- updates_*.csv      -> field values set on sites (an empty new_value clears the field)
- part_values_*.csv  -> inputs/part_values.csv (market-level values per part and region)
- tariffs.csv        -> inputs/tariffs.csv
- own_plant.csv      -> inputs/own_plant.csv

Round 2 (data/network/staging/research3/, format in its BRIEF.md). Every value carries
data_kind = sourced | derived | simulated (D-031):
- sources_, suppliers_, updates_, part_values_   as in round 1, with more fields
- price_breaks_      -> inputs/price_breaks.csv
- volume_curves_     -> inputs/volume_curves.csv
- parts_             -> kg_per_unit in parts.csv
- bom_               -> qty in bom.csv
- own_plant_         -> fields of inputs/own_plant.csv
- lanes_             -> fields of lanes.csv
- import_costs_      -> inputs/import_costs.csv
- tariff_changes_    -> fields of inputs/tariffs.csv; tariffs_added.csv -> rows added to it

Every value the research sets is recorded in field_sources.csv (table, key, field, value, old value,
data_kind, confidence, source, track).

When two values compete for the same field, the higher confidence wins; on a tie the later round wins
within round 2 order, and the tie is reported. A value never replaces a better-ranked one.
Stops with errors (and writes nothing beyond merge_staging's output) if a file's columns, a key, a
part_id, a region, a field name, a label or a source_ref is wrong.
"""
import csv
import glob
import os
import shutil
import sys

import merge_staging

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "network")
R2 = os.path.join(ROOT, "staging", "research2")
R3 = os.path.join(ROOT, "staging", "research3")
BASE = os.path.join(ROOT, "staging", "base")
INPUTS = os.path.join(ROOT, "inputs")

NEW_SUPPLIER_COLS = ["offers", "make_weeks", "make_price_usd", "price_qty", "price_basis", "price_terms",
                     "moq", "setup_usd", "spec_class"]
FIELDS = {"unit_price_usd", "price_low_usd", "price_high_usd", "price_year", "lead_time_weeks",
          "capacity", "us_made", "offers", "make_weeks", "make_price_usd",
          "price_qty", "price_basis", "price_terms", "moq", "setup_usd", "spec_class"}
TEXT = {"us_made", "offers", "price_basis", "price_terms", "spec_class"}
NUMERIC = FIELDS - TEXT
ENUMS = {"offers": {"turnkey", "consigned", "both"},
         "price_basis": {"list", "distributor", "marketplace", "quote", "market", "estimate"},
         "price_terms": {"exw", "fob", "delivered", "duty-paid", "unknown"},
         "us_made": {"yes", "no"}}
RANK = {"high": 4, "medium": 3, "low": 2, "estimate": 1, "synthetic": 0}
KINDS = {"sourced": {"high", "medium", "low"}, "derived": {"estimate"}, "simulated": {"synthetic"}}
LABEL = ["data_kind", "confidence", "source_ref", "note"]
COLS = {
    "updates": ["node_id", "field", "old_value", "new_value", "confidence", "source_ref", "note"],
    "part_values": ["part_id", "region", "field", "value", "low", "high", "unit", "year", "volume",
                    "confidence", "source_ref", "note"],
    "tariffs": ["program", "origin", "part_ids", "hts", "rate", "base", "effective_from", "effective_to",
                "excludes", "confidence", "source_ref", "notes", "use"],
    "own_plant": ["part_id", "labor_hours_per_unit", "labor_rate_usd_per_hour", "overhead_share",
                  "cost_per_unit_usd", "batch_days", "confidence", "source_ref", "notes"],
}
COLS2 = {
    "updates": ["node_id", "field", "old_value", "new_value"] + LABEL,
    "part_values": ["part_id", "region", "field", "value", "low", "high", "unit", "year", "qty", "volume"] + LABEL,
    "price_breaks": ["part_id", "node_id", "company", "region", "product", "qty", "unit_price_usd",
                     "price_basis", "price_terms", "year"] + LABEL,
    "volume_curves": ["part_id", "qty", "ratio", "ref_qty"] + LABEL,
    "parts": ["part_id", "field", "old_value", "new_value"] + LABEL,
    "bom": ["robot", "parent", "child", "old_qty", "new_qty"] + LABEL,
    "own_plant": ["part_id", "field", "new_value"] + LABEL,
    "lanes": ["origin", "dest", "mode", "field", "old_value", "new_value"] + LABEL,
    "import_costs": ["item", "value", "unit", "applies_to"] + LABEL,
    "tariff_changes": ["program", "origin", "part_ids", "field", "old_value", "new_value"] + LABEL,
    "tariffs_added": COLS["tariffs"] + ["data_kind"],
}
OWN_PLANT_FIELDS = ["labor_hours_per_unit", "labor_rate_usd_per_hour", "overhead_share", "cost_per_unit_usd",
                    "batch_days", "batch_units", "setup_usd"]
LANE_FIELDS = {"days_port", "days_typ", "days_bad", "cost", "cost_low", "cost_high", "cost_unit", "usd_per_kg",
               "rate_date", "lcl_usd_per_cbm"}
# a lane carries one label for its times and one for its costs (D-031); notes_append adds text to the notes
LANE_LABEL_FIELDS = {"data_kind_time": "time", "data_kind_cost": "cost"}
NEW_LANE_COLS = ["lcl_usd_per_cbm", "data_kind_time", "confidence_time", "source_ref_time",
                 "data_kind_cost", "confidence_cost", "source_ref_cost"]
PROVENANCE_COLS = ["table", "node_id", "field", "value", "old_value", "data_kind", "confidence", "source_ref",
                   "track", "note"]


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(path, cols, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def track(path):
    name = os.path.splitext(os.path.basename(path))[0]
    for prefix in ("part_values_", "suppliers_", "sources_", "updates_", "price_breaks_", "volume_curves_",
                   "parts_", "bom_", "own_plant_", "lanes_", "import_costs_", "tariff_changes_"):
        if name.startswith(prefix):
            return name[len(prefix):]
    return name


def is_num(v):
    try:
        float(v)
        return True
    except ValueError:
        return False


def snapshot(name):
    """parts.csv and bom.csv are not rebuilt by merge_staging, so keep their originals in staging/base/."""
    base = os.path.join(BASE, name)
    if not os.path.exists(base):
        os.makedirs(BASE, exist_ok=True)
        shutil.copyfile(os.path.join(ROOT, name), base)
    return read(base)


TRACKS = None  # round-2 tracks to merge; None means all
GUARDED = ["suppliers.csv", "sources.csv", "lanes.csv"]


def main():
    global TRACKS
    if "--tracks" in sys.argv:
        TRACKS = set(sys.argv[sys.argv.index("--tracks") + 1].split(","))
    saved = {}
    for name in GUARDED:
        with open(os.path.join(ROOT, name), encoding="utf-8") as f:
            saved[name] = f.read()
    result = merge()
    if result:
        for name, text in saved.items():
            with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
                f.write(text)
        print("Tables put back as they were before this run.")
    return result


def merge():
    if merge_staging.main():
        return 1
    errors, notes = [], []
    part_cols, parts_rows = snapshot("parts.csv")
    bom_cols, bom_rows = snapshot("bom.csv")
    parts = {r["part_id"] for r in parts_rows}
    regions = {r["region"] for r in read(os.path.join(ROOT, "regions.csv"))[1]}
    sup_cols, suppliers = read(os.path.join(ROOT, "suppliers.csv"))
    src_cols, sources = read(os.path.join(ROOT, "sources.csv"))
    lane_cols, lanes = read(os.path.join(ROOT, "lanes.csv"))

    def files(folder, pattern, cols):
        for path in sorted(glob.glob(os.path.join(folder, pattern))):
            if folder == R3 and TRACKS is not None and track(path) not in TRACKS:
                continue
            c, rows = read(path)
            # round-1 part values may carry the quantity basis that round 2 added (qty, after year)
            if folder == R2 and cols == COLS["part_values"] and c == cols[:8] + ["qty"] + cols[8:]:
                c = cols
            if c != cols:
                errors.append(f"{os.path.relpath(path, ROOT)}: columns {c}, expected {cols}")
                continue
            yield path, rows

    # sources, both rounds
    refs = {r["source_ref"] for r in sources}
    for folder in (R2, R3):
        for path, rows in files(folder, "sources_*.csv", src_cols):
            for r in rows:
                if r["source_ref"] in refs:
                    errors.append(f"{os.path.basename(path)}: repeated source_ref {r['source_ref']}")
                refs.add(r["source_ref"])
                sources.append(r)

    def check_refs(value, where):
        for ref in filter(None, (x.strip() for x in (value or "").split(";"))):
            if ref not in refs:
                errors.append(f"{where}: unknown source_ref {ref}")

    def check_label(r, where, round2=True):
        conf = r.get("confidence", "")
        if conf not in RANK:
            errors.append(f"{where}: unknown confidence {conf!r}")
            return False
        if round2:
            kind = r.get("data_kind", "")
            if kind not in KINDS:
                errors.append(f"{where}: data_kind {kind!r} must be sourced, derived or simulated")
                return False
            if conf not in KINDS[kind]:
                errors.append(f"{where}: data_kind {kind} does not match confidence {conf}")
                return False
            if kind != "simulated" and not (r.get("source_ref") or "").strip():
                errors.append(f"{where}: {kind} value needs a source_ref")
                return False
        check_refs(r.get("source_ref"), where)
        return True

    # new supplier sites, both rounds
    ids = {r["node_id"] for r in suppliers}
    for folder in (R2, R3):
        for path in sorted(glob.glob(os.path.join(folder, "suppliers_*.csv"))):
            if folder == R3 and TRACKS is not None and track(path) not in TRACKS:
                continue
            cols, rows = read(path)
            if cols[:len(merge_staging.COLS["suppliers"])] != merge_staging.COLS["suppliers"]:
                errors.append(f"{os.path.basename(path)}: columns {cols}")
                continue
            for r in rows:
                where = f"{os.path.basename(path)} {r['node_id']}"
                if r["node_id"] in ids:
                    errors.append(f"{where}: node_id already exists")
                if r["part_id"] not in parts:
                    errors.append(f"{where}: unknown part {r['part_id']}")
                if r["region"] not in regions:
                    errors.append(f"{where}: unknown region {r['region']}")
                check_refs(r["source_ref"], where)
                ids.add(r["node_id"])
                suppliers.append(r)
    by_id = {r["node_id"]: r for r in suppliers}

    # supplier field updates: round 1, then round 2; the better-ranked value wins
    chosen = {}
    for folder, cols, round2 in ((R2, COLS["updates"], False), (R3, COLS2["updates"], True)):
        for path, rows in files(folder, "updates_*.csv", cols):
            for r in rows:
                where = f"{os.path.basename(path)} {r['node_id']}.{r['field']}"
                if r["node_id"] not in ids:
                    errors.append(f"{where}: unknown node_id")
                    continue
                if r["field"] not in FIELDS:
                    errors.append(f"{where}: unknown field")
                    continue
                v = r["new_value"]
                if r["field"] in NUMERIC and v != "" and not is_num(v):
                    errors.append(f"{where}: not a number: {v!r}")
                    continue
                if r["field"] in ENUMS and v not in ENUMS[r["field"]] | {""}:
                    errors.append(f"{where}: {r['field']} must be one of {sorted(ENUMS[r['field']])}")
                    continue
                if not check_label(r, where, round2):
                    continue
                r = dict(r, track=track(path))
                key = (r["node_id"], r["field"])
                old = chosen.get(key)
                if old is None:
                    base = by_id[r["node_id"]]
                    if round2 and base.get(r["field"]) and RANK.get(base["confidence"], 0) > RANK[r["confidence"]]:
                        notes.append(f"{where}: kept the existing {base['confidence']} value "
                                     f"{base[r['field']]} over {r['confidence']} {v}")
                        continue
                    chosen[key] = r
                elif RANK[r["confidence"]] > RANK[old["confidence"]] or \
                        (round2 and RANK[r["confidence"]] == RANK[old["confidence"]] and not old.get("data_kind")):
                    chosen[key] = r
                elif RANK[r["confidence"]] == RANK[old["confidence"]] and v != old["new_value"]:
                    notes.append(f"tie on {key}: {old['track']} {old['new_value']} kept over {r['track']} {v}")
                elif v != old["new_value"]:
                    notes.append(f"{where}: kept {old['track']} {old['confidence']} {old['new_value']} "
                                 f"over {r['confidence']} {v}")
    provenance = []

    def record(table, key, field, value, old_value, r):
        provenance.append({"table": table, "node_id": key, "field": field, "value": value, "old_value": old_value,
                           "data_kind": r.get("data_kind", ""), "confidence": r["confidence"],
                           "source_ref": r["source_ref"], "track": r["track"], "note": r["note"]})

    for (node, field), r in sorted(chosen.items()):
        row = by_id[node]
        old_value = row.get(field, "")
        row[field] = r["new_value"]
        refs_now = [x for x in row["source_ref"].split(";") if x]
        for ref in r["source_ref"].split(";"):
            if ref and ref not in refs_now:
                refs_now.append(ref)
        row["source_ref"] = ";".join(refs_now)
        record("suppliers", node, field, r["new_value"], old_value, r)

    # market-level values, tariffs, own plant: round 1
    tables = {}
    for name, pattern, key_check in [("part_values", "part_values_*.csv", "part"),
                                     ("tariffs", "tariffs.csv", "parts"),
                                     ("own_plant", "own_plant.csv", "part")]:
        out = []
        for path, rows in files(R2, pattern, COLS[name]):
            for i, r in enumerate(rows, 2):
                where = f"{os.path.basename(path)} line {i}"
                if key_check == "part" and r["part_id"] not in parts:
                    errors.append(f"{where}: unknown part {r['part_id']}")
                if key_check == "parts":
                    for p in filter(None, (x.strip() for x in r["part_ids"].split(";"))):
                        if p not in parts and p != "*":
                            errors.append(f"{where}: unknown part {p}")
                region = r.get("region") or r.get("origin")
                if region and region not in regions | {"*"}:
                    errors.append(f"{where}: unknown region {region}")
                if r.get("confidence") and r["confidence"] not in RANK:
                    errors.append(f"{where}: unknown confidence {r['confidence']!r}")
                check_refs(r["source_ref"], where)
                out.append(dict(r, track=track(path)) if name == "part_values" else r)
        tables[name] = out

    # round 2: market-level values, price breaks, volume curves, import costs (new rows)
    for name, key_check in [("part_values", "part"), ("price_breaks", "part"), ("volume_curves", "part"),
                            ("import_costs", None)]:
        new = []
        for path, rows in files(R3, f"{name}_*.csv", COLS2[name]):
            for i, r in enumerate(rows, 2):
                where = f"{os.path.basename(path)} line {i}"
                if key_check and r["part_id"] not in parts:
                    errors.append(f"{where}: unknown part {r['part_id']}")
                if r.get("region") and r["region"] not in regions | {"*"}:
                    errors.append(f"{where}: unknown region {r['region']}")
                if r.get("node_id") and r["node_id"] not in ids:
                    errors.append(f"{where}: unknown node_id {r['node_id']}")
                for num in ("value", "qty", "unit_price_usd", "ratio", "ref_qty"):
                    if r.get(num) and not is_num(r[num]) and not (name == "import_costs" and num == "value"):
                        errors.append(f"{where}: {num} is not a number: {r[num]!r}")
                check_label(r, where)
                new.append(dict(r, track=track(path)))
        tables[name] = tables.get(name, []) + new

    # round 2: field changes to parts, bom, own plant, lanes, tariffs
    part_by = {r["part_id"]: r for r in parts_rows}
    bom_by = {(r["robot"], r["parent"], r["child"]): r for r in bom_rows}
    lane_by = {(r["origin"], r["dest"], r["mode"]): r for r in lanes}
    own_by = {r["part_id"]: r for r in tables["own_plant"]}
    tariff_by = {(r["program"], r["origin"], r["part_ids"]): r for r in tables["tariffs"]}

    def apply(table, key, row, field, new_value, r, where, old_value=None):
        if old_value not in (None, "") and row.get(field, "") not in (old_value, new_value):
            errors.append(f"{where}: old_value {old_value!r} does not match {row.get(field, '')!r}")
            return
        record(table, key, field, new_value, row.get(field, ""), r)
        row[field] = new_value

    for path, rows in files(R3, "parts_*.csv", COLS2["parts"]):
        for r in rows:
            where = f"{os.path.basename(path)} {r['part_id']}"
            if r["part_id"] not in part_by or r["field"] != "kg_per_unit" or not is_num(r["new_value"]):
                errors.append(f"{where}: unknown part, field other than kg_per_unit, or not a number")
                continue
            if check_label(r, where):
                apply("parts", r["part_id"], part_by[r["part_id"]], "kg_per_unit", r["new_value"],
                      dict(r, track=track(path)), where, r["old_value"])
    for path, rows in files(R3, "bom_*.csv", COLS2["bom"]):
        for r in rows:
            key = (r["robot"], r["parent"], r["child"])
            where = f"{os.path.basename(path)} {':'.join(key)}"
            if key not in bom_by and r["old_qty"] == "" and r["parent"] in part_by and r["child"] in part_by \
                    and int(part_by[r["child"]]["tier"]) > int(part_by[r["parent"]]["tier"]):
                new_line = {"robot": r["robot"], "parent": r["parent"], "child": r["child"], "qty": "",
                            "notes": "Added by research round 2. " + r["note"], "confidence": r["confidence"],
                            "source_ref": r["source_ref"]}
                bom_rows.append(new_line)
                bom_by[key] = new_line
                notes.append(f"{where}: new recipe line, qty {r['new_qty']}")
            if key not in bom_by or not is_num(r["new_qty"]):
                errors.append(f"{where}: unknown recipe line, or qty not a number")
                continue
            if check_label(r, where):
                apply("bom", f"{r['robot']}:{r['parent']}>{r['child']}", bom_by[key], "qty", r["new_qty"],
                      dict(r, track=track(path)), where, r["old_qty"])
    for path, rows in files(R3, "own_plant_*.csv", COLS2["own_plant"]):
        for r in rows:
            where = f"{os.path.basename(path)} {r['part_id']}.{r['field']}"
            if r["part_id"] not in own_by or r["field"] not in OWN_PLANT_FIELDS or \
                    (r["new_value"] and not is_num(r["new_value"])):
                errors.append(f"{where}: unknown part or field, or not a number")
                continue
            if check_label(r, where):
                apply("own_plant", r["part_id"], own_by[r["part_id"]], r["field"], r["new_value"],
                      dict(r, track=track(path)), where)
    # own-plant cost per unit follows from hours x wage x (1 + benefits share)
    for row in tables["own_plant"]:
        try:
            h, w, o = (float(row[f]) for f in ("labor_hours_per_unit", "labor_rate_usd_per_hour", "overhead_share"))
        except (ValueError, KeyError, TypeError):
            continue
        cost = f"{h * w * (1 + o):.2f}"
        if row.get("cost_per_unit_usd") != cost:
            record("own_plant", row["part_id"], "cost_per_unit_usd", cost, row.get("cost_per_unit_usd", ""),
                   {"data_kind": "derived", "confidence": "estimate", "source_ref": row["source_ref"],
                    "track": "merge", "note": "labor_hours_per_unit x labor_rate_usd_per_hour x (1 + overhead_share)"})
            row["cost_per_unit_usd"] = cost

    for path, rows in files(R3, "lanes_*.csv", COLS2["lanes"]):
        for r in rows:
            key = (r["origin"], r["dest"], r["mode"])
            where = f"{os.path.basename(path)} {':'.join(key)}.{r['field']}"
            if key in lane_by and r["field"] == "notes_append":
                if check_label(r, where):
                    lane_by[key]["notes"] = (lane_by[key]["notes"] + " " + r["new_value"]).strip()
                continue
            if key in lane_by and r["field"] in LANE_LABEL_FIELDS:
                group = LANE_LABEL_FIELDS[r["field"]]
                if r["new_value"] != r["data_kind"]:
                    errors.append(f"{where}: label {r['new_value']!r} differs from the row's data_kind")
                elif check_label(r, where):
                    for f in ("data_kind", "confidence", "source_ref"):
                        lane_by[key][f"{f}_{group}"] = r[f]
                continue
            if key not in lane_by or r["field"] not in LANE_FIELDS:
                errors.append(f"{where}: unknown lane or field")
                continue
            if check_label(r, where):
                apply("lanes", f"{r['origin']}>{r['dest']}:{r['mode']}", lane_by[key], r["field"], r["new_value"],
                      dict(r, track=track(path)), where, r["old_value"])
    for path, rows in files(R3, "tariff_changes_*.csv", COLS2["tariff_changes"]):
        for r in rows:
            key = (r["program"], r["origin"], r["part_ids"])
            where = f"{os.path.basename(path)} {':'.join(key)}.{r['field']}"
            if r["field"] == "check":
                if check_label(r, where):
                    notes.append(f"{where}: checked, {r['new_value']} ({r['source_ref']})")
                continue
            if r["field"] == "new_row":
                notes.append(f"{where}: proposed new row, add it to tariffs_added.csv by hand: {r['note'][:200]}")
                continue
            if key not in tariff_by or r["field"] not in COLS["tariffs"]:
                errors.append(f"{where}: unknown tariff row or field")
                continue
            if check_label(r, where):
                apply("tariffs", f"{r['program']}:{r['origin']}:{r['part_ids']}", tariff_by[key], r["field"],
                      r["new_value"], dict(r, track=track(path)), where, r["old_value"])
    for path, rows in files(R3, "tariffs_added.csv", COLS2["tariffs_added"]) if TRACKS is None else []:
        for r in rows:
            if check_label(dict(r, note=""), f"tariffs_added {r['program']}:{r['origin']}"):
                tables["tariffs"].append(r)

    for n in notes:
        print("NOTE:", n)
    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"{len(errors)} errors; nothing written beyond merge_staging's output.")
        return 1

    write(os.path.join(ROOT, "sources.csv"), src_cols, sources)
    write(os.path.join(ROOT, "suppliers.csv"), merge_staging.COLS["suppliers"] + NEW_SUPPLIER_COLS, suppliers)
    write(os.path.join(ROOT, "lanes.csv"), lane_cols + [c for c in NEW_LANE_COLS if c not in lane_cols], lanes)
    write(os.path.join(ROOT, "parts.csv"), part_cols, parts_rows)
    write(os.path.join(ROOT, "bom.csv"), bom_cols, bom_rows)
    write(os.path.join(ROOT, "field_sources.csv"), PROVENANCE_COLS, provenance)
    pv_cols = ["part_id", "region", "field", "value", "low", "high", "unit", "year", "qty", "volume",
               "data_kind", "confidence", "source_ref", "note", "track"]
    write(os.path.join(INPUTS, "part_values.csv"), pv_cols, tables["part_values"])
    write(os.path.join(INPUTS, "tariffs.csv"), COLS["tariffs"] + ["data_kind"], tables["tariffs"])
    own_cols = ["part_id"] + OWN_PLANT_FIELDS + ["confidence", "source_ref", "notes"]
    write(os.path.join(INPUTS, "own_plant.csv"), own_cols, tables["own_plant"])
    for name in ("price_breaks", "volume_curves", "import_costs"):
        if tables[name]:
            write(os.path.join(INPUTS, f"{name}.csv"), COLS2[name] + ["track"], tables[name])
    print(f"sources {len(sources)}, suppliers {len(suppliers)}, values set by research {len(provenance)}, "
          f"part values {len(tables['part_values'])}, price breaks {len(tables['price_breaks'])}, "
          f"volume-curve points {len(tables['volume_curves'])}, import costs {len(tables['import_costs'])}, "
          f"tariff rows {len(tables['tariffs'])}, own-plant rows {len(tables['own_plant'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
