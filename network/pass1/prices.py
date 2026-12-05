"""Price schedules and price tiers for the pass-1 model (design §5.5-§5.6; D-029, D-033, D-036).

A site's price is a schedule: its own break table (rule 1), else its quoted price moved along the part's volume
curve (rule 2), else a flat price. The model buys from a schedule through all-units tiers: a tier is a quantity
range [start, end] with one unit price. Quantities are compared with a relative tolerance, so tables read per robot
set (D-036) still meet the need exactly.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Callable

from network.pass1.data import weakest

REL_TOL = 1e-9
PER_SET_PARTS = {"STRUCT", "FRAME"}
SET_KG = {"welded-steel": 195.5}
DEFAULT_SET_KG = 21.0


def ge(a: float, b: float) -> bool:
    """a >= b within the relative tolerance."""
    return a >= b - REL_TOL * abs(b)


def le(a: float, b: float) -> bool:
    """a <= b within the relative tolerance."""
    return a <= b + REL_TOL * abs(b)


def close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=REL_TOL, abs_tol=1e-12)


def _round(x: float) -> float:
    return float(f"{x:.12g}")


def ratio_at(points, q: float) -> float:
    """Volume-curve ratio at q: log-log between points, flat past the ends (as network/check_prices.py)."""
    if not points:
        return 1.0
    if q <= points[0][0]:
        return points[0][1]
    if q >= points[-1][0]:
        return points[-1][1]
    for (q1, r1), (q2, r2) in zip(points, points[1:]):
        if q1 <= q <= q2:
            if q2 == q1:
                return r2
            return r1 * math.exp(math.log(r2 / r1) * math.log(q / q1) / math.log(q2 / q1))
    return points[-1][1]


@dataclass(frozen=True)
class Schedule:
    shape: str                      # "table" | "curve" | "flat"
    points: tuple = ()              # table breaks (qty, price), sorted
    curve: tuple = ()               # (qty, ratio), sorted
    base_qty: float = 1.0
    base_price: float = 0.0
    kind: str = "sourced"
    rule: str = ""

    def price(self, q: float) -> float:
        if self.shape == "table":
            below = [p for b, p in self.points if le(b, q)]
            if below:
                return below[-1]
            b0, p0 = self.points[0]
            return p0 * ratio_at(self.curve, q) / ratio_at(self.curve, b0)
        if self.shape == "curve":
            return self.base_price * ratio_at(self.curve, q) / ratio_at(self.curve, self.base_qty)
        return self.base_price

    def breaks(self) -> list[float]:
        if self.shape == "table":
            return [b for b, _ in self.points]
        if self.shape == "curve":
            return sorted({q for q, _ in self.curve} | {self.base_qty})
        return []

    def first_qty(self) -> float:
        """Smallest quantity at which the schedule states a price."""
        qs = self.breaks() + [q for q, _ in self.curve]
        return min(qs) if qs else self.base_qty

    def scaled(self, k: float) -> "Schedule":
        """Read the schedule per robot set (D-036): every quantity divided by k."""
        if k == 1.0:
            return self
        return replace(self, points=tuple((_round(b / k), p) for b, p in self.points),
                       curve=tuple((_round(q / k), r) for q, r in self.curve), base_qty=_round(self.base_qty / k))

    def converted(self, fn: Callable[[float], float]) -> "Schedule":
        """Map every price (e.g. back to factory gate); the curve ratios are unchanged."""
        return replace(self, points=tuple((b, fn(p)) for b, p in self.points), base_price=fn(self.base_price))


def pick_table(price: float, qty: float, tables) -> int | None:
    """Rule 1 (D-033): the table whose price at the site's quoted quantity is closest to the site's price, within
    1/2 to 2 times."""
    best = None
    for i, tab in enumerate(tables):
        tab = sorted(tab)
        if not tab:
            continue
        at = [p for q, p in tab if q <= qty] or [tab[0][1]]
        if at[-1] <= 0 or price <= 0:
            continue
        gap = abs(math.log(at[-1] / price))
        if gap <= math.log(2) + 1e-12 and (best is None or gap < best[1]):
            best = (i, gap)
    return best[0] if best else None


def make_schedule(price: float, qty: float, kind: str, rule: str, tables, curve) -> Schedule:
    """tables: [(points, kind)]; curve: (points, kind) or None."""
    cpts = tuple(sorted(curve[0])) if curve else ()
    idx = pick_table(price, qty, [t for t, _ in tables]) if tables else None
    if idx is not None:
        tab, tkind = tables[idx]
        pts = sorted([(q, p) for q, p in tab if not close(q, qty)] + [(qty, price)])
        return Schedule("table", tuple(pts), cpts, qty, price, weakest(kind, tkind), rule)
    if curve:
        ckind = "simulated" if curve[1] == "simulated" else "derived"
        return Schedule("curve", (), cpts, qty, price, weakest(kind, ckind), rule)
    return Schedule("flat", (), (), qty, price, kind, rule)


def _dedupe(qs: list[float]) -> list[float]:
    out: list[float] = []
    for q in sorted(qs):
        if not out or not close(q, out[-1]):
            out.append(q)
    return out


def build_tiers(s: Schedule, need: float, moq: float, spares: bool):
    """All-units tiers [(start, end, price)] and the most the model may buy (U-bar), or None when the choice can't
    be used (its minimum order is above the need and spares are off)."""
    if not spares and moq > need and not close(moq, need):
        return None
    B = s.breaks()
    if spares:
        up = [b for b in B if ge(b, need)]
        first_up = min(up) if up else need
    else:
        first_up = need
    ubar = max(moq, first_up)
    starts = [moq] + [b for b in B if not le(b, moq) and le(b, ubar)]
    # a curve prices every quantity: the need gets its own start, so buying exactly the need pays the price there,
    # also when U-bar is the need itself (spares off, or no break above the need: milestone-1 finding, D-040)
    if s.curve and not le(need, moq) and le(need, ubar):
        starts.append(need)
    starts = _dedupe(starts)
    q0 = s.first_qty()
    prices = [s.price(max(st, q0)) for st in starts]
    ends = starts[1:] + [ubar]
    tiers: list[tuple[float, float, float]] = []
    for st, en, p in zip(starts, ends, prices):
        if tiers and math.isclose(tiers[-1][2], p, rel_tol=1e-12):
            tiers[-1] = (tiers[-1][0], en, p)
        else:
            tiers.append((st, en, p))
    return tiers, ubar


def tier_at(starts: list[float], q: float) -> int:
    """Index of the tier whose start is the highest at or below q (0 when q lies below every start)."""
    i = 0
    for k, st in enumerate(starts):
        if ge(q, st):
            i = k
    return i


def set_scale(part: str, spec_class: str, per_robot: float) -> float:
    """Per-robot-set rule (D-036): per-kg STRUCT and FRAME tables are in kg of reference sets."""
    if part not in PER_SET_PARTS or not per_robot:
        return 1.0
    return SET_KG.get(spec_class, DEFAULT_SET_KG) / per_robot
