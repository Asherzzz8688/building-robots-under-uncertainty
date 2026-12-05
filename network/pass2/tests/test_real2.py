import json
import subprocess
import sys

import pytest

from network.pass1.load import build_instance, read_tables
from network.pass2.benders import solve_benders
from network.pass2.data import Settings2
from network.pass2.extensive import solve_ef
from network.pass2.sampler import draw_sample
from network.pass2.scenario import build_scenario
from network.pass2.tables import read_world_tables


@pytest.mark.solve
def test_pass1_reproduced_on_every_case():                     # F§9 item 1
    r = subprocess.run([sys.executable, "-m", "network.pass2.repro"], capture_output=True, text=True)
    rows = json.load(open("results/pass2/repro/repro.json"))
    assert r.returncode == 0 and rows and all(x["ok"] for x in rows)


@pytest.mark.solve
@pytest.mark.parametrize("robot,budget", [("HUM", 800_000), ("COB", 250_000), ("AMR", 250_000)])
def test_benders_equals_extensive_form_on_real_data(robot, budget):   # F§9 item 2
    t, wt = read_tables(), read_world_tables()
    psi = {"HUM": 279.45, "COB": 96.95, "AMR": 65.75}[robot] * 10
    s = build_scenario(build_instance(t, robot, 10, 144, budget), t, wt, Settings2(psi=psi))
    smp = draw_sample(s, wt, 10, 20261203)
    assert solve_benders(s, smp).objective == pytest.approx(solve_ef(s, smp).objective, rel=1e-6)


@pytest.mark.solve
def test_default_method_finds_the_saa_optimum_at_full_penalty_scale():
    # Task 15 pilot: HUM N10 D144, S = 25 at seed 20261203. The Benders master closed at $300.3M "optimal" while the
    # extensive form's optimum is $210.5M: every cut held there, the solver's numerics did not (cut coefficients ~1e10).
    from network.pass2.saa import solve
    t, wt = read_tables(), read_world_tables()
    s = build_scenario(build_instance(t, "HUM", 10, 144, 800_000), t, wt, Settings2(psi=2794.5))
    smp = draw_sample(s, wt, 25, 20261203)
    assert solve(s, smp).objective == pytest.approx(solve_ef(s, smp).objective, rel=1e-6)
