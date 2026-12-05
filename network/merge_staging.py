"""Merge the extraction tracks in data/network/staging/ into the network files.

Usage: python3 network/merge_staging.py   (then run network/check_network.py)

suppliers_*.csv -> suppliers.csv, sources_*.csv -> sources.csv, lanes.csv -> lanes.csv.
Stops if a staging file's columns differ from the README's, or if a node_id or source_ref repeats.
"""
import csv
import glob
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "network")
STAGING = os.path.join(ROOT, "staging")
COLS = {
    "suppliers": ["node_id", "company", "part_id", "region", "country", "city", "lat", "lon",
                  "unit_price_usd", "price_low_usd", "price_high_usd", "price_year", "lead_time_weeks",
                  "capacity", "us_made", "robot_customers", "notes", "confidence", "source_ref"],
    "sources": ["source_ref", "title", "publisher", "url", "date", "file"],
    "lanes": ["origin", "dest", "mode", "gateway_pair", "days_port", "days_typ", "days_bad", "cost",
              "cost_low", "cost_high", "cost_unit", "usd_per_kg", "rate_date", "notes", "confidence", "source_ref"],
}
KEY = {"suppliers": "node_id", "sources": "source_ref", "lanes": None}


def merge(table, pattern):
    rows, seen, problems = [], set(), []
    for path in sorted(glob.glob(os.path.join(STAGING, pattern))):
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != COLS[table]:
                problems.append(f"{os.path.basename(path)}: columns {reader.fieldnames} differ from README")
                continue
            for row in reader:
                key = row[KEY[table]] if KEY[table] else (row["origin"], row["dest"], row["mode"])
                if key in seen:
                    problems.append(f"{os.path.basename(path)}: repeated {key}")
                    continue
                seen.add(key)
                rows.append(row)
        print(f"{table}: {os.path.basename(path)}")
    with open(os.path.join(ROOT, f"{table}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS[table])
        w.writeheader()
        w.writerows(rows)
    print(f"  -> {table}.csv, {len(rows)} rows")
    return problems


def main():
    problems = merge("suppliers", "suppliers_*.csv") + merge("sources", "sources_*.csv") + merge("lanes", "lanes.csv")
    for p in problems:
        print("ERROR:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
