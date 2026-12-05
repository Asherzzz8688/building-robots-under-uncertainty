"""Sample average approximation: M replications, the out-of-sample upper bound, the optimality-gap statistics, and
the pilot that times both methods (formulation F§6.1; plan Task 12)."""
from __future__ import annotations

import dataclasses
import math
import statistics
import time
from dataclasses import dataclass, field

import numpy as np

from network.pass2.benders import BENDERS_SCALE_MAX, cut_scale, solve_benders
from network.pass2.data import Plan2, Scenario
from network.pass2.evaluate import Priced, price_plan
from network.pass2.extensive import solve_ef
from network.pass2.sampler import draw_sample, draw_worlds
from network.pass2.tables import WorldTables

T975 = (12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228, 2.201, 2.179, 2.160, 2.145, 2.131,
        2.120, 2.110, 2.101, 2.093, 2.086, 2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042)


def t975(df: int) -> float:
    if df < 1:
        return math.inf
    return T975[df - 1] if df <= len(T975) else 1.96


@dataclass
class SAAResult:
    values: list
    lb: float
    lb_half: float
    plans: list
    priced: list
    best: int
    ub: float
    ub_half: float
    gap: float
    gap_hi: float
    target_met: bool
    out_worlds: int
    ub_boot_half: float = 0.0
    ub_real: float = float("nan")       # the best plan under the real duty step: the decision number
    ub_real_half: float = float("nan")
    ub_broken: int = 0                  # promises the best plan broke on the worlds its upper bound is priced on
    seconds: float = 0.0
    extra: dict = field(default_factory=dict)


def boot_half(costs: list[float], weights: list[float] | None = None, seed: int = 0, n: int = 2000) -> float:
    """Half the width of a 95% percentile bootstrap interval on the (weighted) mean (A-012, D-055)."""
    c = np.asarray(costs, dtype=float)
    N = len(c)
    if N == 0:
        return 0.0
    w = np.ones(N) if not weights else np.asarray(weights, dtype=float)
    rng = np.random.default_rng(seed)
    means = np.empty(n)
    chunk = max(1, int(2_000_000 // N))
    for s in range(0, n, chunk):
        k = min(chunk, n - s)
        idx = rng.integers(0, N, size=(k, N))
        ww = w[idx]
        means[s:s + k] = (ww * c[idx]).sum(axis=1) / ww.sum(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return float(hi - lo) / 2


def summarize(values: list[float], priced: list[Priced], out_worlds: int = 0, ub_priced: Priced | None = None) -> SAAResult:
    """The best plan is the cheapest in `priced`; its upper bound is `ub_priced`, the same plan priced on worlds apart
    from those that chose it (A-017), or, without it, its own price in `priced`."""
    M = len(values)
    lb = statistics.fmean(values)
    lb_half = t975(M - 1) * statistics.stdev(values) / math.sqrt(M) if M > 1 else math.inf
    best = min(range(len(priced)), key=lambda i: (priced[i].mean, i))
    pb = priced[best] if ub_priced is None else ub_priced
    ub, ub_half = pb.mean, pb.half95
    bh = boot_half(pb.per_world, getattr(pb, "weights", None)) if pb.per_world else 0.0
    gap_hi = (ub + max(ub_half, bh)) - (lb - lb_half)
    return SAAResult(values=list(values), lb=lb, lb_half=lb_half, plans=[], priced=list(priced), best=best, ub=ub,
                     ub_half=ub_half, gap=ub - lb, gap_hi=gap_hi, target_met=gap_hi <= 0.01 * ub,
                     out_worlds=out_worlds or pb.n, ub_boot_half=bh, ub_broken=pb.broken)


def solve(scn: Scenario, smp) -> Plan2:
    """Benders when asked and its cuts stay within BENDERS_SCALE_MAX; past it the extensive form, saying why."""
    if scn.settings.method != "benders":
        return solve_ef(scn, smp)
    sc = cut_scale(scn, smp)
    if sc <= BENDERS_SCALE_MAX:
        return solve_benders(scn, smp)
    plan = solve_ef(scn, smp)
    plan.extra["benders_skipped"] = (f"cuts would carry coefficients up to {sc:.1e} (the dearest late day times the "
                                     f"longest big-M), above {BENDERS_SCALE_MAX:.0e}, the largest scale at which Benders "
                                     "was checked against the extensive form; past it the Benders master is not "
                                     "numerically reliable; solved as the extensive form")
    return plan


def plan_key(plan: Plan2) -> tuple:
    return (frozenset((a, round(v, 6)) for a, v in plan.base.x.items() if v > 1e-9), plan.w)


def run_saa(scn: Scenario, wt: WorldTables) -> SAAResult:
    """M replications at seeds seed + m; one out-of-sample set of S' worlds at seed + 1000, shared by every plan, picks
    the best. A replication stopped by the time limit, or at a MIP gap above zero (D-065), contributes its proven bound
    to the lower-bound estimate. Plans
    are priced under the model's own duty rule, so the upper bound prices the costs the lower bound does and the gap is
    an optimality gap (review finding 5). The best plan's mean on the worlds that chose it is the least of M noisy
    estimates and flatters it, so its upper bound, and its cost under the real duty step (the decision number), are
    priced on a second set of S' worlds at seed + 2000 (A-017; Mak, Morton and Wood 1999)."""
    st = scn.settings
    t0 = time.perf_counter()
    plans, values, no_plan, stopped, at_gap = [], [], [], [], []
    for m in range(st.M):
        plan = solve(scn, draw_sample(scn, wt, st.S, st.seed + m))
        if plan.base is None:           # e.g. hard promise rows no plan keeps in this sample: say so and go on
            no_plan.append(dict(replication=m, seed=st.seed + m, status=plan.status))
            continue
        plans.append(plan)
        # D-065: a solve stopped at a MIP gap above zero is "optimal" to the solver, but its value can sit up to the
        # gap above the sample's optimum; only a proven value or the proven bound belongs in a lower bound.
        proven = plan.status == "optimal" and (st.mip_gap == 0 or plan.gap <= 1e-9)
        values.append(plan.objective if proven else plan.bound)
        if plan.status != "optimal":    # its proven bound, not its value, enters the lower bound: say so (A-017)
            stopped.append(dict(replication=m, seed=st.seed + m, status=plan.status, found=plan.objective,
                                bound=plan.bound))
        elif not proven:
            at_gap.append(dict(replication=m, seed=st.seed + m, found=plan.objective, bound=plan.bound,
                               gap=plan.gap))
    if not plans:
        nan = float("nan")
        return SAAResult(values=[], lb=nan, lb_half=nan, plans=[], priced=[], best=-1, ub=nan, ub_half=nan, gap=nan,
                         gap_hi=nan, target_met=False, out_worlds=0, seconds=time.perf_counter() - t0,
                         extra={"no_plan": no_plan})
    worlds, p = draw_worlds(scn, wt, st.S_out, st.seed + 1000)
    cache: dict = {}
    priced = []
    for plan in plans:
        k = plan_key(plan)
        if k not in cache:
            cache[k] = price_plan(scn, plan, worlds, p, rule="model")
        priced.append(cache[k])
    best = min(range(len(priced)), key=lambda i: (priced[i].mean, i))
    apart, pa = draw_worlds(scn, wt, st.S_out, st.seed + 2000)
    res = summarize(values, priced, len(worlds), ub_priced=price_plan(scn, plans[best], apart, pa, rule="model"))
    res.plans = plans
    real = price_plan(scn, plans[res.best], apart, pa)
    res.ub_real, res.ub_real_half = real.mean, real.half95
    res.extra["ub_rule"] = "model"
    res.extra["ub_worlds"] = (f"the best plan was chosen on {len(worlds):,} fresh worlds (seed {st.seed + 1000}); its "
                              f"upper bound is priced on {len(apart):,} others (seed {st.seed + 2000})")
    if no_plan:
        res.extra["no_plan"] = no_plan
    if stopped:
        res.extra["time_limited"] = stopped
    if at_gap:
        res.extra["stopped_at_gap"] = at_gap
    res.seconds = time.perf_counter() - t0
    res.extra["distinct_plans"] = len(cache)
    return res


def pilot(scn: Scenario, wt: WorldTables, sizes=(25, 50, 100, 200)) -> list[dict]:
    """Per S and method: time, objective, nodes, cuts and size, on one sample per S (seed = settings.seed). Benders is
    timed as itself even past BENDERS_SCALE_MAX, with the sample's cut scale and whether it matched the extensive form."""
    rows = []
    for S in sizes:
        smp = draw_sample(scn, wt, S, scn.settings.seed)
        sc = cut_scale(scn, smp)
        for method, fn in (("ef", solve_ef), ("benders", solve_benders)):
            s = dataclasses.replace(scn, settings=dataclasses.replace(scn.settings, method=method))
            t0 = time.perf_counter()
            plan = fn(s, smp)
            rows.append(dict(S=S, method=method, seconds=time.perf_counter() - t0, status=plan.status,
                             objective=plan.objective, bound=plan.bound, gap=plan.gap, nodes=plan.nodes,
                             cuts=dict(plan.cuts), vars=plan.size.get("vars"), binaries=plan.size.get("binaries"),
                             rows=plan.size.get("constraints"), cut_scale=sc))
        ef, bd = rows[-2]["objective"], rows[-1]["objective"]
        rows[-1]["agrees_with_ef"] = bool(ef is not None and bd is not None
                                          and abs(bd - ef) <= 1e-6 * max(1.0, abs(ef)))
    return rows
