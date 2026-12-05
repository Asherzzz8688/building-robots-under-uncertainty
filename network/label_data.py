"""Label every value in the network data as sourced, derived or simulated (D-031).

Usage: python3 network/label_data.py   (after merge_research.py)

Writes:
- data/network/provenance.csv          one row per value: table, key, field, value, data_kind, confidence,
                                       source_ref, rule (how the label was decided), note and note_scope (the
                                       written reason: "value" when it was written for this value, "row" when it
                                       is the general note of the site, lane or part row, blank when none)
- data/network/provenance_summary.csv  counts per table and field: sourced, derived, simulated, and blanks
                                       by reason: blank_na (does not apply), blank_fill (a design 5.6 rule
                                       supplies it when the model is built), blank_gap (nothing supplies it)

Labels:
- sourced   = read from a cited real-world source (confidence high, medium or low, with a source_ref)
- derived   = calculated from sourced numbers by a stated method (confidence estimate, with a source_ref)
- simulated = Claude's best guess, no source gives the number (confidence synthetic, or no source_ref)

How each label is decided, first match wins:
1. the row's own data_kind column (research round 2 onward);
2. for any value the research set: that value's record in field_sources.csv (its data_kind, or its
   confidence and source);
3. per-field rules: own-plant wage rates and benefit shares are BLS figures (sourced);
   coordinates "placed by Claude" are simulated; a lane's times and costs take the lane's own
   time and cost labels;
4. the row's confidence and source_ref, mapped as above.
"""
import collections
import csv
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "network")
SOURCED = {"high", "medium", "low"}
# words that show a site's general note speaks to this field
SAYS = {"unit_price_usd": ("price",), "price_low_usd": ("price",), "price_high_usd": ("price",),
        "lead_time_weeks": ("lead time", "lead-time"), "moq": ("moq", "minimum"), "setup_usd": ("setup", "nre", "tooling")}


def read(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def by_confidence(confidence, source_ref):
    has_ref = bool((source_ref or "").strip())
    if confidence in SOURCED and has_ref:
        return "sourced", "row confidence with a source"
    if confidence == "estimate" and has_ref:
        return "derived", "row confidence estimate with a source"
    if confidence in SOURCED:
        return "simulated", "row has a confidence level but no source_ref"
    return "simulated", f"row confidence {confidence or 'blank'}" + ("" if has_ref else ", no source")


def label(row, field_override=None):
    if row.get("data_kind"):
        return row["data_kind"], row.get("confidence", ""), row.get("source_ref", ""), "data_kind given"
    if field_override:
        return field_override
    kind, rule = by_confidence(row.get("confidence", ""), row.get("source_ref", ""))
    return kind, row.get("confidence", ""), row.get("source_ref", ""), rule


# parts whose sites carry a product class (round-2 brief, item H; O-012); each robot accepts the classes in
# inputs/required_class.csv (D-035)
SPEC_PARTS = {"IMU", "TACTILE", "SOC", "HAND", "MOTOR-CL", "DRIVER", "SCREW-PR", "LIDAR", "BEARING", "SCREW-BALL",
              "FT-SENS", "POWER-SEMI", "CELL-NMC", "COMPUTE", "FRAME"}


def blank_reason(table, field, row, tier=None, filled=None):
    """Why a value is blank: 'n/a: ...' (does not apply), 'fill: ...' (a rule supplies it when the model
    is built, design 5.6) or 'gap: ...' (nothing supplies it)."""
    if table == "suppliers":
        if ".OWN." in row["node_id"]:
            return "n/a: own plant, values in inputs/own_plant.csv"
        if tier == "5":
            return "n/a: tier 5 (raw materials) is outside the default model; tier 4 is bought turnkey (design 9, call 1)"
        if field in ("price_low_usd", "price_high_usd"):
            return "n/a: optional price range"
        if field in ("price_qty", "price_basis", "price_terms") and not row["unit_price_usd"]:
            return "n/a: the site has no price of its own"
        if field == "unit_price_usd":
            return "fill: part_values market value, then the median of the part's makers (design 5.6, price rule 3)"
        if field == "lead_time_weeks":
            return "fill: part_values, then inputs/lead_times.csv by tier, or stock dispatch at tier 4 (design 5.6)"
        if field == "capacity":
            return "fill: no capacity limit"
        if field in ("make_weeks", "make_price_usd"):
            if row.get("offers") == "turnkey" or tier == "4":
                return "n/a: the site sells turnkey only"
            return "fill: part_values (region, then '*'), then inputs/make_times.csv (design 5.6)"
        if field == "moq":
            return "fill: part_values moq, else no minimum order"
        if field == "setup_usd":
            return "fill: part_values setup_usd, else no setup charge"
        if field == "offers":
            return ("fill: default turnkey at tier 4 (design 9, call 1)" if tier == "4"
                    else "fill: default both paths at tiers 1-3 (design 9, call 2)")
        if field == "spec_class" and row["part_id"] not in SPEC_PARTS:
            return "n/a: one product class for this part"
    if table == "lanes":
        if field == "days_port" and row["mode"] != "ocean":
            return "n/a: port-to-port time applies to ocean lanes"
        if field == "lcl_usd_per_cbm" and not (row["mode"] == "ocean" and row["dest"] == "US"):
            return "n/a: LCL rate applies to ocean lanes into the US"
    if table == "part_values" and filled:
        return "n/a: bounds only; a filled row for the same part, region and field exists"
    if table == "tariffs" and row.get("use") == "pending":
        return "n/a: pending program, no rate announced yet"
    return "gap: no value and no rule supplies one"


def main():
    out = []

    def add(table, key, field, value, lab, note=("", "")):
        if value in (None, ""):
            reason = lab if isinstance(lab, str) else "gap: no value and no rule supplies one"
            out.append({"table": table, "key": key, "field": field, "value": "", "data_kind": "blank",
                        "confidence": "", "source_ref": "", "rule": reason, "note": "", "note_scope": ""})
            return
        kind, conf, ref, rule = lab
        out.append({"table": table, "key": key, "field": field, "value": value, "data_kind": kind,
                    "confidence": conf, "source_ref": ref, "rule": rule, "note": " ".join(note[0].split()),
                    "note_scope": note[1] if note[0].strip() else ""})

    fs = {(r.get("table") or "suppliers", r["node_id"], r["field"]): r
          for r in read(os.path.join(ROOT, "field_sources.csv"))}

    def why(table, key, field, value, row, scope="row", says=()):
        """The written reason for a value: the research note set with it, else the row's own note. A row note
        counts for the value when it has the value's own part (a lane note's "Time:" or "Cost:")."""
        s = fs.get((table, key, field))
        if s and s.get("value", "") == value and (s.get("note") or "").strip():
            return s["note"], "value"
        note = row.get("notes") or row.get("note") or ""
        if says and any(w in note.lower() for w in says):
            scope = "value"
        return note, scope

    def from_research(table, key, field, value, row, override=None):
        s = fs.get((table, key, field))
        if s and s.get("value", "") == value:
            if s.get("data_kind"):
                return s["data_kind"], s["confidence"], s["source_ref"], f"research ({s['track']})"
            kind, rule = by_confidence(s["confidence"], s["source_ref"])
            return kind, s["confidence"], s["source_ref"], f"research ({s['track']}): " + rule
        return label(row, override)

    tiers = {r["part_id"]: r["tier"] for r in read(os.path.join(ROOT, "parts.csv"))}
    for r in read(os.path.join(ROOT, "parts.csv")):
        add("parts", r["part_id"], "kg_per_unit", r["kg_per_unit"],
            from_research("parts", r["part_id"], "kg_per_unit", r["kg_per_unit"], r),
            why("parts", r["part_id"], "kg_per_unit", r["kg_per_unit"], r))
    for r in read(os.path.join(ROOT, "bom.csv")):
        key = f"{r['robot']}:{r['parent']}>{r['child']}"
        add("bom", key, "qty", r["qty"], from_research("bom", key, "qty", r["qty"], r), why("bom", key, "qty", r["qty"], r))
    sup_fields = ["unit_price_usd", "price_low_usd", "price_high_usd", "price_qty", "price_basis", "price_terms",
                  "moq", "setup_usd", "lead_time_weeks", "capacity", "us_made", "offers", "make_weeks",
                  "make_price_usd", "spec_class"]
    for r in read(os.path.join(ROOT, "suppliers.csv")):
        own = ".OWN." in r["node_id"]
        if "placed by Claude" in r["notes"] or own:
            loc = ("simulated", r["confidence"], r["source_ref"],
                   "own plant: Bay Area, assumed" if own else "coordinates placed by Claude")
        else:
            loc = label(r)
        add("suppliers", r["node_id"], "location", f"{r['lat']},{r['lon']}", loc,
            why("suppliers", r["node_id"], "location", "", r, says=("coordinates", "city")))
        for f in sup_fields:
            if f not in r:
                continue
            if not r[f]:
                add("suppliers", r["node_id"], f, "", blank_reason("suppliers", f, r, tiers.get(r["part_id"])))
                continue
            add("suppliers", r["node_id"], f, r[f], from_research("suppliers", r["node_id"], f, r[f], r),
                why("suppliers", r["node_id"], f, r[f], r, says=SAYS.get(f, ())))

    for r in read(os.path.join(ROOT, "lanes.csv")):
        key = f"{r['origin']}>{r['dest']}:{r['mode']}"
        for f, group in [("days_port", "time"), ("days_typ", "time"), ("days_bad", "time"), ("cost", "cost"),
                         ("usd_per_kg", "cost"), ("lcl_usd_per_cbm", "cost")]:
            if f not in r:
                continue
            if not r[f]:
                add("lanes", key, f, "", blank_reason("lanes", f, r))
                continue
            override = None
            if r.get(f"data_kind_{group}"):
                override = (r[f"data_kind_{group}"], r[f"confidence_{group}"], r[f"source_ref_{group}"],
                            f"lane {group} label")
            add("lanes", key, f, r[f], from_research("lanes", key, f, r[f], r, override),
                why("lanes", key, f, r[f], r, says=("time:", "p2p", "door-to-door") if group == "time" else ("cost:",)))

    pv = read(os.path.join(ROOT, "inputs", "part_values.csv"))
    pv_filled = {(r["part_id"], r["region"], r["field"]) for r in pv if r["value"]}
    for r in pv:
        lab = label(r) if r["value"] else blank_reason(
            "part_values", r["field"], r, filled=(r["part_id"], r["region"], r["field"]) in pv_filled)
        add("part_values", f"{r['part_id']}:{r['region']}:{r.get('volume', '')[:40]}", r["field"], r["value"], lab,
            (r["note"], "value"))
    for r in read(os.path.join(ROOT, "inputs", "tariffs.csv")):
        key = f"{r['program']}:{r['origin']}:{r['part_ids']}"
        add("tariffs", key, "rate", r["rate"], from_research("tariffs", key, "rate", r["rate"], r) if r["rate"]
            else blank_reason("tariffs", "rate", r), why("tariffs", key, "rate", r["rate"], r, "value"))
    for r in read(os.path.join(ROOT, "inputs", "own_plant.csv")):
        for f in ["labor_hours_per_unit", "labor_rate_usd_per_hour", "overhead_share", "cost_per_unit_usd",
                  "batch_days", "batch_units", "setup_usd"]:
            if f not in r:
                continue
            override = None
            if f in ("labor_rate_usd_per_hour", "overhead_share") and not r.get("data_kind") and r[f]:
                override = ("sourced", "high", r["source_ref"], "BLS wage and benefit figures")
            add("own_plant", r["part_id"], f, r[f], from_research("own_plant", r["part_id"], f, r[f], r, override),
                why("own_plant", r["part_id"], f, r[f], r))

    # round-2 tables that carry their own data_kind column
    for name, keyf, fields in [
        ("price_breaks", lambda r: f"{r['part_id']}:{r.get('node_id') or r.get('company')}:{r['product']}:{r['qty']}",
         ["unit_price_usd"]),
        ("volume_curves", lambda r: f"{r['part_id']}:{r['qty']}", ["ratio"]),
        ("import_costs", lambda r: r["item"], ["value"]),
        ("lead_times", lambda r: f"tier {r['tier']}", ["lead_time_weeks"]),
        ("make_times", lambda r: f"tier {r['tier']}", ["make_weeks"]),
        ("required_class", lambda r: f"{r['robot']}:{r['part_id']}", ["spec_class"]),
        ("cost_ranges", lambda r: r["robot"], ["low_usd", "high_usd"]),
    ]:
        for r in read(os.path.join(ROOT, "inputs", f"{name}.csv")):
            for f in fields:
                add(name, keyf(r), f, r[f], label(r), (r.get("note") or "", "value"))

    bad = [r for r in out if r["data_kind"] not in {"sourced", "derived", "simulated", "blank"}]
    if bad:
        for r in bad[:20]:
            print("ERROR: unknown data_kind", r)
        return 1

    cols = ["table", "key", "field", "value", "data_kind", "confidence", "source_ref", "rule", "note", "note_scope"]
    with open(os.path.join(ROOT, "provenance.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)

    def kind(r):
        return r["data_kind"] if r["data_kind"] != "blank" else "blank_" + r["rule"].split(":")[0].replace("/", "")

    kinds = ["sourced", "derived", "simulated", "blank_na", "blank_fill", "blank_gap"]
    counts = collections.defaultdict(collections.Counter)
    for r in out:
        counts[(r["table"], r["field"])][kind(r)] += 1
    rows = [{"table": t, "field": f, **{k: c.get(k, 0) for k in kinds}} for (t, f), c in sorted(counts.items())]
    with open(os.path.join(ROOT, "provenance_summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["table", "field"] + kinds)
        w.writeheader()
        w.writerows(rows)

    total = collections.Counter(kind(r) for r in out)
    print(f"values {len(out)}: " + ", ".join(f"{k} {total.get(k, 0)}" for k in kinds))
    sim = [r for r in out if r["data_kind"] == "simulated"]
    print(f"simulated {len(sim)}: reason written for the value {sum(r['note_scope'] == 'value' for r in sim)}, "
          f"only the row's general note {sum(r['note_scope'] == 'row' for r in sim)}, "
          f"no note {sum(not r['note_scope'] for r in sim)}")
    for r in out:
        if r["rule"].startswith("gap"):
            print("GAP:", r["table"], r["key"], r["field"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
