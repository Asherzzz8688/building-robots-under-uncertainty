"""Result files of a pass-1 run: one CSV per result form (design §6), quick pictures, solver.json and report.md."""
from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from network.pass1.data import Instance, Solution  # noqa: E402

BLUE, ORANGE = "#257de0", "#f47230"          # reference palette slots 1 and 2 (dataviz; validated)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
ORDER = ["making", "setup", "freight", "tariff", "hmf", "insurance", "carrying", "mpf", "bond", "broker", "drayage"]
NAMES = {"making": "making (prices paid to makers and the own plant)", "setup": "setup charges", "freight": "freight",
         "tariff": "tariffs", "hmf": "harbor maintenance fee", "insurance": "cargo insurance",
         "carrying": "carrying cost in transit", "mpf": "merchandise processing fee", "bond": "customs bond",
         "broker": "customs broker", "drayage": "port drayage"}


def _num(v) -> str:
    if v is None:
        return "none"
    v = float(v)
    return f"{v:.0f}" if v == int(v) else f"{v:.2f}".rstrip("0").rstrip(".")


def run_dir(base: Path, inst: Instance, now: datetime) -> Path:
    return Path(base) / f"{inst.robot}-N{inst.n}-D{_num(inst.deadline)}-B{_num(inst.budget)}-{now:%Y%m%d-%H%M%S}"


def _write(path: Path, header: list, rows: list):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else (f"{v:.6g}" if isinstance(v, float) else v) for v in r])


def _style(ax):
    ax.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=8)


def _md_table(header, rows) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def write_run(out: Path, inst: Instance, sol: Solution, rec, flags, *, lp=None, whatif=None, curve_pts=None,
              size_rows=None, diagnosis=None, problems=()) -> Path:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    r = inst.robot_choice
    n = inst.n
    H = inst.deadline if inst.deadline is not None else inst.slowest
    bigms = [H + o.days + inst.choices[o.dst].ready for o in inst.options.values()]
    md = [f"# Pass 1 plan: {inst.robot}, N = {n}", "", "## Request", "",
          f"- Robot: {inst.robot}; order size N = {n}; build site: Bay Area own plant.",
          f"- Deadline: {'day ' + _num(inst.deadline) if inst.deadline is not None else 'none'}; "
          f"budget: {'$' + format(inst.budget, ',.0f') if inst.budget is not None else 'none'}.",
          f"- US-content floor: " + (f"{inst.settings.us_floor:.0%} of component cost US-made, "
                                     f"{inst.settings.us_level} level (D-041)." if inst.settings.us_floor else "off."),
          f"- Settings: {inst.settings}", ""]
    solver = {"status": sol.status, "size": sol.size, "lp_bound": lp, "optimum": sol.cost, "gap": sol.gap,
              "nodes": sol.nodes, "seconds": sol.seconds, "bigm_min": min(bigms) if bigms else None,
              "bigm_max": max(bigms) if bigms else None, "recompute_ok": None, "problems": list(problems),
              "mpf_cap_difference": None, "horizon": H, "idle_fixed_charges_removed": sol.idle}

    if sol.cost is None or rec is None:
        md += ["## Result", "", "**No plan fits this request.**", ""]
        if diagnosis is not None:
            md += [f"What fails: **{', '.join(diagnosis.fails)}**.", "",
                   _md_table(["re-solve", "status", "cost", "ready day", "short by"],
                             [[d["name"], d["status"], f"${d['cost']:,.0f}" if d["cost"] is not None else "-",
                               f"{d['ready']:.1f}" if d["ready"] is not None else "-",
                               f"{d['short_by']:,.2f}" if d["short_by"] is not None else "-"] for d in diagnosis.rows]), ""]
            _write(out / "no_plan_fits.csv", ["name", "status", "cost", "ready", "short_by"],
                   [[d["name"], d["status"], d["cost"], d["ready"], d["short_by"]] for d in diagnosis.rows]
                   + [["fails: " + "; ".join(diagnosis.fails), "", "", "", ""]])
        md += _notes(inst)
        (out / "solver.json").write_text(json.dumps(solver, indent=2, default=str))
        (out / "report.md").write_text("\n".join(md) + "\n")
        return out

    used = sorted(sol.used_choices)
    q = sol.q
    # route map and shipments
    _write(out / "route_map.csv", ["choice", "company", "part", "region", "country", "lat", "lon", "path"],
           [[i, inst.choices[i].company, inst.choices[i].part, inst.choices[i].region, inst.choices[i].country,
             inst.choices[i].lat, inst.choices[i].lon, inst.choices[i].path] for i in used])
    ships = sorted(sol.used_options)
    _write(out / "shipments.csv", ["option", "from", "to", "part", "mode", "units", "days"],
           [[a, inst.options[a].src, inst.options[a].dst, inst.options[a].part, inst.options[a].mode, sol.x[a],
             inst.options[a].days] for a in ships])
    # sourcing plan
    bought: dict = {}
    for i in used:
        if i != r:
            bought[inst.choices[i].part] = bought.get(inst.choices[i].part, 0.0) + q.get(i, 0.0)
    # the plan's own requirement: recipe x units made at the consigned choices it uses (parts inside makers bought
    # turnkey are not bought separately, so the full-recipe count would overstate it)
    req: dict = {}
    for j in used:
        cj = inst.choices[j]
        if cj.path == "C":
            for part, b in inst.parts[cj.part].children.items():
                req[part] = req.get(part, 0.0) + b * q.get(j, 0.0)
    plan_rows = []
    for i in sorted(used, key=lambda i: (inst.parts[inst.choices[i].part].tier, inst.choices[i].part, i)):
        if i == r:
            continue
        c = inst.choices[i]
        t = c.tiers[sol.tier.get(i, 0)]
        pk = c.prov.get("price" if c.path == "T" else "make", ("", ""))
        tk = c.prov.get("ready", ("", ""))
        need = req.get(c.part, inst.parts[c.part].need)
        plan_rows.append([c.part, need, q.get(i, 0.0), max(0.0, bought[c.part] - need), i, c.company, c.country, c.path,
                          c.spec_class, c.class_role, t.start, t.kappa, pk[1], pk[0], tk[1], tk[0]])
    _write(out / "sourcing_plan.csv", ["part", "need", "bought", "spares", "choice", "company", "country", "path",
                                       "spec_class", "class_role", "tier_start", "unit_price", "price_rule",
                                       "price_label", "time_rule", "time_label"], plan_rows)
    # landed cost
    lines = sorted(rec.lines, key=lambda l: (ORDER.index(l["component"]) if l["component"] in ORDER else 99, -l["usd"]))
    _write(out / "landed_cost.csv", ["component", "detail", "usd", "per_robot", "label"],
           [[l["component"], l["detail"], l["usd"], l["usd"] / n, l["kind"]] for l in lines]
           + [[f"share:{k}", "", v * rec.total, v, k] for k, v in sorted(rec.shares.items())])
    # timeline
    crit = set(rec.critical)
    _write(out / "timeline.csv", ["choice", "part", "inputs_arrive", "start", "ready", "critical"],
           [[i, inst.choices[i].part, rec.arrive.get(i), rec.start.get(i), rec.ready.get(i), "yes" if i in crit else ""]
            for i in sorted(used, key=lambda i: rec.ready.get(i, 0))])
    # what-if
    wrows = []
    if whatif is not None:
        wrows.append(["one more robot ($)", whatif.robot, whatif.note])
        for c, v in sorted(whatif.inputs.items()):
            wrows.append([f"one more {c} into the robot ($)", v, whatif.note])
        for a, v in sorted(whatif.reduced.items(), key=lambda kv: kv[1])[:50]:
            wrows.append([f"reduced cost: {a} ($/unit)", v, "how much cheaper a unit on this unused option must get"])
    if curve_pts:
        for a, b in zip(curve_pts, curve_pts[1:]):
            if a.cost is not None and b.cost is not None and b.deadline != a.deadline:
                wrows.append([f"$/day of deadline, day {a.deadline:g} to {b.deadline:g}",
                              (a.cost - b.cost) / (b.deadline - a.deadline), "cost saved per day of extra deadline"])
    _write(out / "whatif.csv", ["item", "value", "note"], wrows)
    if curve_pts:
        _write(out / "curve.csv", ["deadline", "status", "cost", "per_robot", "ready", "changes"],
               [[p.deadline, p.status, p.cost, p.cost / n if p.cost is not None else None, p.ready, " ".join(p.changes)]
                for p in curve_pts])
    if size_rows:
        _write(out / "sizes.csv", ["n", "status", "cost", "per_robot", "ready", "changed"],
               [[s["n"], s["status"], s["cost"], s["per_robot"], s["ready"], " ".join(s["changed"])] for s in size_rows])
    _write(out / "reality_checks.csv", ["kind", "part", "choice", "message", "numbers", "status"],
           [[f.kind, f.part, f.choice, f.message, json.dumps({k: round(v, 4) for k, v in f.numbers.items()}), f.status]
            for f in flags])
    solver.update(recompute_ok=not problems, mpf_cap_difference=rec.mpf_cap_difference)
    (out / "solver.json").write_text(json.dumps(solver, indent=2, default=str))
    _pictures(out, inst, sol, rec, curve_pts)

    # report.md
    ready = rec.ready[r]
    md += ["## Result", "",
           f"- **Total landed cost: ${rec.total:,.0f}**, or **${rec.total / n:,.0f} per robot**.",
           f"- **Ready on day {ready:.1f}**" + (f" against a deadline of day {_num(inst.deadline)}."
                                                 if inst.deadline is not None else " (no deadline set)."),
           f"- Solver: {sol.status}; LP bound {('$' + format(lp, ',.0f')) if lp is not None else 'not computed'}; "
           f"gap {sol.gap if sol.gap is not None else 0:.2%}.", "",
           "## Where the cost goes", ""]
    comp: dict = {}
    for l in rec.lines:
        comp[l["component"]] = comp.get(l["component"], 0.0) + l["usd"]
    md += [_md_table(["component", "US$", "per robot", "share"],
                     [[NAMES.get(k, k), f"{v:,.0f}", f"{v / n:,.0f}", f"{v / rec.total:.1%}"]
                      for k, v in sorted(comp.items(), key=lambda kv: -kv[1])]), "",
           "Labels (D-031): " + ", ".join(f"{k} {v:.0%}" for k, v in sorted(rec.shares.items(), key=lambda kv: -kv[1]))
           + " of the cost.", ""]
    md += ["## Sourcing plan", "",
           _md_table(["part", "need", "bought", "maker", "country", "path", "unit price", "price rule"],
                     [[p[0], f"{p[1]:g}", f"{p[2]:g}", p[5], p[6], p[7], f"${p[11]:,.2f}", p[12]] for p in plan_rows]),
           "", "## Timeline and critical path", "",
           "Critical path (robot back to the slowest input): " + " ← ".join(rec.critical), ""]
    md += ["## What-if values", ""]
    if whatif is not None:
        md += [f"- One more robot would cost about **${whatif.robot:,.0f}** ({whatif.note})."]
        md += [f"- One more {c} into the robot: ${v:,.0f}." for c, v in sorted(whatif.inputs.items())]
        near = sorted(whatif.reduced.items(), key=lambda kv: kv[1])[:5]
        if near:
            md += ["- Unused options closest to being worth using (reduced cost, $/unit): "
                   + "; ".join(f"{a} {v:,.2f}" for a, v in near) + "."]
    else:
        md += ["Not computed."]
    md += ["", "## Cost vs deadline", ""]
    if curve_pts:
        md += [_md_table(["deadline", "cost", "per robot", "ready", "changes"],
                         [[f"{p.deadline:g}", f"${p.cost:,.0f}" if p.cost is not None else p.status,
                           f"${p.cost / n:,.0f}" if p.cost is not None else "-",
                           f"{p.ready:.1f}" if p.ready is not None else "-", " ".join(p.changes)[:120]]
                          for p in curve_pts])]
    else:
        md += ["Not requested (`--curve`)."]
    md += ["", "## Other order sizes", ""]
    if size_rows:
        md += [_md_table(["N", "cost", "per robot", "ready", "parts whose maker changes"],
                         [[s["n"], f"${s['cost']:,.0f}" if s["cost"] is not None else s["status"],
                           f"${s['per_robot']:,.0f}" if s["per_robot"] is not None else "-",
                           f"{s['ready']:.1f}" if s["ready"] is not None else "-", ", ".join(s["changed"])]
                          for s in size_rows])]
    else:
        md += ["Not requested (`--sizes`)."]
    md += ["", "## Solver", "",
           f"- Size: {sol.size.get('vars')} variables ({sol.size.get('binaries')} yes/no), "
           f"{sol.size.get('constraints')} constraints.",
           f"- Optimum ${sol.cost:,.2f}; LP bound {('$' + format(lp, ',.2f')) if lp is not None else '-'}; "
           f"{sol.nodes} branch-and-bound nodes; {sol.seconds:.2f} s.",
           f"- Timing big-M from {solver['bigm_min']:.0f} to {solver['bigm_max']:.0f} days (horizon {H:.0f})."
           if bigms else "", "", "## Checks", ""]
    md += ["- Recompute: " + ("the plan's cost and timeline check out step by step." if not problems
                              else "**problems found:** " + "; ".join(problems))]
    if rec.mpf_cap_difference > 0:
        md += [f"- The processing fee cap ($670.86 per entry) binds: the model overstates the fee by "
               f"${rec.mpf_cap_difference:,.2f}; the capped total is ${rec.total_capped:,.0f}."]
    if flags:
        md += [f"- **{len(flags)} reality-check flags, unreviewed: resolve before reporting (D-023).**", ""]
        md += [f"  - [{f.kind}] {f.message}" for f in flags]
    else:
        md += ["- No reality-check flags."]
    md += [""] + _notes(inst)
    (out / "report.md").write_text("\n".join(md) + "\n")
    return out


def _notes(inst: Instance) -> list:
    out = ["## Notes from the loader", ""]
    out += [f"- {n}" for n in inst.notes] or ["- None."]
    return out


def _pictures(out: Path, inst: Instance, sol: Solution, rec, curve_pts):
    r = inst.robot_choice
    # route map: makers by lon/lat, lines along the used shipments
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=120)
    _style(ax)
    for a in sol.used_options:
        o = inst.options[a]
        s, d = inst.choices[o.src], inst.choices[o.dst]
        if o.mode != "internal":
            ax.plot([s.lon, d.lon], [s.lat, d.lat], color="#b0b0b0", linewidth=0.8, zorder=1)
    mk = [inst.choices[i] for i in sol.used_choices if not inst.choices[i].own]
    ax.scatter([c.lon for c in mk], [c.lat for c in mk], s=36, color=BLUE, edgecolor="white", linewidth=1.5,
               zorder=2, label="maker")
    own = inst.choices[r]
    ax.scatter([own.lon], [own.lat], s=90, marker="s", color=INK, edgecolor="white", linewidth=1.5, zorder=3,
               label="own plant (Bay Area)")
    ax.set_xlabel("longitude", color=INK2, fontsize=8)
    ax.set_ylabel("latitude", color=INK2, fontsize=8)
    ax.set_title(f"Route map: {inst.robot}, N = {inst.n}", color=INK, fontsize=10, loc="left")
    ax.legend(frameon=False, fontsize=8, labelcolor=INK2, loc="lower left")
    fig.tight_layout()
    fig.savefig(out / "route_map.png")
    plt.close(fig)
    # timeline: start -> ready per used choice, critical path highlighted
    used = sorted(sol.used_choices, key=lambda i: rec.ready.get(i, 0))
    crit = set(rec.critical)
    fig, ax = plt.subplots(figsize=(9, max(2.5, 0.22 * len(used) + 1)), dpi=120)
    _style(ax)
    for k, i in enumerate(used):
        c = inst.choices[i]
        st = rec.start.get(i, 0.0) if c.path == "C" else 0.0
        ax.barh(k, rec.ready.get(i, 0.0) - st, left=st, height=0.6, color=ORANGE if i in crit else BLUE,
                edgecolor="white", linewidth=1)
    ax.set_yticks(range(len(used)))
    ax.set_yticklabels([i.split("|")[0] for i in used], fontsize=6, color=INK2)
    ax.set_xlabel("day (0 = all orders placed)", color=INK2, fontsize=8)
    ax.set_title(f"Timeline: ready on day {rec.ready[r]:.1f}", color=INK, fontsize=10, loc="left")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=BLUE, label="quote or make time"), Patch(color=ORANGE, label="critical path")],
              frameon=False, fontsize=8, labelcolor=INK2, loc="lower right")
    fig.tight_layout()
    fig.savefig(out / "timeline.png")
    plt.close(fig)
    pts = [p for p in (curve_pts or []) if p.cost is not None]
    if pts:
        fig, ax = plt.subplots(figsize=(7, 4), dpi=120)
        _style(ax)
        ax.plot([p.deadline for p in pts], [p.cost / inst.n for p in pts], color=BLUE, linewidth=2, marker="o",
                markersize=5, markeredgecolor="white", markeredgewidth=1.5)
        ax.set_xlabel("deadline (day)", color=INK2, fontsize=8)
        ax.set_ylabel("cost per robot (US$)", color=INK2, fontsize=8)
        ax.set_title("Cost vs deadline", color=INK, fontsize=10, loc="left")
        fig.tight_layout()
        fig.savefig(out / "curve.png")
        plt.close(fig)
