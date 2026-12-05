# Course models: IEOR 240 toolkit for modeling pass 1

What the course taught, from the lecture folder (`UCB textbook/240 optimization/lecture/`, 24 PDFs). Pass 1 builds only from these pieces, though it may combine them into larger models than the lecture examples (D-009). Source review: research-log R-012.

**Gaps in the notes:** none for Lectures 11–12 (exam week), L16 part 2 ("solving (M)ILPs", Oct 22), or anything after Nov 12. Several handwritten pages are blank templates.

## By lecture

| Lecture | Date | Topic |
|---|---|---|
| L1 | Aug 27 | Intro; residency matching (binary assignment); roadmap: LP, IP, network, nonlinear, stochastic |
| L2 | Sep 1 | First LP (coffee); graphical solution; picture as an optimality certificate |
| L3 | Sep 3 | Matrix form; product-resource recipe (brewery, steel buy-then-make balance) |
| L4 | Sep 8 | Canonical form conversions; unboundedness certificate |
| L5–L7 | Sep 10–17 | Duality: weak/strong, optimality and infeasibility certificates, primal–dual status table, shadow prices, binding vs slack; "Verifying in Gurobi" |
| L8 | Sep 22 | Complementary slackness; MILP; binary variables; knapsack; logical constraints |
| L9 | Sep 24 | Capacity-expansion MILP; linking constraints; big-M |
| L10 | Sep 29 | Choosing M; fixed costs and tiered prices (EV/gas cars); assignment; why rounding LP solutions fails |
| L13 | Oct 13 | Slack/augmented form; simplex I (tableau, basic solutions, pivoting) |
| L14–L15 | Oct 15–20 | Simplex II–III: optimality test, duals from the tableau, pivot rules, Phase I (artificial variables), infeasibility |
| L16 pt 1 | Oct 22 | Unboundedness in the tableau; reduced costs; sensitivity summary |
| L17–L18 | Oct 27–29 | LP relaxation; branch and bound; node and variable selection; intro to graphs (supply chain named as an application) |
| L19 | Nov 3 | Max flow; edge vs vertex selection; vertex cover; min-cost flow |
| L20 | Nov 5 | TSP with MTZ constraints; nonlinear intro (least squares, router placement, sum vs maximin) |
| L21–L22 | Nov 10–12 | Local/global minimizers; gradients; gradient descent (fixed step, stopping tolerance) |

## Toolkit, as taught

**LP forms**
- Canonical form: max cᵀx s.t. Ax ≤ b, x ≥ 0.
- Augmented form: Ax + s = b, with s ≥ 0.

**Duality**
- Dual: min yᵀb s.t. Aᵀy ≥ c, y ≥ 0.
- Certificates:
  - Optimality: cᵀx\* = y\*ᵀb.
  - Unboundedness: Aλ ≤ 0, λ ≥ 0, cᵀλ > 0.
  - Infeasibility: λ ≥ 0, Aᵀλ ≥ 0, bᵀλ < 0.
- Shadow prices are valid only over a limited range.
- Complementary slackness.
- Reduced costs: how much a coefficient must improve before an unused variable enters. "Any solver can also output this information."

**Simplex**
- Entering variable: largest positive coefficient. Leaving variable: minimum-ratio test.
- Phase I: minimize the sum of the artificial variables.
- Not covered: Bland's rule, cycling.

**Branch and bound**
- The LP relaxation gives the bound. Branch on a fractional variable (x ≤ ⌊r⌋ / x ≥ ⌈r⌉).
- Prune when the bound is no better than the incumbent.
- Node choice: best bound. Variable choice: largest coefficient, or full strong branching.
- *The printed pseudocode's pruning inequality looks reversed against the handwritten rule.*

**Logical constraints and big-M**
- Incompatibility: x₂ + x₄ ≤ 1. At least one: Σx ≥ 1. Implication: x₁ ≤ x₃.
- One implies at least one of several: x₄ ≤ x₁ + x₂ + x₃. One requires both: 2x₆ ≤ x₇ + x₈.
- At least k of m implies x_E: (1/m)Σxᵢ − (k−1)/m ≤ x_E.
- Linking: Ku ≤ x_A (minimum level when on), and x_B ≤ Mu (zero when off). Choose the smallest valid M from the data.
- Fixed charge: cost f·u plus x ≤ Mu (three examples).
- Piecewise-linear prices and tiers: espresso bulk discount, car price tiers.

**Graph ILPs**
- Max flow: conservation at inner nodes, capacities.
- Min-cost flow: send K units from one source to one sink at least cost. There is no node supply/demand vector.
- Vertex cover, assignment/matching.
- TSP with MTZ: u_j ≥ u_i + 1 − M(1 − x_ij).
- Shortest path appears only as a motivating example.

**Nonlinear**
- Unconstrained gradient descent only, with a fixed step and a stopping tolerance.
- Not covered: convexity, line search, constrained methods.

**Software:** Gurobi, with Python (numpy, matplotlib) as background.

## Not covered

Column generation; stochastic programming (on the roadmap, but no notes); multi-commodity flow; Lagrangian relaxation; interior point; network and dual simplex; cutting planes; Benders; KKT; convexity; line search and SGD; formal multi-objective methods; multi-period and inventory models; transportation and shortest-path formulations; spanning trees; sensitivity ranging.

## How the course pieces map to our network

| Need in our network | Course piece | Gap |
|---|---|---|
| Parts flow along lanes | Min-cost flow (conservation, capacity, unit cost) | Ours has many sources and a bill of materials; generalize to supply/demand at nodes |
| Assembly: several inputs make one output | Product-resource recipe; steel buy-then-make balance | Combine the recipe with flow conservation (a small step) |
| Choosing suppliers, lanes, modes | Binary selection, linking x ≤ Mu, fixed charge | None |
| Tariffs, volume tiers, minimum orders | Per-unit costs; piecewise-linear tiers; Ku ≤ x | None |
| Budget | Knapsack-style wᵀx ≤ K | None |
| Deadline; part is ready when its slowest input arrives | MTZ timing u_j ≥ u_i + 1 − M(1 − x_ij) | Generalize to t_j ≥ t_i + τ_ij − M(1 − y_ij), one per input, so t_j is at least the latest arrival (a small step) |
| Solving | Branch and bound (LP relaxation bound) | None; Gurobi runs it |
| What-if values, "no plan fits" | Shadow prices, reduced costs, infeasibility certificates | Exact for an LP; for a MILP, valid only once the yes/no choices are fixed |
| Uncertainty, several periods | — | Not taught: scenarios are solved one at a time in pass 1 |
