"""Brute force for the toy tests: every one-supplier plan, every spare quantity up to a break, costed by recompute.

The referee for the MILP (Tasks 8-9): one supplying option per (buyer, input), followed down from the robot; each
tiered choice may buy its need or any tier start above it up to U-bar; plans that use both paths of a site, break a
minimum order, miss the deadline or the budget, or fall below the US-content floor are dropped.
"""
from __future__ import annotations

import itertools

from network.pass1.data import Instance
from network.pass1.prices import ge, le
from network.pass1.recompute import recompute, solution_from_plan


def _assignments(inst: Instance):
    r = inst.robot_choice

    def expand(pending, assign, used):
        if not pending:
            yield dict(assign)
            return
        (j, c), rest = pending[0], pending[1:]
        for a in inst.opts_in(j, c):
            i = inst.options[a].src
            ci = inst.choices[i]
            if any(inst.choices[u].site == ci.site and u != i for u in used):
                continue
            more = []
            if i not in used and ci.path == "C":
                more = [(i, cc) for cc in inst.parts[ci.part].children]
            assign[(j, c)] = a
            yield from expand(rest + more, assign, used | {i})
            del assign[(j, c)]

    yield from expand([(r, c) for c in inst.parts[inst.choices[r].part].children], {}, {r})


def _topo(inst: Instance, assign: dict) -> list[str]:
    """Buyers before their suppliers."""
    sup = {}
    for (j, c), a in assign.items():
        sup.setdefault(j, []).append(inst.options[a].src)
    seen, order = set(), []

    def visit(i):
        if i in seen:
            return
        seen.add(i)
        for k in sup.get(i, []):
            visit(k)
        order.append(i)
    visit(inst.robot_choice)
    return order[::-1]


def brute(inst: Instance):
    r = inst.robot_choice
    best = None
    for assign in _assignments(inst):
        order = _topo(inst, assign)
        outs = {}
        for (j, c), a in assign.items():
            outs.setdefault(inst.options[a].src, []).append(a)

        def rec_q(k, q, x):
            if k == len(order):
                yield dict(q), dict(x)
                return
            i = order[k]
            c = inst.choices[i]
            need = inst.n if i == r else sum(x[a] for a in outs.get(i, []))
            cands = [need] if i == r else [need] + [t.start for t in c.tiers if t.start > need and le(t.start, c.ubar)]
            for qi in cands:
                if i != r and not le(qi, c.ubar):
                    continue
                if c.moq and qi < c.moq and not ge(qi, c.moq):
                    continue
                q2, x2 = dict(q), dict(x)
                q2[i] = qi
                if i != r and qi > need:
                    x2[outs[i][0]] += qi - need          # spares travel with the order
                if c.path == "C":
                    for part, b in inst.parts[c.part].children.items():
                        x2[assign[(i, part)]] = b * qi
                yield from rec_q(k + 1, q2, x2)

        for q, x in rec_q(0, {}, {}):
            sol = solution_from_plan(inst, q, x)
            rc = recompute(inst, sol)
            ready = rc.ready[r]
            if inst.deadline is not None and ready > inst.deadline + 1e-9:
                continue
            if inst.budget is not None and rc.total > inst.budget + 1e-9:
                continue
            s = inst.settings
            if s.us_floor:
                if s.us_level == "full":
                    L = [i for i in q if q[i] > 0]
                    nu = lambda i: inst.choices[i].tiers[sol.tier[i]].kappa
                else:
                    L = sorted({inst.options[a].src for a in x if x[a] > 0 and inst.options[a].dst == r})
                    nu = lambda i: inst.choices[i].tiers[sol.tier[i]].price
                if sum(((1.0 if inst.choices[i].us_made else 0.0) - s.us_floor) * nu(i) * q[i] for i in L) < -1e-9:
                    continue
            key = (round(rc.total, 9), ready)
            if best is None or key < best:
                best = key
    return None if best is None else (best[0], best[1])
