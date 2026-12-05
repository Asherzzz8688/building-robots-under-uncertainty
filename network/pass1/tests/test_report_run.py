import csv, json, pytest
from datetime import datetime
from pathlib import Path
from network.pass1.load import build_instance
from network.pass1.model import solve
from network.pass1.recompute import recompute
from network.pass1.report import run_dir, write_run
from network.pass1.run import parse_args, main
from network.pass1.tests.toy import two_path

FILES = {"report.md", "route_map.csv", "shipments.csv", "sourcing_plan.csv", "landed_cost.csv", "timeline.csv",
         "whatif.csv", "solver.json", "reality_checks.csv", "route_map.png", "timeline.png"}

def test_run_folder_name():
    inst = build_instance(two_path(), "TOY", 10, deadline=270, budget=800000)
    assert run_dir(Path("results/pass1"), inst, datetime(2026, 12, 2, 14, 5, 9)).name == "TOY-N10-D270-B800000-20261202-140509"
    assert "-Dnone-Bnone-" in run_dir(Path("r"), inst.with_(deadline=None, budget=None), datetime(2026, 12, 2)).name

def test_write_run_writes_every_form(tmp_path):
    inst = build_instance(two_path(), "TOY", 1)
    sol = solve(inst)
    out = write_run(tmp_path / "run", inst, sol, recompute(inst, sol), [], lp=60.0)
    assert FILES <= {p.name for p in out.iterdir()}
    head = next(csv.reader(open(out / "sourcing_plan.csv")))
    assert head == ["part", "need", "bought", "spares", "choice", "company", "country", "path", "spec_class", "class_role",
                    "tier_start", "unit_price", "price_rule", "price_label", "time_rule", "time_label"]
    assert json.load(open(out / "solver.json"))["lp_bound"] == 60.0
    assert "## Where the cost goes" in (out / "report.md").read_text()

@pytest.mark.parametrize("bad", [["--robot", "HUM", "--n", "0"], ["--robot", "XYZ", "--n", "5"],
                                 ["--robot", "HUM", "--n", "5", "--deadline", "-5"]])
def test_bad_requests_are_refused(bad):
    with pytest.raises(SystemExit):
        parse_args(bad)

@pytest.mark.solve
def test_end_to_end_on_the_real_data(tmp_path):
    assert main(["--robot", "COB", "--n", "10", "--out", str(tmp_path)]) == 0
    assert len(list(tmp_path.iterdir())) == 1


def test_mip_gap_defaults_to_zero_and_can_be_set():
    assert parse_args(["--robot", "HUM", "--n", "5"]).mip_gap == 0
    assert parse_args(["--robot", "HUM", "--n", "5", "--mip-gap", "0.001"]).mip_gap == 0.001


def test_us_floor_flag_accepts_zero_to_turn_it_off():
    """D-041: no flag means the robot's default (65% for HUM and AMR, off for COB); 0 turns it off."""
    assert parse_args(["--robot", "HUM", "--n", "5"]).us_floor is None
    assert parse_args(["--robot", "HUM", "--n", "5", "--us-floor", "0"]).us_floor == 0.0
    with pytest.raises(SystemExit):
        parse_args(["--robot", "HUM", "--n", "5", "--us-floor", "1.5"])


def test_report_states_the_us_content_floor(tmp_path):
    """D-041: the request section says whether the US-content floor applied, at what share and level."""
    inst = build_instance(two_path(), "TOY", 1)
    sol = solve(inst)
    md = (write_run(tmp_path / "a", inst, sol, recompute(inst, sol), []) / "report.md").read_text()
    assert "- US-content floor: off." in md
    on = inst.with_(settings=inst.settings.__class__(us_floor=0.65))
    sol = solve(on)
    md = (write_run(tmp_path / "b", on, sol, recompute(on, sol), []) / "report.md").read_text()
    assert "- US-content floor: 65% of component cost US-made, modules level (D-041)." in md
