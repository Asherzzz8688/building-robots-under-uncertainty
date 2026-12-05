"""Data types of the pass-1 model, label helpers and the unit landed cost (formulation §1-§4; D-031).

Labels (D-031): every number is sourced, derived or simulated. A number built from others takes the weakest label of
its inputs.
"""
from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
from typing import Optional

_RANK = {"simulated": 0, "derived": 1, "sourced": 2}


def weakest(*kinds: str) -> str:
    """The weakest label: simulated < derived < sourced. Blank labels are ignored."""
    ks = [k for k in kinds if k]
    return min(ks, key=lambda k: _RANK.get(k, 0)) if ks else "simulated"


def kind_from_confidence(conf: str) -> str:
    """The label a confidence implies, when no provenance entry says otherwise."""
    c = (conf or "").strip().lower()
    if c in ("high", "medium", "low"):
        return "sourced"
    if c == "estimate":
        return "derived"
    return "simulated"


# D-041: the FCC rule on foreign-produced robots covers humanoids and mobile robots, not fixed arms. Buy American
# component test at the modules level, over 65% of the component cost domestic (75% for deliveries from 2029).
US_FLOOR_DEFAULT = {"HUM": 0.65, "AMR": 0.65}


@dataclass(frozen=True)
class Settings:
    one_supplier: bool = True
    spares: bool = True
    lines: int = 1
    stock_days: float = 7.0
    phi: float = 0.15
    rollup_markup: float = 0.25
    us_floor: Optional[float] = None   # None: the robot's default (US_FLOOR_DEFAULT, D-041); 0: off
    us_level: str = "modules"
    tier4_consigned: bool = False
    exclude_regions: frozenset = frozenset()
    exclude_companies: frozenset = frozenset()
    flag_time: float = 2.0
    flag_cost: float = 0.30
    time_limit: float = 300.0
    mip_gap: float = 0.0          # D-039: search to the proven best plan (Gurobi's default is 1e-4)
    tie_break: bool = True        # D-043: among equally cheap plans, the earliest ready day


@dataclass(frozen=True)
class Fees:
    mpf_rate: float
    mpf_min: float
    mpf_max: float
    hmf_rate: float
    broker: float
    bond_rate: float
    bond_min: float
    drayage: float
    insurance: float
    carrying: float
    kinds: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Tier:
    start: float
    end: float
    price: float
    kappa: float
    kind: str
    rule: str


@dataclass
class Part:
    id: str
    tier: int
    kg: float
    per_robot: float
    need: float
    children: dict = field(default_factory=dict)
    ref_value: float = 0.0
    rollup: float = 0.0


@dataclass
class Choice:
    id: str
    site: str
    part: str
    path: str                       # "T" turnkey | "C" consigned
    own: bool
    company: str = ""
    region: str = ""
    country: str = ""
    lat: float = 0.0
    lon: float = 0.0
    us_made: bool = False
    spec_class: str = ""
    class_role: str = ""
    tiers: list = field(default_factory=list)
    ubar: float = 0.0
    ubar_from_break: bool = False
    moq: float = 0.0
    setup: float = 0.0
    vhat: float = 0.0
    ready: float = 0.0              # Q (turnkey quote) or m (make time), days
    capacity: Optional[float] = None
    flat: bool = False
    quoted_qty: float = 1.0
    prov: dict = field(default_factory=dict)   # key -> (label, rule)
    make_cost: float = 0.0          # own plant: cost per unit (labour)


@dataclass
class Option:
    id: str
    src: str
    dst: str
    part: str
    mode: str
    days: float
    usd_per_kg: float
    kg: float
    imp: bool
    cross: bool
    theta: float = 0.0
    programs: dict = field(default_factory=dict)
    lam: float = 0.0
    lam_parts: dict = field(default_factory=dict)
    entry: Optional[str] = None
    kinds: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Entry:
    id: str
    site: str
    place: str
    mode: str
    fixed: float


@dataclass
class Instance:
    robot: str
    n: int
    deadline: Optional[float]
    budget: Optional[float]
    settings: Settings
    fees: Fees
    parts: dict
    choices: dict
    options: dict
    entries: dict
    robot_choice: str
    earliest: dict = field(default_factory=dict)
    slowest: float = 0.0
    notes: list = field(default_factory=list)
    _idx: Optional[dict] = field(default=None, init=False, repr=False, compare=False)

    def _index(self) -> dict:
        if self._idx is None:
            into_c: dict = {}
            into: dict = {}
            out: dict = {}
            for a, o in self.options.items():
                into_c.setdefault((o.dst, o.part), []).append(a)
                into.setdefault(o.dst, []).append(a)
                out.setdefault(o.src, []).append(a)
            self._idx = {"in_c": into_c, "in": into, "out": out}
        return self._idx

    def opts_in(self, j: str, c: str) -> list:
        return self._index()["in_c"].get((j, c), [])

    def opts_into(self, j: str) -> list:
        return self._index()["in"].get(j, [])

    def opts_out(self, i: str) -> list:
        return self._index()["out"].get(i, [])

    def with_(self, **kw) -> "Instance":
        return dataclasses.replace(self, **kw)


@dataclass
class Solution:
    status: str
    cost: Optional[float] = None
    ready: Optional[float] = None
    bound: Optional[float] = None
    gap: Optional[float] = None
    nodes: int = 0
    seconds: float = 0.0
    q: dict = field(default_factory=dict)
    tier: dict = field(default_factory=dict)
    x: dict = field(default_factory=dict)
    used_options: set = field(default_factory=set)
    used_choices: set = field(default_factory=set)
    t: dict = field(default_factory=dict)
    entries: set = field(default_factory=set)
    mpf: dict = field(default_factory=dict)
    bond: dict = field(default_factory=dict)
    size: dict = field(default_factory=dict)
    idle: float = 0.0               # fixed charges the solver left on with nothing flowing (removed from cost)


def unit_cost(*, usd_per_kg: float, kg: float, vhat: float, days: float, imp: bool, cross: bool, ocean: bool,
              programs: dict, fees: Fees) -> tuple[float, dict]:
    """Unit landed cost of moving one unit along an option (formulation §4, lambda_a), and its parts."""
    parts = {"freight": usd_per_kg * kg}
    if imp:
        for prog, rate in programs.items():
            if rate:
                parts[f"tariff:{prog}"] = rate * vhat
        if ocean and fees.hmf_rate:
            parts["hmf"] = fees.hmf_rate * vhat
    if cross and fees.insurance:
        parts["insurance"] = fees.insurance * vhat
    if days > 0 and fees.carrying:
        parts["carrying"] = fees.carrying * days / 365.0 * vhat
    return sum(parts.values()), parts
