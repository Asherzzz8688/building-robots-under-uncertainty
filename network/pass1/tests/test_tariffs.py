import pytest
from network.pass1.tariffs import combined_rate

def row(program, origin, parts, rate, excludes="", use="default"):
    return dict(program=program, origin=origin, part_ids=parts, rate=str(rate), excludes=excludes, use=use, kind="sourced")

ROWS = [row("MFN", "*", "A;B", 0.025), row("MFN", "KR", "A", 0), row("S301-CN", "CN", "A", 0.25),
        row("S232-METALS", "*", "A", 0.5, "S301-FL"), row("S301-FL", "CN", "B", 0.125, "S232-METALS"),
        row("USMCA", "MX", "B", 0, "MFN;S301-FL"), row("S301-FL", "MX", "B", 0.1, "USMCA;S232-METALS"),
        row("S301-EC", "CN", "A;B", 0.2, use="pending")]

def test_programs_stack_and_pending_rows_are_ignored():
    rate, progs, _ = combined_rate(ROWS, "CN", "CN", "A")
    assert rate == pytest.approx(0.775) and set(progs) == {"MFN", "S301-CN", "S232-METALS"}

def test_most_specific_origin_per_program_wins():
    assert combined_rate(ROWS, "KR", "KR", "A")[0] == pytest.approx(0.5)     # MFN KR 0 overrides MFN *

def test_excluded_programs_drop_out():
    assert combined_rate(ROWS, "CN", "CN", "B")[0] == pytest.approx(0.15)
    assert combined_rate(ROWS, "MX", "MX", "B") == (0.0, {}, "derived")      # USMCA and the forced-labor duty exclude each other: free

def test_no_matching_row_is_free():
    assert combined_rate(ROWS, "JP", "JP", "C") == (0.0, {}, "derived")
