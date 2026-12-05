import pytest
from network.pass1.data import Fees, unit_cost, weakest, kind_from_confidence

F = Fees(mpf_rate=0.003464, mpf_min=34.58, mpf_max=670.86, hmf_rate=0.00125, broker=275, bond_rate=0.0075,
         bond_min=50, drayage=1000, insurance=0.005, carrying=0.15, kinds={})

def test_import_by_ocean_pays_every_part():
    lam, parts = unit_cost(usd_per_kg=2.0, kg=1.5, vhat=100.0, days=30, imp=True, cross=True, ocean=True,
                           programs={"S301-CN": 0.25}, fees=F)
    assert parts == pytest.approx({"freight": 3.0, "tariff:S301-CN": 25.0, "hmf": 0.125, "insurance": 0.5,
                                   "carrying": 0.15 * 30 / 365 * 100})
    assert lam == pytest.approx(sum(parts.values()))

def test_domestic_and_third_country_legs_pay_no_duty():
    _, home = unit_cost(usd_per_kg=0.5, kg=1.5, vhat=100.0, days=2, imp=False, cross=False, ocean=False,
                        programs={"S301-CN": 0.25}, fees=F)
    assert set(home) == {"freight", "carrying"}
    _, abroad = unit_cost(usd_per_kg=1.0, kg=1.5, vhat=100.0, days=20, imp=False, cross=True, ocean=True,
                          programs={"S301-CN": 0.25}, fees=F)
    assert "tariff:S301-CN" not in abroad and "hmf" not in abroad and abroad["insurance"] == pytest.approx(0.5)

def test_labels():
    assert weakest("sourced", "derived") == "derived" and weakest("derived", "simulated") == "simulated"
    assert [kind_from_confidence(c) for c in ("high", "low", "estimate", "synthetic", "")] == \
           ["sourced", "sourced", "derived", "simulated", "simulated"]
