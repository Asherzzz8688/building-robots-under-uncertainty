"""Scratch test for the pass-2 algorithm choice (not project code; logged as an analysis, A-010).

Question: does the pass-1 plan change, or go wrong, when tariffs or lead times turn out differently? If every
scenario's best plan is the pass-1 plan, a stochastic model buys nothing; if plans differ and the pass-1 plan
loses money or goes late, a model that plans across scenarios has something to win.

Run from the project root:
  PYTHONPATH=. .venv/bin/python docs/research/pass2-algorithm/scenario_test.py OUT.json
  CASES='[["HUM",100,270,null]]' PYTHONPATH=. .venv/bin/python docs/research/pass2-algorithm/scenario_test.py OUT.json

Scenarios are simulated best guesses for this test only (nothing enters the model or data):
  T10, T25   a robotics Section 232 duty of 10% or 25% on every imported part (stacks on today's duties)
  OCN        ocean transit 1.5 x (port congestion)
  CN30       every China turnkey quote 30 days later (e.g. rare-earth licences after 10 Jan 2027)
  T25+OCN    both
The pass-1 plan is held fixed in each scenario (no change once ordered) and its cost and ready day rebuilt
step by step (recompute); the scenario's own best plan is solved fresh.
"""
import copy
import json
import sys
import time

from network.pass1.load import load
from network.pass1.model import solve
from network.pass1.recompute import recompute

import os
CASES = json.loads(os.environ.get("CASES", '[["HUM",10,270,800000],["COB",10,270,250000],["AMR",10,270,250000]]'))


def tariff(inst, rate):
    s = copy.deepcopy(inst)
    for o in s.options.values():
        if o.imp:
            v = s.choices[o.src].vhat
            o.theta += rate
            o.lam += rate * v
            o.lam_parts["tariff:S232-ROB"] = o.lam_parts.get("tariff:S232-ROB", 0.0) + rate * v
    return s


def ocean(inst, mult):
    s = copy.deepcopy(inst)
    for o in s.options.values():
        if o.mode == "ocean":
            extra = o.days * (mult - 1)
            o.days += extra
            if s.fees.carrying:
                add = s.fees.carrying * extra / 365.0 * s.choices[o.src].vhat
                o.lam += add
                o.lam_parts["carrying"] = o.lam_parts.get("carrying", 0.0) + add
    return s


def cn_late(inst, days):
    s = copy.deepcopy(inst)
    for c in s.choices.values():
        if c.path == "T" and c.country == "CN":
            c.ready += days
    return s


SCEN = {
    "T10": lambda i: tariff(i, 0.10),
    "T25": lambda i: tariff(i, 0.25),
    "OCN": lambda i: ocean(i, 1.5),
    "CN30": lambda i: cn_late(i, 30),
    "T25+OCN": lambda i: ocean(tariff(i, 0.25), 1.5),
}


DEADLINE = None


def plan_key(sol):
    return tuple(sorted(i for i in sol.used_choices)), tuple(sorted(sol.used_options))


def main(budget_on=True):
    out = []
    for robot, n, DEADLINE, budget in CASES:
        base_inst = load(robot, n, DEADLINE, budget if budget_on else None)
        t0 = time.time()
        base = solve(base_inst)
        rb = recompute(base_inst, base)
        row = {"robot": robot, "n": n, "deadline": DEADLINE, "budget": budget if budget_on else None, "base_cost": rb.total,
               "base_ready": rb.ready[base_inst.robot_choice], "solve_s": time.time() - t0, "scen": {}}
        cands = {"pass1": base}
        insts = {"nominal": base_inst}
        for name, f in SCEN.items():
            si = f(base_inst)
            insts[name] = si
            fixed = recompute(si, base)
            ws = solve(si)
            r = {"fixed_cost": fixed.total, "fixed_ready": fixed.ready[si.robot_choice],
                 "fixed_late": max(0.0, fixed.ready[si.robot_choice] - DEADLINE),
                 "fixed_over_budget": (budget is not None and budget_on and fixed.total > budget)}
            if ws.status == "optimal":
                rw = recompute(si, ws)
                r.update(best_cost=rw.total, best_ready=rw.ready[si.robot_choice],
                         regret=fixed.total - rw.total, same_plan=plan_key(ws) == plan_key(base),
                         n_choices_changed=len(set(ws.used_choices) ^ set(base.used_choices)))
                cands[name] = ws
            else:
                r.update(best_status=ws.status)
            row["scen"][name] = r
        # each candidate plan (pass-1 and each scenario's best) held fixed across all scenarios, equal weights
        table = {}
        for cname, csol in cands.items():
            costs, lates = [], []
            for sname, si in insts.items():
                rc = recompute(si, csol)
                costs.append(rc.total)
                lates.append(max(0.0, rc.ready[si.robot_choice] - DEADLINE))
            table[cname] = {"mean_cost": sum(costs) / len(costs), "worst_cost": max(costs),
                            "max_late": max(lates), "n_late": sum(1 for l in lates if l > 0)}
        row["candidates"] = table
        out.append(row)
        print(json.dumps(row, indent=1, default=str), flush=True)
    return out


if __name__ == "__main__":
    res = main(budget_on="--no-budget" not in sys.argv)
    with open(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "/dev/null", "w") as f:
        json.dump(res, f, indent=1, default=str)
