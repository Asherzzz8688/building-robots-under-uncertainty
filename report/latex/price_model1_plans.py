"""Price each Model 1 plan on Model 2's 5,000 fresh scenarios, for the report's results table (D-068).

The saved Model 2 runs (results/pass2/runs) priced Model 1's plan but kept only its expected cost. This script
rebuilds the same scenario and fresh worlds (same seed and settings as those runs), prices the same plan with the
same code (network.pass2.evaluate.price_plan) and also keeps how often it is late and by how much. It first checks
that the expected cost matches the saved run.

Run:  .venv/bin/python report/latex/price_model1_plans.py
Writes results/pass2/model1-plans-priced.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from network.pass1.load import build_instance, read_tables  # noqa: E402
from network.pass2.baselines import pass1_plan  # noqa: E402
from network.pass2.evaluate import price_plan  # noqa: E402
from network.pass2.run import _mid_anchor, parse_args, settings_from_args  # noqa: E402
from network.pass2.sampler import draw_worlds  # noqa: E402
from network.pass2.scenario import build_scenario  # noqa: E402
from network.pass2.tables import read_world_tables  # noqa: E402
from network.pass1.data import Settings  # noqa: E402

RUNS = {  # the saved Model 2 run each case reproduces, and its request
    "HUM-10": ("HUM-N10-D144-B800000-psi279.45-20261205-025529",
               "--S-out 5000 --robot HUM --n 10 --deadline 144 --budget 800000 --S 100 --time-limit 1200 --M 10"),
    "COB-10": ("COB-N10-D78-B250000-psi96.95-20261205-033358",
               "--S-out 5000 --robot COB --n 10 --deadline 78 --budget 250000 --S 100 --time-limit 1200 --M 10"),
    "AMR-10": ("AMR-N10-D100-B250000-psi65.75-20261205-025650",
               "--S-out 5000 --robot AMR --n 10 --deadline 100 --budget 250000 --S 100 --time-limit 1200 --M 10"),
}


def main():
    t, wt = read_tables(), read_world_tables()
    out = {}
    for case, (run, req) in RUNS.items():
        a = parse_args(req.split())
        inst = build_instance(t, a.robot, a.n, a.deadline, a.budget,
                              Settings(time_limit=a.time_limit, mip_gap=a.mip_gap))
        psi = a.psi if a.psi is not None else _mid_anchor(wt, a.robot)
        scn = build_scenario(inst, t, wt, settings_from_args(a, wt, psi))
        worlds, p = draw_worlds(scn, wt, a.S_out, a.seed + 1000)
        plan = pass1_plan(scn)
        pr = price_plan(scn, plan, worlds, p)
        saved = json.loads((ROOT / "results/pass2/runs" / run / "comparisons.json").read_text())["pass1"]["out_mean"]
        match = abs(pr.mean - saved) <= 1e-6 * saved
        out[case] = dict(run=run, expected_cost=pr.mean, half95=pr.half95, p_late=pr.p_late,
                         mean_days_late=pr.late_mean, expedite_mean=pr.expedite_mean,
                         new_duty_mean=pr.duty_new_mean, first_cost=plan.first_cost,
                         saved_expected_cost=saved, matches_saved_run=match)
        print(f"{case}: ${pr.mean:,.0f} (saved ${saved:,.0f}, {'match' if match else 'MISMATCH'}); "
              f"late in {100 * pr.p_late:.1f}% of worlds, {pr.late_mean:.1f} days on average", flush=True)
    dest = ROOT / "results/pass2/model1-plans-priced.json"
    dest.write_text(json.dumps(out, indent=2))
    print(f"wrote {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
