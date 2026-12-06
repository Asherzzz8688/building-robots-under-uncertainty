"""Draw the per-future numbers the web page's distributions show, for the humanoid order of ten (D-081).

The saved runs keep only averages. This script rebuilds the humanoid scenario and its 5,000 fresh futures with the
same seed and settings as the saved Model 2 run, re-solves Model 2's plan (checking it matches the saved run), and
keeps, for every future:
  - three uncertain inputs of Model 1's plan: the rotary actuators' sea crossing from Shenzhen, the head camera's
    flight from Vietnam, and the head camera supplier's lead time (quoted 126 days);
  - the day each plan's robots are ready if nothing is rushed;
  - each plan's cost and days late, priced by the same code as the paper (network.pass2.evaluate.price_plan).

For the cobot and the mobile robot (D-084), `--robot COB` or `--robot AMR` keeps the same per-plan numbers (ready days,
costs, parts bought) and, since D-085, the inputs on each robot's slowest chain: the compute's flight from Taipei, the
lead time of the supplier that starts the chain (NVIDIA's SoC modules; GigaDevice's chips) and, for the mobile robot,
the drive units' sea crossing.

Run:  .venv/bin/python report/talk/draw_talk_data.py [--robot HUM|COB|AMR]     (a few minutes each)
Writes results/pass2/talk-draws.json (humanoid) or talk-draws-COB.json / talk-draws-AMR.json, which
report/talk/build_talk.py reads.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from network.pass1.data import Settings  # noqa: E402
from network.pass1.load import build_instance, read_tables  # noqa: E402
from network.pass2.baselines import pass1_plan  # noqa: E402
from network.pass2.data import World  # noqa: E402
from network.pass2.evaluate import price_plan  # noqa: E402
from network.pass2.recompute2 import walk  # noqa: E402
from network.pass2.run import _mid_anchor, parse_args, settings_from_args  # noqa: E402
from network.pass2.saa import solve  # noqa: E402
from network.pass2.sampler import bind, draw_sample, draw_worlds  # noqa: E402
from network.pass2.scenario import build_scenario  # noqa: E402
from network.pass2.tables import read_world_tables  # noqa: E402

RUNS = {"HUM": ("HUM-N10-D144-B800000-psi279.45-20261205-025529", "--deadline 144 --budget 800000", (877268, 772404)),
        "COB": ("COB-N10-D78-B250000-psi96.95-20261205-033358", "--deadline 78 --budget 250000", (181125, 179818)),
        "AMR": ("AMR-N10-D100-B250000-psi65.75-20261205-025650", "--deadline 100 --budget 250000", (169308, 160847))}
PLANT = {"HUM": {"ROBOT-HUM", "HUM-HEAD", "HUM-TORSO", "HUM-ARM", "HUM-LEG", "FRAME"},
         "COB": {"ROBOT-COB", "COB-ARM", "COB-WRIST", "COB-CTRL", "COB-PENDANT", "FRAME"},
         "AMR": {"ROBOT-AMR", "AMR-BASE", "AMR-MAST", "AMR-POWER", "AMR-CTRL"}}

NAMED = {"COB": dict(air="COMPUTE", lead="SOC"), "AMR": dict(sea="DRIVE-UNIT", air="COMPUTE", lead="CHIP")}


def main(robot="HUM"):
    RUN, req, expect = RUNS[robot]
    t, wt = read_tables(), read_world_tables()
    saved_req = (ROOT / "results/pass2/runs" / RUN / "summary.md").read_text()
    method = ["--method", "ef"] if json.loads((ROOT / "results/pass2/runs" / RUN / "plan.json").read_text())["method"] == "ef" else []
    a = parse_args(f"--S-out 5000 --robot {robot} --n 10 {req} --S 100 --time-limit 1200 --M 10".split() + method)
    assert f"--robot {robot} --n 10 {req}" in saved_req
    inst = build_instance(t, a.robot, a.n, a.deadline, a.budget, Settings(time_limit=a.time_limit, mip_gap=a.mip_gap))
    psi = a.psi if a.psi is not None else _mid_anchor(wt, a.robot)
    scn = build_scenario(inst, t, wt, settings_from_args(a, wt, psi))
    saved = json.loads((ROOT / "results/pass2/runs" / RUN / "plan.json").read_text())

    m2 = solve(scn, draw_sample(scn, wt, a.S, a.seed))
    assert abs(m2.objective - saved["objective"]) <= 1e-6 * saved["objective"], (m2.objective, saved["objective"])
    m1 = pass1_plan(scn)
    worlds, p = draw_worlds(scn, wt, a.S_out, a.seed + 1000)
    smp = bind(scn, worlds, p)

    used1 = m1.base.used_options
    out = dict(run=RUN, robot=robot, weights=[round(q, 8) for q in p], states=[w.state for w in worlds])
    plant_parts = PLANT[robot]
    if robot != "HUM":
        # the inputs screen 4.2 shows (D-085): a sea import (the mobile robot's drive units), the air import on the
        # slowest chain (compute from Taipei) and the lead time of the supplier that starts that chain
        nm = NAMED[robot]
        into = lambda part, mode: next(k for k in used1 if inst.options[k].part == part and inst.options[k].mode == mode
                                       and inst.choices[inst.options[k].dst].part in plant_parts)
        for key in ("sea", "air"):
            if key in nm:
                k = into(nm[key], "ocean" if key == "sea" else "air")
                out[key] = dict(option=k, quoted=inst.options[k].days, days=[round(w.tau.get(k), 2) for w in worlds])
        src = next(inst.options[k].src for k in used1 if inst.choices[inst.options[k].src].part == nm["lead"])
        assert inst.choices[src].path == "T"
        out["lead"] = dict(choice=src, quoted=inst.choices[src].ready, days=[round(w.quote.get(src), 2) for w in worlds])
    if robot == "HUM":
        sea = next(o for o in used1 if o.startswith("ACT-ROT.") and o.endswith(":ocean"))
        air = next(o for o in used1 if o.startswith("SENSOR-HEAD.") and o.endswith(":air"))
        cam = inst.options[air].src
        assert inst.choices[cam].ready == 126.0 and inst.options[sea].days == 33.5, (inst.choices[cam].ready,)
        out.update(sea=dict(option=sea, quoted=inst.options[sea].days, days=[round(w.tau.get(sea), 2) for w in worlds]),
                   air=dict(option=air, quoted=inst.options[air].days, days=[round(w.tau.get(air), 2) for w in worlds]),
                   lead=dict(choice=cam, quoted=inst.choices[cam].ready, days=[round(w.quote.get(cam), 2) for w in worlds]))
    # how many supplier sites could make each purchased part, and by which modes it could travel to the plant
    cands = {}
    for k, o in inst.options.items():
        src, dst = inst.choices[o.src], inst.choices[o.dst]
        if not src.own and dst.part in plant_parts and o.mode != "internal":
            c = cands.setdefault(src.part, dict(sites=set(), modes=set()))
            c["sites"].add(o.src.split("|")[0])
            c["modes"].add(o.mode)
    out["candidates"] = {k: dict(sites=len(v["sites"]), modes=sorted(v["modes"])) for k, v in sorted(cands.items())}
    quoted = World(id=0, state="TODAY", tau={k: o.days for k, o in inst.options.items()}, pre={},
                   quote={i: c.ready for i, c in inst.choices.items() if c.path == "T"}, ebar={})

    def q(vals, k):
        """Weighted quantile k of the fresh futures."""
        s = sorted(zip(vals, p))
        tot, acc = sum(p), 0.0
        for v, w in s:
            acc += w
            if acc >= k * tot:
                return round(v, 1)
        return round(s[-1][0], 1)

    for key, plan in (("m1", m1), ("m2", m2)):
        walks = [walk(scn, smp, plan, w, {}).ready for w in worlds]
        base = walk(scn, smp, plan, quoted, {}).ready
        ready = [round(r[inst.robot_choice], 2) for r in walks]
        pr = price_plan(scn, plan, worlds, p)
        # each purchased part the plan ships to the plant: its supplier, mode, quoted days and their spread;
        # a part a supplier builds from parts we buy (path C) is ready when the walk says, not on a quote
        bought = {}
        for k in plan.base.used_options:
            o = inst.options[k]
            src, dst = inst.choices[o.src], inst.choices[o.dst]
            if src.own or dst.part not in plant_parts or src.part in bought:
                continue
            lead = [w.quote.get(o.src) for w in worlds] if src.path == "T" else [r[o.src] for r in walks]
            days = [w.tau.get(k) for w in worlds]
            bought[src.part] = dict(site=o.src.split("|")[0], path=src.path, mode=o.mode,
                                    lead=src.ready if src.path == "T" else round(base[o.src], 2), days=o.days,
                                    lead_q=[q(lead, x) for x in (0.1, 0.5, 0.9)],
                                    days_q=[q(days, x) for x in (0.1, 0.5, 0.9)])
        out[key] = dict(ready=ready, cost=[round(c) for c in pr.per_world], expected_cost=pr.mean,
                        p_late=pr.p_late,
                        z_state=plan.z_state, bought=bought, ready_quoted=round(base[inst.robot_choice], 2))
        print(f"{robot} {key}: expected ${pr.mean:,.0f}; ready day median {sorted(ready)[len(ready) // 2]}", flush=True)
    assert (round(out["m1"]["expected_cost"]), round(out["m2"]["expected_cost"])) == expect, robot
    dest = ROOT / "results/pass2" / ("talk-draws.json" if robot == "HUM" else f"talk-draws-{robot}.json")
    dest.write_text(json.dumps(out, separators=(",", ":")))
    print(f"wrote {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--robot") + 1] if "--robot" in sys.argv else "HUM")
