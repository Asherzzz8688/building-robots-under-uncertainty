"""The world sampler (formulation F§1 "How a world is drawn", D-055; plan Task 5).

A world is fixed data: lane days per option, the part known before departure, quote days, expediting bounds and
surge multipliers. Nothing in it depends on the plan (R4), which the Benders cuts and the average-world bound need.

Storage: `tau`, `quote` and `ebar` are `Vec`s, read-only mappings over one key index shared by every world of a
draw and a numpy array, so 5,000 out-of-sample worlds of a 1,422-option network fit in memory. Hand-made worlds
may use plain dicts; read them with `tau_of`, `quote_of`, `ebar_of` (a missing key reads as typical or 0).
"""
from __future__ import annotations

import dataclasses
import math
from collections.abc import Mapping
from statistics import NormalDist
from types import SimpleNamespace

import numpy as np

from network.pass1.data import Instance, unit_cost
from network.pass1.load import DataError
from network.pass2.data import Sample, Scenario, World
from network.pass2.scenario import bounds, first_hit, lane_row, late_prices, quote_row
from network.pass2.tables import WorldTables, lane_match, split

ZQ = (-1.2815515655446006, 0.0, 1.2815515655446006, 2.3263478740408408)   # normal scores of P10, P50, P90, P99
Z90 = ZQ[2]
QCOLS = ("p10_days", "p50_days", "p90_days", "p99_days")
PHI = NormalDist().cdf


class Vec(Mapping):
    """A read-only mapping over a shared key index and a numpy array."""
    __slots__ = ("_idx", "_v")

    def __init__(self, idx: dict, v: np.ndarray):
        self._idx, self._v = idx, v

    def __getitem__(self, k):
        return float(self._v[self._idx[k]])

    def get(self, k, default=None):
        i = self._idx.get(k)
        return default if i is None else float(self._v[i])

    def __contains__(self, k):
        return k in self._idx

    def __iter__(self):
        return iter(self._idx)

    def __len__(self):
        return len(self._idx)

    def __eq__(self, other):
        if isinstance(other, Vec) and (other._idx is self._idx or other._idx == self._idx):
            return bool(np.array_equal(self._v, other._v))
        return Mapping.__eq__(self, other)

    __hash__ = None

    def __repr__(self):
        return f"Vec({dict(self.items())!r})"


def tau_of(inst: Instance, w: World, a: str) -> float:
    return w.tau.get(a, inst.options[a].days)


def quote_of(inst: Instance, w: World, i: str) -> float:
    return w.quote.get(i, inst.choices[i].ready)


def ebar_of(w: World, a: str, kind: str) -> float:
    return w.ebar.get((a, kind), 0.0)


# ---------------------------------------------------------------- strata

def state_counts(P: dict[str, float], S: int) -> dict[str, int]:
    """Worlds per tariff state: largest remainder, at least one per state, summing to S (D-053 call 8)."""
    n = len(P)
    if S < n:
        raise ValueError(f"S = {S} is below the number of tariff states ({n}); each state needs a world")
    q = {s: P[s] * S for s in P}
    c = {s: max(1, math.floor(q[s] + 1e-9)) for s in P}
    while sum(c.values()) < S:
        s = min(P, key=lambda s: (-(q[s] - c[s]), s))
        c[s] += 1
    while sum(c.values()) > S:
        s = min((s for s in P if c[s] > 1), key=lambda s: (q[s] - c[s], s))
        c[s] -= 1
    return c


# ---------------------------------------------------------------- lane days

def base_days(row: dict, z: float) -> float:
    """D-055: shift + exp(h(z)), h linear in z through ln(P - shift) at P10, P50, P90, P99, end slopes kept."""
    s = float(row["fit_shift"])
    h = [math.log(float(row[c]) - s) for c in QCOLS]
    k = 0 if z < ZQ[1] else 1 if z < ZQ[2] else 2
    slope = (h[k + 1] - h[k]) / (ZQ[k + 1] - ZQ[k])
    return s + math.exp(h[k] + slope * (z - ZQ[k]))


def _base_days_vec(shift: np.ndarray, h: np.ndarray, z: np.ndarray) -> np.ndarray:
    zq = np.array(ZQ)
    k = np.clip(np.searchsorted(zq, z, side="right") - 1, 0, 2)
    rows = np.arange(len(z))
    slope = (h[rows, k + 1] - h[rows, k]) / (zq[k + 1] - zq[k])
    return shift + np.exp(h[rows, k] + slope * (z - zq[k]))


# ---------------------------------------------------------------- preparation (once per draw)

def _f(v, default=None):
    v = (v or "").strip() if isinstance(v, str) else v
    return default if v in ("", None) else float(v)


def _chance_by_state(s: str) -> dict:
    out = {}
    for item in split(s):
        k, v = item.split(":")
        out[k] = float(v)
    return out


def _event(r: dict, table: str) -> SimpleNamespace:
    if table == "q":
        start, high = _f(r["start_day"], 0.0), _f(r.get("start_day_high"))
        low_d, mode_d, high_d = (_f(r[f"delay_days_{x}"], 0.0) for x in ("low", "mode", "high"))
        end = None
    else:
        start, high, end = _f(r["window_start_day"], 0.0), None, _f(r["window_end_day"], 365.0)
        low_d, mode_d, high_d = (_f(r[f"add_days_{x}"], 0.0) for x in ("low", "mode", "high"))
    return SimpleNamespace(
        id=r["event_id"], table=table, prob=_f(r["prob"], 0.0), by_state=_chance_by_state(r.get("prob_by_state", "")),
        group=(r.get("exclusive_group") or "").strip(), trigger=[t for t in (r.get("trigger") or "").split("|") if t],
        given=_f(r.get("prob_given_trigger"), 0.0), start=start, start_high=high, end=end,
        lag=_f(r.get("start_lag_days"), 0.0) if table == "q" else 0.0, delay=(low_d, mode_d, high_d),
        per_site_delay=(r.get("delay_draw") == "per_site"), occurrence=(r.get("occurrence") or "per_world"),
        known=str(r.get("known_before_departure", "")).strip().lower() == "true")


def _prepare(scn: Scenario, wt: WorldTables) -> SimpleNamespace:
    inst = scn.inst
    ch, op = inst.choices, inst.options
    ids = list(op)
    idx = {a: n for n, a in enumerate(ids)}
    days0 = np.array([op[a].days for a in ids])
    depart = np.array([scn.depart[a] for a in ids])
    region = [ch[op[a].src].region for a in ids]
    dest = [ch[op[a].dst].region for a in ids]
    mode = [op[a].mode for a in ids]

    # lanes: one per (origin region, destination region, mode)
    lanes, lane_pos = [], np.full(len(ids), -1)
    lane_ix = {}
    for n, a in enumerate(ids):
        if mode[n] == "internal":
            continue
        key = (region[n], dest[n], mode[n])
        if key not in lane_ix:
            lane_ix[key] = len(lanes)
            lanes.append(lane_row(wt.lane_spread, *key))
        lane_pos[n] = lane_ix[key]
    groups = sorted({r["a"] for r in wt.correlations if r["kind"] == "lane_group"}
                    | {r["b"] for r in wt.correlations if r["kind"] == "lane_group"} | {r["group"] for r in lanes})
    gi = {g: n for n, g in enumerate(groups)}
    sigma = np.eye(len(groups))
    for r in wt.correlations:
        if r["kind"] == "lane_group":
            sigma[gi[r["a"]], gi[r["b"]]] = sigma[gi[r["b"]], gi[r["a"]]] = float(r["value"])
    chol = np.linalg.cholesky(sigma) if groups else np.zeros((0, 0))
    shift = np.array([float(r["fit_shift"]) for r in lanes])
    h = np.array([[math.log(float(r[c]) - float(r["fit_shift"])) for c in QCOLS] for r in lanes]).reshape(len(lanes), 4)
    common = np.array([float(r["common_share"]) for r in lanes])
    lmax = np.array([float(r["max_days"]) for r in lanes])     # D-059: the lane's researched worst case
    lane_group = np.array([gi[r["group"]] for r in lanes], dtype=int)

    # events of both tables; triggers are root events (checked by the merge)
    events = [_event(r, "q") for r in wt.quote_events] + [_event(r, "l") for r in wt.lane_events]
    roots = [e for e in events if not e.trigger]
    triggered = [e for e in events if e.trigger]
    members: dict[str, list] = {}
    for e in roots:
        if e.group:
            members.setdefault(e.group, []).append(e)
    lane_ev = [e for e in events if e.table == "l"]
    lane_mask = {e.id: np.array([mode[n] != "internal" and lane_match(r["lanes"], region[n], dest[n], mode[n])
                                 for n in range(len(ids))])
                 for e, r in zip(lane_ev, wt.lane_events)}

    # quotes: every turnkey choice, its pair, its loadings, the events' hit rows
    tk = sorted(scn.p_on)
    tki = {i: n for n, i in enumerate(tk)}
    q0 = np.array([ch[i].ready for i in tk])
    p_on = np.array([scn.p_on[i] for i in tk])
    fam = [scn.family.get(ch[i].part, "") for i in tk]
    reg = [ch[i].region for i in tk]
    rows = [quote_row(wt.quote_delay, ch[i].region, fam[n]) for n, i in enumerate(tk)]
    p50 = np.array([max(float(r["late_days_p50"]), 1e-9) for r in rows])
    p90 = np.array([max(float(r["late_days_p90"]), 1e-9) for r in rows])
    # D-059: by its cap the buyer has the part from elsewhere. cap = min(maximum, max(floor, mult x quote days)): about a
    # month to the decision plus a fresh order of about one quote; with no floor or mult the cap is the maximum
    def cap(r, sfx, q):
        top, fl, k = float(r["late_days_max" + sfx]), _f(r.get("late_days_floor" + sfx)), \
            _f(r.get("late_days_quote_mult" + sfx))
        return top if fl is None or k is None else min(top, max(fl, k * q))
    qmax = np.array([cap(r, "", q) for r, q in zip(rows, q0)])            # the ordinary slip's maximum
    qmax_all = np.array([cap(r, "_all", q) for r, q in zip(rows, q0)])    # slip plus events, at most
    load_f = {r["a"]: float(r["value"]) for r in wt.correlations if r["kind"] == "quote_family"}
    load_r = {r["a"]: float(r["value"]) for r in wt.correlations if r["kind"] == "quote_region"}
    rho_f = np.array([load_f.get(f, load_f.get("*", 0.0)) for f in fam])
    rho_r = np.array([load_r.get(g, load_r.get("*", 0.0)) for g in reg])
    if np.any(rho_f + rho_r > 1.0):
        raise DataError("quote copula loadings sum above 1")
    fams, regs = sorted(set(fam)), sorted(set(reg))
    fam_ix = np.array([fams.index(f) for f in fam], dtype=int)
    reg_ix = np.array([regs.index(g) for g in reg], dtype=int)
    hits = {}
    for e in events:
        if e.table != "q":
            continue
        lst = []
        for n, i in enumerate(tk):
            hr = first_hit(wt.quote_event_hits, e.id, reg[n], ch[i].country, ch[i].part, fam[n])
            if hr is not None:
                lst.append((n, float(hr["hit_share"]), _f(hr.get("due_day_low")), _f(hr.get("due_day_high"))))
        hits[e.id] = lst

    # expediting bounds: typical (pre = 0) once; options with known delay are recomputed per world
    ekeys = [(a, k) for a in ids for k in sorted(bounds(scn, a, 0.0))]
    eidx = {k: n for n, k in enumerate(ekeys)}
    e0 = np.array([bounds(scn, a, 0.0)[k] for a, k in ekeys])

    # surge (D-055)
    surge = None
    if scn.settings.surge and wt.expedite_surge:
        (rule,) = wt.expedite_surge
        if rule["trigger"] != "ocean_over_days_bad" or rule["scope"] != "route":
            raise DataError(f"expedite_surge: rule {rule['scope']}/{rule['trigger']} is not one the sampler knows")
        surge = (float(rule["mult_low"]), float(rule["mult_high"]))
    ocean = np.array([m == "ocean" for m in mode])
    tau_bad = np.array([scn.tau_bad[a] for a in ids])
    route = [scn.route_of[a] for a in ids]
    return SimpleNamespace(ids=ids, idx=idx, days0=days0, depart=depart, route=route, lane_pos=lane_pos,
                           chol=chol, shift=shift, h=h, common=common, lmax=lmax, lane_group=lane_group,
                           n_lanes=len(lanes),
                           roots=roots, triggered=triggered, members=members, lane_ev=lane_ev, lane_mask=lane_mask,
                           tk=tk, tki=tki, q0=q0, p_on=p_on, p50=p50, p90=p90, qmax=qmax, qmax_all=qmax_all,
                           rho_f=rho_f, rho_r=rho_r,
                           fam_ix=fam_ix, reg_ix=reg_ix, n_fam=len(fams), n_reg=len(regs), hits=hits,
                           ekeys=ekeys, eidx=eidx, e0=e0, surge=surge, ocean=ocean, tau_bad=tau_bad)


# ---------------------------------------------------------------- one world

def _tri(rng, d) -> float:
    lo, mo, hi = d
    return lo if hi <= lo else float(rng.triangular(lo, min(max(mo, lo), hi), hi))


def _start(rng, e) -> float:
    return e.start if e.start_high is None or e.start_high <= e.start else float(rng.uniform(e.start, e.start_high))


def _draw_events(pr, xi: str, rng) -> dict:
    """Step 2: which events happen, their start day and (common) delay."""
    happened = {}

    def chance(e):
        return e.by_state.get(xi, e.prob) if e.by_state else e.prob

    def occur(e, start):
        happened[e.id] = SimpleNamespace(start=start, end=e.end, delay=None if e.per_site_delay else _tri(rng, e.delay))

    seen = set()
    for e in pr.roots:
        if e.group:
            if e.group in seen:
                continue
            seen.add(e.group)
            u, acc = rng.random(), 0.0
            for m in pr.members[e.group]:
                acc += chance(m)
                if u < acc:
                    occur(m, _start(rng, m))
                    break
            continue
        if e.occurrence == "per_site":
            continue                          # drawn site by site in step 5
        if rng.random() < chance(e):
            occur(e, _start(rng, e))
    for e in pr.triggered:
        trig = [t for t in e.trigger if t in happened]
        if not trig or rng.random() >= e.given:
            continue
        ts = max(happened[t].start for t in trig)
        occur(e, max(_start(rng, e), ts + e.lag))   # lane events: window start, lag 0 (D-053 call 5)
    return happened


def _draw_world(scn: Scenario, pr, wid: int, xi: str, seq: np.random.SeedSequence) -> World:
    r_ev, r_lane, r_q, r_s = (np.random.Generator(np.random.PCG64(s)) for s in seq.spawn(4))
    happened = _draw_events(pr, xi, r_ev)

    # 3. lane base days; 4. option days and the part known before departure
    F = pr.chol @ r_lane.standard_normal(pr.chol.shape[0])
    eps = r_lane.standard_normal(pr.n_lanes)
    z = np.sqrt(pr.common) * F[pr.lane_group] + np.sqrt(1.0 - pr.common) * eps
    base = np.minimum(_base_days_vec(pr.shift, pr.h, z), pr.lmax) if pr.n_lanes else np.zeros(0)
    tau = np.where(pr.lane_pos >= 0, base[np.maximum(pr.lane_pos, 0)] if pr.n_lanes else 0.0, pr.days0)
    pre = np.zeros(len(pr.ids))
    for e in pr.lane_ev:
        if e.id not in happened:
            continue
        hv = happened[e.id]
        hit = pr.lane_mask[e.id] & (pr.depart >= hv.start) & (pr.depart <= hv.end)
        tau = tau + hit * hv.delay
        if e.known:
            pre = pre + hit * hv.delay
    if pr.n_lanes:
        # D-059: events stop at the lane's worst case too; the known part is only what was really added
        cap = np.where(pr.lane_pos >= 0, pr.lmax[np.maximum(pr.lane_pos, 0)], np.inf)
        capped = np.minimum(tau, cap)
        start = np.where(pr.lane_pos >= 0, base[np.maximum(pr.lane_pos, 0)], pr.days0)
        pre = np.minimum(pre, np.maximum(capped - start, 0.0))
        tau = capped

    # 5. quote days: copula lateness, lognormal slip, the largest event delay
    Ff, Gr = r_q.standard_normal(pr.n_fam), r_q.standard_normal(pr.n_reg)
    e_i, zeta = r_q.standard_normal(len(pr.tk)), r_q.standard_normal(len(pr.tk))
    zl = np.sqrt(pr.rho_f) * Ff[pr.fam_ix] + np.sqrt(pr.rho_r) * Gr[pr.reg_ix] + np.sqrt(1 - pr.rho_f - pr.rho_r) * e_i
    late = np.array([PHI(v) for v in zl]) > pr.p_on
    slip = np.where(late, np.exp(np.log(pr.p50) + (np.log(pr.p90) - np.log(pr.p50)) / Z90 * zeta), 0.0)
    slip = np.minimum(slip, pr.qmax)          # D-059: by then the buyer has the part from elsewhere
    ev_delay = np.zeros(len(pr.tk))
    names = []
    for e in [*pr.roots, *pr.triggered]:
        if e.table != "q":
            continue
        if e.occurrence == "per_site":
            hit_any = False
            for n, share, lo, hi in pr.hits[e.id]:
                if r_q.random() >= (e.by_state.get(xi, e.prob) if e.by_state else e.prob):
                    continue
                st = _start(r_q, e)
                if _due_ok(pr.q0[n], st, lo, hi) and r_q.random() < share:
                    ev_delay[n] = max(ev_delay[n], _tri(r_q, e.delay))
                    hit_any = True
            if hit_any:
                names.append(e.id)
            continue
        if e.id not in happened:
            continue
        hv = happened[e.id]
        ok = [(n, share) for n, share, lo, hi in pr.hits[e.id] if _due_ok(pr.q0[n], hv.start, lo, hi)]
        if e.occurrence == "one_site":
            ok = [ok[int(r_q.integers(len(ok)))]] if ok else []
        for n, share in ok:
            if r_q.random() < share:
                d = hv.delay if hv.delay is not None else _tri(r_q, e.delay)
                ev_delay[n] = max(ev_delay[n], d)
    quote = pr.q0 + np.minimum(slip + ev_delay, pr.qmax_all)       # D-059

    # 6. expediting bounds where part of the delay is known before departure
    ebar = pr.e0.copy()
    for n in np.flatnonzero(pre):
        a = pr.ids[n]
        for k, v in bounds(scn, a, float(pre[n])).items():
            ebar[pr.eidx[(a, k)]] = v

    # 7. surge (D-055, route rule): routes whose ocean lane runs past its bad case
    surge = {}
    if pr.surge is not None:
        late_o = pr.ocean & (tau > pr.tau_bad)
        for o in sorted({pr.route[n] for n in np.flatnonzero(late_o)}):
            surge[o] = float(r_s.uniform(*pr.surge))

    events = tuple(e for e in happened) + tuple(names)
    return World(id=wid, state=xi, tau=Vec(pr.idx, tau), pre={pr.ids[n]: float(pre[n]) for n in np.flatnonzero(pre)},
                 quote=Vec(pr.tki, quote), ebar=Vec(pr.eidx, ebar), events=events, surge=surge)


def _due_ok(due: float, start: float, lo, hi) -> bool:
    """A site is hit only if its quote comes due on or after the event starts, inside the row's due window."""
    if due < start:
        return False
    if lo is not None and due < lo:
        return False
    return hi is None or due <= hi


# ---------------------------------------------------------------- samples

def draw_worlds(scn: Scenario, wt: WorldTables, S: int, seed: int) -> tuple[list[World], list[float]]:
    counts = state_counts(scn.states, S)
    pr = _prepare(scn, wt)
    seqs = np.random.SeedSequence(seed).spawn(S)
    worlds, p = [], []
    wid = 0
    for xi in sorted(counts):
        for _ in range(counts[xi]):
            worlds.append(_draw_world(scn, pr, wid, xi, seqs[wid]))
            p.append(scn.states[xi] / counts[xi])
            wid += 1
    return worlds, p


def _slowest(inst: Instance, w: World, order: list[str]) -> float:
    """The slowest plan's robot ready day in a world, forward pass without expediting (F§2 H)."""
    late = {}
    for i in order:
        c = inst.choices[i]
        if c.path == "T":
            late[i] = quote_of(inst, w, i)
            continue
        s = 0.0
        for part in inst.parts[c.part].children:
            ins = inst.opts_in(i, part)
            if ins:
                s = max(s, max(late[inst.options[a].src] + tau_of(inst, w, a) for a in ins))
        late[i] = c.ready + s
    return max(late.values())


def _topo(inst: Instance) -> list[str]:
    order, seen = [], set()

    def go(i):
        if i in seen:
            return
        seen.add(i)
        c = inst.choices[i]
        if c.path != "T":
            for part in inst.parts[c.part].children:
                for a in inst.opts_in(i, part):
                    go(inst.options[a].src)
        order.append(i)

    for i in inst.choices:
        go(i)
    return order


def with_lam(inst: Instance, tau: Mapping) -> Instance:
    """Options' lam and lam_parts at the given days (carrying is linear in days); typical days stay."""
    ops = {}
    for a, o in inst.options.items():
        if o.mode == "internal":
            ops[a] = o
            continue
        lam, lp = unit_cost(usd_per_kg=o.usd_per_kg, kg=o.kg, vhat=inst.choices[o.src].vhat, days=tau.get(a, o.days),
                            imp=o.imp, cross=o.cross, ocean=o.mode == "ocean", programs=o.programs, fees=inst.fees)
        ops[a] = dataclasses.replace(o, lam=lam, lam_parts=lp)
    return inst.with_(options=ops)


def bind(scn: Scenario, worlds: list[World], p: list[float], seed: int | None = None) -> Sample:
    inst, st = scn.inst, scn.settings
    order = _topo(inst)
    H = max(_slowest(inst, w, order) for w in worlds)
    tmax = {a: max(tau_of(inst, w, a) for w in worlds) for a in inst.options}
    tau_bar = {a: sum(q * tau_of(inst, w, a) for w, q in zip(worlds, p)) for a in inst.options}
    M = {a: H + tmax[a] + inst.choices[o.dst].ready for a, o in inst.options.items()}
    if scn.theta_new:
        tmin = min(scn.t_eff.values())
        Mp = {a: H + tmax[a] - tmin for a in inst.options}
        psi_p = max(th * scn.vbar[k] for (k, n, xi), th in scn.theta_new.items()) / min(p)
    else:
        Mp, psi_p = {a: 0.0 for a in inst.options}, 0.0
    max_days = H - inst.deadline if inst.deadline is not None else 1.0
    late = late_prices(st.psi or 0.0, st.growth, max_days)
    return Sample(worlds=worlds, p=list(p), H=H, M=M, Mp=Mp, psi_p=psi_p, tau_bar=tau_bar,
                  inst_bar=with_lam(inst, tau_bar), late=late, seed=seed)


def draw_sample(scn: Scenario, wt: WorldTables, S: int, seed: int) -> Sample:
    return bind(scn, *draw_worlds(scn, wt, S, seed), seed)


def typical_sample(scn: Scenario) -> Sample:
    inst = scn.inst
    w = World(id=0, state="TODAY", tau={a: o.days for a, o in inst.options.items()}, pre={},
              quote={i: c.ready for i, c in inst.choices.items() if c.path == "T"},
              ebar={(a, k): v for a in inst.options for k, v in bounds(scn, a, 0.0).items()})
    return bind(scn, [w], [1.0])


def average_world(smp: Sample, state: str) -> World:
    """The state's worlds averaged (Jensen block, F§6.3): weighted means of tau, quote, ebar and pre; no surge."""
    ws = [(w, q) for w, q in zip(smp.worlds, smp.p) if w.state == state]
    if not ws:
        raise ValueError(f"no world in state {state}")
    tot = sum(q for _, q in ws)
    inst = smp.inst_bar

    def mean(get, keys):
        return {k: sum(q * get(w, k) for w, q in ws) / tot for k in keys}

    first = ws[0][0]
    if all(isinstance(w.tau, Vec) and w.tau._idx is first.tau._idx for w, _ in ws):
        wts = np.array([q for _, q in ws]) / tot
        tau = Vec(first.tau._idx, sum(c * w.tau._v for (w, _), c in zip(ws, wts)))
        quote = Vec(first.quote._idx, sum(c * w.quote._v for (w, _), c in zip(ws, wts)))
        ebar = Vec(first.ebar._idx, sum(c * w.ebar._v for (w, _), c in zip(ws, wts)))
    else:
        tau = mean(lambda w, a: tau_of(inst, w, a), inst.options)
        quote = mean(lambda w, i: quote_of(inst, w, i), [i for i, c in inst.choices.items() if c.path == "T"])
        ebar = mean(lambda w, k: ebar_of(w, *k), sorted({k for w, _ in ws for k in w.ebar}))
    pre_keys = sorted({a for w, _ in ws for a in w.pre})
    pre = {a: v for a, v in mean(lambda w, a: w.pre.get(a, 0.0), pre_keys).items() if v}
    return World(id=-1, state=state, tau=tau, pre=pre, quote=quote, ebar=ebar, events=(), surge={})
