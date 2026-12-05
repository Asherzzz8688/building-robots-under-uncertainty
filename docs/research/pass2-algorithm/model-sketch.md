# Pass-2 model: first sketch (proposal P-015, now superseded)

A working sketch for the pass-2 algorithm report, kept as a record. You approved the approach on 2026-12-03 (D-046, D-047),
and the full formulation is now [`docs/pass2-formulation.md`](../../pass2-formulation.md), which supersedes this sketch
wherever they differ (D-025: formulation, then data, then code).

## Question

Which suppliers, paths, price tiers and lanes should we commit to now? The plan should be cheapest on average and
still on time, across the ways tariffs and lead times can turn out.

## Two stages

**Now (first stage, the same choices as pass 1, decided once):**
- maker choice used `z_i` (supplier plus path, turnkey or consigned)
- price tier `σ_it`
- lane and mode `y_a`
- quantities `q_i`, `x_a`

All of pass 1's rules stay: recipes, tiers, one supplier per part, minimum orders, the US-content floor, the budget.

**After the world is known (second stage, one copy per scenario ω):**
- ready day of each used choice: `t_iω`
- days bought back on a used lane by expediting: `e_aω`, with `0 ≤ e_aω ≤ ē_a y_a`, at `c_a` per day
- days late: `L_ω ≥ t_robot,ω − D`, `L_ω ≥ 0`
- timing, as in pass 1's C9/C10 but with the scenario's days:
  - `t_iω ≥ Q_iω z_i` (turnkey)
  - `t_jω ≥ t_iω + d_aω − e_aω + m_j − M(1 − y_a)`

Once the first stage is fixed, the second stage is a linear program: a longest path with "crashing", as in
project scheduling. Its dual is a flow on the network. That is LP duality, which the course taught.

## Scenarios (SAA)

Each scenario draws:
- the robotics Section 232 rate (e.g. 0, 10% or 25%, after day 144)
- lane days `d_aω` (ocean and customs spread)
- supplier delays `Q_iω` (e.g. China quotes after the rare-earth controls return on day 38)

A sample of S scenarios with equal weight stands in for the true distribution (sample average approximation).
Fresh samples give statistical bounds on how far the plan is from the true best.

## Objective

minimize  pass-1 cost at today's rules
        + expected extra duty  `Σ_ω p_ω θ_ω Σ_a v_a x_a`
        + `Σ_ω p_ω ( Σ_a c_a e_aω + π L_ω )`
        [+ λ · CVaR_α of total cost, if you want protection against the bad worlds]

**Finding from A-010:** cost is linear in the duty rate. With no risk term and no per-scenario budget, the duty
part therefore reduces to its average rate. A stochastic model adds nothing for tariffs alone in that case: the
average-rate pass-1 run already gives the risk-neutral plan. In A-010 the 10% plan, the average of the six
worlds' rates, had the lowest mean cost.

What makes pass 2 truly stochastic:
- lateness, `max(0, longest path − D)`, which is not linear in the days;
- the budget, if it must hold in every world;
- a risk term (CVaR).

## How the deadline is treated (your call)

- **Soft:** π dollars per day late. Needs a value for π.
- **Chance:** on time with probability at least 1 − α. Adds one binary per scenario to the second stage.
- **Robust:** on time if any Γ lanes are at their worst. Bertsimas–Sim budget; conservative.

## Algorithm (proposed)

**Branch-and-Benders-cut (L-shaped) on the SAA model, inside Gurobi's branch and bound as lazy cuts.**
- The master holds the first-stage choices plus one cost estimate `η_ω` per scenario.
- At each candidate plan, each scenario's LP (timeline, expediting, lateness) is solved. Its duals give a cut on `η_ω`.
- Stop when the master's bound meets the best plan's average cost.

**Known weakness:** cuts taken through big-M rows are weak, because their coefficients carry M (C10's
M_a = H + τ_a + m_j). A dual price u_a on a critical lane's row puts u_a·M_a on y_a, so the cut says almost nothing
once that lane is swapped. Three additions, in priority order (research report, 2026-12-03):
- **The average-world timeline in the master as a lower bound.** Each world's days sit on the right-hand side of its
  LP, so the recourse cost is convex in them. By Jensen's inequality, E[Q(y, d)] ≥ Q(y, E[d]), which is A-010's
  average-world model. The idea is partial Benders' "scenario creation" (Crainic et al. 2021, R-046); the Jensen
  argument for our model is ours. A toy check found no violation (A-011).
- **Critical-path cuts:** if every lane on path P is chosen, the cost in world ω is at least the cheapest cost of
  bringing P within D (logic-based Benders).
- **Magnanti–Wong cut strengthening.**

**Integer L-shaped cuts are dropped as a planned fix.** They are needed only if the second stage gains yes/no
switches (e.g. ocean to air as a binary), and they are very weak away from the point they were built at (Luedtke 2025).

**Duty timing.** The real duty hits only entries after day 144. Charged inside the second stage, that is a step
function of a random arrival day, which puts binaries into the recourse. Instead, "clear customs before day 144"
becomes a first-stage choice per import lane, enforced in each world's timeline with a penalty. The second stage then
stays an LP.

**Comparisons:**
- the extensive form (the course algorithm; also the correctness check);
- an adjustable-robust deadline model ("on time unless more than Γ lanes slip"), using a layered graph or one
  constraint per path, never row by row (R-043).

## Checks

- With one scenario at today's values, the model must give pass 1's plan and cost, exactly (150 cases).
- At small S, the extensive form (all scenarios in one Gurobi model) must give the same optimum as Benders.
- Out-of-sample: price the chosen plan on fresh scenarios.
- Report VSS (value of the stochastic solution) and EVPI (value of perfect information).

## Size

HUM per scenario: about 200 ready days and up to 1,422 lane options, so about 1,600 second-stage variables and
rows. The first stage is about 5,000 variables, 2,400 of them binary. With S = 200 the extensive form has about
330,000 variables.
