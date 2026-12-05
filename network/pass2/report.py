"""Result files of a pass-2 run (plan Task 13): the plan, its worlds, the comparisons, the SAA statistics, the ψ
sweep, the flags, a plain-words summary and two pictures."""
from __future__ import annotations

import dataclasses
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from network.pass1.report import BLUE, INK, INK2, ORANGE, _style, _write  # noqa: E402
from network.pass2.data import PENALTY_DAY_CAP  # noqa: E402
from network.pass2.recompute2 import _price  # noqa: E402

LABEL_WORDS = {"simulated": "simulated best guess, reason written down", "derived": "derived from sourced numbers",
               "sourced": "sourced"}


def _f(v):
    if v is None:
        return None
    v = float(v)
    return None if math.isnan(v) else (v if math.isfinite(v) else str(v))


def _usd(v) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "n/a"
    return f"${v:,.0f}"


def cap_day(late: tuple) -> int | None:
    """The first day whose price reaches the cap, if the day prices reach it (D-054)."""
    return len(late) if late and late[-1] >= PENALTY_DAY_CAP else None


def plan_dict(scn, plan) -> dict:
    inst, base = scn.inst, plan.base
    return dict(
        status=plan.status, method=plan.method, objective=_f(plan.objective), first_cost=_f(plan.first_cost),
        recourse=_f(plan.recourse), bound=_f(plan.bound), gap=_f(plan.gap), seconds=plan.seconds, cuts=plan.cuts,
        size=plan.size,
        makers=[dict(choice=i, part=inst.choices[i].part, site=inst.choices[i].site, path=inst.choices[i].path,
                     q=base.q.get(i, 0.0), tier=base.tier.get(i, 0))
                for i in sorted(base.used_choices) if base.q.get(i, 0.0) > 1e-9],
        lanes=[dict(option=a, src=inst.options[a].src, dst=inst.options[a].dst, mode=inst.options[a].mode,
                    x=base.x[a], entry=inst.options[a].entry) for a in sorted(base.used_options)],
        promises=[dict(entry=k, duty=n, start_by_state={xi: scn.t_eff[(n, xi)] for xi in scn.states
                                                        if (k, n, xi) in scn.theta_new})
                  for k, n in sorted(plan.w)],
        bond=[dict(entry=k, state=xi, usd=v) for (k, xi), v in sorted(plan.bond.items())],
        Z_by_state=plan.z_state, labels=scn.labels)


def write_results(out: Path, run: dict) -> list[Path]:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    scn, smp, plan, priced = run["scn"], run["smp"], run["plan"], run["priced"]
    paths = []

    def put(name, obj):
        p = out / name
        p.write_text(json.dumps(obj, indent=2, default=str), encoding="utf-8")
        paths.append(p)

    put("plan.json", plan_dict(scn, plan))

    rows = []
    for w, p, ws in zip(smp.worlds, smp.p, plan.worlds):
        exp = {f"{a}:{k}": v for (a, k), v in sorted(ws.e.items())}
        usd = sum(_price(scn, w, a, k) * v for (a, k), v in ws.e.items())
        rows.append([w.id, w.state, p, ";".join(map(str, w.events)), ws.late,
                     int(plan.extra.get("zc", {}).get(w.id, 0.0) > 0.5),
                     ";".join(f"{k}={v:.4g}" for k, v in exp.items()), usd, ws.value,
                     plan.z_state.get(w.state, 0.0) + ws.value])
    _write(out / "worlds.csv", ["world", "state", "weight", "events", "late_days", "at_ceiling", "expedite_days",
                                "expedite_usd", "recourse_usd", "total_usd"], rows)
    paths.append(out / "worlds.csv")

    c = dict(RP=_f(plan.objective), RP_out=_f(priced.mean), RP_out_half95=_f(priced.half95))
    if run.get("ev") is not None:
        ev = run["ev"]
        c.update(EV=_f(ev.objective), EEV_in=_f(run.get("eev_in")))
        if run.get("eev_out") is not None:
            c.update(EEV_out=_f(run["eev_out"].mean), VSS_out=_f(run["eev_out"].mean - priced.mean))
        if run.get("eev_in") is not None and run.get("rp_in") is not None:
            # both plans priced on the sample under the out-of-sample rule: a broken promise pays the real duty
            c.update(RP_in=_f(run["rp_in"]), VSS_in=_f(run["eev_in"] - run["rp_in"]))
    if run.get("ws") is not None:
        c.update(WS=_f(run["ws"]), EVPI=_f(plan.objective - run["ws"]))
    if run.get("pass1") is not None:
        p1, pp = run["pass1"], run.get("pass1_priced")
        c["pass1"] = dict(status=p1.status, first_cost=_f(p1.first_cost), out_mean=_f(pp.mean) if pp else None,
                          out_half95=_f(pp.half95) if pp else None,
                          over_budget={xi: _f(v) for xi, v in pp.over_budget.items()} if pp else {})
    if run.get("robust") is not None:
        c["robust"] = [dict(gamma=g, status=pl.status, first_cost=_f(pl.first_cost) if pl.base else None,
                            out_mean=_f(pp.mean) if pp else None, why=pl.extra.get("why"),
                            why_text=pl.extra.get("why_text")) for g, pl, pp in run["robust"]]
    put("comparisons.json", c)

    if run.get("saa") is not None:
        r = run["saa"]
        put("saa.json", dict(values=r.values, lb=r.lb, lb_half=_f(r.lb_half), ub=r.ub, ub_half=r.ub_half,
                             ub_boot_half=r.ub_boot_half, ub_real=_f(r.ub_real), ub_real_half=_f(r.ub_real_half),
                             gap=r.gap, gap_hi=_f(r.gap_hi), target_met=r.target_met, ub_broken=r.ub_broken,
                             out_worlds=r.out_worlds, best=r.best, out_means=[p.mean for p in r.priced],
                             seconds=r.seconds, **r.extra))
    if run.get("pilot") is not None:
        put("pilot.json", run["pilot"])
    if run.get("sweep") is not None:
        keys = ["psi", "psi_per_robot", "kind", "status", "objective", "first_cost", "late_mean", "p_late",
                "worlds_late", "expedite_mean", "changed", "note"]
        _write(out / "sweep.csv", keys, [[(";".join(r[k]) if k == "changed" and k in r else r.get(k)) for k in keys]
                                         for r in run["sweep"]])
        paths.append(out / "sweep.csv")
        paths += _sweep_picture(out, scn, run["sweep"])
    if run.get("robust") is not None:
        paths += _robust_picture(out, run["robust"])
    put("flags.json", [dataclasses.asdict(f) for f in run.get("flags", [])])
    (out / "summary.md").write_text(summary(run), encoding="utf-8")
    paths.append(out / "summary.md")
    return paths


def summary(run: dict) -> str:
    scn, smp, plan, priced, req = run["scn"], run["smp"], run["plan"], run["priced"], run["request"]
    inst, st = scn.inst, scn.settings
    L = [f"# Pass 2: {inst.robot}, {inst.n} robots, deadline day {inst.deadline:g}, "
         f"budget {_usd(inst.budget) if inst.budget else 'none'}", ""]
    L.append(f"**Request:** {req.get('command', '')}")
    L.append("")
    psi = st.psi or 0.0
    if st.growth == 1.0 or psi == 0:
        line = f"**Late cost:** every day late costs {_usd(psi)} for the order ({_usd(psi / inst.n)} per robot)"
    else:
        cd = cap_day(smp.late)
        tail = (f". Day {cd} is the first to cost {_usd(PENALTY_DAY_CAP)} or more, so from day {cd} on every day costs "
                f"{_usd(smp.late[-1])}" if cd else "")
        line = (f"**Late cost:** the first day late costs ψ = {_usd(psi)} for the order ({_usd(psi / inst.n)} per robot "
                f"times N = {inst.n}), and each further day costs {st.growth:g} times the day before (D-054){tail}")
    if st.ceiling is not None:
        basis = req.get("ceiling_basis")
        line += (f", up to a ceiling of {_usd(st.ceiling)} per world{f' ({basis})' if basis else ''}, reached after "
                 f"{st.ceiling / psi:.1f} days at the first day's price (D-058): past it a late day costs nothing more, "
                 f"as under a contract's cap on delay damages. Fresh worlds reach the ceiling in "
                 f"{100 * priced.at_ceiling:.1f}% of cases (weighted)")
    L.append(line + ".")
    L.append("")
    L.append(f"**Plan** ({plan.method}, {len(smp.worlds)} worlds in sample): {len(plan.base.used_options)} lanes, "
             f"{sum(1 for i in plan.base.used_choices if plan.base.q.get(i, 0) > 1e-9)} makers, "
             f"{len(plan.w)} promise(s) to clear customs before a new duty starts.")
    if plan.status == "optimal":
        L.append(f"**Solve:** optimal (MIP gap {100 * (plan.gap if plan.gap == plan.gap else 0.0):.2f}%).")
    else:
        L.append(f"**Solve:** {plan.status}, with a MIP gap of {100 * plan.gap:.1f}% (best bound {_usd(plan.bound)}): the "
                 "plan is the best found, not proven optimal.")
    lk = plan.extra.get("leaks", {})
    if lk:
        tiny = max([*lk.get("q", {}).values(), *lk.get("x", {}).values()])
        L.append(f"The solver left tiny flows (at most {tiny:.2g} units) at {len(lk.get('q', {}))} maker(s) and "
                 f"{len(lk.get('x', {}))} lane(s) whose binary was off, within its integrality tolerance; they were "
                 "dropped, since the model charged no setup for them (D-062).")
    if plan.extra.get("benders_skipped"):
        L.append("")
        L.append(f"**Method:** Benders was asked for, but its {plan.extra['benders_skipped']}.")
    L.append("")
    L.append("| tariff state | chance | plan cost in that state |")
    L.append("|---|---|---|")
    for xi, P in scn.states.items():
        L.append(f"| {xi} | {P:.2f} | {_usd(plan.z_state.get(xi))} |")
    L.append("")
    L.append(f"**In sample:** expected cost {_usd(plan.objective)} = plan {_usd(plan.first_cost)} + expediting, "
             f"lateness and broken promises {_usd(plan.recourse)}.")
    L.append(f"**Out of sample** ({priced.n:,} fresh worlds): expected cost {_usd(priced.mean)} ± {_usd(priced.half95)} "
             f"(95%). The robots are late in {100 * priced.p_late:.1f}% of worlds, {priced.late_mean:.2f} days on average; "
             f"expediting averages {_usd(priced.expedite_mean)}, new duty {_usd(priced.duty_new_mean)}; "
             f"{priced.broken} promise(s) broken.")
    L.append("")
    if any(run.get(k) is not None for k in ("ev", "ws", "pass1", "robust")):
        L.append("## Comparisons")
        L.append("")
        L.append("| plan | in sample | out of sample |")
        L.append("|---|---|---|")
        rp_in = run.get("rp_in")
        L.append(f"| stochastic plan (RP) | {_usd(plan.objective)}"
                 + (f" (priced: {_usd(rp_in)})" if rp_in is not None else "") + f" | {_usd(priced.mean)} |")
        if run.get("ev") is not None:
            eo = run.get("eev_out")
            L.append(f"| average-world plan (EEV; EV = {_usd(run['ev'].objective)}) | {_usd(run.get('eev_in'))} | "
                     f"{_usd(eo.mean) if eo else 'n/a'} |")
        if run.get("pass1") is not None:
            pp = run.get("pass1_priced")
            L.append(f"| pass 1's plan | n/a | {_usd(pp.mean) if pp else 'no plan: ' + run['pass1'].status} |")
            p1_over = pp.over_budget if pp else {}
        robust_why = []
        for g, pl, pp in run.get("robust") or []:
            why = pl.extra.get("why") if pl.base is None else None
            L.append(f"| robust, Γ = {g} | {_usd(pl.first_cost) if pl.base else pl.status + (f' ({why})' if why else '')}"
                     f" | {_usd(pp.mean) if pp else 'n/a'} |")
            if why:
                robust_why.append(f"Robust, Γ = {g}: no plan fits. What broke it: {pl.extra['why_text']}.")
            elif pl.extra.get("over_budget"):
                robust_why.append(f"Robust, Γ = {g}: fits the budget at the mean duty (D-060), and costs more than it in "
                                  + ", ".join(f"{xi} (by {_usd(v)})" for xi, v in pl.extra["over_budget"].items())
                                  + ": it makes no promises.")
        if run.get("ws") is not None:
            L.append(f"| perfect foresight (WS) | {_usd(run['ws'])} | |")
        if robust_why:
            L.append("")
            L += robust_why
        if run.get("ws") is not None:
            L.append("")
            L.append(f"Perfect forecasts would be worth {_usd(plan.objective - run['ws'])} (EVPI).")
        if rp_in is not None and run.get("eev_in") is not None:
            L.append("")
            L.append(f"In sample, the average-world plan ({_usd(run['eev_in'])}) and the stochastic plan ({_usd(rp_in)}, "
                     f"\"priced\") are priced as out of sample: a broken promise pays the real new duty. Under the "
                     "model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.")
        if run.get("pass1") is not None and p1_over:
            L.append("")
            L.append("Pass 1's plan is over the budget in " + ", ".join(f"{xi} (by {_usd(v)})" for xi, v in p1_over.items())
                     + ": pass 1 checks the budget at today's duties only. It is priced there with nothing left for "
                     "expediting.")
        L.append("")
    if run.get("saa") is not None and not run["saa"].values:
        L.append(f"**SAA:** none of the {len(run['saa'].extra.get('no_plan', []))} replications found a plan, so "
                 "there are no bounds.")
        L.append("")
    elif run.get("saa") is not None:
        r = run["saa"]
        miss = r.extra.get("no_plan", [])
        if miss:
            L.append(f"**SAA:** {len(miss)} of the {len(miss) + len(r.values)} replications found no plan ("
                     + "; ".join(f"seed {d['seed']}: {d['status']}" for d in miss) + "). The bounds use the others; "
                     "leaving a replication out can only lower the lower bound.")
        L.append(f"**SAA** ({len(r.values)} replications): lower bound {_usd(r.lb)} ± {_usd(r.lb_half)}, upper bound "
                 f"{_usd(r.ub)} ± {_usd(max(r.ub_half, r.ub_boot_half))}; gap {_usd(r.gap)} (at most {_usd(r.gap_hi)}). "
                 f"The 1% target is {'met' if r.target_met else 'not met'}. Both bounds price the new duty by the "
                 "model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap "
                 "measures how far the plan is from the model's optimum.")
        stop = r.extra.get("time_limited", [])
        if stop:
            L.append(f"{len(stop)} of the {len(r.values)} replications stopped at the time limit ("
                     + "; ".join(f"seed {d['seed']}: best found {_usd(d['found'])}, proven bound {_usd(d['bound'])}"
                                 for d in stop)
                     + "). Each adds its proven bound to the lower bound, which is then valid but looser; a longer "
                     "--time-limit tightens it (A-017).")
        at_gap = r.extra.get("stopped_at_gap", [])
        if at_gap:
            L.append(f"{len(at_gap)} of the {len(r.values)} replications stopped at the MIP gap of "
                     f"{100 * run['scn'].settings.mip_gap:g}% (--mip-gap) before proving their sample's optimum ("
                     + "; ".join(f"seed {d['seed']}: found {_usd(d['found'])}, proven bound {_usd(d['bound'])}"
                                 for d in at_gap)
                     + "). Each adds its proven bound, not its value, which can sit up to the gap above the "
                     "optimum: the lower bound is then valid but looser by up to the gap (D-065).")
        if r.extra.get("ub_worlds"):
            L.append(f"The upper bound is the best of the {len(r.values)} plans, chosen on one set of fresh worlds and "
                     "priced on a second, so the choice does not flatter it (A-017).")
        nb = r.ub_broken
        if nb:
            L.append(f"Read this gap as a comparison, not an optimality gap (D-060; A-016 finding 4): the lower bound "
                     f"solves a model whose promises hold in every sampled world, while on the fresh worlds the best "
                     f"plan broke {nb} promise(s) and paid their duty. A replication whose sample holds a world where a "
                     "promise cannot be kept is forced to another plan, which can put the lower bound above the upper.")
        if r.ub_real == r.ub_real:
            L.append(f"Under the real duty step (the duty paid only when the goods arrive after its start day) the same "
                     f"plan expects {_usd(r.ub_real)} ± {_usd(r.ub_real_half)} on the same worlds: that is "
                     "the cost to plan around.")
        L.append("")
    flags = run.get("flags", [])
    L.append("## Flags")
    L.append("")
    L += [f"- **{f.kind}**: {f.message}" for f in flags] or ["- none"]
    L.append("")
    if run.get("problems"):
        L.append("## Recompute problems")
        L += [f"- {p}" for p in run["problems"]]
        L.append("")
    L.append("## Where the world-driven costs come from")
    L.append("")
    names = {"expedite": "Expediting prices", "lateness": "Late cost per day", "new_duty": "New duties"}
    for k, v in scn.labels.items():
        L.append(f"- {names.get(k, k)}: {LABEL_WORDS.get(v, v)}.")
    return "\n".join(L) + "\n"


def _sweep_picture(out: Path, scn, rows) -> list[Path]:
    pts = [r for r in rows if r.get("objective") is not None and r.get("p_late") is not None]
    if len(pts) < 2:
        return []
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    x = [100 * r["p_late"] for r in pts]
    y = [r["objective"] for r in pts]
    ax.plot(x, y, color=BLUE, linewidth=2, marker="o", markersize=8, markeredgecolor="white", markeredgewidth=2)
    for r, xi, yi in zip(pts, x, y):
        if r is pts[0] or r is pts[-1] or r.get("changed"):
            ax.annotate(f"ψ {r['psi_per_robot']:,.0f}/robot", (xi, yi), textcoords="offset points", xytext=(6, 6),
                        fontsize=8, color=INK)
    _style(ax)
    ax.set_xlabel("worlds with the robots late (%)", color=INK2)
    ax.set_ylabel("expected cost in sample (US$)", color=INK2)
    ax.set_title(f"{scn.inst.robot}, N = {scn.inst.n}: cost against lateness as ψ rises", color=INK, fontsize=10)
    fig.tight_layout()
    p = out / "cost_vs_lateness.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    return [p]


def _robust_picture(out: Path, robust) -> list[Path]:
    pts = [(g, pl, pp) for g, pl, pp in robust if pl.base is not None]
    if len(pts) < 2:
        return []
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    g = [t[0] for t in pts]
    ax.plot(g, [t[1].first_cost for t in pts], color=BLUE, linewidth=2, marker="o", markersize=8,
            markeredgecolor="white", markeredgewidth=2, label="plan cost at the mean duty")
    if all(t[2] is not None for t in pts):
        ax.plot(g, [t[2].mean for t in pts], color=ORANGE, linewidth=2, marker="o", markersize=8,
                markeredgecolor="white", markeredgewidth=2, label="expected cost out of sample")
    ax.legend(frameon=False, fontsize=8)
    _style(ax)
    ax.set_xlabel("Γ: lanes or quotes allowed to hit their bad case", color=INK2)
    ax.set_ylabel("US$", color=INK2)
    ax.set_title("Robust plans: cost against protection", color=INK, fontsize=10)
    ax.set_xticks(g)
    fig.tight_layout()
    p = out / "robust_curve.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    return [p]
