"""Pass-2 data types (formulation F§1–§8, plan Task 3).

Units: US$ and days, day 0 = 3 Dec 2026. A world is fixed data (lane days, quote days, expediting bounds,
surge multipliers); the plan's choices never change a world (D-048, R4).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional

from network.pass1.data import Instance, Solution

PSI_P_HARD = 1e8          # above this promise price, promises become hard rows (D-053 call 9)
PAYLOAD_KG = 10_000       # kg per container or truckload, as lanes.csv uses (R13)
PENALTY_DAY_CAP = 1e7     # D-054: from the first day whose price reaches this, every day costs that day's price

MODES = {
    "deadline_mode": {"penalty", "hard", "chance"},
    "duty_mode": {"entry_date", "every_import"},
    "risk": {"mean", "cvar"},
    "expedite": {"segments", "straight", "off"},
    "promise_rows": {"auto", "soft", "hard"},
    "method": {"benders", "ef"},
}


@dataclass(frozen=True)
class Settings2:
    psi: Optional[float] = None          # the order's first-day late cost (N x per-robot value, F§8)
    deadline_mode: str = "penalty"
    eps: Optional[float] = None          # chance mode: P(late) <= eps
    duty_mode: str = "entry_date"
    risk: str = "mean"
    cvar_lambda: Optional[float] = None
    cvar_alpha: Optional[float] = None
    growth: float = 1.0                  # D-058: linear by default; D-054: day k costs psi * growth**(k-1)
    late_cap: Optional[float] = None     # D-058: the most a world's lateness can cost the order, US$ (penalty mode)
    surge: bool = True                   # D-055: expediting prices surge in disrupted worlds
    expedite: str = "segments"
    promise_rows: str = "auto"
    method: str = "benders"
    avg_blocks: bool = True
    path_cuts: bool = True
    S: int = 100
    M: int = 10
    S_out: int = 5000
    seed: int = 20261203
    time_limit: float = 300.0
    mip_gap: float = 0.0

    def __post_init__(self):
        for name, allowed in MODES.items():
            if getattr(self, name) not in allowed:
                raise ValueError(f"{name} must be one of {sorted(allowed)}, not {getattr(self, name)!r}")
        if self.deadline_mode == "chance" and self.eps is None:
            raise ValueError("chance mode needs eps")
        if self.risk == "cvar" and (self.cvar_lambda is None or self.cvar_alpha is None):
            raise ValueError("cvar needs cvar_lambda and cvar_alpha")
        if self.growth < 1.0:
            raise ValueError("growth must be at least 1: a day's late cost may not fall (the LP pieces need it)")
        if self.late_cap is not None:
            if not self.late_cap > 0:
                raise ValueError("late_cap must be above 0 (leave it out for no ceiling)")
            if self.deadline_mode != "penalty":
                raise ValueError("the late ceiling applies in penalty mode only: hard mode prices no lateness, and "
                                 "in chance mode a world at its ceiling would no longer count as late")

    @property
    def ceiling(self) -> Optional[float]:
        """D-058: the most a world's lateness can cost the order (US$), or None when there is no ceiling."""
        if self.late_cap is None or not (self.psi or 0.0) > 0:
            return None
        return self.late_cap


@dataclass(frozen=True)
class Duty:
    id: str
    origins: frozenset          # country codes (tariff_events.csv `origin`)
    parts: frozenset            # part ids; "*" for all
    rate: dict                  # state -> rate added
    start: dict                 # state -> start day


@dataclass(frozen=True)
class Segment:
    option: str
    kind: str                   # "dest" | "prem" | "sw"
    chi: float                  # US$ per day bought back, at base prices
    days: float                 # the segment's typical days d_as
    service: str


@dataclass
class World:
    id: int
    state: str
    tau: dict                   # option -> days (missing: typical)
    pre: dict                   # option -> days known before departure (non-zero only)
    quote: dict                 # turnkey choice -> quote days
    ebar: dict                  # (option, kind) -> bound (non-zero only)
    events: tuple = ()
    surge: dict = field(default_factory=dict)   # route "origin>dest" -> multiplier (missing: 1)


@dataclass
class Sample:
    worlds: list
    p: list
    H: float
    M: dict
    Mp: dict
    psi_p: float
    tau_bar: dict
    inst_bar: Instance
    late: tuple                 # day prices c_1..c_K (D-054)
    seed: Optional[int]


@dataclass
class Scenario:
    inst: Instance
    settings: Settings2
    states: dict                # state -> P
    duties: dict                # id -> Duty
    entry_duties: dict          # entry -> sorted duty ids (keys are E^new)
    theta_new: dict             # (entry, duty, state) -> rate > 0
    t_eff: dict                 # (duty, state) -> start day
    vbar: dict                  # entry -> customs-value bound V-bar_k
    lane_of: dict               # option -> lane_spread key or None
    fastest: dict               # option -> the fastest option with the same ends, None if it is the fastest
    segments: dict              # option -> tuple[Segment, ...]
    depart: dict                # option -> earliest departure day
    family: dict                # part -> family
    p_on: dict                  # turnkey choice -> p_on_time
    tau_bad: dict               # option -> bad-case days
    q_bad: dict                 # turnkey choice -> bad-case quote days
    labels: dict = field(default_factory=dict)
    route_of: dict = field(default_factory=dict)    # option -> "origin>dest" regions (the surge's key, D-055)
    ocean_of: dict = field(default_factory=dict)    # option -> the ocean option with the same ends (None if none)


@dataclass
class Plan2:
    status: str
    objective: float = float("nan")
    first_cost: float = float("nan")
    recourse: float = float("nan")
    z_state: dict = field(default_factory=dict)
    base: Optional[Solution] = None
    w: frozenset = frozenset()
    bond: dict = field(default_factory=dict)
    vnew: dict = field(default_factory=dict)
    worlds: list = field(default_factory=list)
    bound: float = float("nan")
    gap: float = float("nan")
    nodes: float = 0.0
    seconds: float = 0.0
    cuts: dict = field(default_factory=dict)
    size: dict = field(default_factory=dict)
    method: str = ""
    extra: dict[str, Any] = field(default_factory=dict)
