"""Build the report's web page: report/talk/index.html from report/talk/template.html.

Run:  python3 report/talk/build_talk.py

The page is one self-contained HTML file. This script collects the numbers its visuals draw from the
project's data and saved runs, checks the figures quoted in the page's text against them, and writes
them into the template as one JSON object (DATA). Names and colours follow the paper: Model 1 orange,
Model 2 blue. Each part of the page fits one screen; the words to say are in report/talk/script.md.
"""
from __future__ import annotations

import csv
import json
import re
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
import build_report as br  # noqa: E402  the paper's figure code: map places, lanes, land outline

S = 4.2                                   # map units per degree of latitude
KX = S * math.cos(math.radians(30))       # equirectangular, true to scale at 30 N
SEAM = -25.0                              # longitudes west of 25 W are drawn east of Asia


def xy(lat, lon):
    return round((lon + (360 if lon < SEAM else 0) - SEAM) * KX, 1), round((85 - lat) * S, 1)


def rows(path):
    with open(ROOT / path, newline="") as f:
        return list(csv.DictReader(f))


def land_path():
    d = json.loads((ROOT / "data/maps/ne_110m_land.geojson").read_text())
    out = []
    for f in d["features"]:
        g = f["geometry"]
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            for ring in poly:
                if max(p[1] for p in ring) < -60:
                    continue                                     # Antarctica is below every frame
                shift = 360 if sum(p[0] for p in ring) / len(ring) < SEAM else 0
                pts, last = [], None
                for lon, lat in ring:
                    x, y = (lon + shift - SEAM) * KX, (85 - lat) * S
                    if last and abs(x - last[0]) + abs(y - last[1]) < 1.2:
                        continue
                    pts.append(f"{x:.0f},{y:.0f}")
                    last = (x, y)
                if len(pts) > 2:
                    out.append("M" + "L".join(pts) + "Z")
    return "".join(out)


def network():
    sup = rows("data/network/suppliers.csv")
    out = [r for r in sup if not r["company"].startswith("Own plant")]
    counts = dict(offers=len(out), companies=len({r["company"] for r in out}),
                  countries=len({r["country"] for r in out}), parts=len(rows("data/network/parts.csv")),
                  lanes=len(rows("data/network/lanes.csv")))
    sites = sorted({xy(float(r["lat"]), float(r["lon"])) for r in out})
    return counts, [list(s) for s in sites]


def plans():
    """The humanoid's lanes under each model, grouped as in the paper's route map."""
    m1, m2 = br._map_lanes()
    coords = br._site_coords()
    px, py = xy(*br.MAP_PLANT)
    frame_x = (99 - SEAM) * KX                     # the Pacific frame starts at 99 E and is 700 wide

    def place_of(site):
        lat, lon = coords[site]
        if lon < 0 and abs(lat - br.MAP_PLANT[0]) + abs(lon - br.MAP_PLANT[1]) < 1:
            return "plant"
        if -30 < lon < 40:
            return "Germany"
        return min(br.MAP_PLACES, key=lambda p: abs(p[1] - lat) + abs(p[2] - lon))[0]

    lift = {("Ningbo", "both"): 108, ("Ningbo", "m2"): 120, ("Nanchang", "m2"): 100, ("Taipei", "both"): 90,
            ("Shenzhen, Huizhou", "both"): 80, ("Shenzhen, Huizhou", "m1"): 70, ("Shenzhen, Huizhou", "m2"): 89,
            ("Bac Ninh", "m1"): 74}
    days = {"air": 5.5, "ocean": 33.5, "truck": 5}
    groups = {}
    for site, mode in m1 | m2:
        cat = "both" if (site, mode) in m1 and (site, mode) in m2 else "m1" if (site, mode) in m1 else "m2"
        groups.setdefault((place_of(site), mode, cat), []).append(site)
    lanes = []
    for (place, mode, cat), sites in sorted(groups.items()):
        if place == "plant":
            continue
        if place == "Germany":
            x0, y0, rise = frame_x + 702, (85 - 59) * S + 20, 14
        else:
            p = next(p for p in br.MAP_PLACES if p[0] == place)
            x0, y0 = xy(p[1], p[2])
            rise = 26 if mode == "ocean" else 18 if mode == "truck" else lift[(place, cat)]
        mx, my = (x0 + px) / 2, (y0 + py) / 2 - rise
        lanes.append(dict(place=place, mode=mode, cat=cat, days=days[mode], n=len(sites),
                          d=f"M{x0:.1f},{y0:.1f} Q{mx:.1f},{my:.1f} {px:.1f},{py:.1f}"))
    places = []
    for name, lat, lon, dx, dy, anchor in br.MAP_PLACES:
        cats = {c for (pl, _, c) in groups if pl == name}
        x, y = xy(lat, lon)
        places.append(dict(name=name, x=x, y=y, dx=dx, dy=dy, anchor=anchor, cats=sorted(cats)))
    swaps = [dict(part=p, m1=l1, m2=l2) for p, _, l1, _, l2 in br.MAP_SWAPS]
    assert sum(l["n"] for l in lanes if l["cat"] in ("m1", "both")) == 8      # 9 makers less the Bay Area one
    return dict(lanes=lanes, places=places, swaps=swaps, plant=[px, py],
                frame=[round(frame_x, 1), round((85 - 62) * S, 1), 700, 280])


NAMES = {"STRUCT": "Structure parts, San Francisco", "FRAME": "Frame", "FT-SENS": "Force sensors, Ningbo",
         "HARNESS": "Wiring harness, Florida", "BATT-PACK": "Battery, Huizhou", "HAND": "Hands, Shenzhen",
         "COMPUTE": "Compute, Taipei", "ACT-ROT": "Rotary actuators, Shenzhen",
         "ACT-LIN": "Linear actuators, Germany", "HUM-TORSO": "Torso", "HUM-ARM": "Arms", "HUM-LEG": "Legs",
         "SENSOR-HEAD": "Head camera, Vietnam", "HUM-HEAD": "Head", "ROBOT-HUM": "Final assembly"}


def gantt():
    """Model 1's humanoid schedule: each maker's lead time, its transit, and the plant's work."""
    run = "results/pass1/HUM-N10-D144-B800000-20261205-142939"
    transit = {}
    for r in rows(f"{run}/shipments.csv"):
        if r["mode"] != "internal":
            transit[r["part"]] = (r["mode"], float(r["days"]))
    out = []
    for r in rows(f"{run}/timeline.csv"):
        own = ".OWN." in r["choice"]
        mode, days = transit.get(r["part"], (None, 0))
        out.append(dict(code=r["part"], name=NAMES[r["part"]], own=own, start=float(r["start"]), ready=float(r["ready"]),
                        mode=mode, transit=days, critical=r["critical"] == "yes"))
    assert out[-1]["ready"] == 142.5
    return out


PARTS = [("SENSOR-HEAD", "camera", "Head camera"), ("ACT-ROT", "rotary", "Rotary actuators"),
         ("FT-SENS", "force", "Force sensors"), ("HAND", "hands", "Hands"), ("ACT-LIN", "linear", "Linear actuators"),
         ("COMPUTE", "compute", "Compute"), ("BATT-PACK", "battery", "Battery"), ("HARNESS", "harness", "Wiring harness"),
         ("STRUCT", "structure", "Structure parts")]
KEPT = {"HAND.HITBOT.SHENZHEN": "Hitbot, Shenzhen", "FT-SENS.KELI.NINGBO": "Keli, Ningbo",
        "COMPUTE.ADVANTECH.TW": "Advantech, Taipei", "HARNESS.CLOOM.MEDLEY": "Cloom, Medley, Florida",
        "STRUCT.FICTIV.SAN-FRANCISCO": "Fictiv, San Francisco"}


def parts():
    """The humanoid's nine purchased parts: maker under each model, and Model 1's lead time and transit."""
    assert set(KEPT) == br.MAP_SHARED
    run = "results/pass1/HUM-N10-D144-B800000-20261205-142939"
    lead = {r["part"]: float(r["ready"]) - float(r["start"]) for r in rows(f"{run}/timeline.csv")}
    ship = {r["part"]: (r["mode"], float(r["days"])) for r in rows(f"{run}/shipments.csv") if r["mode"] != "internal"}
    swap = {s1.split(".")[0]: (l1.replace(" (sea)", ""), l2) for _, s1, l1, _, l2 in br.MAP_SWAPS}
    kept = {s_.split(".")[0]: label for s_, label in KEPT.items()}
    out = []
    for code, key, name in PARTS:
        m1, m2 = swap[code] if code in swap else (kept[code], kept[code])
        mode, days = ship[code]
        out.append(dict(key=key, name=name, m1=m1, m2=m2, changed=code in swap, lead=round(lead[code], 1),
                        mode=mode, transit=days))
    assert sum(p["changed"] for p in out) == 4 and len(out) == 9
    head = next(p for p in out if p["key"] == "camera")
    assert (head["lead"], head["transit"], head["mode"]) == (126.0, 5.5, "air")
    return out


def tariffs():
    run = ROOT / "results/pass2/runs/HUM-N10-D144-B800000-psi279.45-20261205-025529"
    plan = json.loads((run / "plan.json").read_text())
    comp = json.loads((run / "comparisons.json").read_text())
    m2 = plan["Z_by_state"]
    over = comp["pass1"]["over_budget"]
    why = comp["robust"][0]["why_text"]                  # Model 1's plan cost in each state is quoted there
    m1 = {w: float(why.split(f"in {w}")[0].split("$")[-1].replace(",", "").strip()) for w in m2}
    names = {"W0": "No change", "W1": "China deal", "W2": "Base case", "W3": "Robot-parts duty",
             "W4": "Truce lapses", "W5": "Escalation"}
    out = []
    for r in rows("data/network/inputs/worlds/tariff_states.csv"):
        w = r["state_id"]
        out.append(dict(id=w, name=names[w], p=float(r["probability"]), m1=round(m1[w]), m2=round(m2[w]), what=OUTLOOK[w]))
        assert (m1[w] > 800000) == (w in over)
    assert out[0]["m1"] == 778482 and out[-1]["m1"] == 914236 and out[0]["m2"] == 697618 and out[-1]["m2"] == 783478
    return out


PART_NAME = {"SENSOR-HEAD": "Head camera", "ACT-ROT": "Rotary actuators", "FT-SENS": "Force sensors", "HAND": "Hands",
             "ACT-LIN": "Linear actuators", "COMPUTE": "Compute", "BATT-PACK": "Battery", "HARNESS": "Wiring harness",
             "STRUCT": "Structure parts"}
# the humanoid's recipe at the plant (data/network/bom.csv): each plant step and the parts it joins
JOINS = {"FRAME": ["STRUCT"], "HUM-HEAD": ["SENSOR-HEAD", "FRAME"],
         "HUM-TORSO": ["ACT-ROT", "BATT-PACK", "COMPUTE", "HARNESS", "FRAME"],
         "HUM-ARM": ["ACT-ROT", "ACT-LIN", "FT-SENS", "FRAME"], "HUM-LEG": ["ACT-ROT", "ACT-LIN", "FT-SENS", "FRAME"],
         "ROBOT-HUM": ["HUM-HEAD", "HUM-TORSO", "HUM-ARM", "HUM-LEG", "HAND"]}
SITE = {"SENSOR-HEAD.ORBBEC.BAC-NINH": "Orbbec, Vietnam", "SENSOR-HEAD.ROBOSENSE.SHENZHEN": "RoboSense, Shenzhen",
        "ACT-ROT.LEADSHINE.SHENZHEN": "Leadshine, Shenzhen", "ACT-ROT.CUBEMARS.NANCHANG": "CubeMars, Nanchang",
        "COMPUTE.ADVANTECH.TW": "Advantech, Taipei", "FT-SENS.KELI.NINGBO": "Keli, Ningbo",
        "HARNESS.CLOOM.MEDLEY": "Cloom, Florida", "STRUCT.FICTIV.SAN-FRANCISCO": "Fictiv, San Francisco",
        "ACT-LIN.SCHAEFFLER.HERZOGENAURACH": "Schaeffler, Germany", "ACT-LIN.SHUANGLIN.NINGBO": "Shuanglin, Ningbo",
        "HAND.HITBOT.SHENZHEN": "Hitbot, Shenzhen", "BATT-PACK.EVE.HUIZHOU": "EVE, Huizhou",
        "BATT-PACK.BAK.CN": "BAK, Shenzhen"}


def wq(vals, wts, k):
    """Weighted quantile k."""
    s = sorted(zip(vals, wts))
    tot, acc = sum(wts), 0.0
    for v, w in s:
        acc += w
        if acc >= k * tot - 1e-12:
            return v
    return s[-1][0]


def draws():
    """Per-future numbers for the humanoid (results/pass2/talk-draws.json, written by draw_talk_data.py, D-081)."""
    d = json.loads((ROOT / "results/pass2/talk-draws.json").read_text())
    w = d["weights"]
    dots = lambda vals: [round(wq(vals, w, (i + 0.5) / 100), 2) for i in range(100)]   # 100 evenly spaced futures
    dist = dict(sea=dict(quoted=d["sea"]["quoted"], dots=dots(d["sea"]["days"])),
                air=dict(quoted=d["air"]["quoted"], dots=dots(d["air"]["days"])),
                lead=dict(quoted=d["lead"]["quoted"], dots=dots(d["lead"]["days"]),
                          on_time=round(sum(q for v, q in zip(d["lead"]["days"], w) if v <= d["lead"]["quoted"] + 1e-9), 3)),
                ready=dict(quoted=d["m1"]["ready_quoted"], dots=dots(d["m1"]["ready"])))
    assert dist["ready"]["quoted"] == 142.5 and d["m2"]["ready_quoted"] == 159.5
    # the cost of each plan in every future, as shares of futures per $10,000
    bins = list(range(720000, 1040001, 10000))
    hist = {}
    for k in ("m1", "m2"):
        h = [0.0] * (len(bins) - 1)
        for c, q in zip(d[k]["cost"], w):
            h[min(max(int((c - bins[0]) // 10000), 0), len(h) - 1)] += q / sum(w)
        hist[k] = [round(x, 4) for x in h]
        assert min(d[k]["cost"]) >= bins[0] and max(d[k]["cost"]) <= bins[-1]
    cost = dict(lo=bins[0], step=10000, m1=hist["m1"], m2=hist["m2"],
                mean=[round(d["m1"]["expected_cost"]), round(d["m2"]["expected_cost"])], paper=778482)
    # each plan's nine purchased parts: supplier, mode, quoted days and their spread over the futures
    plan = {}
    for k in ("m1", "m2"):
        rows_ = []
        for code, name in PART_NAME.items():
            b = d[k]["bought"][code]
            rows_.append(dict(code=code, name=name, site=SITE[b["site"]], mode=b["mode"], lead=round(b["lead"], 1),
                              days=b["days"], lead_q=b["lead_q"], days_q=b["days_q"]))
        r = d[k]["ready"]
        plan[k] = dict(parts=rows_, cost=round(d[k]["z_state"]["W0"]), ready=d[k]["ready_quoted"],
                       ready_q=[round(wq(r, w, x), 1) for x in (0.1, 0.5, 0.9)])
    cands = {c: d["candidates"][c]["sites"] for c in PART_NAME}
    return dist, cost, plan, cands


ROBOT_NAME = {"HUM": "Humanoid", "COB": "Collaborative arm", "AMR": "Mobile robot"}
TREE_PART = {"HUM": PART_NAME,
             "COB": {"ACT-ROT": "Rotary actuators", "HARNESS": "Wiring harness", "STRUCT": "Structure parts",
                     "FT-SENS": "Force sensor", "PCBA": "Circuit boards", "COMPUTE": "Compute"},
             "AMR": {"DRIVE-UNIT": "Drive units", "CASTER": "Casters", "HARNESS": "Wiring harness", "FRAME": "Frame",
                     "SENSOR-HEAD": "Sensor unit", "BATT-PACK": "Battery", "PCBA": "Circuit boards", "COMPUTE": "Compute"}}
TREE_STEP = {"FRAME": "Frame", "HUM-HEAD": "Head", "HUM-TORSO": "Torso", "HUM-ARM": "Arms", "HUM-LEG": "Legs",
             "COB-ARM": "Arm", "COB-WRIST": "Wrist", "COB-CTRL": "Control box", "COB-PENDANT": "Pendant",
             "AMR-BASE": "Base", "AMR-MAST": "Mast", "AMR-POWER": "Power", "AMR-CTRL": "Controls"}
TREE_SITE = dict(SITE, **{"ACT-ROT.CUBEMARS.NANCHANG": "CubeMars, Nanchang", "FT-SENS.KUNWEI.CHANGZHOU": "Kunwei, Changzhou",
                          "PCBA.PCBCART.SAMUT-PRAKAN": "PCBCart, Thailand", "COMPUTE.AAEON.TW": "AAEON, Taipei",
                          "DRIVE-UNIT.ZLTECH.SHENZHEN": "ZLTECH, Shenzhen", "CASTER.CARSUN.DONGGUAN": "Carsun, Dongguan",
                          "FRAME.YIJIN.SHENZHEN": "Yijin, Shenzhen", "PCBA.PCBWAY.SHENZHEN": "PCBWay, Shenzhen", "PCBA.JLCPCB.ZHUHAI": "JLCPCB, Zhuhai",
                          "SOC.NVIDIA-ORIN.SANTA-CLARA": "NVIDIA, Santa Clara", "CHIP.GIGADEVICE.BEIJING": "GigaDevice, Beijing",
                          "POWER-SEMI.NCE-POWER.WUXI": "NCE Power, Wuxi"})
INPUT_TITLE = {"HUM": {"sea": "Rotary actuators by sea, Shenzhen to the plant: days", "air": "Head camera by air, Vietnam to the plant: days",
                       "lead": "Head camera supplier's lead time: days"},
               "COB": {"air": "Compute by air, Taipei to the plant: days", "lead": "SoC modules supplier's lead time (NVIDIA, Santa Clara): days"},
               "AMR": {"sea": "Drive units by sea, Shenzhen to the plant: days", "air": "Compute by air, Taipei to the plant: days",
                       "lead": "Chip supplier's lead time (GigaDevice, Beijing): days"}}
INPUT_LANE = {"HUM": {"sea": "CN", "air": "SEA"}, "COB": {"air": "TW"}, "AMR": {"sea": "CN", "air": "TW"}}
CHAIN = {"HUM": ["head camera", "rotary actuators", "linear actuators"], "COB": ["SoC modules", "force sensor", "rotary actuators"],
         "AMR": ["chips", "battery", "drive units"]}               # three inputs drawn in the ready-day pop-up
SUB_NAME = {"SOC": "SoC modules", "PCBA": "circuit boards", "CHIP": "chips", "POWER-SEMI": "power chips"}


def trees():
    """Each robot's assembly tree with Model 1's choices (results/pass2/talk-trees.json, from draw_talk_trees.py, D-083)."""
    d = json.loads((ROOT / "results/pass2/talk-trees.json").read_text())
    out = {}
    for r, v in d.items():
        names = TREE_PART[r]
        parts_ = [dict(code=p["code"], name=names[p["code"]], site=TREE_SITE[p["site"]["id"]], mode=p["mode"],
                       days=p["days"], lead=p["made"], lead_q=p["made_q"], days_q=p["days_q"], into=p["into"],
                       cands=p["cands"], built=[[SUB_NAME[c], TREE_SITE[s]] for c, s in p.get("from", [])])
                  for p in v["parts"]]
        assert {p["code"] for p in parts_} == set(names), r
        steps = {k: dict(name=TREE_STEP[k], inputs=i) for k, i in v["steps"].items() if k != v["robot_part"]}
        out[r] = dict(name=ROBOT_NAME[r], deadline=v["deadline"], budget=v["budget"], ready=v["ready"],
                      ready_q=v["ready_q"], root=v["robot_part"], top=v["steps"][v["robot_part"]], steps=steps, parts=parts_)
    # the humanoid's tree is the one the rest of the page uses (talk-draws.json): same supplier, same spreads
    hum = {p["code"]: p for p in out["HUM"]["parts"]}
    for p in json.loads((ROOT / "results/pass2/talk-draws.json").read_text())["m1"]["bought"].items():
        assert hum[p[0]]["lead_q"] == p[1]["lead_q"] and hum[p[0]]["days_q"] == p[1]["days_q"], p[0]
    return out


def landed():
    """The humanoid's rotary actuators (Leadshine, Shenzhen, by sea) in Model 1's plan: landed cost per robot, line by line.
    Price, fees, freight, insurance and capital from the pass-1 run's landed_cost.csv; duties from the model's rates."""
    run = "results/pass1/HUM-N10-D144-B800000-20261205-142939"
    lc = rows(f"{run}/landed_cost.csv")
    mine = lambda comp, key: sum(float(r["usd"]) for r in lc if r["component"] == comp and key in r["detail"])
    t = json.loads((ROOT / "results/pass2/talk-trees.json").read_text())["HUM"]["landed"]
    price = mine("making", "ACT-ROT.LEADSHINE")
    units = price / t["vhat"]
    duty = {k: v * price for k, v in t["programs"].items()}
    fees = dict(processing=mine("mpf", "ACT-ROT.LEADSHINE"), harbor=mine("hmf", "ACT-ROT"),
                broker=mine("broker", "ACT-ROT.LEADSHINE"), bond=mine("bond", "ACT-ROT.LEADSHINE"),
                drayage=mine("drayage", "ACT-ROT.LEADSHINE"))
    move = dict(freight=mine("freight", "ACT-ROT"), insurance=mine("insurance", "ACT-ROT"),
                capital=mine("carrying", "ACT-ROT"))
    n = 10
    out = dict(units=round(units / n, 1), unit_price=t["vhat"], price=price / n, theta=t["theta"],
               duty={k: round(v / n, 2) for k, v in duty.items()}, fees={k: round(v / n, 2) for k, v in fees.items()},
               move={k: round(v / n, 2) for k, v in move.items()}, days=t["days"])
    total = out["price"] + sum(out["duty"].values()) + sum(out["fees"].values()) + sum(out["move"].values())
    out["total"] = round(total, 2)
    assert round(units) == 140 and round(sum(out["duty"].values())) == 3780 and round(total) == 14346, (units, total)
    return out


PASS1 = {"HUM": "results/pass1/HUM-N10-D144-B800000-20261205-142939", "COB": "results/pass1/COB-N10-D78-B250000-20261205-142940",
         "AMR": "results/pass1/AMR-N10-D100-B250000-20261205-142940"}
DRAWS = {"HUM": "results/pass2/talk-draws.json", "COB": "results/pass2/talk-draws-COB.json", "AMR": "results/pass2/talk-draws-AMR.json"}
STATE_NAME = {"W0": "No change", "W1": "China deal", "W2": "Base case", "W3": "Robot-parts duty", "W4": "Truce lapses",
              "W5": "Escalation"}


def site_xy():
    return {r["node_id"]: (float(r["lat"]), float(r["lon"])) for r in rows("data/network/suppliers.csv")}


def robot_results(r):
    """Everything the results screens draw for one robot's order of ten (D-084): both plans' parts, costs, ready days,
    cost by tariff outlook, cost in every future, Model 1's schedule, and the routes on the map."""
    d = json.loads((ROOT / DRAWS[r]).read_text())
    w = d["weights"]
    tr = json.loads((ROOT / "results/pass2/talk-trees.json").read_text())[r]
    names = TREE_PART[r]
    out = dict(robot=r, name=ROBOT_NAME[r], deadline=tr["deadline"], budget=tr["budget"])
    # both plans; for a part a supplier builds from parts we buy (path C), the supplier of the boards inside it
    # (a second-tier change: the cobot's Model 2 buys its compute's boards in Zhuhai, not Thailand, D-086)
    run2 = json.loads((ROOT / "results/pass2/runs" / d["run"] / "plan.json").read_text())
    feeds = {"m1": [(x["from"], x["to"]) for x in rows(f"{PASS1[r]}/shipments.csv")],
             "m2": [(x["src"], x["dst"]) for x in run2["lanes"]]}
    plan = {}
    for k in ("m1", "m2"):
        parts_ = []
        for code in names:
            b = d[k]["bought"][code]
            src = next(f for f, t in feeds[k] if f.split("|")[0] == b["site"] and t.split(".")[0] in TREE_STEP | {"ROBOT-" + r: 1}) \
                if b.get("path") == "C" else None
            boards = sorted({TREE_SITE[f.split("|")[0]] for f, t in feeds[k] if t == src and f.startswith("PCBA.")}) if src else []
            parts_.append(dict(code=code, name=names[code], site=TREE_SITE[b["site"]], path=b.get("path", "T"), boards=boards,
                               mode=b["mode"], lead=round(b["lead"], 1),
                               days=b["days"], lead_q=b["lead_q"], days_q=b["days_q"]))
        rr = d[k]["ready"]
        plan[k] = dict(parts=parts_, cost=round(d[k]["z_state"]["W0"]), ready=d[k]["ready_quoted"],
                       ready_q=[round(wq(rr, w, x), 1) for x in (0.1, 0.5, 0.9)], expected=round(d[k]["expected_cost"]),
                       p_late=round(100 * d[k]["p_late"], 1))
    out["plan"] = plan
    # cost by tariff outlook
    out["tariffs"] = [dict(id=x["state_id"], name=STATE_NAME[x["state_id"]], p=float(x["probability"]),
                           m1=round(d["m1"]["z_state"][x["state_id"]]), m2=round(d["m2"]["z_state"][x["state_id"]]),
                           what=OUTLOOK[x["state_id"]]) for x in rows("data/network/inputs/worlds/tariff_states.csv")]
    # cost in every future: shares per bin, bins sized to the robot
    allc = d["m1"]["cost"] + d["m2"]["cost"]
    step = 10000 if r == "HUM" else 2000
    lo = (min(allc) // step) * step
    if r == "HUM":
        lo = 720000
    nb = int((max(allc) - lo) // step) + 1
    hist = {}
    for k in ("m1", "m2"):
        h = [0.0] * nb
        for c, q in zip(d[k]["cost"], w):
            h[min(int((c - lo) // step), nb - 1)] += q / sum(w)
        hist[k] = [round(x, 4) for x in h]
    out["cost"] = dict(lo=lo, step=step, m1=hist["m1"], m2=hist["m2"],
                       mean=[round(d["m1"]["expected_cost"]), round(d["m2"]["expected_cost"])], paper=plan["m1"]["cost"])
    # Model 1's schedule, by choice (a part can come from two suppliers), with each step's inputs
    run = PASS1[r]
    ship = rows(f"{run}/shipments.csv")
    joins, tin = {}, {}
    for x in ship:
        joins.setdefault(x["to"], []).append(x["from"])
        tin.setdefault(x["to"], {})[x["from"]] = float(x["days"] or 0)   # transit on this route (a part can ship two ways)
    xy_ = site_xy()
    gantt_ = []
    for x in rows(f"{run}/timeline.csv"):
        c = x["choice"]
        own = ".OWN." in c
        node = c.split("|")[0]
        legs = [y for y in ship if y["from"] == c and y["mode"] != "internal"]
        mode, days = (legs[0]["mode"], float(legs[0]["days"])) if legs else (None, 0)
        part = x["part"]
        if own:
            label = TREE_STEP.get(part, "Final assembly")
        else:
            city = TREE_SITE.get(node, node).split(", ")[-1]
            label = f"{names.get(part, (lambda s: s[0].upper() + s[1:])(SUB_NAME.get(part, part)))}, {city}"
        gantt_.append(dict(code=c, name=label, own=own, start=float(x["start"]), ready=float(x["ready"]), mode=mode,
                           transit=days, critical=x["critical"] == "yes", inputs=sorted(set(joins.get(c, []))), tin=tin.get(c, {})))
    assert abs(gantt_[-1]["ready"] - tr["ready"]) < 0.05, (r, gantt_[-1]["ready"])
    out["gantt"] = gantt_
    # what can go wrong (4.2): inputs on the robot's slowest chain, as 100 evenly spaced futures (D-085)
    dots = lambda vals: [round(wq(vals, w, (i + 0.5) / 100), 2) for i in range(100)]
    dist = {}
    for key in ("sea", "air", "lead"):
        if key in d:
            x = dict(quoted=d[key]["quoted"], dots=dots(d[key]["days"]), title=INPUT_TITLE[r][key])
            if key == "lead":
                x["on_time"] = round(sum(q for v, q in zip(d[key]["days"], w) if v <= d[key]["quoted"] + 1e-9), 3)
            else:
                x["lane"] = lane_fit(INPUT_LANE[r][key], "ocean" if key == "sea" else "air")
            dist[key] = x
    dist["ready"] = dict(quoted=d["m1"]["ready_quoted"], dots=dots(d["m1"]["ready"]), deadline=tr["deadline"], chain=CHAIN[r])
    out["dist"] = dist
    out["steps"] = speed_steps(r)
    out["sweep"] = sweep(r)
    # the routes on the map: each purchased part's supplier, by plan, into the plant
    px, py = xy(*br.MAP_PLANT)
    groups = {}
    for k in ("m1", "m2"):
        for code in names:
            b = d[k]["bought"][code]
            lat, lon = xy_[b["site"]]
            if abs(lat - br.MAP_PLANT[0]) + abs(lon - br.MAP_PLANT[1]) < 1.5:
                continue                                     # made in the Bay Area: no route to draw
            groups.setdefault((b["site"], b["mode"]), set()).add(k)
    places = []                                              # supplier sites within 3 degrees share a label
    for (site, mode) in groups:
        lat, lon = xy_[site]
        city = TREE_SITE[site].split(", ")[-1]
        pl = next((p for p in places if abs(p["lat"] - lat) + abs(p["lon"] - lon) < 3), None)
        if pl is None:
            places.append(dict(lat=lat, lon=lon, names=[city], cats=set()))
        elif city not in pl["names"]:
            pl["names"].append(city)
    lanes_ = []
    for (site, mode), ks in sorted(groups.items()):
        cat = "both" if len(ks) == 2 else next(iter(ks))
        lat, lon = xy_[site]
        pl = next(p for p in places if abs(p["lat"] - lat) + abs(p["lon"] - lon) < 3)
        pl["cats"].add(cat)
        x0, y0 = xy(lat, lon)
        if lon < 0 and lon > br.MAP_PLANT[1]:
            rise = 30                                        # east of the plant: across the US
        else:
            rise = 26 if mode == "ocean" else {"both": 80, "m1": 68, "m2": 92}[cat]
        mx, my = (x0 + px) / 2, (y0 + py) / 2 - rise
        lanes_.append(dict(mode=mode, cat=cat, days=dict(air=5.5, ocean=33.5, truck=5).get(mode, 5), n=1,
                           d=f"M{x0:.1f},{y0:.1f} Q{mx:.1f},{my:.1f} {px:.1f},{py:.1f}"))
    out["map"] = dict(lanes=lanes_, places=[dict(name=", ".join(p["names"]), x=xy(p["lat"], p["lon"])[0],
                                                 y=xy(p["lat"], p["lon"])[1], cats=sorted(p["cats"]),
                                                 east=p["lon"] < 0) for p in places])
    return out


def speed_steps(robot="HUM"):
    """A robot's cheapest plan by deadline (results/pass1/milestone1-cases/cases.json): for each point of the
    cost-of-speed curve, the parts whose supplier differs from the next slower point."""
    rows_ = json.loads((ROOT / "results/pass1/milestone1-cases/cases.json").read_text())["curves"][robot]
    name = (lambda p: PART_NAME.get(p, "Compute")) if robot == "HUM" else \
        (lambda p: TREE_PART[robot].get(p) or (lambda t: t[0].upper() + t[1:])(SUB_NAME.get(p, p)))
    pts, out = [], []
    for r in rows_:
        if not pts or (round(r["cost"]), r["ready"]) != pts[-1][0]:
            pts.append([(round(r["cost"]), r["ready"]), []])
        pts[-1][1] += r["changes"]
    for i, ((cost, ready), _) in enumerate(pts):
        if i + 1 == len(pts):
            out.append(dict(ready=ready, cost=cost, parts=[]))
            continue
        first, last = {}, {}
        for ch in pts[i + 1][1]:                       # the changes on the way to the next slower point
            part = ch[1:].split(".")[0]
            if ch[0] == "-":
                first.setdefault(part, ch[1:])
            else:
                last[part] = ch[1:]
        moved = sorted({p for p in set(first) | set(last) if first.get(p) != last.get(p)})
        names = sorted({name(p) for p in moved})
        out.append(dict(ready=ready, cost=cost, parts=names))
    if robot == "HUM":
        assert [o["ready"] for o in out] == [87.5, 103.5, 131.5, 142.5, 159.5, 185.5, 200.0], [o["ready"] for o in out]
    return out


SWEEP = {"HUM": "results/pass2/sweeps/HUM-N10-D144-B800000-psi279.45-20261205-030709",
         "COB": "results/pass2/sweeps/COB-N10-D78-B250000-psi96.95-20261205-051118",
         "AMR": "results/pass2/sweeps/AMR-N10-D100-B250000-psi65.75-20261205-032851"}
BASE_PSI = {"HUM": 279.45, "COB": 96.95, "AMR": 65.75}           # the base-case late cost per robot-day
CAP = {"HUM": 150000, "COB": 60000, "AMR": 52500}               # the ceiling on late cost for the order (sweep summary.md)


def sweep(robot):
    """Model 2 re-solved as the cost of a late day rises (the saved sweeps, in sample): mean days late at each price
    from $4 to $3,500 per robot-day, where the plan's behaviour changes, and what each range costs (D-085)."""
    rs = [r for r in rows(f"{SWEEP[robot]}/sweep.csv") if r["psi_per_robot"]]
    cap = int(re.search(r"ceiling of \$([\d,]+)", (ROOT / SWEEP[robot] / "summary.md").read_text()).group(1).replace(",", ""))
    assert cap == CAP[robot], (robot, cap)
    pts = [[float(r["psi_per_robot"]), round(float(r["late_mean"]), 2)] for r in rs if 4 <= float(r["psi_per_robot"]) <= 3500]
    first = {float(r["psi_per_robot"]): float(r["first_cost"]) for r in rs}
    if robot == "HUM":
        edges = [(75 * 100) ** 0.5, (279.45 * 730.32) ** 0.5]
        info = [["Cheapest plan", "88 days late"], ["Buys speed", "+$51,000, 26 days late"], ["Pays the cap", "cheapest plan returns"]]
        assert pts[:3] == [[5.0, 88.36], [10.0, 87.53], [15.0, 87.53]] and pts[-1] == [2921.28, 99.17], pts
    else:
        # the first big drop in lateness: below it the cheapest plan, above it the plan buys speed and keeps it
        i = next(i for i in range(1, len(pts)) if pts[i][1] < 0.5 * pts[i - 1][1])
        edges = [(pts[i - 1][0] * pts[i][0]) ** 0.5]
        assert all(y < 0.5 * pts[i - 1][1] for _, y in pts[i:]), (robot, pts)   # the cheapest plan never returns
        extra = first[BASE_PSI[robot]] - min(first.values())
        late0 = sum(y for _, y in pts[:i]) / i
        late1 = next(y for v, y in pts if abs(v - BASE_PSI[robot]) < 0.01)
        info = [["Cheapest plan", f"{round(late0)} days late"], ["Buys speed", f"+${round(extra, -2):,.0f}, {round(late1)} days late"]]
    extra = round(first[BASE_PSI[robot]] - min(first.values()), -2)   # what the base-case plan pays for speed
    return dict(points=pts, base=BASE_PSI[robot], cap=CAP[robot], extra=extra, edges=[round(e, 2) for e in edges], info=info)


# what each kind of input value rests on (data/network/provenance.csv notes; paper Section 5 and Table E.1)
PROV_NOTES = {
    "All 6,023 values": ["Public sources: catalogues, tariff schedules, freight indices", "Computed from sourced values by a stated rule",
                         "Our estimate with its reason written down, where nothing is published"],
    "Tariff and fee rates": ["US tariff schedule (HTS) and Section 301 notices; customs fee from CBP", "Metal-duty share of a part",
                             "Cargo insurance 0.5% and a 15% yearly carrying rate, from published ranges"],
    "Route costs": ["Freight indices: Freightos, Drewry, KCCI, DAT truck rates", "Nearest sourced lane, scaled by distance",
                    "A few short truck moves, priced from typical road miles"],
    "Unit prices": ["DigiKey and Alibaba price tables, maker list prices", "Built from component prices (a board = chips + assembly)",
                    "Anchored on a similar product, e.g. a gear priced 25% under Western makers"],
    "Route times": ["Carrier schedules, e.g. Shanghai to Oakland, 24 days port to port", "Sailing distance at 16 knots plus port days",
                    "The same method where no schedule exists, e.g. air from Mexico to Asia"],
    "Supplier lead times": ["Distributor lead times read on 2 December 2026", "Median of sourced quotes for the same kind of part",
                            "Judged from the plant's status, e.g. 20 weeks for a plant still ramping up"],
    "Minimum orders": ["Distributor minimums, e.g. 1 piece at LCSC", "Recipe mass of one set, e.g. one harness = 3 kg",
                       "Typical batch for a custom build, e.g. about 10 battery packs"],
    "Recipe quantities": ["Analyst teardowns: 14 roller screws in an Optimus-class robot", "One driver per hand motor",
                          "Split of a sourced total across modules, e.g. actuators per arm"],
    "Consigned make terms": ["Maker claims, e.g. Fictiv parts in 10 days", "Turnkey price minus the metal we supply",
                             "Labour hours times a local wage, times 2 for overhead"],
    "Capacity": ["Published output, e.g. 15 million castors a year", "Wafers a month times good chips per wafer",
                 "A share of the group's output, e.g. 6% for a US plant"],
    "Setup charges": ["Published board set-up fees", "Midpoints of stencil and programming fees",
                      "Tooling and testing judged per part; zero for catalogue items"],
    "Own-plant hours": ["", "", "Hours per robot split across assembly steps, from a pilot line's takt time"],
}

# the six tariff outlooks: extra duty points over today's (paper Table "Tariff states")
OUTLOOK = {"W0": ["no new duty", ""], "W1": ["no new duty on China", "other Asian makers: new duty from day 112"],
           "W2": ["China motion parts +7.5 from day 112", "China chips +10, then +25 more from day 202"],
           "W3": ["as Base case, then robot parts +25 from day 210", ""],
           "W4": ["China motion parts +27.5", "China chips +90"],
           "W5": ["as Truce lapses, then motion parts +50 from day 180", "chips +25 more from day 272"]}


def lane_fit(o, m, d="US"):
    """The fitted spread of one lane (data/network/inputs/worlds/lane_spread.csv)."""
    r = next(r for r in rows("data/network/inputs/worlds/lane_spread.csv") if (r["origin"], r["dest"], r["mode"]) == (o, d, m))
    return {k: float(r[c]) for k, c in (("shift", "fit_shift"), ("mu", "fit_mu"), ("sigma", "fit_sigma"), ("p10", "p10_days"),
                                        ("p50", "p50_days"), ("p90", "p90_days"), ("max", "max_days"))}


def lanes():
    """The fitted spread of the two lanes the page explains: China to the US by sea, Southeast Asia to the US by air."""
    return {"sea": lane_fit("CN", "ocean"), "air": lane_fit("SEA", "air")}


def main():
    counts, sites = network()
    dist, cost, plan, cands = draws()
    assert counts == dict(offers=392, companies=299, countries=38, parts=65, lanes=157), counts
    priced = json.loads((ROOT / "results/pass2/model1-plans-priced.json").read_text())
    assert round(priced["HUM-10"]["expected_cost"]) == 877268 and round(100 * priced["HUM-10"]["p_late"], 1) == 85.9
    data = dict(
        land=land_path(), sites=sites, plant=list(xy(*br.MAP_PLANT)), world=[0, round((85 - 72) * S, 1),
                                                                             round(360 * KX, 1), round(114 * S, 1)],
        plans=plans(), gantt=gantt(), joins=JOINS, parts=parts(), tariffs=tariffs(), steps=speed_steps(),
        dist=dist, cost=cost, plan=plan, cands=cands, trees=trees(), landed=landed(), res={r: robot_results(r) for r in ("HUM", "COB", "AMR")}, provnotes=PROV_NOTES, lanes=lanes(),
        # data/network/provenance.csv, non-blank values (sourced, derived, simulated), as in the paper's Figure E.1
        provenance=[["All 6,023 values", 2434, 1069, 2520], ["Tariff and fee rates", 78, 6, 3],
                    ["Route costs", 52, 238, 31], ["Unit prices", 615, 153, 149], ["Route times", 37, 191, 157],
                    ["Supplier lead times", 152, 26, 209], ["Minimum orders", 91, 11, 130],
                    ["Recipe quantities", 55, 17, 121], ["Consigned make terms", 10, 25, 145],
                    ["Capacity", 41, 14, 278], ["Setup charges", 2, 4, 214], ["Own-plant hours", 0, 0, 17]],
        # the paper's Table 2: both plans priced on the same 5,000 scenarios
        results=[dict(robot="Humanoid", m1=877268, m2=772404, extra=13.6, late=[85.9, 100], days=[34.0, 25.0]),
                 dict(robot="Collaborative arm", m1=181125, m2=179818, extra=0.7, late=[47.4, 50.5], days=[8.8, 7.3]),
                 dict(robot="Mobile robot", m1=169308, m2=160847, extra=5.3, late=[55.7, 14.1], days=[18.1, 2.3])],
        # results/pass1/milestone1-cases/cases.json: cheapest plan ready by each day (order of 10)
        speed=dict(HUM=[640731.73, [[87.5, 870301.61], [103.5, 868301.09], [131.5, 786097.48], [142.5, 778482.30],
                                    [159.5, 687696.07], [185.5, 644163.10], [200.0, 640731.73]]],
                   COB=[168920.90, [[52.5, 177739.86], [61.5, 172725.52], [79.1, 172153.82], [81.1, 170755.20],
                                    [87.0, 170484.86], [95.6, 169810.87], [103.5, 168920.90]]],
                   AMR=[149766.86, [[57.5, 171720.17], [59.5, 166705.82], [69.9, 159144.76], [79.1, 158145.73],
                                    [85.0, 158038.14], [93.6, 157382.04], [141.5, 149766.86]]]),
        # results/pass2/sweeps/HUM-N10-D144-B800000-psi279.45-20261205-030709/sweep.csv (in sample)
        sweep=[[5, 88.36], [10, 87.53], [15, 87.53], [20, 87.53], [25, 87.53], [30, 87.53], [40, 87.53],
               [45.77, 87.53], [50, 87.53], [75, 87.50], [100, 25.56], [150, 25.61], [279.45, 25.89],
               [730.32, 99.17], [1460.64, 99.17], [2921.28, 99.17]],
    )
    # the humanoid on the switchable screens (4.2, 7.1, 7.2) must read exactly as before the switch (D-085)
    H = data["res"]["HUM"]
    assert all(H["dist"][k]["dots"] == dist[k]["dots"] and H["dist"][k]["quoted"] == dist[k]["quoted"] for k in dist), "HUM dist"
    assert H["dist"]["lead"]["on_time"] == dist["lead"]["on_time"] and H["dist"]["sea"]["lane"] == data["lanes"]["sea"]
    assert H["steps"] == data["steps"] and H["sweep"]["points"] == data["sweep"], "HUM steps or sweep"
    for k in ("dist", "steps", "sweep", "lanes"):                  # read from DATA.res now
        del data[k]
    page = (HERE / "template.html").read_text(encoding="utf-8")
    assert page.count("/*DATA*/") == 1
    page = page.replace("/*DATA*/", "const DATA = " + json.dumps(data, separators=(",", ":")) + ";")
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote report/talk/index.html ({len(page):,} bytes; land outline {len(data['land']):,}; "
          f"{len(sites)} supplier places)")


if __name__ == "__main__":
    main()
