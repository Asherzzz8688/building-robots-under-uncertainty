"""Collect the project's data tables into one Excel workbook.

Run:  python3 data/make_workbook.py
Reads the CSV tables under data/network/ (they stay the tables of record) and writes
data/robot-parts-network-data.xlsx: a Contents sheet, then one sheet per table.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
NET = ROOT / "network"
OUT = ROOT / "robot-parts-network-data.xlsx"

# (group, sheet name, file under data/network, what one row is)
TABLES = [
    ("The network", "regions", "regions.csv", "A region, with its gateway and countries"),
    ("The network", "parts", "parts.csv", "A part or material (tier 0 = finished robot, 5 = raw material)"),
    ("The network", "bom", "bom.csv", "One recipe line: a parent part needs qty of a child part, per robot"),
    ("The network", "suppliers", "suppliers.csv", "One supplier site making one part: price, lead time, minimum order, grade"),
    ("The network", "lanes", "lanes.csv", "One region-to-region link by one mode: days and cost"),
    ("The network", "sources", "sources.csv", "One cited source (the source_ref of every other sheet points here)"),
    ("Model 1 inputs", "in_tariffs", "inputs/tariffs.csv", "One duty: program x origin x part group"),
    ("Model 1 inputs", "in_import_costs", "inputs/import_costs.csv", "One import fee or rate"),
    ("Model 1 inputs", "in_price_breaks", "inputs/price_breaks.csv", "One price break: part, seller, starting quantity, unit price"),
    ("Model 1 inputs", "in_volume_curves", "inputs/volume_curves.csv", "A price ratio by quantity, for parts with no break table"),
    ("Model 1 inputs", "in_part_values", "inputs/part_values.csv", "A market-level value for a part in a region, used when a maker has none"),
    ("Model 1 inputs", "in_required_class", "inputs/required_class.csv", "A product grade a robot accepts for a part"),
    ("Model 1 inputs", "in_own_plant", "inputs/own_plant.csv", "Assembly at the Bay Area plant: hours, wage, cost and batch days"),
    ("Model 1 inputs", "in_lead_times", "inputs/lead_times.csv", "The fallback lead time for a tier"),
    ("Model 1 inputs", "in_make_times", "inputs/make_times.csv", "The fallback make time for a tier"),
    ("Model 1 inputs", "in_cost_ranges", "inputs/cost_ranges.csv", "The researched cost range per robot, used as a reality check"),
    ("Model 2 scenario data", "scn_tariff_states", "inputs/worlds/tariff_states.csv", "One of the six tariff states, with its probability"),
    ("Model 2 scenario data", "scn_tariff_events", "inputs/worlds/tariff_events.csv", "One possible new duty on a group of parts and origins"),
    ("Model 2 scenario data", "scn_lane_spread", "inputs/worlds/lane_spread.csv", "The spread of door-to-door days on one lane (P10 to P99, worst case)"),
    ("Model 2 scenario data", "scn_lane_events", "inputs/worlds/lane_events.csv", "One dated disruption on a set of lanes"),
    ("Model 2 scenario data", "scn_quote_delay", "inputs/worlds/quote_delay.csv", "How late suppliers run, by region and part family"),
    ("Model 2 scenario data", "scn_quote_events", "inputs/worlds/quote_events.csv", "One supply event that delays a group of suppliers"),
    ("Model 2 scenario data", "scn_quote_event_hits", "inputs/worlds/quote_event_hits.csv", "Which sites a supply event hits"),
    ("Model 2 scenario data", "scn_correlations", "inputs/worlds/correlations.csv", "One correlation between lane groups, part families or regions"),
    ("Model 2 scenario data", "scn_expedite", "inputs/worlds/expedite.csv", "One researched way to buy back days on a lane"),
    ("Model 2 scenario data", "scn_expedite_lanes", "inputs/worlds/expedite_lanes.csv", "One expediting service on one lane, as the model uses it"),
    ("Model 2 scenario data", "scn_expedite_surge", "inputs/worlds/expedite_surge.csv", "The rule that raises expediting prices when ocean lanes run late"),
    ("Model 2 scenario data", "scn_lateness", "inputs/worlds/lateness.csv", "One anchor for the cost of a late day, or for its ceiling"),
    ("Labels and checks", "provenance", "provenance.csv", "One value of the tables above, with its label, source and written reason"),
    ("Labels and checks", "provenance_summary", "provenance_summary.csv", "Counts of sourced, derived and simulated values per table and field"),
    ("Labels and checks", "field_sources", "field_sources.csv", "One value set by the data research, with the value it replaced"),
    ("Labels and checks", "price_check", "price_check.csv", "A site price brought to 10, 100 and 1,000 units and compared with its peers"),
    ("Labels and checks", "grade_check", "grade_check.csv", "The sites open to each robot for each graded part"),
]

NOTES = [
    "Every value carries one of three labels (column data_kind, or confidence where a table has no data_kind):",
    "  sourced: read from a cited real-world source (confidence high, medium or low).",
    "  derived: calculated from sourced numbers by a stated method (confidence estimate).",
    "  simulated: a best guess where no source gives the number, with its reasoning in the note (confidence synthetic).",
    "A blank cell means not found or not applicable, never zero. Prices are US$; lead and make times are weeks; lane times are days.",
    "Robots: HUM humanoid, COB collaborative arm, AMR mobile robot. Day 0 of the scenario data is 3 Dec 2026.",
    "The scenario data files are named 'worlds' in the code; the report calls a world a scenario.",
    "The CSV files under data/network/ are the tables of record; data/network/README.md describes every column.",
]

FONT = "Arial"
HEAD_FILL = PatternFill("solid", start_color="1F3A5F")
GROUP_FILL = PatternFill("solid", start_color="E8EDF3")


def read(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, keep_default_na=False, na_values=[""])


def write_table(ws, df: pd.DataFrame):
    ws.append(list(df.columns))
    for c in ws[1]:
        c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        c.fill = HEAD_FILL
        c.alignment = Alignment(vertical="center")
    body = Font(name=FONT, size=10)
    for row in df.itertuples(index=False):
        ws.append([None if pd.isna(v) else (v.item() if hasattr(v, "item") else v) for v in row])
    for r in ws.iter_rows(min_row=2):
        for c in r:
            c.font = body
            if isinstance(c.value, str) and c.value[:1] in "=+-@":
                c.data_type = "s"  # text that starts like a formula stays text
    for i, col in enumerate(df.columns, 1):
        longest = max([len(str(col))] + [len(str(v)) for v in df[col].dropna().head(400)])
        ws.column_dimensions[get_column_letter(i)].width = min(max(longest + 2, 9), 60)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def main():
    wb = Workbook()
    toc = wb.active
    toc.title = "Contents"
    toc["A1"] = "Robot-parts supply network: data tables"
    toc["A1"].font = Font(name=FONT, size=14, bold=True)
    toc["A2"] = ("Input data of the two sourcing models (Model 1 deterministic, Model 2 two-stage stochastic) "
                 "for three robots built in the Bay Area.")
    toc["A2"].font = Font(name=FONT, size=10)
    r = 4
    for line in NOTES:
        toc.cell(r, 1, line).font = Font(name=FONT, size=10)
        r += 1
    r += 1
    for j, h in enumerate(["Sheet", "One row is", "Rows", "Columns", "File (data/network/)"], 1):
        c = toc.cell(r, j, h)
        c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        c.fill = HEAD_FILL
    r += 1
    group = None
    for g, sheet, file, what in TABLES:
        df = read(NET / file)
        write_table(wb.create_sheet(sheet), df)
        if g != group:
            for j in range(1, 6):
                toc.cell(r, j).fill = GROUP_FILL
            toc.cell(r, 1, g).font = Font(name=FONT, size=10, bold=True)
            group, r = g, r + 1
        link = toc.cell(r, 1, sheet)
        link.hyperlink = f"#'{sheet}'!A1"
        link.font = Font(name=FONT, size=10, color="0563C1", underline="single")
        for j, v in enumerate([what, len(df), len(df.columns), file], 2):
            toc.cell(r, j, v).font = Font(name=FONT, size=10)
        r += 1
        print(f"{sheet:22s} {len(df):6d} rows  {len(df.columns):3d} columns")
    for col, w in zip("ABCDE", (24, 78, 8, 9, 36)):
        toc.column_dimensions[col].width = w
    wb.save(OUT)
    print(f"wrote {OUT.relative_to(ROOT.parent)}")


if __name__ == "__main__":
    main()
