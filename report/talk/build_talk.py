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
import math
import sys
from pathlib import Path
from statistics import NormalDist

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
        out.append(dict(name=NAMES[r["part"]], own=own, start=float(r["start"]), ready=float(r["ready"]),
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


def crossings():
    """100 China-US ocean crossings spaced evenly through the distribution Model 2 samples from (D-055)."""
    row = next(r for r in rows("data/network/inputs/worlds/lane_spread.csv")
               if (r["origin"], r["dest"], r["mode"]) == ("CN", "US", "ocean"))
    zq = (-1.2815515655446006, 0.0, 1.2815515655446006, 2.3263478740408408)
    s = float(row["fit_shift"])
    h = [math.log(float(row[c]) - s) for c in ("p10_days", "p50_days", "p90_days", "p99_days")]

    def days(z):
        k = 0 if z < zq[1] else 1 if z < zq[2] else 2
        return s + math.exp(h[k] + (h[k + 1] - h[k]) / (zq[k + 1] - zq[k]) * (z - zq[k]))

    d = [round(days(NormalDist().inv_cdf((i + 0.5) / 100)), 2) for i in range(100)]
    assert sum(v <= 33.5 for v in d) == 21 and sum(v >= 46 for v in d) == 10, (sum(v <= 33.5 for v in d),)
    return d


def tariffs():
    run = ROOT / "results/pass2/runs/HUM-N10-D144-B800000-psi279.45-20261205-025529"
    plan = json.loads((run / "plan.json").read_text())
    comp = json.loads((run / "comparisons.json").read_text())
    m2 = plan["Z_by_state"]
    over = comp["pass1"]["over_budget"]
    why = comp["robust"][0]["why_text"]                  # Model 1's plan cost in each state is quoted there
    m1 = {w: float(why.split(f"in {w}")[0].split("$")[-1].replace(",", "").strip()) for w in m2}
    names = {"W0": "Quiet year", "W1": "China deal", "W2": "Base case", "W3": "Robot-parts duty",
             "W4": "Truce lapses", "W5": "Escalation"}
    out = []
    for r in rows("data/network/inputs/worlds/tariff_states.csv"):
        w = r["state_id"]
        out.append(dict(id=w, name=names[w], p=float(r["probability"]), m1=round(m1[w]), m2=round(m2[w])))
        assert (m1[w] > 800000) == (w in over)
    assert out[0]["m1"] == 778482 and out[-1]["m1"] == 914236 and out[0]["m2"] == 697618 and out[-1]["m2"] == 783478
    return out


def main():
    counts, sites = network()
    assert counts == dict(offers=392, companies=299, countries=38, parts=65, lanes=157), counts
    priced = json.loads((ROOT / "results/pass2/model1-plans-priced.json").read_text())
    assert round(priced["HUM-10"]["expected_cost"]) == 877268 and round(100 * priced["HUM-10"]["p_late"], 1) == 85.9
    data = dict(
        land=land_path(), sites=sites, plant=list(xy(*br.MAP_PLANT)), world=[0, round((85 - 72) * S, 1),
                                                                             round(360 * KX, 1), round(114 * S, 1)],
        plans=plans(), gantt=gantt(), parts=parts(), crossings=crossings(), tariffs=tariffs(),
        # data/network/provenance.csv, non-blank values (sourced, derived, simulated), as in the paper's Figure E.1
        provenance=[["All 6,023 values", 2434, 1069, 2520], ["Tariff and fee rates", 78, 6, 3],
                    ["Lane costs", 52, 238, 31], ["Unit prices", 615, 153, 149], ["Lane times", 37, 191, 157],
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
        # results/pass2/runs/*/comparisons.json: extra expected cost over Model 2's plan, %
        value=[["Humanoid, 10", 13.58, 4.17], ["Collaborative arm, 10", 0.73, 0.73], ["Mobile robot, 10", 5.26, 17.13],
               ["Humanoid, 100", 4.35, 11.43]],
        # results/pass2/sweeps/HUM-N10-D144-B800000-psi279.45-20261205-030709/sweep.csv (in sample)
        sweep=[[5, 88.36], [10, 87.53], [15, 87.53], [20, 87.53], [25, 87.53], [30, 87.53], [40, 87.53],
               [45.77, 87.53], [50, 87.53], [75, 87.50], [100, 25.56], [150, 25.61], [279.45, 25.89],
               [730.32, 99.17], [1460.64, 99.17], [2921.28, 99.17]],
    )
    page = (HERE / "template.html").read_text(encoding="utf-8")
    assert page.count("/*DATA*/") == 1
    page = page.replace("/*DATA*/", "const DATA = " + json.dumps(data, separators=(",", ":")) + ";")
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote report/talk/index.html ({len(page):,} bytes; land outline {len(data['land']):,}; "
          f"{len(sites)} supplier places)")


if __name__ == "__main__":
    main()
