"""The second stage S1–S6 written once, as data (formulation F§5.2, F§6.2; plan Task 6).

Every row reads   sum(terms[v] * v) >= const + sum(first[k] * x_k)
over second-stage variables v (all >= 0) and first-stage values x. The extensive form, the average-world blocks,
the Benders subproblems, the cuts and the out-of-sample pricing all read these rows, so the second stage has one
source of truth.

First-stage keys:  ("z", i), ("y", a), ("w", k, n), ("Z", xi), ("zl", world_id), ("zc", world_id)
Second-stage keys: ("t", i), ("e", a, kind), ("l", k) for the k-th late day (D-054), ("lp", k, n)
"""
from __future__ import annotations

from dataclasses import dataclass

from network.pass2.data import Sample, Scenario, World
from network.pass2.sampler import ebar_of, quote_of, tau_of
from network.pass2.scenario import chi


@dataclass
class Row:
    kind: str
    key: tuple
    terms: dict
    const: float
    first: dict


def _scope(scn: Scenario, used: set | None):
    inst = scn.inst
    if used is None:
        return list(inst.options), list(inst.choices)
    ch = {inst.robot_choice}
    for a in used:
        o = inst.options[a]
        ch.update((o.src, o.dst))
    return [a for a in inst.options if a in used], [i for i in inst.choices if i in ch]


def world_rows(scn: Scenario, smp: Sample, world: World, *, used: set | None = None, promised: set | None = None,
               hard_promises: bool = False) -> list[Row]:
    inst, st = scn.inst, scn.settings
    ch, op = inst.choices, inst.options
    opts, chs = _scope(scn, used)
    rows: list[Row] = []
    K = len(smp.late)
    D, B = inst.deadline, inst.budget
    r = inst.robot_choice

    # S1: a turnkey part is ready on its quote
    for i in chs:
        if ch[i].path == "T":
            rows.append(Row("S1", ("S1", i), {("t", i): 1.0}, 0.0, {("z", i): quote_of(inst, world, i)}))
    # S2: ready after the last input arrives, less days bought back, plus the make time
    for a in opts:
        o = op[a]
        terms = {("t", o.dst): 1.0, ("t", o.src): -1.0}
        for g in scn.segments.get(a, ()):
            terms[("e", a, g.kind)] = 1.0
        m_j = ch[o.dst].ready
        rows.append(Row("S2", ("S2", a), terms, tau_of(inst, world, a) + m_j - smp.M[a], {("y", a): smp.M[a]}))
    # S3: expediting only on a used option, up to each segment's bound
    for a in opts:
        for g in scn.segments.get(a, ()):
            rows.append(Row("S3", ("S3", a, g.kind), {("e", a, g.kind): -1.0}, 0.0,
                            {("y", a): -ebar_of(world, a, g.kind)}))
    # S4: days late, priced by the day (D-054); hard and chance modes (F§5.2)
    if D is not None:
        if st.deadline_mode == "hard":
            rows.append(Row("S4", ("S4",), {("t", r): -1.0}, -D, {}))
        else:
            terms = {("l", k): 1.0 for k in range(1, K + 1)}
            terms[("t", r)] = -1.0
            # D-058: zc = 1 when the world's late cost is at its ceiling; its late days then cost nothing here and
            # the ceiling is paid in the first stage (sum p C zc), so the second stage stays an LP
            cap = {("zc", world.id): -(smp.H - D)} if st.ceiling is not None else {}
            rows.append(Row("S4", ("S4",), terms, -D, cap))
            for k in range(1, K):
                rows.append(Row("L", ("L", k), {("l", k): -1.0}, -1.0, {}))
            if st.deadline_mode == "chance":
                rows.append(Row("CH", ("CH",), {("l", k): -1.0 for k in range(1, K + 1)}, 0.0,
                                {("zl", world.id): -(smp.H - D)}))
    # S5: a promised entry clears before each duty it promised to beat (duties the world's state holds)
    xi = world.state
    for a in opts:
        o = op[a]
        k = o.entry
        if not k or k not in scn.entry_duties:
            continue
        for n in scn.entry_duties[k]:
            if (k, n, xi) not in scn.theta_new:
                continue
            if promised is not None and (k, n) not in promised:
                continue
            terms = {("t", o.src): -1.0}
            for g in scn.segments.get(a, ()):
                terms[("e", a, g.kind)] = 1.0
            if not hard_promises:
                terms[("lp", k, n)] = 1.0
            Mp = smp.Mp[a]
            rows.append(Row("S5", ("S5", a, n), terms, tau_of(inst, world, a) - scn.t_eff[(n, xi)] - 2 * Mp,
                            {("w", k, n): Mp, ("y", a): Mp}))
    # S6: expediting is paid within the budget
    if B is not None:
        terms = {("e", a, g.kind): -chi(scn, world, a, g) for a in opts for g in scn.segments.get(a, ())}
        rows.append(Row("S6", ("S6",), terms, -B, {("Z", xi): 1.0}))
    # t <= H
    for i in chs:
        rows.append(Row("H", ("H", i), {("t", i): -1.0}, -smp.H, {}))
    return rows


def objective(scn: Scenario, smp: Sample, world: World) -> dict:
    out = {}
    for a, segs in scn.segments.items():
        for g in segs:
            out[("e", a, g.kind)] = chi(scn, world, a, g)
    if scn.settings.deadline_mode != "hard":
        for k, c in enumerate(smp.late, start=1):
            out[("l", k)] = c
    for k, ns in scn.entry_duties.items():
        for n in ns:
            out[("lp", k, n)] = smp.psi_p
    return out
