"""Build the final course report as one HTML page (screen) that prints to a 4-page PDF body plus appendix.

Run:  python report/build_report.py            -> report/report.html
      python report/print_report.py            -> report/Building robots under uncertainty.pdf

Every number below comes from the project's saved outputs; the source of each block is named in a comment.
Figures are hand-built SVG, one style for all: grey for context, one blue for the point of the figure.
The report of record is the LaTeX paper (report/latex/report.tex, D-067, rewritten in D-068). Its figures are
drawn by the fig_* functions here, so those stay live: they use the paper's names (Model 1, Model 2, scenario)
and colours (Model 1 orange, Model 2 blue). fig_map, the route map, is drawn for the paper only.
This page's own text is frozen at D-066: it still says "pass 1", "pass 2" and "world", and is not kept in step.
"""
from __future__ import annotations

import html
import math
from pathlib import Path

OUT = Path(__file__).with_name("report.html")

ACC = "#1b64be"      # accent: the point of each figure
ACC_T = "#e8f0fb"    # accent tint, for panels and pills
INK = "#16181d"
INK2 = "#5b6270"
INK3 = "#8a919c"
RULE = "#c9ced6"
RULE2 = "#e3e6eb"
DARK = "#3d4652"     # sourced
LIGHT = "#c3c8cf"    # derived
GREY = "#9aa1ab"     # comparison series
M1 = "#c4581b"       # Model 1 (the deterministic model) wherever the two models are compared; Model 2 is ACC
M1_T = "#fbece3"     # Model 1 tint, for pills
BOTH = "#6f7782"     # a lane both models use (route map)
ROOT = Path(__file__).resolve().parents[1]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def text(x, y, s, cls="", anchor="start", size=None, weight=None, fill=None, extra=""):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    c = f' class="{cls}"' if cls else ""
    st = []
    if size:
        st.append(f"font-size:{size}px")
    if weight:
        st.append(f"font-weight:{weight}")
    if fill:
        st.append(f"fill:{fill}")
    s_attr = f' style="{";".join(st)}"' if st else ""
    return f'<text x="{x:.1f}" y="{y:.1f}"{a}{c}{s_attr}{extra}>{esc(s)}</text>'


def svg(w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


def arrow_defs():
    return ('<defs><marker id="ah" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0.8 L7,4 L0,7.2 z" fill="{INK3}"/></marker></defs>')


def pill(cx, cy, s, w=None, c=ACC, ct=ACC_T):
    w = w or (len(s) * 5.35 + 16)
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - 8.5:.1f}" width="{w:.1f}" height="17" rx="8.5" '
            f'fill="{ct}" stroke="{c}" stroke-width="0.8"/>'
            + text(cx, cy + 3.4, s, anchor="middle", size=9.4, weight=600, fill=c))


def box(x, y, w, h, title, sub=None, stroke=RULE, fill="#fff", sw=1):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    if sub:
        out += text(x + w / 2, y + h / 2 - 2, title, anchor="middle", size=10.5, weight=600)
        out += text(x + w / 2, y + h / 2 + 11, sub, anchor="middle", size=9.5, fill=INK2)
    else:
        out += text(x + w / 2, y + h / 2 + 3.5, title, anchor="middle", size=10.5, weight=600)
    return out


# ---------------------------------------------------------------- Figure 1: factor screening
def fig_factors():
    # Source: decision log P-010 / D-013 and the report's factor screen (22 factors = 3 required + 19 screened).
    W = 337
    rows = [
        ("In the models · 9", None),
        ("Both passes", 3, ACC, ["Tariffs, US-content rule, import costs"]),
        ("Added in pass 1", 2, ACC, ["Volume discounts, minimum orders"]),
        ("Added in pass 2", 4, ACC, ["Transit and supplier delays, mid-order", "tariff changes, disruption events"]),
        ("Not modeled · 13", None),
        ("Logged for later", 9, GREY, ["Led by Mexico's duties on Chinese", "inputs and the forced-labor import ban"]),
        ("Left out", 4, None, ["Trade zones and drawback, tax,", "carbon, political and IP risk"]),
    ]
    y = 12
    b = []
    for r in rows:
        if r[1] is None:
            if y > 20:
                b.append(f'<line x1="0" x2="{W}" y1="{y - 6}" y2="{y - 6}" stroke="{RULE2}"/>')
                y += 6
            b.append(text(0, y, r[0], size=10, weight=600, fill=INK2))
            y += 12
            continue
        name, n, col, lines = r
        for i in range(n):
            x = i * 11.5
            if col:
                b.append(f'<rect x="{x:.1f}" y="{y}" width="9" height="9" rx="1.5" fill="{col}"/>')
            else:
                b.append(f'<rect x="{x + 0.6:.1f}" y="{y + 0.6}" width="7.8" height="7.8" rx="1.5" fill="none" stroke="{INK3}" stroke-width="1.2"/>')
        b.append(text(116, y + 8, f"{name} · {n}", size=10.5, weight=600))
        for j, ln in enumerate(lines):
            b.append(text(116, y + 21 + j * 11.5, ln, size=9.5, fill=INK2))
        y += 22 + 11.5 * len(lines) + 4
    H = int(y) - 2
    return svg(W, H, "".join(b), "Nine of 22 factors are modeled, nine are logged for later and four are left out")


# ---------------------------------------------------------------- Model 1 anatomy (column width)
def fig_anatomy():
    """One part's path to the robot, top to bottom; each stage's course model sits on its right."""
    W = 337
    rows = [  # (title, sub, pills)
        ("Input makers", "chips, motors, metals", ["Flow + recipe · L19, L3"]),
        ("Part maker", "turnkey or consigned", ["One maker per part · L8", "Price tiers + setups · L10"]),
        ("Ready day", "slowest input + make days", ["MTZ ready day · L20"]),
        ("Lane and mode", "ocean, air or truck", ["Big-M link · L10"]),
        ("Robot plant", "Bay Area · N robots", ["Deadline · L20, budget · L8"]),
    ]
    b = [arrow_defs()]
    y, bx, bw, gap = 2, 6, 142, 10
    px = 168  # left edge of the pills
    ln = f'stroke="{INK3}" stroke-width="1.3" fill="none" marker-end="url(#ah)"'
    for i, (t, sub, pills) in enumerate(rows):
        h = 32 if len(pills) == 1 else 41
        last = i == len(rows) - 1
        b.append(box(bx, y, bw, h, t, sub, stroke=INK2 if last else RULE, sw=1.2 if last else 1))
        cy = y + h / 2
        b.append(f'<line x1="{bx + bw}" y1="{cy}" x2="{px - 4}" y2="{cy}" stroke="{RULE}" stroke-dasharray="2 2"/>')
        for k, ptxt in enumerate(pills):
            w = len(ptxt) * 5.35 + 16
            off = 0 if len(pills) == 1 else (k - 0.5) * 20
            b.append(pill(px + w / 2, cy + off, ptxt, w, M1, M1_T))
        if not last:
            b.append(f'<path d="M{bx + bw / 2},{y + h} L{bx + bw / 2},{y + h + gap - 1.5}" {ln}/>')
        y += h + gap
    # the whole plan
    y += 2
    b.append(f'<rect x="{bx}" y="{y}" width="{W - 2 * bx}" height="24" rx="4" fill="#f3f5f8"/>')
    b.append(text(bx + 10, y + 15.5, "The whole plan", size=10, weight=600))
    ptxt = "Duality, Phase I · L5–7, L15"
    w = len(ptxt) * 5.35 + 16
    b.append(pill(px + w / 2, y + 12, ptxt, w, M1, M1_T))
    H = y + 26
    return svg(W, H, "".join(b), "Model 1 anatomy: each stage of a part's path is labelled with the course model behind it")


# ---------------------------------------------------------------- Figure 2: two stages (column width)
def fig_stages():
    W = 337
    b = [arrow_defs()]

    def panel(y, title, items, accent):
        fill, stroke, tc = (ACC_T, ACC, ACC) if accent else ("#fff", RULE, INK)
        out = [f'<rect x="4" y="{y}" width="{W - 8}" height="58" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{1.4 if accent else 1}"/>',
               text(14, y + 17, title, size=10.5, weight=700, fill=tc)]
        for i, it in enumerate(items):
            out.append(text(14 + (i % 2) * 160, y + 34 + (i // 2) * 15, "· " + it, size=9.6))
        return out

    b += panel(1, "Day 0: one plan, fixed now", ["makers and quantities", "lanes, modes, price tiers",
                                                 "in budget in every tariff state", "entry promised before duty rises"], True)
    xs = [10, 92, 250]                       # scenario boxes, 76 wide
    cx = [x + 38 for x in xs]
    ln = f'stroke="{INK3}" stroke-width="1.1" fill="none"'
    # fan out: stem, bar, drops
    b.append(f'<path d="M168,59 V68 M{cx[0]},68 H{cx[-1]}" {ln}/>')
    for c in cx:
        b.append(f'<path d="M{c},68 V79" {ln} marker-end="url(#ah)"/>')
    for x, s_ in zip(xs, ["Scenario 1", "Scenario 2", "Scenario 100"]):
        b.append(box(x, 81, 76, 22, s_))
    b.append(text(209, 96, "· · ·", anchor="middle", size=11, fill=INK2))
    # gather: ticks, bar, stem
    b.append(f'<path d="M{cx[0]},103 V112 M{cx[1]},103 V112 M{cx[2]},103 V112 M{cx[0]},112 H{cx[-1]}" {ln}/>')
    b.append(f'<path d="M168,112 V131" {ln} marker-end="url(#ah)"/>')
    b += panel(133, "Then each scenario reacts (recourse): a linear program", ["ready days play out", "expedite: up to 3 levers",
                                                                         "pay ψ per robot-day late", "… up to the ceiling C"], False)
    b.append(f'<rect x="4" y="198" width="{W - 8}" height="34" rx="4" fill="#f3f5f8"/>')
    b.append(text(W / 2, 212, "Minimize: plan cost, averaged over the six tariff states,", anchor="middle", size=9.6))
    b.append(text(W / 2, 225, "+ the average over scenarios of expediting and late cost", anchor="middle", size=9.6))
    return svg(W, 233, "".join(b), "Two-stage structure: one plan now, then each sampled scenario reacts")


# ---------------------------------------------------------------- Figure 4: provenance
def fig_provenance():
    # Source: data/network/provenance.csv, non-blank values counted 2026-12-05 (sourced, derived, simulated).
    rows = [("All 6,023 values", 2434, 1069, 2520, True),
            ("Tariff and fee rates", 78, 6, 3, False), ("Lane costs", 52, 238, 31, False),
            ("Unit prices", 615, 153, 149, False), ("Lane times", 37, 191, 157, False),
            ("Supplier lead times", 152, 26, 209, False), ("Minimum orders", 91, 11, 130, False),
            ("Recipe quantities", 55, 17, 121, False), ("Consigned make terms", 10, 25, 145, False),
            ("Capacity", 41, 14, 278, False), ("Setup charges", 2, 4, 214, False),
            ("Own-plant hours", 0, 0, 17, False)]
    W = 337
    x0, x1 = 116, 300
    b = []
    lx = 0
    for lab, col in [("Sourced", DARK), ("Derived", LIGHT), ("Simulated best guess", ACC)]:
        b.append(f'<rect x="{lx}" y="2" width="9" height="9" rx="1.5" fill="{col}"/>')
        b.append(text(lx + 13, 10.5, lab, size=10))
        lx += 13 + len(lab) * 5.6 + 14
    y = 22
    for lab, s, d, m, bold in rows:
        tot = s + d + m
        b.append(text(x0 - 6, y + 8, lab, anchor="end", size=10, weight=700 if bold else None))
        x = x0
        for v, col in [(s, DARK), (d, LIGHT), (m, ACC)]:
            if v == 0:
                continue
            w = (x1 - x0) * v / tot
            gap = 1.5 if x + w < x1 - 0.1 else 0
            b.append(f'<rect x="{x:.2f}" y="{y}" width="{max(w - gap, 0.6):.2f}" height="10" fill="{col}"/>')
            x += w
        b.append(text(W, y + 8.5, f"{100 * m / tot:.0f}%", anchor="end", size=10, weight=700 if bold else None))
        y += 13 + (7 if bold else 0)
        if bold:
            b.append(f'<line x1="0" x2="{W}" y1="{y - 6}" y2="{y - 6}" stroke="{RULE2}"/>')
    return svg(W, int(y) + 2, "".join(b), "Share of each kind of input value that is sourced, derived or a simulated best guess")


# ---------------------------------------------------------------- Figure 5: ocean spread
def fig_ocean():
    # Source: data/network/inputs/worlds lane-days table, China-US ocean: P10 32, P50 37, P90 46, P99 56.5 days;
    # Model 1 uses 33.5 days (P21) and a bad case of 47.5 days (P93) (D-050).
    W, H = 337, 108
    lo, hi = 25, 60
    X = lambda d: 12 + (d - lo) / (hi - lo) * (W - 24)
    b = []
    b.append(f'<line x1="{X(lo)}" x2="{X(hi)}" y1="88" y2="88" stroke="{INK3}" stroke-width="0.8"/>')
    for d in range(25, 61, 5):
        b.append(f'<line x1="{X(d):.1f}" x2="{X(d):.1f}" y1="88" y2="92" stroke="{INK3}" stroke-width="0.8"/>')
        b.append(text(X(d), 103, str(d), anchor="middle", size=9.5, fill=INK2))
    b.append(f'<rect x="{X(32):.1f}" y="42" width="{X(46) - X(32):.1f}" height="16" rx="2" fill="#d9dde3"/>')
    b.append(f'<line x1="{X(46):.1f}" x2="{X(56.5):.1f}" y1="50" y2="50" stroke="{INK2}" stroke-width="1"/>')
    b.append(f'<line x1="{X(56.5):.1f}" x2="{X(56.5):.1f}" y1="45" y2="55" stroke="{INK2}" stroke-width="1"/>')
    b.append(f'<line x1="{X(37):.1f}" x2="{X(37):.1f}" y1="38" y2="62" stroke="{INK}" stroke-width="1.6"/>')
    for d, s in [(32, "P10 32"), (37, "median 37"), (46, "P90 46"), (56.5, "P99 56.5")]:
        b.append(text(X(d), 76, s, anchor="middle", size=9.5, fill=INK2))
    # Model 1 markers
    b.append(f'<line x1="{X(33.5):.1f}" x2="{X(33.5):.1f}" y1="18" y2="64" stroke="{M1}" stroke-width="2"/>')
    b.append(text(X(33.5) - 4, 12, "Model 1 plans on 33.5 days (P21)", size=10, weight=700, fill=M1))
    b.append(f'<line x1="{X(47.5):.1f}" x2="{X(47.5):.1f}" y1="32" y2="64" stroke="{M1}" stroke-width="1.4" stroke-dasharray="3 2.5"/>')
    b.append(text(X(47.5) + 4, 30, "its bad case 47.5 (P93)", size=10, fill=M1))
    return svg(W, H, "".join(b), "China to US ocean transit days: Model 1's typical 33.5 days sits at the 21st percentile")


# ---------------------------------------------------------------- Model 1 cost of speed
def fig_speed():
    # Source: results/pass1/milestone1-cases/cases.json curves (proven-optimal cost at each deadline, N = 10).
    curves = {
        "HUM": (640731.73, [(87.5, 870301.61), (103.5, 868301.09), (131.5, 786097.48), (142.5, 778482.30),
                            (159.5, 687696.07), (185.5, 644163.10), (200.0, 640731.73)]),
        "COB": (168920.90, [(52.5, 177739.86), (61.5, 172725.52), (79.1, 172153.82), (81.1, 170755.20),
                            (87.0, 170484.86), (95.6, 169810.87), (103.5, 168920.90)]),
        "AMR": (149766.86, [(57.5, 171720.17), (59.5, 166705.82), (69.9, 159144.76), (79.1, 158145.73),
                            (85.0, 158038.14), (93.6, 157382.04), (141.5, 149766.86)]),
    }
    W, H = 337, 184
    L, R, T, B = 30, 330, 28, 158
    X = lambda d: L + (d - 30) / (210 - 30) * (R - L)
    Y = lambda p: B - p / 40 * (B - T)
    b = []
    for p in (0, 10, 20, 30, 40):
        b.append(f'<line x1="{L}" x2="{R}" y1="{Y(p):.1f}" y2="{Y(p):.1f}" stroke="{RULE2 if p else INK3}" stroke-width="0.8"/>')
        b.append(text(L - 4, Y(p) + 3.4, f"{p}%", anchor="end", size=9.5, fill=INK2))
    for d in (50, 75, 100, 125, 150, 175, 200):
        b.append(text(X(d), B + 13, str(d), anchor="middle", size=9.5, fill=INK2))
    b.append(text(R, B + 25, "ready by day", anchor="end", size=9.5, fill=INK2))
    styles = {"HUM": (M1, 2.2, ""), "COB": (DARK, 1.5, ""), "AMR": (INK2, 1.5, ' stroke-dasharray="4 3"')}
    for k, (cheap, pts) in curves.items():
        pts2 = [(d, 100 * (c / cheap - 1)) for d, c in pts]
        dpath = f"M{X(pts2[0][0]):.1f},{Y(pts2[0][1]):.1f}"
        for (d0, p0), (d1, p1) in zip(pts2, pts2[1:]):
            dpath += f" H{X(d1):.1f} V{Y(p1):.1f}"
        dpath += f" H{X(210):.1f}"
        col, sw, da = styles[k]
        b.append(f'<path d="{dpath}" fill="none" stroke="{col}" stroke-width="{sw}"{da} stroke-linejoin="round"/>')
        b.append(f'<circle cx="{X(pts2[0][0]):.1f}" cy="{Y(pts2[0][1]):.1f}" r="2.6" fill="{col}"/>')
    # direct labels at each fastest plan
    b.append(text(X(87.5) + 6, Y(35.83) - 6, "Humanoid +36%", size=10.5, weight=700, fill=M1))
    b.append(text(X(57.5) + 5, Y(14.66) - 6, "AMR +15%", size=10, weight=600, fill=INK2))
    b.append(text(X(52.5) - 6, Y(5.22) + 3.5, "Cobot +5%", anchor="end", size=10, weight=600, fill=DARK))
    # legend
    lx = L
    for lab, (col, sw, da) in [("Humanoid", styles["HUM"]), ("Cobot", styles["COB"]), ("AMR", styles["AMR"])]:
        b.append(f'<line x1="{lx}" x2="{lx + 16}" y1="8" y2="8" stroke="{col}" stroke-width="{sw}"{da}/>')
        b.append(text(lx + 20, 11.5, lab, size=10))
        lx += 20 + len(lab) * 5.6 + 14
    return svg(W, H, "".join(b), "Model 1: extra cost of the cheapest plan that is ready by each day, by robot")


# ---------------------------------------------------------------- Figure 7: value of planning for the spread
def fig_value():
    # Source: results/pass2/runs/*/comparisons.json; all plans priced on the same 5,000 fresh scenarios.
    rows = [("Humanoid, 10", 13.58, 4.17), ("Cobot, 10", 0.73, 0.73), ("AMR, 10", 5.26, 17.13),
            ("Humanoid, 100", 4.35, 11.43)]
    W = 337
    x0, x1, vmax = 92, 300, 18.0
    b = []
    lx = 0
    for lab, col in [("Model 1 plan", M1), ("Average-scenario plan", GREY)]:
        b.append(f'<rect x="{lx}" y="2" width="9" height="9" rx="1.5" fill="{col}"/>')
        b.append(text(lx + 13, 10.5, lab, size=10))
        lx += 13 + len(lab) * 5.6 + 16
    y = 26
    b.append(f'<line x1="{x0}" x2="{x0}" y1="{y - 4}" y2="{y + 4 * 31 - 6}" stroke="{INK3}" stroke-width="0.8"/>')
    for lab, p1, ev in rows:
        b.append(text(0, y + 15.5, lab, size=10, weight=600))
        for i, (v, col) in enumerate([(p1, M1), (ev, GREY)]):
            yy = y + 3 + i * 12.5
            w = (x1 - x0) * v / vmax
            b.append(f'<rect x="{x0}" y="{yy}" width="{max(w, 1):.1f}" height="10" rx="1.5" fill="{col}"/>')
            b.append(text(x0 + w + 4, yy + 8.6, f"+{v:.1f}%", size=10, weight=700 if col == M1 else None,
                          fill=INK if col == M1 else INK2))
        y += 31
    return svg(W, int(y) - 1, "".join(b), "Extra expected cost of the Model 1 plan and of the average-scenario plan over the Model 2 plan")


# ---------------------------------------------------------------- Figure 8: late-cost sweep, humanoid
def fig_sweep():
    # Source: results/pass2/sweeps/HUM-N10-D144-B800000-psi279.45-20261205-030709/sweep.csv (in sample, 100 scenarios).
    pts = [(5, 88.36), (10, 87.53), (15, 87.53), (20, 87.53), (25, 87.53), (30, 87.53), (40, 87.53), (45.77, 87.53),
           (50, 87.53), (75, 87.50), (100, 25.56), (150, 25.61), (279.45, 25.89), (730.32, 99.17), (1460.64, 99.17),
           (2921.28, 99.17)]
    W, H = 337, 190
    L, R, T, B = 30, 318, 46, 162
    lmin, lmax = math.log10(4), math.log10(3500)
    X = lambda v: L + (math.log10(v) - lmin) / (lmax - lmin) * (R - L)
    Y = lambda d: B - d / 100 * (B - T)
    b = []
    s1, s2 = math.sqrt(75 * 100), math.sqrt(279.45 * 730.32)
    b.append(f'<rect x="{X(s1):.1f}" y="{T - 40}" width="{X(s2) - X(s1):.1f}" height="{B - T + 40}" fill="#f1f4f8"/>')
    for d in (0, 25, 50, 75, 100):
        b.append(f'<line x1="{L}" x2="{R}" y1="{Y(d):.1f}" y2="{Y(d):.1f}" stroke="{RULE2 if d else INK3}" stroke-width="0.8"/>')
        b.append(text(L - 4, Y(d) + 3.4, str(d), anchor="end", size=9.5, fill=INK2))
    for v, s in [(10, "$10"), (30, "$30"), (100, "$100"), (300, "$300"), (1000, "$1,000"), (3000, "$3,000")]:
        b.append(text(X(v), B + 13, s, anchor="middle", size=9.5, fill=INK2))
    b.append(text(R, B + 25, "cost per robot-day late (log scale)", anchor="end", size=9.5, fill=INK2))
    b.append(text(L - 26, T - 10, "days late", size=9.5, fill=INK2))
    # regime labels
    for cx, l1, l2 in [((L + X(s1)) / 2, "Cheapest plan", "88 days late"),
                       ((X(s1) + X(s2)) / 2, "Buys speed", "+$51k, 26 days"),
                       ((X(s2) + R) / 2, "Ceiling caps", "lateness at $150k")]:
        b.append(text(cx, 18, l1, anchor="middle", size=10, weight=700))
        b.append(text(cx, 30, l2, anchor="middle", size=9.5, fill=INK2))
    # segments within regimes
    for grp in ([p for p in pts if p[0] < s1], [p for p in pts if s1 < p[0] < s2], [p for p in pts if p[0] > s2]):
        d = " ".join(f"{'M' if i == 0 else 'L'}{X(v):.1f},{Y(y):.1f}" for i, (v, y) in enumerate(grp))
        b.append(f'<path d="{d}" fill="none" stroke="{INK3}" stroke-width="1"/>')
    for v, y in pts:
        if abs(v - 279.45) < 1:
            continue
        b.append(f'<circle cx="{X(v):.1f}" cy="{Y(y):.1f}" r="2.4" fill="{INK2}"/>')
    bx, by = X(279.45), Y(25.89)
    b.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="4.2" fill="{ACC}" stroke="#fff" stroke-width="1.5"/>')
    b.append(text(bx, by + 17, "base case $279", anchor="middle", size=10, weight=700, fill=ACC))
    return svg(W, H, "".join(b), "Humanoid: mean days late as the cost of a late day rises")


# ---------------------------------------------------------------- Route map: the humanoid's two plans (full width)
# The plans drawn: the humanoid order of 10, ready by day 144, budget $800,000 (D-068).
MAP_RUNS = {"m1": ROOT / "results/pass1/HUM-N10-D144-B800000-20261205-142939",
            "m2": ROOT / "results/pass2/runs/HUM-N10-D144-B800000-psi279.45-20261205-025529"}
MAP_PLANT = (37.55, -121.99)  # own plant, Bay Area (data/network/suppliers.csv)
MAP_PLACES = [  # maker cities drawn on the map: (name, lat, lon, label dx, label dy, anchor)
    ("Bac Ninh", 21.19, 106.08, 0, 13, "middle"),
    ("Shenzhen, Huizhou", 22.54, 114.06, 4, 13, "start"),
    ("Nanchang", 28.68, 115.86, -6, 3.5, "end"),
    ("Ningbo", 29.87, 121.54, -5, -5, "end"),
    ("Taipei", 25.06, 121.58, 6, 9, "start"),
    ("Medley, Florida", 25.84, -80.33, 5, 13, "end"),
]
MAP_SWAPS = [  # the parts whose maker differs: (part, Model 1 site, label, Model 2 site, label)
    ("Linear actuators", "ACT-LIN.SCHAEFFLER.HERZOGENAURACH", "Schaeffler, Germany",
     "ACT-LIN.SHUANGLIN.NINGBO", "Shuanglin, Ningbo"),
    ("Rotary actuators", "ACT-ROT.LEADSHINE.SHENZHEN", "Leadshine, Shenzhen (sea)",
     "ACT-ROT.CUBEMARS.NANCHANG", "CubeMars, Nanchang"),
    ("Battery", "BATT-PACK.EVE.HUIZHOU", "EVE, Huizhou", "BATT-PACK.BAK.CN", "BAK, Shenzhen"),
    ("Head camera", "SENSOR-HEAD.ORBBEC.BAC-NINH", "Orbbec, Bac Ninh, Vietnam",
     "SENSOR-HEAD.ROBOSENSE.SHENZHEN", "RoboSense, Shenzhen"),
]
MAP_SHARED = {"HAND.HITBOT.SHENZHEN", "FT-SENS.KELI.NINGBO", "COMPUTE.ADVANTECH.TW", "HARNESS.CLOOM.MEDLEY",
              "STRUCT.FICTIV.SAN-FRANCISCO"}


def _map_lanes():
    """Each model's lanes from an outside maker to the own plant, as a set of (maker site, mode)."""
    import csv
    import json
    with open(MAP_RUNS["m1"] / "shipments.csv") as f:
        m1 = {(r["from"].split("|")[0], r["mode"]) for r in csv.DictReader(f) if r["mode"] != "internal"}
    lanes = json.loads((MAP_RUNS["m2"] / "plan.json").read_text())["lanes"]
    m2 = {(l["src"].split("|")[0], l["mode"]) for l in lanes if l["mode"] != "internal"}
    return m1, m2


def _site_coords():
    import csv
    with open(ROOT / "data/network/suppliers.csv") as f:
        return {r["node_id"]: (float(r["lat"]), float(r["lon"])) for r in csv.DictReader(f)}


def _land_path(proj):
    """Natural Earth 1:110m land (public domain) as one path; rings centred west of 25°W move east by 360°."""
    import json
    d = json.loads((ROOT / "data/maps/ne_110m_land.geojson").read_text())
    out = []
    for f in d["features"]:
        g = f["geometry"]
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            for ring in poly:
                shift = 360 if sum(p[0] for p in ring) / len(ring) < -25 else 0
                pts, last = [], None
                for lon, lat in ring:
                    x, y = proj(lat, lon + shift)
                    if last and abs(x - last[0]) + abs(y - last[1]) < 0.7:
                        continue
                    pts.append(f"{x:.1f},{y:.1f}")
                    last = (x, y)
                if len(pts) > 2:
                    out.append("M" + "L".join(pts) + "Z")
    return "".join(out)


def fig_map():
    """Where each model buys the humanoid's parts and how they travel to the plant, on one map."""
    W, H = 700, 236
    lon0, lat0, s = 99.0, 59.0, 4.2
    kx = s * math.cos(math.radians(30))          # equirectangular, true to scale at 30°N

    def proj(lat, lon):
        return (lon - lon0) * kx, (lat0 - lat) * s

    def at(lat, lon):
        return proj(lat, lon + 360 if lon < 0 else lon)

    m1, m2 = _map_lanes()
    # the key below must describe the plans the runs hold
    assert {s_ for s_, _ in m1 - m2} == {r[1] for r in MAP_SWAPS}, m1 - m2
    assert {s_ for s_, _ in m2 - m1} == {r[3] for r in MAP_SWAPS}, m2 - m1
    assert {s_ for s_, _ in m1 & m2} == MAP_SHARED, m1 & m2
    coords = _site_coords()

    def place_of(site):
        lat, lon = coords[site]
        if lon < 0 and abs(lat - MAP_PLANT[0]) + abs(lon - MAP_PLANT[1]) < 1:
            return "plant"                         # a Bay Area maker: its truck lane is too short to draw
        if -30 < lon < 40:
            return "Germany"           # off the map to the east: drawn entering at the edge
        near = min(MAP_PLACES, key=lambda p: abs(p[1] - lat) + abs(p[2] - lon))
        assert abs(near[1] - lat) + abs(near[2] - lon) < 1.5, site
        return near[0]

    groups = {}                                    # (place, mode, which model) -> maker sites
    for site, mode in m1 | m2:
        cat = "both" if (site, mode) in m1 and (site, mode) in m2 else ("m1" if (site, mode) in m1 else "m2")
        groups.setdefault((place_of(site), mode, cat), []).append(site)

    col = {"m1": M1, "m2": ACC, "both": BOTH}
    dash = {"air": "", "ocean": ' stroke-dasharray="5 3"', "truck": ' stroke-dasharray="0.1 3" stroke-linecap="round"'}
    width = {"air": 1.6, "ocean": 1.7, "truck": 2.0}
    lift = {  # control-point rise of each arc above the middle of its chord, to fan the arcs apart
        ("Ningbo", "both"): 108, ("Ningbo", "m2"): 120, ("Nanchang", "m2"): 100, ("Taipei", "both"): 90,
        ("Shenzhen, Huizhou", "both"): 80, ("Shenzhen, Huizhou", "m1"): 70, ("Shenzhen, Huizhou", "m2"): 89,
        ("Bac Ninh", "m1"): 74,
    }
    px, py = at(*MAP_PLANT)
    halo = ' stroke="#fff" stroke-width="2.8" stroke-linejoin="round" paint-order="stroke"'

    b = [f'<defs><clipPath id="mapclip"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath></defs>',
         f'<g clip-path="url(#mapclip)"><path d="{_land_path(proj)}" fill="#eceef1" stroke="#d9dde3" '
         f'stroke-width="0.5" fill-rule="evenodd"/>']
    order = {"both": 0, "m1": 1, "m2": 2}          # shared lanes underneath, the two models on top
    for (place, mode, cat), sites in sorted(groups.items(), key=lambda kv: order[kv[0][2]]):
        if place == "plant":
            continue
        if place == "Germany":
            x0, y0, rise = W + 2, 20, 14
        else:
            p = next(p for p in MAP_PLACES if p[0] == place)
            x0, y0 = at(p[1], p[2])
            rise = 26 if mode == "ocean" else 18 if mode == "truck" else lift[(place, cat)]
        mx, my = (x0 + px) / 2, (y0 + py) / 2 - rise
        b.append(f'<path d="M{x0:.1f},{y0:.1f} Q{mx:.1f},{my:.1f} {px:.1f},{py:.1f}" fill="none" '
                 f'stroke="{col[cat]}" stroke-width="{width[mode] - (0.4 if cat == "both" else 0)}"{dash[mode]}/>')
    b.append("</g>")

    # maker cities: dot colour says which model buys there (ink: both)
    for name, lat, lon, dx, dy, anchor in MAP_PLACES:
        cats = {c for (pl, _, c) in groups if pl == name}
        fill = INK if ("both" in cats or cats == {"m1", "m2"}) else col[cats.pop()]
        x, y = at(lat, lon)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{fill}" stroke="#fff" stroke-width="1.2"/>')
        b.append(text(x + dx, y + dy, name, anchor=anchor, size=9.5, weight=600, extra=halo))
    b.append(text(W - 3, 12, "from Herzogenaurach, Germany", anchor="end", size=9.5, weight=600, extra=halo))
    b.append(f'<rect x="{px - 4:.1f}" y="{py - 4:.1f}" width="8" height="8" fill="{INK}" stroke="#fff" stroke-width="1.2"/>')
    b.append(text(px - 8, py + 15, "Own plant, Bay Area", anchor="end", size=9.5, weight=700, extra=halo))
    b.append(text(px - 8, py + 26, "builds arms, legs, torso, head; assembles", anchor="end", size=9, fill=INK2, extra=halo))

    # legend, top left
    lx, ly = 6, 8
    b.append(f'<rect x="2" y="2" width="318" height="36" rx="3" fill="#fff" fill-opacity="0.92"/>')
    for lab, c in [("Model 1 only", M1), ("Model 2 only", ACC), ("Both models", BOTH)]:
        b.append(f'<line x1="{lx}" x2="{lx + 16}" y1="{ly + 4}" y2="{ly + 4}" stroke="{c}" stroke-width="2.2"/>')
        b.append(text(lx + 20, ly + 7.5, lab, size=9.5))
        lx += 20 + len(lab) * 5.0 + 18
    lx, ly = 6, 23
    for lab, mode in [("air, 5–5.5 days", "air"), ("sea, 33.5 days", "ocean"), ("truck, 5 days", "truck")]:
        b.append(f'<line x1="{lx}" x2="{lx + 16}" y1="{ly + 4}" y2="{ly + 4}" stroke="{INK}" '
                 f'stroke-width="{width[mode]}"{dash[mode]}/>')
        b.append(text(lx + 20, ly + 7.5, lab, size=9.5))
        lx += 20 + len(lab) * 5.0 + 18

    # key: the four parts whose maker changes
    kx0, ky0 = 178, 148
    c1, c2 = kx0 + 96, kx0 + 236
    b.append(f'<rect x="{kx0 - 6}" y="{ky0 - 4}" width="{c2 - kx0 + 112}" height="{H - ky0 + 2}" rx="3" '
             f'fill="#fff" fill-opacity="0.92"/>')
    b.append(text(kx0, ky0 + 8, "Part", size=9.5, weight=700, fill=INK2))
    for x, lab, c in [(c1, "Model 1", M1), (c2, "Model 2", ACC)]:
        b.append(f'<line x1="{x}" x2="{x + 12}" y1="{ky0 + 4.5}" y2="{ky0 + 4.5}" stroke="{c}" stroke-width="2.2"/>')
        b.append(text(x + 16, ky0 + 8, lab, size=9.5, weight=700, fill=INK2))
    b.append(f'<line x1="{kx0}" x2="{c2 + 104}" y1="{ky0 + 12}" y2="{ky0 + 12}" stroke="{RULE}" stroke-width="0.7"/>')
    y = ky0 + 23
    for part, _, l1, _, l2 in MAP_SWAPS:
        b.append(text(kx0, y, part, size=9.5, weight=600))
        b.append(text(c1, y, l1, size=9.5))
        b.append(text(c2, y, l2, size=9.5))
        y += 11.5
    b.append(text(kx0, y + 2, "Same in both models: hands, force sensors and compute by air;", size=9, fill=INK2))
    b.append(text(kx0, y + 12.5, "the wiring harness (Florida) and structure (San Francisco) by truck.", size=9, fill=INK2))
    return svg(W, H, "".join(b), "Map of the humanoid's suppliers and lanes under Model 1 and Model 2")


# ---------------------------------------------------------------- page text
def fig(num, title, sub, body, note, wide=False):
    cls = "fig wide" if wide else "fig"
    return (f'<figure class="{cls}" id="fig{num}"><figcaption><b>Figure {num}.</b> {title}'
            f'<span class="sub">{sub}</span></figcaption><div class="art">{body}</div>'
            + (f'<p class="note">{note}</p>' if note else '') + '</figure>')


def tex(s, display=True):
    return f'<span class="tex{" disp" if display else ""}" data-tex="{esc(s)}"></span>'


MTZ_TEX = tex(r"\begin{aligned}\text{tour (L20):}\quad & u_j \ge u_i + 1 - M\,(1-x_{ij})\\ \text{ready day:}\quad & t_j \ge t_i + \tau_a + m_j - M_a\,(1-y_a)\end{aligned}")
LATE_TEX = tex(r"\min\big(\psi\,N\,\ell_\omega,\; C\big)")

BODY = f"""
<header class="titleblock">
  <h1>Building robots under uncertainty</h1>
  <p class="dek">A robot-parts supply chain optimized twice: first with course models, then for an uncertain future</p>
  <p class="meta">Zelin Zhao, Hanao Zheng, Hong Hang, Zexi Xie, Chenglin Yang · Optimization course project · 5 December 2026</p>
  <div class="summary">
    <p><b>Summary.</b> A Bay Area robot maker needs N robots by a deadline and within a budget, and must choose a maker for every part and a lane and transport mode for every shipment. Pass 1 solves this as one mixed-integer linear program (MILP) built from course models. Pass 2 plans for sampled futures of tariffs, transit days and supplier delays with a two-stage stochastic program. Where several suppliers can hold up one part, a plan built for the average world costs 4–17% more than one built for that spread; for a simple chain it costs almost nothing extra.</p>
    <dl class="kpis">
      <div><dt>17%</dt><dd>extra cost of the AMR's average-world plan over the plan built for the spread</dd></div>
      <div><dt>36%</dt><dd>extra cost of the fastest humanoid plan in pass 1</dd></div>
      <div><dt>42%</dt><dd>of the 6,023 input values are written best guesses</dd></div>
      <div><dt>1.8%</dt><dd>SAA gap on the largest order (2.8% at the 95% end), against a 1% target</dd></div>
    </dl>
  </div>
</header>

<main class="cols">
<section id="s1">
<h2><span class="n">1</span>Why robots need a supply-chain model</h2>
<p>Physical intelligence, AI that acts in the world through robots, is one of the fastest-moving technical trends of 2026. Every robot it needs must first be built, which ties the trend to manufacturing and to a deep, global supply chain.</p>
<p>We study three robots that share few parts: a humanoid, a collaborative robot arm (cobot) and an autonomous mobile robot (AMR). Each draws on five tiers of suppliers and is assembled in the Bay Area. Industry estimates put 50–70% of the humanoid chain in China: the same humanoid costs about $46k to build from Chinese parts and $130k without them. Tariffs change by the quarter, and suppliers slip by weeks.</p>
<p><b>The question.</b> Which makers, lanes and transport modes should a robot maker use, and how should that plan change once lead times, delays and tariffs are uncertain? Pass 1 answers with course models only. Pass 2 uses two-stage stochastic programming to measure what uncertainty changes.</p>
</section>

<section id="s2">
<h2><span class="n">2</span>Factors: only what can change the plan</h2>
<p>A factor enters the model only if it passes one test: does it differ between the options the model chooses among, and can it flip a choice or make a plan illegal? A cost every option pays equally changes the total, not the plan. Three factors were required from the start:</p>
<ul>
<li><b>Tariffs:</b> 75 rows by program, origin and part: base duties, Section 301 duties (mostly on Chinese goods) and Section 232 duties (on national-security grounds).</li>
<li><b>US content:</b> a new FCC rule bars foreign-made humanoids and mobile robots; a robot counts as US-made above 65% domestic content. Fixed arms such as the cobot are exempt.</li>
<li><b>Hidden import costs:</b> customs and broker fees, bonds, drayage, insurance, and capital tied up in transit at 15% a year.</li>
</ul>
<p>Nineteen more factors went through the same test. Pass 1 added two: volume discounts and minimum orders. Pass 2 added four, all about the timeline: transit delays, supplier delays, tariffs that change mid-order and disruption events. Nine are logged for later, led by Mexico's duties on Chinese inputs and the US ban on imports made with forced labor. Four are left out; trade zones and duty drawback, for example, do not lower Section 232 or 301 duties.</p>
</section>

<section id="s3">
<h2><span class="n">3</span>Pass 1: course models, adapted to a supply chain</h2>
<p>Pass 1 is one MILP, built only from models taught in the course and solved by branch and bound in Gurobi. It plans one order: a robot type, N robots, and optionally a deadline and a budget.</p>
<p><b>What it decides.</b> For each of the robot's parts (41 for the humanoid), it picks a maker, a quantity and a price tier. A maker is either <b>turnkey</b>, buying its own inputs, or <b>consigned</b>: we ship it the inputs and pay only for assembly. The model also picks every shipment's lane and mode. It minimizes total landed cost: making, setups, freight, tariffs, fees, insurance and capital in transit.</p>
<p><b>What we changed.</b> Figure 1 shows where each course model sits, and Table 1 the change each one needed. The biggest is to the Miller–Tucker–Zemlin (MTZ) rows: in the travelling-salesman model they order a tour; here they order time. A consigned part is ready only after its slowest input arrives, plus its making time:</p>
{MTZ_TEX}
<p>The “+1” became transit days τ plus making days m, and the row binds only if lane a is used. M<sub>a</sub> = horizon + τ<sub>a</sub> + m<sub>j</sub> is the smallest valid value, which keeps the linear-programming (LP) relaxation tight.</p>
<p><b>Beyond the lectures,</b> the US-content rule is a linear share constraint: domestic value at least 65% of the total. The solver runs at a gap of 0, because its default gap returned a humanoid plan 53 days slower, and a second solve picks the earliest of equally cheap plans. All 150 checks pass.</p>
{fig(1, "Pass 1 is built from course models, one for each piece of the chain", "One part's path to the robot; each blue label names the course model behind that piece, with its lecture number", fig_anatomy(), "")}
<div class="tbl"><p class="tcap"><b>Table 1.</b> Course models in pass 1, and what we changed</p>
<table class="t1"><thead><tr><th>Course model</th><th>Job in pass 1</th><th>Change</th></tr></thead><tbody>
<tr><td>Min-cost flow (L19) + recipe (L3)</td><td>Units flow up the tiers to the robot</td><td>Many sources; inputs ≥ recipe, so spares can ride along</td></tr>
<tr><td>Binary logic, knapsack row (L8)</td><td>Use a maker; turnkey or consigned; one supplier per input; cost within budget</td><td>As taught</td></tr>
<tr><td>Big-M linking (L10)</td><td>No shipment on an unchosen lane or maker</td><td>Smallest valid M; a second link stops duty-free spares to unused makers</td></tr>
<tr><td>Fixed charges, price tiers (L10)</td><td>Setups, broker fees, discounts, minimum orders</td><td>One binary per tier: pilot and volume prices differ 3–12×</td></tr>
<tr><td>MTZ subtour rows (L20)</td><td>Ready day of every part</td><td>Tour order became time</td></tr>
<tr><td>LP duality (L5–L7)</td><td>Value of one more robot</td><td>Read with binaries fixed: valid for the chosen plan only</td></tr>
<tr><td>Phase I (L15)</td><td>Why a request is impossible</td><td>Drop deadline, budget or US-content rule in turn</td></tr>
</tbody></table></div>
</section>

<section id="s4">
<h2><span class="n">4</span>Pass 2: one plan for many possible futures</h2>
<p>Pass 2 keeps pass 1's network and costs, but picks the plan that is cheapest on average over many possible futures. It is a two-stage stochastic MILP, solved by Benders decomposition inside sample average approximation (SAA).</p>
<p><b>Why the timeline is what is uncertain.</b> Duty costs are linear in the rate, so for tariffs alone the average world would be enough. Time is not linear: a part is ready only when its slowest input arrives, and on six hand-made worlds the average-world plan was late in three. Pass 2 therefore samples (Figure 2):</p>
<ul>
<li><b>Tariffs:</b> six policy states, from quiet (8%) to escalation (7%), with 24 dated duty changes.</li>
<li><b>Transit days:</b> a spread for every lane, with correlated lanes and 24 disruption events.</li>
<li><b>Supplier delays:</b> correlated across suppliers, plus 22 supplier events.</li>
<li><b>Expediting prices:</b> 20–50% higher in disrupted worlds.</li>
</ul>
{fig(2, "Pass 2 commits to one plan now, then reacts in each world once it is known", "Each sampled world draws a tariff state, transit days, supplier delays and events; it can then only expedite or pay for days late", fig_stages(), "")}
<p><b>Late cost: linear, with a ceiling.</b> Our first penalty grew 65% a day and priced the humanoid plan at $191M, for an order worth about $1M. Of 14 real supply contracts, 13 charge a flat rate per day or week. Each world ω now pays</p>
{LATE_TEX}
<p>for ℓ<sub>ω</sub> days late, with ψ = $279 per robot-day for the humanoid and C = 15% of the order's value, the point where real contracts let the buyer cancel. One yes/no choice per world marks the worlds that pay C, so each world stays a linear program (LP). Every delay is also capped at the worst real case found.</p>
<p><b>Why SAA with Benders.</b> We scored 14 algorithm families (appendix D). Once the plan is fixed, each world is a project-crashing LP from scheduling, which buys back days at a price per day; its dual is a min-cost flow. So each world returns an exact Benders cut, all inside one Gurobi branch-and-bound tree. The rivals lost on guarantees, data or accuracy; the extensive form, the course method, is the referee. SAA solves 100 sampled worlds ten times, then prices the best plan on 5,000 fresh worlds. The gap to the average sample optimum bounds the distance to the true optimum; we aimed for under 1%. Table 2 sums up how pass 2 differs.</p>
<div class="tbl"><p class="tcap"><b>Table 2.</b> How pass 2 differs from pass 1</p>
<table class="t2"><thead><tr><th></th><th>Pass 1</th><th>Pass 2</th></tr></thead><tbody>
<tr><td>Future</td><td>One typical world, today's duties</td><td>Tariff states, transit days, supplier delays, events</td></tr>
<tr><td>Deadline</td><td>Hard</td><td>Priced per day late, up to a ceiling</td></tr>
<tr><td>Budget</td><td>At today's duties</td><td>In every tariff state</td></tr>
<tr><td>Decided per world</td><td>Nothing</td><td>Ready days, expediting, days late</td></tr>
<tr><td>Size</td><td>3,100–5,100 variables</td><td>11,800–18,500 (Benders master) to 152,000 (extensive form)</td></tr>
<tr><td>Solve time</td><td>Under half a second</td><td>16–224 s, plus 6–42 min of SAA checks (100 robots: 594 s and 84 min)</td></tr>
</tbody></table></div>
</section>

<section id="s5">
<h2><span class="n">5</span>Data: sourced, derived, or a written best guess</h2>
<p>Each of the model's 6,023 input values carries one of three labels (Figure 3), and every value not sourced carries a written reason:</p>
<ul>
<li><b>Sourced (40%):</b> read from a source, such as China–US ocean freight at $7,462 per 40-foot container.</li>
<li><b>Derived (18%):</b> computed by a written rule. A missing tier-3 lead time is the median of 79 sourced quotes, 21 weeks.</li>
<li><b>Simulated best guess (42%):</b> where no source gives the number, Claude picks one and records its anchor. A $12,000 battery-pack setup is “a guess at the total” of certification, safety-testing and fixture quotes.</li>
</ul>
{fig(3, "Tariffs and prices are mostly sourced; guesses fill what suppliers never publish", "Share of each kind of input value by label; the right column is the share that is a best guess (counts in appendix E)", fig_provenance(), "")}
<p><b>How it was found and checked.</b> The network holds 65 parts, 409 candidate sites from 299 companies in 38 countries, 157 lanes and 75 tariff rows. Claude ran 26 research tracks over 1,038 sources, from price-break tables and tariff schedules to freight indices and real contracts. Pages that block automated reading were opened in the user's browser, read only. Where tracks disagree, the higher-confidence value wins and ties are settled by hand: one track capped chip delays at 365 days, another at 180, and the model uses 270. Scripts merge the tracks, flag outlier prices and reject any world table that fails a check.</p>
<p>Best guesses carry 31% of the humanoid plan's cost, 50% of the cobot's and 75% of the AMR's. Four pass-2 inputs rest on judgment: the cost of a late day (its $279 middle value is derived from an $8,500 monthly rental, but the anchor is a choice and its $730 high value a guess), the sale prices behind the ceiling, the expediting surge and the tariff-state chances. Section 6 varies the first two.</p>
<p><b>World data turn typical days into spreads.</b> Of 805 rows, 30 are sourced and 192 derived; the rest are best guesses anchored on sourced 2026 figures. Pass 1's typical days sit at the fast end of those spreads (Figure 4).</p>
{fig(4, "Pass 1 plans on a fast crossing: 79% of China–US voyages take longer", "Days in transit, China to US by ocean; the grey band holds the middle 80% of voyages", fig_ocean(), "Carrier schedules list the fast end of real voyages, so a plan built on them is late more often than it looks.")}
</section>

<section id="s6">
<h2><span class="n">6</span>Results: planning for the spread pays where delays pile up</h2>
<h3>Pass 1: what speed costs</h3>
{fig(5, "Speed costs the humanoid most: 36% more for a plan ready by day 88", "Extra cost of the cheapest plan ready by each day, over the cheapest plan overall; each step is a cheaper plan that a later deadline allows", fig_speed(), "")}
<p>For an order of 10 robots, the cheapest humanoid plan costs $640,732 and is ready on day 200. The fastest, ready on day 87.5, costs 36% more; for the cobot and AMR, speed costs 5% and 15% (Figure 5). Faster plans mostly switch makers. Making parts is 70–75% of humanoid and cobot cost and tariffs 12–16%; setups are 34% of the AMR's. Without Chinese suppliers no humanoid plan exists: one force-sensor grade is made only in China.</p>
<h3>Pass 2: the spread changes the plan</h3>
{fig(6, "Pass 2's plan is the cheapest in every case", "Extra expected cost over the pass-2 plan; every plan is priced on the same 5,000 fresh worlds, so the costs compare like for like", fig_value(), "The grey bars are the value of the stochastic solution (VSS). The cobot's two plans cost the same in fresh worlds.")}
<div class="tbl"><p class="tcap"><b>Table 3.</b> The pass-2 plans in fresh worlds</p>
<table class="t3 num"><thead><tr><th>Order</th><th>Humanoid, 10</th><th>Cobot, 10</th><th>AMR, 10</th><th>Humanoid, 100</th></tr></thead><tbody>
<tr><td>Deadline (days)</td><td>144</td><td>78</td><td>100</td><td>270</td></tr>
<tr><td>Expected cost</td><td>$772,404</td><td>$179,818</td><td>$160,847</td><td>$5,210,167</td></tr>
<tr><td>Worlds late</td><td>100%</td><td>50.5%</td><td>14.1%</td><td>28.0%</td></tr>
<tr><td>Mean days late</td><td>25.0</td><td>7.3</td><td>2.3</td><td>7.0</td></tr>
<tr><td>Foresight saves</td><td>2.9%</td><td>2.8%</td><td>1.8%</td><td>3.4%</td></tr>
<tr><td>SAA gap (95%)</td><td>0.17%</td><td>0.24%</td><td>0.01%</td><td>2.8%</td></tr>
</tbody></table></div>
<ol class="findings">
<li><b>Delays pile up.</b> The AMR's average-world plan is late in every world, by 57.5 days on average: a part waits for its slowest supplier, and the slowest of several random slips is later than any average. That plan costs 17% more than pass 2's (Figure 6).</li>
<li><b>Speed bought for a typical world does not pay.</b> Pass 1's humanoid plan pays $102,000 more up front, yet its costs after day 0 are about the same ($60,000 against $57,000). It also breaks the $800,000 budget in four of the six tariff states.</li>
<li><b>The humanoid is late in every world, by choice.</b> Meeting the 144-day deadline costs more up front than the days late (Figure 7). Below $100 per robot-day the plan runs about 88 days late; from $100, $51,000 more up front cuts that to 26 days. By $730 the $150,000 ceiling is cheaper than speed, so the cheap plan returns. The cobot and AMR plans shift by at most 1.2% up front, and not at all with the ceiling.</li>
</ol>
{fig(7, "A higher late cost first buys speed; past the ceiling, lateness is cheaper again", "Humanoid order of 10, deadline 144 days: mean days late in the 100 sampled worlds, by cost of a late day", fig_sweep(), "Every plan from $730 up to $750,000 per robot-day is the same cheap plan, with every world at the ceiling.")}
<ol class="findings" start="4">
<li><b>Some worlds stay late at any price:</b> 14 of 100 AMR worlds and 35 of 100 cobot worlds, even at millions of dollars per day. Only 5 and 10 of them hold a delay that no plan within budget avoids; the rest are late because makers are chosen before the world is known. Perfect foresight would save at most 3.4% (Table 3).</li>
</ol>
<div class="limits">
<h3>What is not perfect</h3>
<ul>
<li><b>The largest order misses the SAA target:</b> the humanoid order of 100 has a gap of 1.8% (2.8% at the 95% end) against 1%, because its sample solves stopped at a 1% solver gap. Read its numbers to within about 3%.</li>
<li><b>Two cobot sweep points hit the time limit</b> ($493 and $986 per robot-day): best found, not proven, and the same plan as their proven neighbours.</li>
<li><b>Four inputs rest on simulated best guesses:</b> the cost of a late day, the sale prices, the expediting surge and the tariff-state chances. The first two move the humanoid plan and shift the cobot and AMR by at most 1.2%; the last two were not varied.</li>
<li><b>No backup sourcing:</b> a disrupted world can expedite but not switch supplier, so some worlds stay late at any price (finding 4). The missing option is worth an estimated 0.2–0.7% of expected cost.</li>
<li><b>Two gaps are comparisons, not proofs:</b> the humanoid and AMR plans broke duty promises in some fresh worlds that the sample problems treat as binding.</li>
<li><b>Pass 1:</b> the US-content rule, checked per module, never binds, and own-plant steps cannot overlap.</li>
</ul>
</div>
<p class="closing"><b>What it means for a robot maker.</b> For a simple chain like the cobot's, a plan for one typical world is enough. Where parts wait on several suppliers, or tariffs can break a budget, it costs 4–17% more than a plan for the spread, and the price of a late day decides how much speed to buy.</p>
</section>
</main>
"""

APPENDIX = r"""
<section class="appendix cols">
<h2 class="aph">Appendix</h2>

<h3>A. Glossary</h3>
<table class="ta"><tbody>
<tr><td>MILP</td><td>Mixed-integer linear program: a linear model in which some variables must be whole numbers, here mostly yes/no choices</td></tr>
<tr><td>Turnkey / consigned</td><td>A turnkey maker buys its own inputs; a consigned maker receives inputs from us and is paid only for assembly</td></tr>
<tr><td>World</td><td>One sampled future: a tariff state, transit days for every lane, a delay for every supplier, and any disruption events</td></tr>
<tr><td>First / second stage</td><td>What is decided now, before the world is known / what is decided in each world once it is known</td></tr>
<tr><td>Extensive form (EF)</td><td>Every sampled world written into one large MILP</td></tr>
<tr><td>Benders decomposition</td><td>Solve the first stage alone, and add a cut from each world's LP dual whenever the plan underestimates that world's cost</td></tr>
<tr><td>SAA</td><td>Sample average approximation: solve on a sample of worlds, repeat, and price the best plan on fresh worlds to bound its distance from the optimum</td></tr>
<tr><td>ψ, C</td><td>Cost per robot-day late; ceiling on one world's late cost</td></tr>
<tr><td>EV, EEV, VSS</td><td>Plan for the average world; its cost in fresh worlds; how much more it costs than the pass-2 plan</td></tr>
<tr><td>WS, EVPI</td><td>Average cost with perfect foresight in each world; what that foresight would save</td></tr>
<tr><td>Robust (Γ)</td><td>A plan that is on time if at most Γ lanes or suppliers hit their bad case</td></tr>
<tr><td>P10 … P99</td><td>Percentiles: P90 is the value that 90% of outcomes fall below</td></tr>
<tr><td>MTZ rows</td><td>Miller–Tucker–Zemlin rows: in the travelling-salesman model they number the stops so a tour has no loops; pass 1 uses them for ready days</td></tr>
<tr><td>Section 301, 232</td><td>US tariff laws: 301 duties answer unfair trade practices (mostly on China); 232 duties are set on national-security grounds</td></tr>
<tr><td>Recourse</td><td>What the second stage can still do in a world once it is known: here, expedite or pay for days late</td></tr>
<tr><td>Project crashing</td><td>The scheduling LP that buys back days on a project's tasks at a price per day</td></tr>
</tbody></table>

<h3>B. Factor screening</h3>
<p>Test: a factor enters only if it differs between the options the model chooses among and can flip a choice or make a plan illegal. Of 22 factors, 3 were required (tariffs, the US-content rule, hidden import costs). Of the other 19, pass 1 added 2 (volume discounts, minimum orders) and pass 2 added 4 (transit delays, supplier delays, mid-order tariff changes, disruption events). Nine are logged for later, led by Mexico's duties on Chinese inputs and the US ban on goods made with forced labor (the Uyghur Forced Labor Prevention Act, UFLPA). Four are left out: trade zones and duty drawback (they do not lower Section 232 or 301 duties), income tax and transfer pricing, carbon reporting, and political and IP risk.</p>

<h3>C. Pass 1 in outline</h3>
""" + tex(r"\min Z = \underbrace{\textstyle\sum_{i,t} p_{it}\, q_{it}}_{\text{making, by tier}} + \underbrace{\textstyle\sum_i F_i z_i}_{\text{setups}} + \underbrace{\textstyle\sum_a c_a\, x_a}_{\text{per unit shipped}} + \underbrace{\textstyle\sum_k F_k \delta_k}_{\text{per customs entry}}") + r"""
<p class="small">c<sub>a</sub> is freight + duty + insurance + carrying cost per unit on lane a.</p>
<table class="ta brk"><thead><tr><th>Rows</th><th>What they say</th><th>Course model</th></tr></thead><tbody>
<tr><td>Flow</td><td>Robots made = N; units bought = units shipped; each maker receives at least its recipe</td><td>Min-cost flow (L19), product-resource (L3)</td></tr>
<tr><td>Linking</td><td>A lane carries units only if chosen; a maker makes units only if used, and at least a token amount if used</td><td>Big-M (L10)</td></tr>
<tr><td>Logic</td><td>Turnkey or consigned, never both; one supplier per input; an import opens its customs entry</td><td>Binary logic (L8)</td></tr>
<tr><td>Time</td><td>A turnkey part is ready at its quote; a consigned part after its slowest input plus make time; the robot by the deadline</td><td>MTZ (L20)</td></tr>
<tr><td>Money</td><td>Total within budget; fees at least their minimum; one price tier per maker, minimum order = tier floor</td><td>Knapsack (L8), fixed charges (L10)</td></tr>
<tr><td>US content</td><td>Domestic value ≥ 65% of total value (humanoid, AMR)</td><td>Beyond the course</td></tr>
</tbody></table>

<h3>D. Pass 2 in outline</h3>
""" + tex(r"\min_{x \in X}\; \sum_{\xi} P_\xi\, Z_\xi(x) \;+\; \sum_{\omega} p_\omega \Big( C\, z^{c}_\omega + Q_\omega(x) \Big)") + r"""
<p class="small">Z<sub>ξ</sub> is the plan's cost in tariff state ξ, with that state's duties and bond. Q<sub>ω</sub> is world ω's LP: ready times as in pass 1, but with that world's transit days and supplier delays, and days that can be bought back by expediting; it adds expediting, ψNℓ<sub>ω</sub> and the cost of any missed duty promise. z<sup>c</sup><sub>ω</sub> = 1 means world ω pays the ceiling instead of its late days.</p>
""" + tex(r"\text{LB} = \frac{1}{M}\sum_{m=1}^{M} v_m, \qquad \text{UB} = \frac{1}{S'}\sum_{\omega'=1}^{S'} \text{cost}(\hat x, \omega')") + r"""
<p class="small">Here M = 10 samples of S = 100 worlds, and S′ = 5,000 fresh worlds. v<sub>m</sub> is the optimum of sample m, or its proven bound when the solve was stopped early. x̂ is the best of the M plans, chosen on one fresh set of worlds and priced on another.</p>
<table class="ta"><thead><tr><th>Method</th><th>Verdict</th></tr></thead><tbody>
<tr><td>Extensive form: all worlds in one MILP (the course method)</td><td>Kept as the referee; used when Benders' cuts grow numerically too large (cobot, humanoid 100)</td></tr>
<tr><td><b>SAA + branch-and-Benders-cut</b></td><td><b>Chosen.</b> With the plan fixed, each world is an LP, so its dual gives an exact cut</td></tr>
<tr><td>Progressive hedging</td><td>A heuristic for integer first stages; gaps near 10% in published tests</td></tr>
<tr><td>Robust optimization</td><td>Throws away the tariff probabilities; one slip allowed means every lane at its worst</td></tr>
<tr><td>Chance constraints, distributionally robust</td><td>Need about 344,000 samples, or a reference sample we do not have</td></tr>
<tr><td>Metaheuristics, learned and LLM methods</td><td>10–17% off the optimum, or 43% formulation accuracy, on published benchmarks</td></tr>
</tbody></table>
<p class="small">First late penalty: day k cost ψ·1.65<sup>k−1</sup>. It priced the humanoid plan at $191.1M ± $10.8M and gave SAA gaps of 33–56%; it was replaced by the linear cost with a ceiling.</p>

<h3>E. Data</h3>
<table class="ta num"><thead><tr><th>Kind of value</th><th>Sourced</th><th>Derived</th><th>Simulated</th><th>% best guess</th></tr></thead><tbody>
<tr><td>Tariff and fee rates</td><td>78</td><td>6</td><td>3</td><td>3%</td></tr>
<tr><td>Lane costs</td><td>52</td><td>238</td><td>31</td><td>10%</td></tr>
<tr><td>Unit prices</td><td>615</td><td>153</td><td>149</td><td>16%</td></tr>
<tr><td>Lane times</td><td>37</td><td>191</td><td>157</td><td>41%</td></tr>
<tr><td>Supplier lead times</td><td>152</td><td>26</td><td>209</td><td>54%</td></tr>
<tr><td>Minimum orders</td><td>91</td><td>11</td><td>130</td><td>56%</td></tr>
<tr><td>Recipe quantities</td><td>55</td><td>17</td><td>121</td><td>63%</td></tr>
<tr><td>Consigned make time and price</td><td>10</td><td>25</td><td>145</td><td>81%</td></tr>
<tr><td>Capacity</td><td>41</td><td>14</td><td>278</td><td>83%</td></tr>
<tr><td>Setup charges</td><td>2</td><td>4</td><td>214</td><td>97%</td></tr>
<tr><td>Own-plant hours</td><td>0</td><td>0</td><td>17</td><td>100%</td></tr>
<tr class="tot"><td>All values</td><td>2,434</td><td>1,069</td><td>2,520</td><td>42%</td></tr>
</tbody></table>
<p class="small">Tariff states: extra duty points over today's, with start day. The Section 301 rates and their day 112 are sourced; the other rates, their days and the chances are simulated best guesses.</p>
<table class="ta"><thead><tr><th>State</th><th>Chance</th><th>China motion parts</th><th>China chips</th></tr></thead><tbody>
<tr><td>W0 quiet</td><td>8%</td><td>0</td><td>0</td></tr>
<tr><td>W1 China deal</td><td>16%</td><td>0</td><td>0</td></tr>
<tr><td>W2 base</td><td>46%</td><td>+7.5 from day 112</td><td>+10 from day 112, +25 more from day 202</td></tr>
<tr><td>W3 base + robotics 232</td><td>15%</td><td>+7.5, then +25 from day 210</td><td>as W2</td></tr>
<tr><td>W4 truce lapses</td><td>8%</td><td>+27.5</td><td>+90</td></tr>
<tr><td>W5 escalation</td><td>7%</td><td>+27.5, then +50 from day 180</td><td>+90, then +25 from day 272</td></tr>
</tbody></table>
<p class="small">Delay caps: each supplier's delay is capped at 1.5 times its quoted lead time, within a floor and a maximum by part family (for example, electronics at most 180 days, or 270 with a disruption event). Each lane is capped at its median plus 60 days by ocean or 14 by air, never below its P99.</p>

<h3>F. Pass 1 results (orders of 10)</h3>
<table class="ta num"><thead><tr><th></th><th>Humanoid</th><th>Cobot</th><th>AMR</th></tr></thead><tbody>
<tr><td>Cheapest plan</td><td>$640,732 · day 200</td><td>$168,921 · day 103.5</td><td>$149,767 · day 141.5</td></tr>
<tr><td>Fastest plan</td><td>$870,302 · day 87.5</td><td>$177,740 · day 52.5</td><td>$171,720 · day 57.5</td></tr>
<tr><td>Tight deadline</td><td>144 days</td><td>78 days</td><td>100 days</td></tr>
<tr><td>… its cheapest plan</td><td>$778,482 · day 142.5</td><td>$172,726 · day 61.5</td><td>$157,382 · day 93.6</td></tr>
<tr><td>30-day deadline</td><td>57.5 days short</td><td>22.5 days short</td><td>27.5 days short</td></tr>
<tr><td>Budget at 80%</td><td>$128,147 short</td><td>$33,784 short</td><td>$29,954 short</td></tr>
</tbody></table>
<p class="small">Cost per robot at 1 / 10 / 100 / 1,000 / 10,000 robots: humanoid $158,556 / $64,073 / $43,181 / $32,235 / $30,927; cobot $40,658 / $16,892 / $11,853 / $8,595 / $8,142; AMR $77,492 / $14,977 / $8,065 / $6,732 / $5,903. Budget at 80% means 80% of the cheapest plan's cost.</p>

<h3>G. Pass 2 results</h3>
<p class="small">Expected cost out of sample on 5,000 fresh worlds, unless marked in sample. EF = extensive form; the humanoid order of 100 was solved at S = 50 worlds to a 1% solver gap.</p>
<table class="ta num"><thead><tr><th></th><th>Humanoid, 10</th><th>Cobot, 10</th><th>AMR, 10</th><th>Humanoid, 100</th></tr></thead><tbody>
<tr><td>Pass-2 plan</td><td>$772,404</td><td>$179,818</td><td>$160,847</td><td>$5,210,167</td></tr>
<tr><td>… ± 95% half-width</td><td>1,148</td><td>323</td><td>152</td><td>11,043</td></tr>
<tr><td>Average-world plan (EEV)</td><td>$804,598</td><td>$181,125</td><td>$188,401</td><td>$5,805,861</td></tr>
<tr><td>VSS</td><td>$32,194</td><td>$1,307</td><td>$27,555</td><td>$595,693</td></tr>
<tr><td>… as a share</td><td>4.2%</td><td>0.7%</td><td>17.1%</td><td>11.4%</td></tr>
<tr><td>Pass-1 plan</td><td>$877,268</td><td>$181,125</td><td>$169,308</td><td>$5,436,986</td></tr>
<tr><td>Perfect foresight (WS, in sample)</td><td>$759,269</td><td>$174,819</td><td>$159,010</td><td>$4,997,844</td></tr>
<tr><td>EVPI</td><td>$22,455</td><td>$4,958</td><td>$2,870</td><td>$174,254</td></tr>
<tr><td>… as a share</td><td>2.9%</td><td>2.8%</td><td>1.8%</td><td>3.4%</td></tr>
<tr><td>Robust, Γ = 0</td><td>none in budget</td><td>$181,151</td><td>$169,308</td><td>$5,391,251</td></tr>
<tr><td>Robust, Γ = 1</td><td>—</td><td>none on time</td><td>none on time</td><td>none on time</td></tr>
<tr><td>Solved by</td><td>Benders</td><td>EF</td><td>Benders</td><td>EF, S = 50</td></tr>
</tbody></table>
<p class="small">SAA bounds (lower bound, upper bound, gap at the 95% upper end): humanoid 10: $776,314 ± 4,431, $772,003 ± 1,142, 0.17%; cobot: $180,416 ± 583, $179,941 ± 321, 0.24%; AMR: $161,751 ± 835, $160,783 ± 153, 0.01%; humanoid 100: $5,162,464 ± 40,081, $5,257,980 ± 11,031, 2.8% (point gap 1.8%). For the orders of 10 the upper bound falls below the lower bound by sampling noise, so the gap's upper end is what certifies the plan.</p>
<table class="ta num"><thead><tr><th>Late-cost ceiling</th><th>Humanoid</th><th>Cobot</th><th>AMR</th></tr></thead><tbody>
<tr><td>5% of order value</td><td>$706,876 · 98.8 d</td><td>$178,251 · 7.9</td><td>$160,538 · 2.5</td></tr>
<tr><td>10%</td><td>$756,876 · 98.8</td><td>$179,388 · 7.4</td><td>$160,846 · 2.3</td></tr>
<tr><td>15% (base)</td><td>$772,404 · 25.0</td><td>$179,818 · 7.3</td><td>$160,847 · 2.3</td></tr>
<tr><td>20%</td><td>$775,785 · 24.9</td><td>$179,918 · 7.3</td><td>$160,847 · 2.3</td></tr>
<tr><td>None</td><td>$778,498 · 24.8</td><td>$179,918 · 7.3</td><td>$160,847 · 2.3</td></tr>
<tr><td>15%, penalty rising 65% a day</td><td>$806,876 · 98.8</td><td>$193,364 · 8.0</td><td>$164,072 · 2.6</td></tr>
</tbody></table>
<p class="small">Expected cost out of sample and mean days late.</p>

<h3>H. Faults found by questioning results</h3>
<p class="small">We treated any result that looked too good, or too bad, as a possible bug before reporting it.</p>
<ul class="small">
<li>Spares shipped duty-free to unused makers (pass 1): fixed by a two-sided link between lanes and makers.</li>
<li>The default solver gap returned a humanoid plan 53 days slower for $39 more: pass 1 now runs at gap 0.</li>
<li>The first late penalty grew 65% a day and priced a $1M order's lateness in the hundreds of millions: replaced by the linear cost with a ceiling.</li>
<li>Benders disagreed with the extensive form when cuts grew past about 10<sup>9</sup> in scale: runs above 4 × 10<sup>8</sup> now use the extensive form.</li>
<li>The SAA upper bound was chosen and priced on the same worlds (the winner's curse): it is now priced on independent worlds.</li>
<li>Flows left at solver tolerance under closed makers were charged $972,000 of setups: they are now dropped.</li>
<li>A binary at 0.999999 loosened a timeline row in 13 of 100 cobot worlds: each world is now priced at the rounded plan.</li>
<li>Sample problems stopped at a 1% gap were averaged into the lower bound as if optimal: they now add their proven bound, which lowered the humanoid-100 lower bound from $5,207,803 to $5,162,464.</li>
</ul>

<h3>I. Decisions that shaped the model</h3>
<p class="small">All 66 decisions are logged with their reasons in the project's decision log. The ones that shaped the model most:</p>
<table class="ta"><tbody>
<tr><td>One buyer</td><td>A single Bay Area robot maker places each order</td></tr>
<tr><td>Two passes</td><td>Pass 1 uses course models only and stays as built; pass 2 is the advanced model</td></tr>
<tr><td>Turnkey or consigned</td><td>Each maker may be used either way, never both</td></tr>
<tr><td>Labels on every value</td><td>Sourced, derived or simulated, with a written reason for any value not sourced</td></tr>
<tr><td>US content at module level</td><td>The 65% rule is checked on modules, for the humanoid and AMR</td></tr>
<tr><td>SAA with Benders</td><td>Chosen over 13 other algorithm families; the extensive form is kept as the referee</td></tr>
<tr><td>Make times fixed</td><td>Only transit days, supplier delays and tariffs vary between worlds</td></tr>
<tr><td>Linear late cost with a ceiling</td><td>Replaced a compounding penalty that no real contract uses</td></tr>
<tr><td>Delay caps</td><td>Every sampled delay capped at the worst real case found</td></tr>
<tr><td>Humanoid order of 100</td><td>Extensive form at S = 50, stopped at a 1% gap</td></tr>
</tbody></table>

<h3>J. Code</h3>
<p class="small">The code will be open-sourced on GitHub. It is Python with Gurobi 13 through gurobipy. <code>network/pass1</code> builds and solves the pass-1 MILP and checks every plan by an independent recompute. <code>network/pass2</code> holds the world sampler, the extensive form, branch-and-Benders-cut, SAA, the baselines, the sweeps and their checks; 406 automated tests pass. Every run writes its request, plan, per-world results and a readable summary to <code>results/</code>.</p>

<h3>K. Sources</h3>
<ul class="small src">
<li>Humanoid supply chain and the China cost gap: <a href="https://www.robotaigeek.com/ai-robotics/robotics-platforms-ecosystems/humanoid-robot-bom-teardown-china-cost-advantage-2026">RobotAIGeek, humanoid BOM teardown</a>; <a href="https://www.techtarget.com/news/Humanoid-bottlenecks-emerge-amid-US-China-tensions/833952/">TechTarget, humanoid bottlenecks</a>.</li>
<li>US-content rule: <a href="https://theresarobotforthat.com/blog/humanoid-robot-import-ban/">FCC DA 26-786, import guide</a>.</li>
<li>Tariffs: <a href="https://hts.usitc.gov/">Harmonized Tariff Schedule 2026, Rev. 23</a>; <a href="https://news.metal.com/en/newscontent/TLGAXDPWOTHFE4RJZXC5UV3U3KYOZPVKRHBEXPA-smm-analysis-us-proposes-section-301-overcapacity-tariffs-solar-modules-">SMM on the Section 301 overcapacity proposals</a>; <a href="https://www.wipfli.com/insights/articles/tariff-update-president-delays-new-section-232-tariffs-on-robotics-and-industrial-machinery">Wipfli on Section 232 robotics tariffs</a>.</li>
<li>Freight and delays: <a href="https://www.freightos.com/enterprise/terminal/freightos-baltic-index-global-container-pricing-index/">Freightos Baltic Index</a>; <a href="https://sourceday.com/supplier-reliability-index/">SourceDay Supplier Reliability Index</a>.</li>
<li>Late-delivery contracts: <a href="https://www.jotun.com/br-en/our-commitment/supplier-information/policies-and-procedures/orgalim-s-2012">Orgalime S2012 clauses</a>; <a href="https://caselaw.nationalarchives.gov.uk/ewhc/comm/2010/2643">Gesner v Bombardier (2010)</a>; <a href="https://www.acquisition.gov/far/52.211-11">FAR 52.211-11</a>.</li>
<li>Algorithms: <a href="https://indico.math.cnrs.fr/event/13971/contributions/13921/attachments/6038/10501/luedtke-icsp-2025.pdf">Luedtke, ICSP 2025</a>; <a href="https://optimization-online.org/wp-content/uploads/2025/11/SMIP_Survey.pdf">Romeijnders, Zhang and Sen, stochastic MIP survey (2025)</a>.</li>
</ul>
</section>
"""

CSS = r"""
/* VOICE  work: a course report read on paper first, then on screen
   IDEA   a typeset research brief: serif text in two columns, numbered figures, booktabs tables
   PICTURE eight hand-drawn figures, one style: grey for context, one blue for the point
   COLOUR white paper, near-black ink, one sober blue (#1b64be), greys for context
   TYPE   Source Serif 4 for reading, Inter for figures, tables and headings
   LAYOUT print: letter, two columns, wide figures span both; screen: one 720px column of paper */
:root{color-scheme:light;--ink:#16181d;--ink2:#5b6270;--ink3:#8a919c;--rule:#c9ced6;--rule2:#e3e6eb;--acc:#1b64be;--acc-t:#e8f0fb;--desk:#e9ecf0}
:root[data-theme=dark]{--desk:#1b1e23}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--desk:#1b1e23}}
*{box-sizing:border-box;min-width:0}
html{background:var(--desk)}
body{margin:0;color:var(--ink);font-family:"Source Serif 4",Charter,Georgia,serif;font-optical-sizing:auto;-webkit-font-smoothing:antialiased;font-kerning:normal;font-variant-numeric:lining-nums}
.sheet{background:#fff;color:var(--ink)}
h1,h2,h3,.dek,.meta,figcaption,.note,table,.tcap,.kpis,.aph{font-family:Inter,"Helvetica Neue",Arial,sans-serif}
h1{font-family:"Source Serif 4",Charter,Georgia,serif;font-weight:600;letter-spacing:-.015em;line-height:1.05;margin:0}
.dek{color:var(--ink2);margin:.35em 0 0}
.meta{color:var(--ink2);margin:.5em 0 0}
.summary{background:#f3f6fa;border-top:2px solid var(--acc);margin-top:1em;padding:.9em 1.1em 1em}
.summary p{margin:0}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.4em 1.4em;margin:.9em 0 0}
.kpis div{border-top:1px solid var(--rule);padding-top:.35em}
.kpis dt{font-weight:700;font-variant-numeric:tabular-nums;color:var(--ink);line-height:1.1}
.kpis dd{margin:.15em 0 0;color:var(--ink2);line-height:1.3}
h2{font-weight:650;letter-spacing:-.005em;line-height:1.2;break-after:avoid}
h2 .n{color:var(--acc);margin-right:.5em;font-variant-numeric:tabular-nums}
h3{font-weight:650;break-after:avoid}
p{margin:0}
p+p{text-indent:1.2em}
ul,ol{margin:.35em 0 .45em;padding-left:1.1em}
li{margin:.12em 0}
li::marker{color:var(--ink3)}
.findings{padding-left:1.25em}
.findings li::marker{color:var(--acc);font-family:Inter,sans-serif;font-weight:700}
b{font-weight:650}
code{font-family:"SF Mono",Menlo,monospace;font-size:.88em}
a{color:var(--acc);text-decoration:none}
figure{margin:.8em 0 .9em;break-inside:avoid}
figcaption{line-height:1.3;color:var(--ink)}
figcaption b{font-weight:700}
figcaption .sub{display:block;color:var(--ink2);font-weight:400;margin-top:.15em}
.art{margin-top:.55em}
.art svg{display:block;width:100%;height:auto;overflow:visible}
.art svg text{font-family:Inter,"Helvetica Neue",Arial,sans-serif;fill:var(--ink)}
.note{color:var(--ink2);line-height:1.3;margin-top:.45em!important;text-indent:0!important}
.tex{display:block;text-align:center;margin:.5em 0 .6em;overflow-x:auto;overflow-y:hidden}
.tbl{break-inside:avoid;margin:.7em 0 .8em}
.tcap{text-indent:0!important;margin-bottom:.3em!important}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;line-height:1.25}
thead th{font-weight:650;text-align:left;border-top:1.2px solid var(--ink);border-bottom:.8px solid var(--ink);padding:.3em .4em .3em 0;vertical-align:bottom}
tbody td{padding:.26em .4em .26em 0;border-bottom:.5px solid var(--rule2);vertical-align:top}
tbody tr:last-child td{border-bottom:1.2px solid var(--ink)}
table.num td:not(:first-child),table.num th:not(:first-child){text-align:right;white-space:nowrap}
table.num td:first-child{padding-right:.6em}
tr.tot td{font-weight:650}
.ta tbody tr:first-child td{border-top:1.2px solid var(--ink)}
.ta thead + tbody tr:first-child td{border-top:0}
.ta td:first-child{font-weight:600;white-space:normal}
.limits{background:#f6f7f9;border-left:2px solid var(--ink3);padding:.55em .8em .6em;margin:.8em 0;break-inside:avoid}
.limits h3{margin:0 0 .2em}
.limits ul{margin:0;padding-left:1em}
.closing{margin-top:.7em!important;text-indent:0!important}
.small{line-height:1.35}
.src li{word-break:normal;overflow-wrap:anywhere}
.aph{margin-top:0}

/* ------------------------------------------------ screen: one column of paper */
@media screen{
 body{padding:clamp(0px,3vw,40px) 0}
 .sheet{max-width:780px;margin:0 auto;padding:clamp(20px,5vw,56px) clamp(16px,5vw,56px);box-shadow:0 1px 3px rgba(0,0,0,.12)}
 .sheet+.sheet{margin-top:clamp(12px,3vw,32px)}
 body{font-size:17px;line-height:1.55}
 h1{font-size:clamp(30px,5vw,44px)}
 .dek{font-size:17px}.meta{font-size:14px}
 .summary{font-size:16.5px}
 .kpis dt{font-size:26px}.kpis dd{font-size:13.5px}
 h2{font-size:22px;margin:1.6em 0 .5em}
 h3{font-size:16px;margin:1.2em 0 .4em}
 figcaption{font-size:14.5px}.note{font-size:13px}
 .fig:not(.wide) .art{max-width:500px}
 .wide .art{overflow-x:auto}.wide .art svg{min-width:620px}
 table{font-size:13.5px}.tcap{font-size:14px}
 .tbl,.ta{display:block;overflow-x:auto}
 .ta{display:table}
 .appendix{font-size:15px}
 .appendix h3{font-size:15.5px}
 p+p{text-indent:0;margin-top:.75em}
 ul,ol{margin:.6em 0}
 @media(max-width:620px){.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}table{font-size:12.5px}}
}

/* ------------------------------------------------ print: letter, two columns */
@page{size:letter;margin:.62in .6in .66in .6in;
 @bottom-left{content:"Building robots under uncertainty";font:7.2pt Inter,sans-serif;color:#8a919c}
 @bottom-right{content:counter(page);font:7.2pt Inter,sans-serif;color:#5b6270}}
@page:first{@bottom-left{content:none}}
@media print{
 html{background:#fff}
 body{font-size:9.3pt;line-height:12.5pt;hyphens:auto;-webkit-hyphens:auto;orphans:2;widows:2}
 .sheet{padding:0;box-shadow:none}
 .titleblock{margin-bottom:12pt}
 h1{font-size:25pt}
 .dek{font-size:10.5pt;line-height:1.3}
 .meta{font-size:7.8pt}
 .summary{font-size:9.3pt;line-height:12.5pt;padding:8pt 11pt 9pt}
 .kpis dt{font-size:15pt}.kpis dd{font-size:7.4pt}
 .cols{column-count:2;column-gap:.26in;column-fill:auto}
 main.cols p{text-align:justify}
 main.cols li{text-align:left}
 h2{font-size:10.6pt;margin:11pt 0 4pt}
 section:first-child h2{margin-top:0}
 h3{font-size:9pt;margin:8pt 0 3pt}
 figure{margin:7pt 0 8pt}
 .fig.wide{column-span:all;margin:6pt 0 10pt}
 figcaption{font-size:7.9pt}
 .note{font-size:7pt}
 .tex{font-size:9pt}
 table{font-size:7.25pt}
 .tcap{font-size:7.9pt}
 .limits{font-size:8.2pt;line-height:10.6pt}
 main.cols .limits li{text-align:left}
 .limits li+li{margin-top:1pt}
 .limits h3{font-size:8.6pt}
 .appendix{break-before:page;font-size:7.9pt;line-height:10.4pt}
 .appendix h2{column-span:all;font-size:14pt;margin:0 0 6pt}
 .appendix h3{font-size:8.6pt;margin:8pt 0 3pt}
 .appendix table{font-size:6.9pt;margin:2pt 0 4pt}
 .appendix .tex{font-size:8pt;margin:4pt 0}
 .appendix p+p{text-indent:0}
 .appendix .small{margin:2pt 0}
 .appendix table{break-inside:avoid}
 .appendix table.brk{break-inside:auto}
 .appendix.cols{column-fill:balance}
 a{color:inherit}
}
"""

KATEX = """
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
"""

SCRIPT = """
<script>{
const done=()=>{document.documentElement.dataset.math='done'};
try{
 for(const el of document.querySelectorAll('.tex')){
  katex.render(el.dataset.tex,el,{displayMode:el.classList.contains('disp'),throwOnError:false,output:'html'});
 }
}catch(e){for(const el of document.querySelectorAll('.tex')){el.textContent=el.dataset.tex}}
done();
}</script>
"""


def build():
    page = f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Building robots under uncertainty</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,650;1,8..60,400&display=swap">
{KATEX}
<style>{CSS}</style>
</head><body>
<article class="sheet">{BODY}</article>
<article class="sheet">{APPENDIX}</article>
{SCRIPT}
</body></html>"""
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT} ({len(page):,} bytes)")


if __name__ == "__main__":
    build()
