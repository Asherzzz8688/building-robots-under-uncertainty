"""Milestone-1 cases (design §7, R-039, D-040): every case for each robot, checked against the answer it should give.
Default plans carry the robot's US-content floor (D-041) and break cost ties by the earliest ready day (D-043).

    .venv/bin/python -m network.pass1.cases > results/pass1/milestone1-cases/cases.txt

Writes results/pass1/milestone1-cases/cases.json. Exit code 1 if any check fails.
"""
import json, math, sys, time
from pathlib import Path
from collections import Counter, defaultdict

from network.pass1.checks import read_cost_ranges, reality_checks
from network.pass1.data import US_FLOOR_DEFAULT, Settings
from network.pass1.load import build_instance, read_tables
from network.pass1.model import solve
from network.pass1.recompute import plan_ready, recompute, verify
from network.pass1.variants import curve, fastest, lp_bound, no_plan_fits

OUT = Path(__file__).resolve().parents[2] / "results" / "pass1" / "milestone1-cases" / "cases.json"
t = read_tables()
ranges = read_cost_ranges()
BUDGET = {"HUM": 800_000, "COB": 250_000, "AMR": 250_000}
EPS = 1e-6
res = {"checks": [], "runs": {}, "curves": {}, "sizes": {}, "flags": {}}


def check(robot, case, ok, detail):
    res["checks"].append({"robot": robot, "case": case, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + f"{robot} {case}: {detail}", flush=True)


def makers(inst, sol):
    out = defaultdict(list)
    for i in sol.used_choices:
        if i == inst.robot_choice:
            continue
        c = inst.choices[i]
        out[c.part].append(f"{c.company or c.site} ({c.country}, {'own' if c.own else c.path})")
    return {p: sorted(v) for p, v in sorted(out.items())}


def us_share(inst, sol, level="modules"):
    ch = inst.choices
    if level == "full":
        L = [i for i in sol.used_choices]
        nu = lambda i: ch[i].tiers[sol.tier.get(i, 0)].kappa
    else:
        L = sorted({inst.options[a].src for a in sol.used_options if inst.options[a].dst == inst.robot_choice})
        nu = lambda i: ch[i].tiers[sol.tier.get(i, 0)].price
    tot = sum(nu(i) * sol.q.get(i, 0.0) for i in L)
    us = sum(nu(i) * sol.q.get(i, 0.0) for i in L if ch[i].us_made)
    return us / tot if tot else None


def record(robot, case, inst, sol, flags_too=False):
    """Solve record plus the standing checks: recompute ties, verify clean, LP bound below."""
    r = inst.robot_choice
    if sol.cost is None:
        res["runs"].setdefault(robot, {})[case] = {"status": sol.status}
        return None
    rec = recompute(inst, sol)
    probs = verify(inst, sol, rec)
    lp = lp_bound(inst)
    split = defaultdict(float)
    for ln in rec.lines:
        split[ln["component"] if isinstance(ln, dict) else ln[0]] += ln["usd"] if isinstance(ln, dict) else ln[2]
    row = {"status": sol.status, "n": inst.n, "deadline": inst.deadline, "budget": inst.budget, "cost": sol.cost,
           "per_robot": sol.cost / inst.n, "recomputed": rec.total, "capped": rec.total_capped, "ready": rec.ready[r],
           "lp": lp, "gap": sol.gap, "secs": sol.seconds, "nodes": sol.nodes, "idle": sol.idle, "problems": probs,
           "shares": dict(rec.shares), "split": dict(split), "makers": makers(inst, sol),
           "us_modules": us_share(inst, sol), "us_full": us_share(inst, sol, "full"),
           "used": sorted(sol.used_choices)}
    res["runs"].setdefault(robot, {})[case] = row
    tag = f"{case} (N={inst.n})"
    check(robot, tag + " recompute", abs(rec.total - sol.cost) <= 1e-6 * max(1, sol.cost) and not probs,
          f"model ${sol.cost:,.2f}, recompute ${rec.total:,.2f}, problems {probs or 'none'}")
    check(robot, tag + " proven best", (sol.gap or 0) <= 1e-9 and (lp is None or lp <= sol.cost + 1e-6),
          f"gap {sol.gap}, LP ${lp:,.0f} <= ${sol.cost:,.0f}")
    if inst.deadline is not None:
        check(robot, tag + " on time", rec.ready[r] <= inst.deadline + EPS, f"ready {rec.ready[r]:.1f} <= D {inst.deadline}")
    if inst.budget is not None:
        check(robot, tag + " within budget", sol.cost <= inst.budget + EPS, f"${sol.cost:,.0f} <= B ${inst.budget:,.0f}")
    if flags_too:
        fl = reality_checks(inst, sol, rec, ranges)
        res["flags"].setdefault(robot, {})[case] = [
            {"kind": f.kind, "part": f.part, "choice": f.choice, "message": f.message, "numbers": f.numbers} for f in fl]
    return row


for robot in ["HUM", "COB", "AMR"]:
    T0 = time.time()
    # --- cheapest and fastest at N = 10 -------------------------------------------------------------------------
    base_i = build_instance(t, robot, 10)
    base = solve(base_i)
    b = record(robot, "cheapest", base_i, base, flags_too=True)
    want = US_FLOOR_DEFAULT.get(robot, 0.0)
    check(robot, "US-content floor default (D-041)", (base_i.settings.us_floor or 0.0) == want
          and (not want or b["us_modules"] >= want - 1e-6),
          f"floor {want:.0%} ({'on' if want else 'off'}); US share at the modules level {b['us_modules']:.1%}")
    f = fastest(base_i)
    t_fast = f.t[base_i.robot_choice]
    fr = record(robot, "fastest", base_i.with_(deadline=math.ceil(t_fast - 1e-9)), f)
    res["runs"][robot]["fastest"]["t_star"] = t_fast
    check(robot, "fastest vs cheapest", t_fast <= b["ready"] + EPS and f.cost >= base.cost - EPS,
          f"fastest day {t_fast:.1f} at ${f.cost:,.0f}; cheapest day {b['ready']:.1f} at ${base.cost:,.0f}")

    # --- loose request: D = 270, B generous --> same as the cheapest plan -------------------------------------------
    li = build_instance(t, robot, 10, 270, BUDGET[robot])
    ls = solve(li)
    lr = record(robot, "loose", li, ls, flags_too=True)
    check(robot, "loose = cheapest", lr and abs(lr["cost"] - base.cost) <= 1e-6 * base.cost,
          f"loose ${lr['cost']:,.0f} vs cheapest ${base.cost:,.0f}")

    # --- tight deadline: midway between fastest and cheapest -------------------------------------------------------
    D_t = math.ceil((t_fast + b["ready"]) / 2)
    ti = build_instance(t, robot, 10, D_t, BUDGET[robot])
    ts = solve(ti)
    tr = record(robot, "tight", ti, ts, flags_too=True)
    check(robot, "tight costs more, is earlier", tr and tr["cost"] >= base.cost - EPS and tr["ready"] <= D_t + EPS,
          f"D={D_t}: ${tr['cost']:,.0f} (+${tr['cost'] - base.cost:,.0f}), ready {tr['ready']:.1f}")
    res["runs"][robot]["tight"]["changed_parts"] = sorted(
        p for p in set(tr["makers"]) | set(b["makers"]) if tr["makers"].get(p) != b["makers"].get(p))

    # --- impossible deadline: D = 30 ---------------------------------------------------------------------------
    ii = build_instance(t, robot, 10, 30, BUDGET[robot])
    is_ = solve(ii)
    check(robot, "impossible: no plan", is_.cost is None, f"status {is_.status}")
    dg = no_plan_fits(ii)
    fr0 = next(r for r in dg.rows if r["name"] == "fastest possible")
    check(robot, "impossible: diagnosis", dg.fails == ["deadline"] and abs(fr0["short_by"] - (t_fast - 30)) < 1e-6,
          f"fails {dg.fails}; short by {fr0['short_by']:.1f} days (fastest {t_fast:.1f} - 30)")
    res["runs"][robot]["impossible"] = {"fails": dg.fails, "rows": dg.rows}

    # --- budget too low: 0.8 x cheapest ------------------------------------------------------------------------
    B_low = round(0.8 * base.cost)
    bi = build_instance(t, robot, 10, None, B_low)
    bs = solve(bi)
    dgb = no_plan_fits(bi) if bs.cost is None else None
    ok = bs.cost is None and dgb.fails == ["budget"]
    chp = next(r for r in dgb.rows if r["name"] == "cheapest") if dgb else {}
    check(robot, "budget too low", ok and abs(chp["short_by"] - (base.cost - B_low)) < 1e-3,
          f"B=${B_low:,}: fails {dgb.fails if dgb else bs.status}; short by ${chp.get('short_by', 0):,.0f}")
    res["runs"][robot]["budget_low"] = {"budget": B_low, "fails": dgb.fails if dgb else None, "rows": dgb.rows if dgb else None}

    # --- each limit alone fits, both together do not ---------------------------------------------------------
    B_both = round(base.cost + 0.5 * (tr["cost"] - base.cost))
    if tr["cost"] - base.cost > 1:
        ci = build_instance(t, robot, 10, D_t, B_both)
        cs = solve(ci)
        dgc = no_plan_fits(ci) if cs.cost is None else None
        check(robot, "deadline + budget together", cs.cost is None and dgc.fails == ["deadline and budget together"],
              f"D={D_t}, B=${B_both:,}: {dgc.fails if dgc else 'plan $' + format(cs.cost, ',.0f')}")
        res["runs"][robot]["together"] = {"deadline": D_t, "budget": B_both, "fails": dgc.fails if dgc else None,
                                          "rows": dgc.rows if dgc else None}

    # --- larger order: N = 100 with D = 270; N = 500 with 1 and 4 lines ----------------------------------------------
    for n in (100,):
        gi = build_instance(t, robot, n, 270)
        gs = solve(gi)
        if gs.cost is None:
            dgg = no_plan_fits(gi)
            res["runs"][robot][f"N{n}_D270"] = {"status": gs.status, "fails": dgg.fails, "rows": dgg.rows}
            print(f"INFO {robot} N={n} D=270: no plan ({dgg.fails}); rows {dgg.rows}")
        else:
            record(robot, f"N{n}_D270", gi, gs, flags_too=True)
    for lines in (1, 4):
        gi = build_instance(t, robot, 500, None, None, Settings(lines=lines))
        gs = solve(gi)
        record(robot, f"N500_lines{lines}", gi, gs, flags_too=(lines == 1))
    l1, l4 = res["runs"][robot]["N500_lines1"], res["runs"][robot]["N500_lines4"]
    check(robot, "4 lines: earlier, no dearer", l4["ready"] < l1["ready"] and l4["cost"] <= l1["cost"] + EPS,
          f"1 line day {l1['ready']:.1f} ${l1['cost']:,.0f}; 4 lines day {l4['ready']:.1f} ${l4['cost']:,.0f}")

    # --- cost-vs-deadline curve at N = 10 -----------------------------------------------------------------------
    pts = curve(base_i)
    res["curves"][robot] = [{"deadline": p.deadline, "status": p.status, "cost": p.cost, "ready": p.ready,
                             "changes": p.changes} for p in pts]
    costs = [p.cost for p in pts]
    mono = all(c is not None for c in costs) and all(costs[k + 1] <= costs[k] + 1e-6 for k in range(len(costs) - 1))
    check(robot, "curve falls steadily", mono and abs(costs[-1] - base.cost) < 1e-6 * base.cost
          and abs(costs[0] - f.cost) < 1e-6 * f.cost and all(p.ready <= p.deadline + EPS for p in pts),
          f"{len(pts)} points, ${costs[0]:,.0f} at day {pts[0].deadline} -> ${costs[-1]:,.0f} at day {pts[-1].deadline}")

    # --- order sizes 1 .. 10,000 (no deadline or budget) -------------------------------------------------------
    srow = []
    for n in (1, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000):
        si = build_instance(t, robot, n)
        ss = solve(si)
        rec = recompute(si, ss)
        srow.append({"n": n, "cost": ss.cost, "per_robot": ss.cost / n, "ready": rec.ready[si.robot_choice],
                     "ok": not verify(si, ss, rec), "gap": ss.gap, "secs": ss.seconds,
                     "shares": dict(rec.shares), "makers": makers(si, ss)})
    res["sizes"][robot] = srow
    pr = [s["per_robot"] for s in srow]
    check(robot, "cost per robot falls with N", all(pr[k + 1] <= pr[k] + 1e-6 for k in range(len(pr) - 1))
          and all(s["ok"] for s in srow), " -> ".join(f"{s['n']}: ${s['per_robot']:,.0f}" for s in srow))

    # --- what-ifs at N = 10 -----------------------------------------------------------------------------------
    wi = {
        "no_us_floor": Settings(us_floor=0.0),
        "us_floor_modules_65": Settings(us_floor=0.65),
        "us_floor_full_65": Settings(us_floor=0.65, us_level="full"),
        "exclude_CN": Settings(exclude_regions=frozenset({"CN"})),
        "no_spares": Settings(spares=False),
        "multi_supplier": Settings(one_supplier=False),
    }
    for name, st in wi.items():
        try:
            xi = build_instance(t, robot, 10, None, None, st)
        except Exception as e:
            res["runs"][robot][name] = {"status": f"no model: {e}"}
            print(f"INFO {robot} {name}: no model: {e}")
            continue
        xs = solve(xi)
        if xs.cost is None:
            dgx = no_plan_fits(xi)
            res["runs"][robot][name] = {"status": xs.status, "fails": dgx.fails, "rows": dgx.rows}
            print(f"INFO {robot} {name}: no plan {dgx.fails}")
            continue
        xr = record(robot, name, xi, xs, flags_too=(name == "exclude_CN"))
        if name.startswith("us_floor"):
            sh = xr["us_modules"] if "modules" in name else xr["us_full"]
            check(robot, name, xr["cost"] >= base.cost - EPS and sh >= 0.65 - 1e-6,
                  f"${xr['cost']:,.0f} (+{xr['cost'] / base.cost - 1:.1%}); US share {sh:.1%} (base {b['us_modules' if 'modules' in name else 'us_full']:.1%})")
        elif name == "exclude_CN":
            cn = [i for i in xs.used_choices if xi.choices[i].region.upper() == "CN"]
            check(robot, name, xr["cost"] >= base.cost - EPS and not cn,
                  f"${xr['cost']:,.0f} (+{xr['cost'] / base.cost - 1:.1%}); CN makers used: {len(cn)}")
        elif name == "no_spares":
            check(robot, name, xr["cost"] >= base.cost - EPS, f"${xr['cost']:,.0f} (+${xr['cost'] - base.cost:,.2f})")
        else:
            check(robot, name, xr["cost"] <= base.cost + EPS, f"${xr['cost']:,.0f} (-${base.cost - xr['cost']:,.2f})")
    # flags at N = 500 for the review
    fi = build_instance(t, robot, 500)
    fs = solve(fi)
    record(robot, "N500", fi, fs, flags_too=True)
    print(f"--- {robot} done in {time.time() - T0:.0f}s", flush=True)

OUT.parent.mkdir(parents=True, exist_ok=True)
json.dump(res, open(OUT, "w"), default=str, indent=1)
fails = [c for c in res["checks"] if not c["ok"]]
print(f"\n{len(res['checks'])} checks, {len(fails)} failed")
for c in fails:
    print("FAILED:", c)

if fails:
    sys.exit(1)
