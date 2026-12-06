"""Draw each robot's assembly tree with Model 1's choices on it, for the web page's decision screen (D-083).

For the three orders of ten in the paper (humanoid day 144 and $800,000; cobot day 78 and $250,000; AMR day 100 and
$250,000), this script solves Model 1, draws the 5,000 fresh futures with the same seed as the saved Model 2 runs,
and keeps, for every part that arrives at the plant:
  - Model 1's supplier, mode, quoted made-by day and transit days, and their spread (10th, 50th, 90th percentile);
  - how many supplier sites could make it, the plant steps it goes into, and, for a part a supplier builds from
    inputs we source, those inputs and their suppliers;
and, for the plant: each step's inputs, the deadline and the quoted ready day.
It also keeps the humanoid's rotary actuators' landed cost, line by line (D-083's real-world screen).

Run:  .venv/bin/python report/talk/draw_talk_trees.py      (about a minute)
Writes results/pass2/talk-trees.json, which report/talk/build_talk.py reads.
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
from network.pass2.recompute2 import walk  # noqa: E402
from network.pass2.run import _mid_anchor, parse_args, settings_from_args  # noqa: E402
from network.pass2.sampler import bind, draw_worlds  # noqa: E402
from network.pass2.scenario import build_scenario  # noqa: E402
from network.pass2.tables import read_world_tables  # noqa: E402

ORDERS = {"HUM": "--robot HUM --n 10 --deadline 144 --budget 800000",
          "COB": "--robot COB --n 10 --deadline 78 --budget 250000",
          "AMR": "--robot AMR --n 10 --deadline 100 --budget 250000"}
REST = " --S-out 5000 --S 100 --time-limit 1200 --M 10"
READY = {"HUM": 142.5, "COB": 61.5, "AMR": 93.6}          # Model 1's ready day in the paper's runs


def q3(vals, p):
    """Weighted 10th, 50th and 90th percentiles."""
    s = sorted(zip(vals, p))
    tot, out = sum(p), []
    for k in (0.1, 0.5, 0.9):
        acc = 0.0
        for v, w in s:
            acc += w
            if acc >= k * tot - 1e-12:
                out.append(round(v, 1))
                break
    return out


def site(inst, cid):
    c = inst.choices[cid]
    return dict(id=cid.split("|")[0], company=c.company, country=c.country)


def tree(t, wt, robot):
    a = parse_args((ORDERS[robot] + REST).split())
    inst = build_instance(t, a.robot, a.n, a.deadline, a.budget, Settings(time_limit=a.time_limit, mip_gap=a.mip_gap))
    psi = a.psi if a.psi is not None else _mid_anchor(wt, a.robot)
    scn = build_scenario(inst, t, wt, settings_from_args(a, wt, psi))
    m1 = pass1_plan(scn)
    worlds, p = draw_worlds(scn, wt, a.S_out, a.seed + 1000)
    smp = bind(scn, worlds, p)
    quoted = World(id=0, state="TODAY", tau={k: o.days for k, o in inst.options.items()}, pre={},
                   quote={i: c.ready for i, c in inst.choices.items() if c.path == "T"}, ebar={})
    runs = [walk(scn, smp, m1, w, {}).ready for w in worlds]
    base = walk(scn, smp, m1, quoted, {}).ready
    assert abs(base[inst.robot_choice] - READY[robot]) < 0.05, (robot, base[inst.robot_choice])

    used = m1.base.used_options
    plant = {o.dst for k in used for o in [inst.options[k]] if inst.choices[o.dst].own}
    plant |= {inst.robot_choice}
    steps = {inst.choices[i].part: sorted({inst.options[k].part for k in used if inst.options[k].dst == i}) for i in plant}
    parts = {}
    for k in used:
        o = inst.options[k]
        if o.dst not in plant or o.src in plant:
            continue
        r = parts.setdefault(o.part, dict(code=o.part, site=site(inst, o.src), path=inst.choices[o.src].path,
                                          mode=o.mode, days=o.days, into=[], made=round(base[o.src], 1),
                                          made_q=q3([w[o.src] for w in runs], p),
                                          days_q=q3([w.tau.get(k) for w in worlds], p)))
        r["into"].append(inst.choices[o.dst].part)
        if inst.choices[o.src].path == "C":
            r["from"] = sorted({(inst.options[b].part, inst.options[b].src.split("|")[0])
                                for b in used if inst.options[b].dst == o.src})
    for r in parts.values():
        r["into"] = sorted(set(r["into"]))
        sites = {k2.split("|")[0] for k2, o in inst.options.items()
                 if o.part == r["code"] and o.dst in {i for i in inst.choices if inst.choices[i].own}
                 and not inst.choices[o.src].own}
        r["cands"] = len(sites)
    out = dict(robot=robot, n=a.n, deadline=a.deadline, budget=a.budget, ready=round(base[inst.robot_choice], 1),
               ready_q=q3([w[inst.robot_choice] for w in runs], p), steps=steps, parts=list(parts.values()),
               robot_part=inst.choices[inst.robot_choice].part)
    if robot == "HUM":
        k = next(k for k in used if inst.options[k].part == "ACT-ROT")
        o, c = inst.options[k], inst.choices[inst.options[k].src]
        x = m1.base.x[k]
        out["landed"] = dict(option=k, units=x, vhat=c.vhat, theta=o.theta, programs=o.programs, kg=o.kg, days=o.days)
    print(f"{robot}: {len(parts)} parts at the plant; ready day {out['ready']}", flush=True)
    return out


def main():
    t, wt = read_tables(), read_world_tables()
    out = {r: tree(t, wt, r) for r in ORDERS}
    dest = ROOT / "results/pass2/talk-trees.json"
    dest.write_text(json.dumps(out, indent=1))
    print(f"wrote {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
