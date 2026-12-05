"""Assemble the pass-2 world inputs from the research tracks (D-047, D-048; formulation §10).

Usage (from the project root): .venv/bin/python network/merge_worlds.py

Reads data/network/staging/pass2_worlds/ (format in its BRIEF.md, rulings in its RECONCILE.md, D-049) and writes
data/network/inputs/worlds/:
- tariff_states.csv, tariff_events.csv   track wt
- lane_spread.csv, lane_events.csv       track wl
- quote_delay.csv, quote_events.csv      track wq
- expedite.csv, lateness.csv             track wx
The tracks' sources (WT, WL, WQ, WX) are appended to sources.csv; earlier rows with the same codes are replaced, so
the result is the same however often it is run.

Rulings applied (RECONCILE.md):
- R1: China's export-control events are tied to the tariff states; the day-38 lapse and the later lapse exclude
  each other.
- R5 to R8: the Taiwan quarantine is one event in both tables; the Taiwan drills on quotes are dropped (the lane
  effect stays); the Red Sea re-diversion needs the Suez return; the US port fees return with the truce lapse.
Both event tables gain `prob_track`, `prob_by_state`, `exclusive_group`, `trigger`, `prob_given_trigger` and
`ruling` (how the sampler reads them: the comment at BY_STATE); `prob` becomes each event's marginal chance.
- R9 to R13 (D-052): lane events gain `known_before_departure`; quote events gain their draw rules; three tables
  are added for the pass-2 code: quote_event_hits.csv, correlations.csv, expedite_lanes.csv.
- R16 to R21 (D-058, D-059): real worst cases. Each quote row's caps and crisis-level P90s down to 90; the Taiwan
  quarantine and an exclusive blockade; event days re-set to the worst real cases; each lane's worst case; the late
  ceiling's anchors.

Every value keeps its label (data_kind sourced | derived | simulated, D-031). The run stops with errors and writes
nothing if a label, a written reason, a part id, a region, a source code, a probability or the lane coverage is wrong.
"""
from __future__ import annotations

import math
import re
import sys
from fnmatch import fnmatch
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
NET = ROOT / "data" / "network"
STAGE = NET / "staging" / "pass2_worlds"
OUT = NET / "inputs" / "worlds"

TRACKS = {
    "tariff_states": "tariff_states_wt.csv", "tariff_events": "tariff_events_wt.csv",
    "lane_spread": "lane_spread_wl.csv", "lane_events": "lane_events_wl.csv",
    "quote_delay": "quote_delay_wq.csv", "quote_events": "quote_events_wq.csv",
    "expedite": "expedite_wx.csv", "lateness": "lateness_wx.csv",
}
KINDS = {"sourced", "derived", "simulated"}
INTERNAL_REF = re.compile(r"^(R|A|D|P|O)-\d{3}$")  # research-log and decision-log ids

# R1 (RECONCILE.md): chance that China lets its export-control suspensions lapse within the year, by tariff state.
# W0/W1: a deal or calm; W2/W3: the truce holds at the proposed 20%; W4/W5: the truce has failed (US at 40%).
LAPSE_BY_STATE = {"W0": 0.05, "W1": 0.05, "W2": 0.15, "W3": 0.15, "W4": 0.90, "W5": 0.90}
SHARE_AT_DAY_38 = 0.20 / (0.20 + 0.12)  # wq's split between a lapse on day 38 (E01) and a later lapse (E01e)
# R8: the US port fees on Chinese ships return with the truce lapse; wl's marginal 0.25 is kept.
PORT_FEES_BY_STATE = {"W0": 0.135, "W1": 0.135, "W2": 0.135, "W3": 0.135, "W4": 0.90, "W5": 0.90}

# How the sampler reads the event columns (both event tables, R1 and R5 to R8):
# - prob_by_state set: a root event whose chance depends on the world's tariff state;
# - exclusive_group set: events of one group never happen together (one draw per world for the group);
# - trigger set: the event can happen only if one of the trigger events happened ("|" = any), and then with
#   prob_given_trigger. Triggers may sit in the other table (a lane event triggered by a quote event);
# - otherwise: a root event with chance `prob`.
# `prob` is always the marginal chance per world; the track's own value is kept as `prob_track`.
BY_STATE = {
    "WQ-E01": {s: SHARE_AT_DAY_38 * v for s, v in LAPSE_BY_STATE.items()},
    "WQ-E01e": {s: (1 - SHARE_AT_DAY_38) * v for s, v in LAPSE_BY_STATE.items()},
    "E08_US_PORT_FEES": PORT_FEES_BY_STATE,
}
EXCLUSIVE = {"WQ-E01": "CN-LAPSE", "WQ-E01e": "CN-LAPSE",  # R1: one lapse, on day 38 or later
             "WQ-E08b": "TW-XS", "WQ-E08d": "TW-XS"}       # R18: a Taiwan quarantine or a blockade, not both
LINKS = {  # event -> (trigger, chance given the trigger)
    # R1 (corrected by D-052): a lapse on day 38 or later brings the same effects (wq's note on WQ-E01e)
    "WQ-E01a": ("WQ-E01|WQ-E01e", 1.0), "WQ-E01b": ("WQ-E01|WQ-E01e", 1.0),
    "WQ-E01c": ("WQ-E01|WQ-E01e", 1.0), "WQ-E01d": ("WQ-E01|WQ-E01e", 1.0),
    "WQ-E02": ("WQ-E01|WQ-E01e", 1.0),            # R1: the gallium and germanium ban returns with either lapse
    "WQ-E08c": ("WQ-E08b", 1.0),                  # R5: the Taiwan quarantine is one event
    "WQ-E08e": ("WQ-E08d", 1.0),                  # R18: the blockade's spillover
    "E18_TAIWAN_QUARANTINE": ("WQ-E08b|WQ-E08d", 1.0),       # R5, R18: the lane effect of either branch
    "E18A_TAIWAN_QUARANTINE_AIR": ("WQ-E08b|WQ-E08d", 1.0),  # R18: its air lanes
    "E16R_US_MX_BORDER_RAIL": ("E16_US_MX_BORDER", 1.0),     # R19: the border slowdown's rail lanes, same draw
    "E06_RED_SEA_REDIVERSION": ("E05_SUEZ_RETURN", 0.10),  # R7: wl's 0.10 is given the Suez return
}
DROPPED = {"WQ-E08a": "R6"}  # Taiwan drills on quotes: wq's own note; the lane effect is wl's E17
RULING = {"WQ-E01": "R1", "WQ-E01e": "R1", "WQ-E01a": "R1", "WQ-E01b": "R1", "WQ-E01c": "R1", "WQ-E01d": "R1",
          "WQ-E02": "R1", "WQ-E08a": "R6", "WQ-E08b": "R5;R18", "WQ-E08c": "R5;R18", "WQ-E08d": "R18",
          "WQ-E08e": "R18", "E18_TAIWAN_QUARANTINE": "R5;R18", "E18A_TAIWAN_QUARANTINE_AIR": "R18",
          "E06_RED_SEA_REDIVERSION": "R7", "E08_US_PORT_FEES": "R8", "WQ-E09": "R11", "WQ-E09t": "R11",
          "WQ-E07": "R19", "E01_LNY27_BLANK": "R19", "E09_WC_PORT_LABOR": "R19", "E11_TYPHOON_OCEAN": "R19",
          "E13_PEAK_OCEAN_2027": "R19", "E16_US_MX_BORDER": "R19", "E16R_US_MX_BORDER_RAIL": "R19"}

# ---- D-052 (rulings R9 to R13): make the world data machine-readable for the pass-2 code (formulation §1, §2) ----
# R9: lane events whose days are known before the box departs (P-017 item 2). Mixed or short-notice events: no.
KNOWN_BEFORE_DEPARTURE = {
    "E01_LNY27_BLANK": True, "E02_FRONTLOAD_OCEAN": True, "E03_FRONTLOAD_AIR": False, "E04_PANAMA_DROUGHT": True,
    "E05_SUEZ_RETURN": True, "E06_RED_SEA_REDIVERSION": False, "E07_NEUR_PORTS": False, "E08_US_PORT_FEES": True,
    "E09_WC_PORT_LABOR": False, "E10_US_SHUTDOWN": False, "E11_TYPHOON_OCEAN": False, "E12_TYPHOON_AIR": False,
    "E13_PEAK_OCEAN_2027": True, "E14_PEAK_AIR_2027": False, "E15_MX_BLOCKADES": True, "E16_US_MX_BORDER": True,
    "E17_TAIWAN_DRILLS": False, "E18_TAIWAN_QUARANTINE": True, "E19_FUEL_SHOCK_SLOWSTEAM": True,
    "E20_US_WINTER_STORM": False, "E21_ASIA_XB_BORDER": True, "E22_US_AIR_ATC": False,
    "E16R_US_MX_BORDER_RAIL": True, "E18A_TAIWAN_QUARANTINE_AIR": True,  # R19, R18: as the rows they split from
}
# R10: how each quote event is drawn, from wq's notes: (start_day_high, start_lag_days, delay_draw, occurrence).
# start_day_high blank = fixed start; a triggered event starts at max(own start_day, trigger start + lag).
# occurrence: per_world (one draw), per_site (each site draws `prob` on its own), one_site (one random site of the
# hit regions). delay_draw: common (one delay for all hit sites) or per_site.
QUOTE_DRAW = {
    "WQ-E00": (None, 0, "per_site", "per_world"), "WQ-E01": (None, 0, "common", "per_world"),
    "WQ-E01a": (None, 30, "common", "per_world"),  # makers hold 4-8 weeks of magnets: quotes due before ~day 68 spared
    "WQ-E01b": (None, 0, "per_site", "per_world"), "WQ-E01c": (None, 0, "per_site", "per_world"),
    "WQ-E01d": (None, 0, "per_site", "per_world"), "WQ-E01e": (330, 0, "common", "per_world"),
    "WQ-E02": (None, 0, "common", "per_world"), "WQ-E03": (300, 0, "common", "per_world"),
    "WQ-E04a": (None, 0, "per_site", "per_world"), "WQ-E04b": (None, 0, "per_site", "per_world"),
    "WQ-E05": (180, 0, "common", "per_world"), "WQ-E06": (365, 0, "common", "per_world"),
    "WQ-E07": (270, 0, "common", "per_world"), "WQ-E08a": (365, 0, "common", "per_world"),
    "WQ-E08b": (365, 0, "common", "per_world"), "WQ-E08c": (None, 0, "common", "per_world"),
    "WQ-E08d": (365, 0, "common", "per_world"), "WQ-E08e": (None, 0, "common", "per_world"),  # R18
    "WQ-E09": (365, 0, "common", "one_site"), "WQ-E09t": (365, 0, "common", "one_site"),
    "WQ-E10": (120, 0, "common", "per_world"), "WQ-E11": (365, 0, "per_site", "per_site"),
}
MAGNET_PARTS = "MOTOR-FL;MOTOR-CL;MOTOR-DRV;ACT-ROT;ACT-LIN;HAND;DRIVE-UNIT;ENCODER;LIDAR;CAMERA"
NON_CN = "JP;EU;US;KR;TW;SEA;ROW"
TURNKEY_FAMILIES = "motion;sensing;electronics;power;structure"
# R10: which sites each quote event hits (wq's notes). First matching row wins for a site.
# (event, regions, countries, targets (part ids or families), hit_share, due_day_low, due_day_high)
QUOTE_HITS = [
    ("WQ-E00", "CN", "", "MAGNET;REO", 0.4, None, None),
    ("WQ-E00", NON_CN, "", MAGNET_PARTS, 0.1, None, None),
    ("WQ-E01a", NON_CN, "", "MOTOR-FL;MOTOR-CL;MOTOR-DRV;ACT-ROT;ACT-LIN;HAND;DRIVE-UNIT", 0.6, None, None),
    ("WQ-E01a", NON_CN, "", "ENCODER;LIDAR;CAMERA", 0.3, None, None),
    ("WQ-E01b", "CN", "", MAGNET_PARTS, 0.2, None, None),
    ("WQ-E01c", "CN", "", "BATT-PACK", 0.2, None, None),
    ("WQ-E01c", "CN", "", "CELL-NMC;GRAPHITE", 0.5, None, None),
    ("WQ-E01d", "KR;JP;US;EU;SEA;TW", "", "CELL-NMC;CELL-LFP;GRAPHITE", 0.2, None, None),
    ("WQ-E02", "*", "", "POWER-SEMI;LIDAR;CAMERA;SENSOR-HEAD", 0.2, None, None),
    ("WQ-E03", "JP", "", "DRIVE-UNIT;MOTOR-CL;MOTOR-DRV;ENCODER;LIDAR;MAGNET", 0.5, None, None),
    ("WQ-E04a", "CN", "", TURNKEY_FAMILIES, 0.5, 51, 93),
    ("WQ-E04b", "SEA", "VN", TURNKEY_FAMILIES, 0.4, 58, 80),
    ("WQ-E04b", "TW;SEA;KR", "", TURNKEY_FAMILIES, 0.25, 58, 80),
    ("WQ-E05", "*", "", "SOC;COMPUTE", 0.8, None, None),
    ("WQ-E05", "*", "", "PCBA;DRIVER", 0.4, None, None),
    ("WQ-E06", "*", "", "DRIVER;BMS;PCBA;POWER-SEMI;DRIVE-UNIT", 0.3, None, None),
    ("WQ-E07", "*", "", "RED-HARM;ACT-ROT;ACT-LIN;SCREW-PR", 0.5, None, None),
    ("WQ-E08b", "TW", "", "*", 1.0, None, None),
    ("WQ-E08c", "*", "", "SOC;COMPUTE;PCBA;DRIVER;CHIP;IMG-SENSOR", 0.3, None, None),   # R18: the quarantine
    ("WQ-E08d", "TW", "", "*", 1.0, None, None),                                         # R18: the blockade
    ("WQ-E08e", "*", "", "SOC;COMPUTE;PCBA;DRIVER;CHIP;IMG-SENSOR", 0.7, None, None),
    ("WQ-E09", "JP", "", "*", 1.0, None, None),
    ("WQ-E09t", "TW", "", "*", 1.0, None, None),
    ("WQ-E10", "US", "", "FRAME;STRUCT;CABLE;HARNESS;metals", 0.4, None, None),
    ("WQ-E11", "*", "", "*", 1.0, None, None),
]
# R12: correlations from the tracks' notes (wl section 4, wq "How delays move together"). Simulated.
OCEAN_GROUPS = ["TP_EB", "ASROW_US", "TP_WB", "EU_US_PAN", "MX_OCEAN", "AS_EU", "INTRA_AP"]
TRANSPACIFIC = {"TP_EB", "ASROW_US", "TP_WB"}
AIR_GROUPS = ["AIR_US", "AIR_OTHER"]
MX_BORDER = ["MX_US_TRUCK", "US_MX_TRUCK", "MX_RAIL"]
QUOTE_LOADINGS = [("family", "*", 0.30), ("family", "electronics", 0.40), ("family", "silicon", 0.40),
                  ("region", "*", 0.15)]
# R13: team-trucking miles, from wx's notes (the price is per loaded mile plus a flat fee)
TEAM_MILES = {("US", "US"): 2265, ("US", "MX"): 580, ("MX", "MX"): 560, ("CN", "CN"): 900, ("CN", "SEA"): 590,
              ("SEA", "CN"): 590, ("SEA", "SEA"): 1180, ("EU", "EU"): 400, ("JP", "JP"): 310, ("KR", "KR"): 260,
              ("TW", "TW"): 120, ("ROW", "ROW"): 370, ("MX", "US"): 2000}
NOT_IN_MODEL = {"air_next_flight_out", "air_charter_widebody", "ocean_priority_loading"}  # formulation §11
# R15 (D-055): expediting prices on a route surge in worlds where the route's ocean lane runs past its bad case
SURGE = dict(scope="route", trigger="ocean_over_days_bad", applies_to="prem;sw", mult_low=1.2, mult_high=1.5,
             draw="uniform")
Z90 = 1.2815515655446006  # standard normal 0.90 quantile

# ---- D-058, D-059 (rulings R16 to R21, 2026-12-04): real worst cases (research R-051 wr, R-052 wp, R-053 we) ----
# R16: a late quote stops where a real buyer has the part from elsewhere (wr section 4, we section 7). Per family:
# (maximum, floor, quote mult) for the ordinary slip, then for slip plus events. A site's cap is
# min(maximum, max(floor, mult x its quote days)): about a month to the contract's decision point plus a fresh order
# of about one quote. Chips' total stops at 270 days (about the worst 2021-22 slips, nine months), not wr's 365:
# with the Taiwan blockade a re-source (R18), no single event runs past 240. Metals keep the magnets' 180 (one row
# holds both; no turnkey site uses it). Consigned module and robot builds never slip.
QUOTE_CAPS = {
    "electronics": (180, 45, 1.5, 270, 90, 2.0), "silicon": (180, 45, 1.5, 270, 90, 2.0),
    "power": (150, 45, 1.5, 270, 60, 2.0), "sensing": (150, 45, 1.5, 270, 60, 2.0),
    "motion": (150, 45, 1.5, 270, 60, 2.0), "battery": (120, 30, 1.5, 180, 60, 2.0),
    "metals": (90, 30, 1.5, 180, 60, 2.0), "structure": (60, 30, 1.5, 120, 60, 2.0),
    "module": (0, None, None, 0, None, None), "robot": (0, None, None, 0, None, None),
}
# R17: a P90 of 100 days or more described a 2021-type crisis in a no-event baseline and overlapped the memory
# squeeze (WQ-E05); lowered to 90 (wr section 4; low confidence: no measured days-late data exists)
P90_CRISIS, P90_NEW = 100, 90
# R18: the Taiwan quarantine or blockade becomes two exclusive branches (we section 5). Quarantine (0.015): a
# coast-guard regime active for weeks, chips still fly. Blockade (0.005): Taiwan supply is lost to the plan and a
# real buyer re-sources rather than waits a year, so its days are re-source times (high 240), not 365.
# event -> (prob (a spillover's: its branch's), low, mode, high, hit share, description, note)
TAIWAN = {
    "WQ-E08b": (0.015, 7, 30, 90, None, "Taiwan quarantine: a coast-guard inspection regime on Taiwan's ports; chips "
                "still leave by air.", "Quarantine branch of the old quarantine-or-blockade row (D-059, R18): CSIS "
                "scenarios have it active about one to two weeks or more, with declarations and carrier hesitancy; "
                "chips mostly fly (we section 5). High 90 = a quarter of disrupted output and re-booking."),
    "WQ-E08d": (0.005, 90, 150, 240, None, "Taiwan blockade: Taiwan supply is lost to the plan; its Taiwan parts are "
                "re-sourced elsewhere.", "Blockade branch (D-059, R18): Bloomberg models a year-long blockade with all "
                "Taiwan chips lost; RAND finds no good short-term options. A buyer re-sources or redesigns rather "
                "than waits a year, so the days are re-source times, 90/150/240 (we section 4; simulated). Draw start "
                "uniform on day 0-365. Exclusive with the quarantine."),
    "WQ-E08c": (0.015, 0, 7, 30, 0.3, "Spillover of the Taiwan quarantine on chip-bearing parts made anywhere.",
                "Quarantine spillover (D-059, R18): chips mostly leave Taiwan by air, so little spillover (we "
                "section 5). Fires with WQ-E08b; site hit share 0.3; one common delay draw."),
    "WQ-E08e": (0.005, 60, 120, 240, 0.7, "Spillover of the Taiwan blockade on chip-bearing parts made anywhere.",
                "Blockade spillover (D-059, R18): lagging-edge-chip sectors lose about 35% of output; chip "
                "inventories are gone within weeks; past 240 days buyers redesign (we section 5). Fires with "
                "WQ-E08d; site hit share 0.7; one common delay draw."),
}
# R19: event days re-set to the worst real cases found (we sections 4 and 6); event -> (low, mode, high, reason)
QUOTE_DAYS = {"WQ-E07": (14, 30, 90, "no measured slip beyond the quote; a backlog of about 1.2 quarters of orders, "
                                     "so a missed slot costs about a quarter")}
LANE_DAYS = {
    "E01_LNY27_BLANK": (3, 7, 14, "two blanked weekly sailings in a row are common after the holiday"),
    "E09_WC_PORT_LABOR": (1, 5, 21, "a 2002-type closure: 10 days shut plus weeks of backlog"),
    "E11_TYPHOON_OCEAN": (1, 3, 14, "Yangshan waits up to 12 days in 2026; Yantian 2021 up to 16 days"),
    "E13_PEAK_OCEAN_2027": (2, 7, 14, "two rolled sailings, as E02"),
    "E18_TAIWAN_QUARANTINE": (3, 10, 30, "ocean lanes in the quarantine: weeks of declarations and hesitancy; in the "
                                         "blockade branch the lane is shut and the re-sourced part's days sit in "
                                         "the quote (WQ-E08d)"),
}
LANE_SPLITS = {  # new row -> (copied from, its lanes, the source row's lanes now, low, mode, high, reason)
    "E16R_US_MX_BORDER_RAIL": ("E16_US_MX_BORDER", "MX>US>rail;US>MX>rail", "MX>US>truck;US>MX>truck", 1, 5, 12,
                               "the December 2023 closure of the Eagle Pass and El Paso rail crossings: 5 days shut "
                               "plus the backlog"),
    "E18A_TAIWAN_QUARANTINE_AIR": ("E18_TAIWAN_QUARANTINE", "TW>*>air;*>TW>air", "TW>*>ocean;*>TW>ocean", 1, 3, 10,
                                   "air in the quarantine: chips still fly, with inspections and re-booking"),
}
# R20: a lane's worst case over its P50, by mode (we section 6): ocean +60 (the 2021-22 transpacific record), air
# +14 (a gateway shutdown plus backlog), truck to or from Mexico +7 (a multi-day blockade), other trucks +5, rail +15
# (the 2023 crossing closure plus backlog); never below the lane's P99
LANE_WORST = {"ocean": 60, "air": 14, "rail": 15, "truck": 5}
LANE_WORST_MX_TRUCK = 7
# R21 (D-058): the late cost stops at a ceiling of a share of the order's value (wp section 4)
LATE_CAP_ANCHORS = [
    ("late_cap_share", 0.15, "share of order value (ceiling on all delay cost per world)", "contract ceiling", "all",
     "derived", "medium", "Orgalime S2012: at the LD cap the buyer may terminate, and total compensation including "
     "LDs is capped at 15% of the price (WP-1 in docs/research/pass2-reality/wp-late-penalty.md). Sensitivities: 5% "
     "(ABB/ZVEI), 10% (centre of the sourced LD caps), 20% (Jotun's buyer-side amendment). D-058"),
    ("sale_price_per_robot", 100000.0, "USD per robot", "order value", "HUM", "simulated", "synthetic",
     "Reasoned guess inside public prices of $30k-250k (Unitree H1 $90k list, AgiBot A2 Lite $44.6k, UBTech Walker S2 "
     "about $180k, Agility Digit about $250k pilot pricing; WP-32, WP-33): build cost $64k at N=10 at a ~36% gross "
     "margin. D-058"),
    ("sale_price_per_robot", 40000.0, "USD per robot", "order value", "COB", "simulated", "synthetic",
     "Reasoned guess inside aggregator prices of UR5e $30-48k, UR10e $45-60k, FANUC CRX-10iA $38-52k (WP-34); build "
     "cost $16.9k. D-058"),
    ("sale_price_per_robot", 35000.0, "USD per robot", "order value", "AMR", "simulated", "synthetic",
     "Reasoned guess: MiR250 about $30k, or $50-80k in another catalogue; AMRs $25-150k (WP-35); build cost $15.0k. "
     "D-058"),
]


def fail(errs: list[str]) -> None:
    print("merge_worlds: stopped, nothing written")
    for e in errs:
        print("  -", e)
    sys.exit(1)


def split(v) -> list[str]:
    return [t.strip() for t in re.split(r"[;,]", str(v)) if t.strip()] if pd.notna(v) else []


def check_labels(name: str, t: pd.DataFrame, sources: set[str], errs: list[str]) -> None:
    for i, r in t.iterrows():
        k = r.get("data_kind")
        where = f"{name} row {i + 2}"
        if k not in KINDS:
            errs.append(f"{where}: data_kind {k!r}")
            continue
        if pd.isna(r.get("confidence")) or not str(r.get("confidence")).strip():
            errs.append(f"{where}: no confidence")
        refs = split(r.get("source_ref"))
        if k in ("sourced", "derived") and not refs:
            errs.append(f"{where}: {k} without a source_ref")
        for ref in refs:
            if ref not in sources and not INTERNAL_REF.match(ref):
                errs.append(f"{where}: unknown source_ref {ref}")
        if k == "simulated" and (pd.isna(r.get("note")) or not str(r.get("note")).strip()):
            errs.append(f"{where}: simulated without a written reason")


def main() -> None:
    errs: list[str] = []
    missing = [f for f in TRACKS.values() if not (STAGE / f).exists()]
    missing += [f"sources_{t}.csv" for t in ("wt", "wl", "wq", "wx") if not (STAGE / f"sources_{t}.csv").exists()]
    if missing:
        fail([f"missing {m}" for m in missing])

    old_sources = pd.read_csv(NET / "sources.csv")
    new_sources = pd.concat([pd.read_csv(STAGE / f"sources_{t}.csv") for t in ("wt", "wl", "wq", "wx")])
    dup = new_sources.source_ref[new_sources.source_ref.duplicated()].tolist()
    if dup:
        errs.append(f"source codes used twice: {dup}")
    refs = set(old_sources.source_ref) | set(new_sources.source_ref)

    parts = pd.read_csv(NET / "parts.csv")
    part_ids, families = set(parts.part_id), set(parts.family)
    sup = pd.read_csv(NET / "suppliers.csv")
    regions = set(sup.region.dropna())
    lanes = pd.read_csv(NET / "lanes.csv")

    t = {k: pd.read_csv(STAGE / f) for k, f in TRACKS.items()}
    for k, df in t.items():
        check_labels(k, df, refs, errs)

    # tariff states and events
    ev_ids = set(t["tariff_events"].event_id)
    if abs(t["tariff_states"].probability.sum() - 1) > 1e-9:
        errs.append(f"tariff state probabilities sum to {t['tariff_states'].probability.sum()}")
    for _, r in t["tariff_states"].iterrows():
        if str(r.event_rates).strip().lower() == "none":
            continue
        for item in split(r.event_rates):
            e, rate, day = item.split(":")
            if e not in ev_ids:
                errs.append(f"state {r.state_id}: unknown event {e}")
            if not (0 <= float(rate) <= 1 and 0 <= float(day) <= 365):
                errs.append(f"state {r.state_id}: {item} out of range")
    for _, r in t["tariff_events"].iterrows():
        for p in split(r.part_ids):
            if p != "*" and p not in part_ids:
                errs.append(f"tariff event {r.event_id}: unknown part {p}")

    # lanes: every lane covered, quantiles in order
    ls = t["lane_spread"]
    for _, ln in lanes.iterrows():
        hit = ls[[fnmatch(ln.origin, o) and fnmatch(ln.dest, d) and fnmatch(ln["mode"], m)
                  for o, d, m in zip(ls.origin, ls.dest, ls["mode"])]]
        if hit.empty:
            errs.append(f"lane {ln.origin}>{ln.dest}>{ln['mode']} has no spread row")
    bad_q = ls[~((ls.p10_days <= ls.p50_days) & (ls.p50_days <= ls.p90_days) & (ls.p90_days <= ls.p99_days))]
    errs += [f"lane spread row {i + 2}: quantiles out of order" for i in bad_q.index]
    errs += [f"lane spread row {i + 2}: common_share {v}" for i, v in ls.common_share.items() if not 0 <= v <= 1]
    for _, r in t["lane_events"].iterrows():
        if not 0 <= r.prob <= 1:
            errs.append(f"lane event {r.event_id}: prob {r.prob}")

    # quotes: every region x family with a site is covered
    qd = t["quote_delay"]
    pairs = set(zip(sup.region, sup.part_id.map(dict(zip(parts.part_id, parts.family)))))
    for reg, fam in sorted(p for p in pairs if isinstance(p[1], str) and p[1] not in ("robot", "module")):
        if qd[(qd.region.isin([reg, "*"])) & (qd.family.isin([fam, "*"]))].empty:
            errs.append(f"quote delay: no row for {reg} x {fam}")
    errs += [f"quote delay: unknown region {r}" for r in set(qd.region) - regions - {"*"}]
    errs += [f"quote delay: unknown family {f}" for f in set(qd.family) - families - {"*"}]
    qe = t["quote_events"].copy()
    # R11: wq's WQ-E09 holds two events (JP 0.10 and TW 0.08, drawn separately); split it in two rows
    e09 = qe[qe.event_id == "WQ-E09"].copy()
    qe.loc[qe.event_id == "WQ-E09", "regions"] = "JP"
    e09["event_id"], e09["regions"], e09["prob"] = "WQ-E09t", "TW", 0.08
    qe = pd.concat([qe, e09], ignore_index=True)
    qe = taiwan_split(qe, errs)                                    # R18
    for e, (lo, mo, hi, why) in QUOTE_DAYS.items():               # R19
        amend(qe, e, f"Days re-set to {lo}/{mo}/{hi} (D-059, R19): {why} (we section 4).", "R-053",
              delay_days_low=lo, delay_days_mode=mo, delay_days_high=hi)
    for _, r in qe.iterrows():
        for tok in re.findall(r"\b[A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+\b", str(r.part_ids_or_families)):
            if tok not in part_ids and not tok.startswith("WQ-"):
                errs.append(f"quote event {r.event_id}: unknown part {tok}")

    # R1, R5 to R8: links between events (see the comment at BY_STATE)
    states = list(t["tariff_states"].state_id)
    p_state = dict(zip(t["tariff_states"].state_id, t["tariff_states"].probability))
    le = lane_event_fixes(t["lane_events"].copy())                 # R18, R19
    ids = set(qe.event_id) | set(le.event_id)
    for k, d in BY_STATE.items():
        if set(d) != set(states):
            errs.append(f"{k}: chances by state for {sorted(d)}, tariff states are {states}")
    for k in [*BY_STATE, *EXCLUSIVE, *LINKS, *DROPPED, *RULING]:
        if k not in ids:
            errs.append(f"linked event {k} not in the event tables")
    for k, (trig, given) in LINKS.items():
        trigs = trig.split("|")
        if any(x not in ids or x in LINKS for x in trigs):
            errs.append(f"{k}: trigger {trig} must be a root event")
        if len(trigs) > 1 and len({EXCLUSIVE.get(x) for x in trigs} - {None}) != 1:
            errs.append(f"{k}: several triggers must share one exclusive group")
        if not 0 <= given <= 1:
            errs.append(f"{k}: chance given the trigger {given}")
    track0 = {**dict(zip(qe.event_id, qe.prob)), **dict(zip(le.event_id, le.prob))}
    for g in set(EXCLUSIVE.values()):
        for s in states:
            if sum(BY_STATE[e][s] if e in BY_STATE else track0[e] for e, gg in EXCLUSIVE.items() if gg == g) > 1 + 1e-9:
                errs.append(f"exclusive group {g}: chances sum above 1 in {s}")
    if errs:
        fail(errs)

    def marginal(e: str, track: dict[str, float]) -> float:
        if e in DROPPED:
            return 0.0
        if e in BY_STATE:
            return sum(p_state[s] * BY_STATE[e][s] for s in states)
        if e in LINKS:
            trig, given = LINKS[e]
            return given * sum(marginal(x, track) for x in trig.split("|"))  # several triggers are exclusive
        return track[e]

    track = {**dict(zip(qe.event_id, qe.prob)), **dict(zip(le.event_id, le.prob))}
    fmt = lambda d: ";".join(f"{s}:{v:.4f}" for s, v in d.items())
    for df in (qe, le):
        df["prob_track"] = df.prob
        df["prob"] = [round(marginal(e, track), 4) for e in df.event_id]
        df["prob_by_state"] = [fmt(BY_STATE[e]) if e in BY_STATE else "" for e in df.event_id]
        df["exclusive_group"] = df.event_id.map(EXCLUSIVE).fillna("")
        df["trigger"] = [LINKS[e][0] if e in LINKS else "" for e in df.event_id]
        df["prob_given_trigger"] = [LINKS[e][1] if e in LINKS else None for e in df.event_id]
        df["ruling"] = [f"{RULING[e]} dropped" if e in DROPPED else RULING.get(e, "") for e in df.event_id]
    lapse = marginal("WQ-E01", track) + marginal("WQ-E01e", track)
    t["quote_events"], t["lane_events"] = qe, le
    t.update(machine_readable(qe, le, t["lane_spread"], t["expedite"], part_ids, families, errs))
    if "correlations" in t:
        cor = t["correlations"][t["correlations"].kind == "lane_group"]
        t["lane_spread"] = lane_fit(t["lane_spread"], set(cor.a) | set(cor.b), errs)
    t["lane_spread"] = lane_worst(t["lane_spread"])                # R20
    t["quote_delay"] = quote_caps(t["quote_delay"], errs)          # R16, R17
    t["lateness"] = late_cap_anchors(t["lateness"], errs)          # R21
    t["expedite_surge"] = label(pd.DataFrame([SURGE]), "simulated", "R-050;WX-3",
                                "Simulated best guess, reason written: when the ocean lane of a route (origin and "
                                "destination regions) runs past its bad case, expediting on that route costs more "
                                "(air rates jump when ocean is disrupted; Matson's expedited service sells out). "
                                "Multiplier drawn uniform 1.2-1.5 per route and world, on premium and switch prices "
                                "of every option on the route; destination levers keep their price. Per route, not "
                                "per origin: with 3-7 ocean lanes per origin, 'any of them late' fired in 30-64% of "
                                "worlds. D-055, R15")
    if errs:
        fail(errs)

    OUT.mkdir(parents=True, exist_ok=True)
    for k, df in t.items():
        df.to_csv(OUT / f"{k}.csv", index=False)
    kept = old_sources[~old_sources.source_ref.isin(new_sources.source_ref)]
    pd.concat([kept, new_sources]).to_csv(NET / "sources.csv", index=False)
    print(f"merge_worlds: wrote {len(t)} tables to {OUT.relative_to(ROOT)}; "
          f"{len(new_sources)} sources; China lapse within the year {lapse:.3f} (R1)")
    for k, df in t.items():
        print(f"  {k}: {len(df)} rows, labels {df.data_kind.value_counts().to_dict()}")


def amend(df: pd.DataFrame, eid: str, note: str, ref: str, **vals) -> None:
    """Set an event row's values and say why in its note and source (D-059)."""
    m = df.event_id == eid
    if not m.any():
        raise KeyError(eid)
    for k, v in vals.items():
        df.loc[m, k] = v
    df.loc[m, "note"] = df.loc[m, "note"].fillna("").astype(str) + " " + note
    df.loc[m, "source_ref"] = [f"{r};{ref}" if isinstance(r, str) and r.strip() else ref for r in df.loc[m, "source_ref"]]


def taiwan_split(qe: pd.DataFrame, errs: list[str]) -> pd.DataFrame:
    """R18 (D-059): the Taiwan quarantine-or-blockade row becomes a quarantine and an exclusive blockade, each with its
    spillover (TAIWAN)."""
    if not {"WQ-E08b", "WQ-E08c"} <= set(qe.event_id):
        errs.append("R18: WQ-E08b or WQ-E08c missing from the quote events")
        return qe
    new = []
    for e, src in (("WQ-E08d", "WQ-E08b"), ("WQ-E08e", "WQ-E08c")):
        r = qe[qe.event_id == src].iloc[0].copy()
        r["event_id"], r["source_ref"], r["note"] = e, "R-053", ""
        new.append(r)
    qe = pd.concat([qe, pd.DataFrame(new)], ignore_index=True)
    for e, (prob, lo, mo, hi, _, desc, note) in TAIWAN.items():
        m = qe.event_id == e
        qe.loc[m, ["description", "delay_days_low", "delay_days_mode", "delay_days_high"]] = [desc, lo, mo, hi]
        if prob is not None:
            qe.loc[m, "prob"] = prob
        qe.loc[m, "note"] = note
        qe.loc[m, "source_ref"] = [r if "R-053" in str(r) else f"{r};R-053" if isinstance(r, str) and r.strip()
                                   else "R-053" for r in qe.loc[m, "source_ref"]]
    return qe


def lane_event_fixes(le: pd.DataFrame) -> pd.DataFrame:
    """R18, R19 (D-059): split rows whose modes differ in their worst case, and re-set days to the worst real cases."""
    new = []
    for e, (src, lanes, src_lanes, lo, mo, hi, why) in LANE_SPLITS.items():
        r = le[le.event_id == src].iloc[0].copy()
        r["event_id"], r["lanes"] = e, lanes
        r[["add_days_low", "add_days_mode", "add_days_high"]] = [lo, mo, hi]
        r["note"] = (f"Split from {src} (D-059, R18/R19): its {lanes.split(';')[0].split('>')[-1]} lanes, days "
                     f"{lo}/{mo}/{hi}: {why} (we section 6). Fires with {src}.")
        r["source_ref"] = f"{r['source_ref']};R-053" if isinstance(r["source_ref"], str) else "R-053"
        new.append(r)
        le.loc[le.event_id == src, "lanes"] = src_lanes
    le = pd.concat([le, pd.DataFrame(new)], ignore_index=True)
    for e, (lo, mo, hi, why) in LANE_DAYS.items():
        amend(le, e, f"Days re-set to {lo}/{mo}/{hi} (D-059, R19): {why} (we section 6).", "R-053",
              add_days_low=float(lo), add_days_mode=float(mo), add_days_high=hi)
    return le


def lane_worst(ls: pd.DataFrame) -> pd.DataFrame:
    """R20 (D-059): each lane's worst case, max(P50 + the mode's worst real added days, P99)."""
    out = ls.copy()
    add = [LANE_WORST_MX_TRUCK if m == "truck" and "MX" in (o, d) else LANE_WORST[m]
           for o, d, m in zip(ls.origin, ls.dest, ls["mode"])]
    worst = [round(max(p50 + a, p99), 1) for p50, a, p99 in zip(ls.p50_days, add, ls.p99_days)]
    out.insert(list(out.columns).index("p99_days") + 1, "max_days", worst)
    out["note"] = [f"{n} Worst case max_days = max(P50 + {a}, P99) = {w} (D-059, R20: the worst real added days "
                   f"for the mode, we section 6)." for n, a, w in zip(out.note, add, worst)]
    out["source_ref"] = [f"{r};R-053" for r in out.source_ref]
    return out


def quote_caps(qd: pd.DataFrame, errs: list[str]) -> pd.DataFrame:
    """R16, R17 (D-059): how late a quote can run (QUOTE_CAPS), and crisis-level P90s down to P90_NEW."""
    out = qd.copy()
    p90_old = out.late_days_p90.copy()
    crisis = out.late_days_p90 >= P90_CRISIS
    out.loc[crisis, "late_days_p90"] = P90_NEW
    cols = ["late_days_max", "late_days_floor", "late_days_quote_mult",
            "late_days_max_all", "late_days_floor_all", "late_days_quote_mult_all"]
    vals = []
    for _, r in out.iterrows():
        if r.family not in QUOTE_CAPS:
            errs.append(f"R16: no caps for family {r.family}")
            vals.append((None,) * 6)
            continue
        v = QUOTE_CAPS[r.family]
        if v[0] < r.late_days_p90:
            errs.append(f"R16: {r.region}/{r.family}: cap {v[0]} below the P90 {r.late_days_p90}")
        vals.append(v)
    at = list(out.columns).index("late_days_p90") + 1
    for j, c in enumerate(cols):
        out.insert(at + j, c, [v[j] for v in vals])
    notes = []
    for (_, r), old, cr in zip(out.iterrows(), p90_old, crisis):
        add = ""
        if cr:
            add += (f" P90 lowered from {old:g} to {P90_NEW} days (D-059, R17): the old tail described a 2021-type "
                    "crisis in a world with no named event and overlapped the memory squeeze WQ-E05 (wr section 4; "
                    "low confidence).")
        if pd.notna(r.late_days_floor):
            add += (f" Late days stop at min({r.late_days_max:g}, max({r.late_days_floor:g}, "
                    f"{r.late_days_quote_mult:g} x quote days)), and with events at min({r.late_days_max_all:g}, "
                    f"max({r.late_days_floor_all:g}, {r.late_days_quote_mult_all:g} x quote days)): by then a real "
                    "buyer has the part from elsewhere (D-059, R16; wr section 4, we section 7).")
        notes.append(str(r.note) + add)
    out["note"] = notes
    out["source_ref"] = [f"{s};R-051" if isinstance(s, str) and s.strip() else "R-051" for s in out.source_ref]
    return out


def late_cap_anchors(lt: pd.DataFrame, errs: list[str]) -> pd.DataFrame:
    """R21 (D-058): the ceiling's share of order value and the sale prices behind the order value."""
    cols = ["anchor", "value", "unit", "basis", "robot", "data_kind", "confidence", "note"]
    add = pd.DataFrame([dict(zip(cols, r)) for r in LATE_CAP_ANCHORS]).assign(source_ref="R-052")
    if set(add.anchor) & set(lt.anchor):
        errs.append("R21: the ceiling anchors are already in the wx track's lateness table")
    return pd.concat([lt, add[list(lt.columns)]], ignore_index=True)


def label(df: pd.DataFrame, kind: str, ref: str, note: str) -> pd.DataFrame:
    return df.assign(data_kind=kind, confidence="synthetic" if kind == "simulated" else "estimate",
                     source_ref=ref, note=note)


def lane_fit(ls: pd.DataFrame, groups: set[str], errs: list[str]) -> pd.DataFrame:
    """R14 (D-053 call 1): the group and the shifted-lognormal fit, out of each row's note into columns."""
    out = ls.copy()
    cols = {"group": [], "fit_shift": [], "fit_mu": [], "fit_sigma": []}
    for i, r in ls.iterrows():
        g = re.search(r"group (\S+?);", str(r.note))
        f = re.search(r"days = (-?[\d.]+) \+ exp\((-?[\d.]+) \+ ([\d.]+) Z\)", str(r.note))
        where = f"lane spread row {i + 2} ({r.origin}>{r.dest}>{r['mode']})"
        if not g or not f:
            errs.append(f"R14: {where}: note without the group or the fit")
            for v in cols.values():
                v.append(None)
            continue
        s, mu, sg = map(float, f.groups())
        if g.group(1) not in groups:
            errs.append(f"R14: {where}: group {g.group(1)} not in the lane-group correlations")
        for z, col in ((-Z90, "p10_days"), (0.0, "p50_days"), (Z90, "p90_days")):
            if abs(s + math.exp(mu + sg * z) - r[col]) > 0.3:
                errs.append(f"R14: {where}: fit is {s + math.exp(mu + sg * z):.2f} at {col} {r[col]}")
        if r.p10_days - s < 1.0:
            errs.append(f"R14: {where}: P10 {r.p10_days} less than 1 day above the shift {s}")
        for k, v in zip(cols, (g.group(1), s, mu, sg)):
            cols[k].append(v)
    at = list(out.columns).index("common_share") + 1
    for j, (k, v) in enumerate(cols.items()):
        out.insert(at + j, k, v)
    return out


def machine_readable(qe, le, ls, ex, part_ids, families, errs) -> dict[str, pd.DataFrame]:
    """R9 to R13 (D-052): columns and tables the pass-2 code reads instead of the tracks' notes."""
    # R9
    missing = set(le.event_id) - set(KNOWN_BEFORE_DEPARTURE)
    errs += [f"R9: no known_before_departure for {e}" for e in sorted(missing)]
    le["known_before_departure"] = le.event_id.map(KNOWN_BEFORE_DEPARTURE)
    # R10: draw columns on quote events
    missing = set(qe.event_id) - set(QUOTE_DRAW)
    errs += [f"R10: no draw rule for {e}" for e in sorted(missing)]
    for col, k in (("start_day_high", 0), ("start_lag_days", 1), ("delay_draw", 2), ("occurrence", 3)):
        qe[col] = [QUOTE_DRAW.get(e, (None,) * 4)[k] for e in qe.event_id]
    hits = pd.DataFrame(QUOTE_HITS, columns=["event_id", "regions", "countries", "targets", "hit_share",
                                             "due_day_low", "due_day_high"])
    for r in hits.itertuples():
        if r.event_id not in set(qe.event_id):
            errs.append(f"R10: hit row for unknown event {r.event_id}")
        for tok in r.targets.split(";"):
            if tok != "*" and tok not in part_ids and tok not in families:
                errs.append(f"R10: {r.event_id} targets unknown part or family {tok}")
    hits = label(hits, "simulated", "R-049", "Transcribed from the wq track's note on the event (D-052, R10)")
    # R12: correlations
    rows = []
    groups = sorted({m.group(1) for m in ls.note.str.extract(r"group (\w+)", expand=False).dropna().map(
        lambda g: re.match(r"(\w+)", g))})
    for i, a in enumerate(groups):
        for b in groups[i + 1:]:
            rho = 0.0
            if a in OCEAN_GROUPS and b in OCEAN_GROUPS:
                rho = 0.7 if {a, b} <= TRANSPACIFIC else 0.5
            elif {a, b} <= set(AIR_GROUPS):
                rho = 0.5
            elif (a in OCEAN_GROUPS and b in AIR_GROUPS) or (b in OCEAN_GROUPS and a in AIR_GROUPS):
                rho = 0.2
            elif {a, b} <= set(MX_BORDER):
                rho = 0.6
            elif {a, b} == {"US_TRUCK", "MX_US_TRUCK"}:
                rho = 0.3
            rows.append(("lane_group", a, b, rho))
    import numpy as np
    idx = {g: i for i, g in enumerate(groups)}
    corr = np.eye(len(groups))
    for _, a, b, rho in rows:
        corr[idx[a], idx[b]] = corr[idx[b], idx[a]] = rho
    if np.linalg.eigvalsh(corr).min() < -1e-9:
        errs.append("R12: lane group correlations are not a valid correlation matrix")
    rows += [("quote_" + k, g, "", v) for k, g, v in QUOTE_LOADINGS]
    corr_df = label(pd.DataFrame(rows, columns=["kind", "a", "b", "value"]), "simulated", "R-048;R-049",
                    "From the tracks' notes (wl section 4; wq 'How delays move together'); D-052, R12")
    # R13: expediting services per lane, extra cost in US$ per kg over the option's own freight
    lanes = pd.read_csv(NET / "lanes.csv")
    per_unit = lanes[lanes.cost_unit.isin(["USD/FEU", "USD/truckload"])]
    implied = per_unit.cost / per_unit.usd_per_kg  # usd_per_kg is rounded to 3 decimals, so this wobbles
    kg = float(round(implied.median(), -3))
    if (implied - kg).abs().max() > 0.05 * kg:
        errs.append(f"R13: lanes use several payloads per container or truckload: {sorted(implied.round(-2).unique())}")
        return {}
    rate = {(r.origin, r.dest, r["mode"]): r.usd_per_kg for _, r in lanes.iterrows()}
    out = []
    def kind_of(k):
        return "derived" if k == "sourced" else k
    for _, r in ex.iterrows():
        svc, base = r.to_service, dict(src=r.source_ref, kind=kind_of(r.data_kind))
        if svc in NOT_IN_MODEL:
            continue
        if r.price_unit == "USD/kg over the slower mode" or r.price_unit == "USD/kg over the ocean lane":
            pairs = [(r.origin, r.dest)]
            per_kg = lambda o, d: max(0.0, r.price)
        elif r.price_unit.startswith("%"):
            pairs = [tuple(x.split("-")) for x in re.search(r"typical: ([A-Z;-]+)", r.note).group(1).split(";")]
            per_kg = lambda o, d: r.price / 100 * rate[(o, d, "air")]
        elif "per FEU" in r.price_unit:
            pairs = [(o, r.dest) for o in r.origin.split(";")] if r.origin != "*" else []
            per_kg = lambda o, d: r.price / kg
        elif "loaded mile" in r.price_unit:
            pairs = [(r.origin, r.dest)]
            per_kg = lambda o, d: (TEAM_MILES[(o, d)] * r.price + r.min_charge_usd) / kg
        elif "per entry" in r.price_unit:
            pairs = [(o, d) for (o, d, m) in rate if d == "US" and m == "ocean"]
            for o, d in pairs:
                out.append((o, d, "ocean", svc, r.days_saved_typ, 0.0, r.price, base["kind"], base["src"]))
            continue
        else:
            errs.append(f"R13: price unit not handled: {r.price_unit}")
            continue
        mode = r.from_mode
        for o, d in pairs:
            if (o, d, mode) not in rate:
                errs.append(f"R13: {svc} on {o}>{d}>{mode}: no such lane")
                continue
            out.append((o, d, mode, svc, r.days_saved_typ, round(per_kg(o, d), 4), 0.0, base["kind"], base["src"]))
    xl = pd.DataFrame(out, columns=["origin", "dest", "mode", "service", "days_saved_typ", "extra_usd_per_kg",
                                    "extra_usd_per_entry", "data_kind", "source_ref"])
    xl["confidence"] = xl.data_kind.map({"derived": "estimate", "simulated": "synthetic"})
    xl["note"] = (f"From expedite.csv, converted to US$ per kg at {kg:,.0f} kg per container or truckload "
                  "(lanes.csv) and the lane's air rate; D-052, R13")
    return {"quote_event_hits": hits, "correlations": corr_df, "expedite_lanes": xl}


if __name__ == "__main__":
    main()
