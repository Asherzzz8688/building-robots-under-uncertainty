# Pass 1 formulation: the model skeleton

**Name in the report:** pass 1 is called **Model 1** in the final paper (`report/latex/`, D-068). This document, the code and the logs keep the working name.

**Status:** This is the skeleton you okayed before the data research (D-025). Updated 2026-12-02:
- order size N is now one of your inputs (D-028);
- prices depend on the quantity bought, and own-plant build time on the units built (D-029, D-030);
- tariffs are indexed by the maker's country (D-027);
- each robot buys a graded part only in the classes it accepts, a narrower site set $\mathcal{S}$ (D-035); own-plant sites carry the class their recipe builds, and per-kg structure and frame tables are read per robot set (D-036).

Updated 2026-12-03, when the code was built (D-038):
- $\bar U_i$ also covers a minimum order above the first break, and a curve schedule gets a tier starting at the need (§2);
- an assembly-only price moves with the site's own price schedule (§4);
- own-plant setup charges are paid per batch (§2);
- C11 is not built: tier-5 materials take a quote like any turnkey part (§5);
- C5b and C6b were added after the final code review: an option ships only to a used maker, and a used maker builds something, so spares travel with a real order (§5).

Updated 2026-12-03, at the milestone-1 cases (D-040, R-039): a curve schedule keeps its tier starting at the need also when $\bar U_i=U_{p(i)}$, as with spares off (§2). Breaking ties between equally cheap plans by the earliest ready day is proposed, not built (P-014).

Updated 2026-12-03, loose ends of milestone 1 (D-041 to D-044): C17 is on by default for the humanoid and the mobile robot ($\alpha=0.65$, modules level) and off for the cobot. Equally cheap plans take the earliest ready day: a lexicographic solve, §6 "Tie-break". $\varphi$ and the roll-up markup are simulated best guesses, and the values they set are labeled simulated.

**What this is:** the mathematical model behind the approved design ([pass1-model-design.md](pass1-model-design.md), D-024). It is written out in full:
- sets
- parameters
- decision variables
- objective
- every constraint, with what it means and which course piece it comes from

The last section turns the parameters into the checklist for the data research. The data research is done, and the code is built (`network/pass1/`, D-038).

**Scope:**
- one order of N robots of one type R, built at the Bay Area plant;
- day 0 is when all orders are placed;
- money is in US$ and time in days.

---

## 1. Sets and indices

| Symbol | Meaning |
|---|---|
| $R$ | the robot type ordered (HUM, COB or AMR) |
| $\mathcal{P}$ | parts in the plan: R's recipe walked down from the robot, stopping at tier 4 (D-022, design §9) |
| $\ell(p)$ | tier of part $p$ (0 = robot … 4 = processed material) |
| $\mathcal{C}(p)$ | inputs (children) of part $p$ in R's recipe; empty if $p$ is bought finished |
| $\mathcal{S}$ | sites making parts in $\mathcal{P}$ that R may buy from; site $s$ makes part $p(s)$ in region $g(s)$ and country $o(s)$. For a graded part, only sites with $\gamma(s)\in\Gamma_{R,p(s)}$ (D-035) |
| $\gamma(s)$ | product class of site $s$ (`spec_class`), for the 15 parts whose makers sell very different classes (e.g. a Jetson Thor or a Rockchip SoC); blank for other parts |
| $\Gamma_{Rp}$ | the classes robot R accepts for graded part $p$: the reference design's class and any alternatives the research names for that robot (`inputs/required_class.csv`, D-035) |
| $\Pi = \{\mathrm{T},\mathrm{C}\}$ | buying paths: turnkey, consigned (D-021) |
| $\mathcal{K}$ | choices $i=(s,\pi)$: a site together with a path; $p(i)=p(s)$, $g(i)=g(s)$, $o(i)=o(s)$ |
| $\mathcal{K}^{\mathrm{T}},\ \mathcal{K}^{\mathrm{C}}$ | turnkey choices; consigned choices |
| $\mathcal{K}^{\mathrm{own}}\subseteq\mathcal{K}^{\mathrm{C}}$ | own-plant choices (`*.OWN.BAY-AREA`) |
| $\mathcal{K}_p$ | choices that make part $p$ |
| $\mathcal{T}_i=\{1,\dots,T_i\}$ | price tiers of choice $i$; $T_i=1$ when only one price is known |
| $r$ | the robot choice, `ROBOT-R.OWN.BAY-AREA` (consigned) |
| $\mathcal{M}_{gh}$ | modes with a lane from region $g$ to region $h$ (ocean, air, truck, rail; same region = truck) |
| $\mathcal{A}$ | options $a=(i,j,m)$: choice $i$ ships its part $c(a)=p(i)$ to consigned choice $j$ by mode $m$, where $j\in\mathcal{K}^{\mathrm{C}}$, $c(a)\in\mathcal{C}(p(j))$, $i\in\mathcal{K}_{c(a)}$, $m\in\mathcal{M}_{g(i)g(j)}$ |
| $\mathcal{A}^{\mathrm{in}}_{j,c}$ | options into $j$ carrying input $c$ |
| $\mathcal{A}^{\mathrm{out}}_{i}$ | options out of $i$ |
| $\mathcal{A}^{\mathrm{imp}}$ | import options: $g(i)\neq\mathrm{US}$, $g(j)=\mathrm{US}$ |
| $\mathcal{A}^{\times}$ | cross-border options: $g(i)\neq g(j)$ |
| $\mathcal{E}$ | customs entries $k$ = (supplier site, receiving place, mode); all own-plant sites share one place; $\mathcal{A}_k\subseteq\mathcal{A}^{\mathrm{imp}}$ are its options |

**Which choices exist:**
- **External makers, tiers 1–3, with a recipe:** both paths.
- **Own-plant sites:** consigned only.
- **Parts without a recipe, and all tier-4 makers:** turnkey only.
- **Required grade (D-035):** a site of a graded part whose class R does not accept is left out of $\mathcal{S}$, so it has no choices, options or variables. Own-plant sites carry the class their recipe builds and follow the same rule (D-036). This narrows a set; it adds no constraint.
- **Settings:**
  - a setting can open consigned paths at tier 4, which brings tier-5 raw materials in as turnkey choices;
  - another setting removes excluded regions or companies.

## 2. Parameters

**Inputs from you**

| Symbol | Meaning | Default |
|---|---|---|
| $R$ | robot type | required |
| $N$ | order size: robots to build | required |
| $D$ | deadline, days from the order | none |
| $B$ | budget, US$ | none |

**Recipe and size**

| Symbol | Meaning | Source |
|---|---|---|
| $b_{pc}$ | units of input $c$ per unit of part $p$ (R's recipe) | `bom.csv` |
| $U_p$ | units of $p$ needed for the order: $N\times$ (units of $p$ per robot, multiplied down the recipe) | derived from $N$ |
| $w_c$ | kg per unit of part $c$ | `parts.csv` |

**Prices by quantity (D-029)**

| Symbol | Meaning | Source |
|---|---|---|
| $L_{it}$ | the quantity where tier $t$ of choice $i$ starts. $L_{i1}$ is the minimum order (0 if none), and $L_{i1}<L_{i2}<\dots$ The starts are the minimum order, the breaks up to $\bar U_i$, and, where the schedule has a volume curve, the need $U_{p(i)}$ (also when $\bar U_i=U_{p(i)}$, D-040). Neighbouring tiers with the same price are merged. For per-kg STRUCT and FRAME tables, read at R's own robot sets (D-036); the minimum order is not rescaled | maker's price breaks, else the fill rules (design §5.6) |
| $V_{it}$ | maker's price per unit in tier $t$, for all units bought (an all-units discount) | the same |
| $F^{\mathrm{set}}_i$ | one-time setup charge for using choice $i$ (stencil, tooling, programming); 0 if none. Own plant: paid per batch, `setup_usd` $\times\lceil U_{p(i)}/n^0_i\rceil$ (D-038) | the same |
| $\bar U_i$ | the most choice $i$ may supply: the larger of the minimum order $L_{i1}$ and the first break at or above the need $U_{p(i)}$ ($U_{p(i)}$ itself when no break lies above it) (D-038). With spares switched off, $\bar U_i=U_{p(i)}$, tiers starting above it are dropped (a curve schedule keeps its tier starting at the need, D-040), and a choice whose minimum order is above $U_{p(i)}$ is dropped | derived |
| $\bar L_{it}$ | upper end of tier $t$: $L_{i,t+1}$ for $t<T_i$, and $\bar U_i$ for the last tier | derived |
| $\hat V_i$ | customs value per unit: the price in the tier the full need $U_{p(i)}$ falls in (the first tier if the need is below the minimum order) | derived |
| $\bar V_c$ | reference value of input $c$: the median, over its makers, of the price at the need $U_c$ | derived |
| $\varphi$ | minimum value-added share on the consigned path | 15% (simulated best guess: a maker keeps at least 15% of its turnkey price for its own work; no source) |
| $\kappa_{it}$ | making cost per unit in tier $t$ (defined in §4) | derived |

Tiers starting above $\bar U_i$ are dropped, since the order can never reach them.

**Time**

| Symbol | Meaning | Source |
|---|---|---|
| $Q_i$ | turnkey quote in days ($i\in\mathcal{K}^{\mathrm{T}}$); for an unquoted tier-4 part, the stock dispatch $d$ | `suppliers.csv` (weeks × 7), else the fill rules |
| $m_j$ | consigned make time in days ($j\in\mathcal{K}^{\mathrm{C}}$), with $m_j\le Q_{(s,\mathrm{T})}$ | `suppliers.csv` `make_weeks`, else `inputs/part_values.csv`, else `inputs/make_times.csv` |
| $m^0_j,\ n^0_j$ | own plant: days to build a batch of $n^0_j$ units | `inputs/own_plant.csv` `batch_days` and `batch_units`, one row for every own-plant part (humanoid: 7 days per module batch and 7 days of final integration per 10 robots, 14 along the critical path) |
| $\Lambda$ | own-plant lines working in parallel | setting, 1 |
| $d$ | stock dispatch, days | 7 (synthetic) |
| $\tau_a$ | transit days of option $a$'s lane ($0$ inside the own plant) | `lanes.csv` `days_typ` (ocean: planned schedules, about P15–P21 of real transit, R-048; kept by D-050) |

**Own-plant build time grows with order size (D-030):**

$$
m_j = m^0_j\cdot\max\!\Big(1,\ \frac{U_{p(j)}}{n^0_j\,\Lambda}\Big)\qquad j\in\mathcal{K}^{\mathrm{own}}
$$

This is computed before solving, so it stays a constant in the model.

**Freight and import costs**

| Symbol | Meaning | Source |
|---|---|---|
| $f_a$ | freight, US$ per kg, on option $a$'s lane ($0$ inside the own plant) | `lanes.csv` `usd_per_kg` |
| $\theta_{o c}$ | combined tariff rate on part $c$ made in country $o$: the sum of the `default` programs that apply, after dropping any program another applicable row excludes (design §5.6) | `inputs/tariffs.csv` (R-021) |
| $\mu,\ \underline F^{\mathrm{mpf}}$ | merchandise processing fee rate and minimum per entry | 0.3464%, \$34.58 (R-009) |
| $\eta$ | harbor maintenance fee rate, ocean only | 0.125% (R-009) |
| $\beta,\ \underline F^{\mathrm{bond}}$ | customs bond rate on (value + duty) and minimum per entry | 0.75%, \$50 (R-009) |
| $F_k$ | fixed charges per entry: broker \$275, plus drayage \$1,000 if ocean | R-009 |
| $\iota$ | cargo insurance rate, on cross-border options | 0.5% (R-009) |
| $\rho$ | yearly carrying rate on goods in transit | 15% (R-009 method) |

**US content and solver constants**

| Symbol | Meaning | Source |
|---|---|---|
| $u_i$ | 1 if choice $i$ is US-made (own plant = 1; unknown = 0) | `suppliers.csv` `us_made` |
| $\alpha$ | US-content floor, when switched on | 0.65 (R-007) |
| $H$ | time horizon: $D$ if set, else the slowest possible plan by a forward pass | derived |
| $U_a,\ M_a$ | big-M constants (§5) | derived |

## 3. Decision variables

| Variable | Domain | Meaning |
|---|---|---|
| $q_i$ | $\ge 0$ | units bought from choice $i$ (made, for the own plant) |
| $q_{it}$ | $\ge 0$ | units bought from choice $i$ in tier $t$ |
| $\sigma_{it}$ | $\{0,1\}$ | tier $t$ applies to choice $i$ |
| $x_a$ | $\ge 0$ | units shipped on option $a$ |
| $y_a$ | $\{0,1\}$ | option $a$ is used |
| $z_i$ | $\{0,1\}$ | choice $i$ is used |
| $t_i$ | $[0,H]$ | day choice $i$'s output is ready to ship |
| $\delta_k$ | $\{0,1\}$ | customs entry $k$ is used |
| $c^{\mathrm{mpf}}_k,\ c^{\mathrm{bond}}_k$ | $\ge 0$ | processing fee and bond paid on entry $k$ |

A tier that starts below every quantity the price schedule states is priced at the first one. Quantities are compared with a relative tolerance of $10^{-9}$.

A choice with one tier and no minimum order needs no tier variables. For it, $q_{i1}=q_i$ and C18–C20 reduce to C6.

## 4. Objective: total landed cost

**Making cost per unit in tier $t$, $\kappa_{it}$:**

$$
\kappa_{it}=\begin{cases}
V_{it} & i\in\mathcal{K}^{\mathrm{T}} \quad\text{(turnkey: full price)}\\[2pt]
V^{\mathrm{make}}_{it} & i\in\mathcal{K}^{\mathrm{C}}\ \text{external, with a researched assembly-only price}\\[2pt]
\max\!\big(V_{it}-\textstyle\sum_{c\in\mathcal{C}(p(i))} b_{p(i)c}\,\bar V_c,\ \varphi V_{it}\big) & i\in\mathcal{K}^{\mathrm{C}}\ \text{external, otherwise (value added)}\\[2pt]
\text{assembly cost per unit} & i\in\mathcal{K}^{\mathrm{own}}\ \text{(one tier)}
\end{cases}
$$

The assembly-only price moves with the site's own price schedule (D-038): $V^{\mathrm{make}}_{it}=V^{\mathrm{make}}\cdot V_{it}/V_i(q^{\mathrm{make}})$, where $V^{\mathrm{make}}$ is the researched price (the site's own, else the part's market value) quoted at quantity $q^{\mathrm{make}}$.

**Cost per unit shipped on option $a=(i,j,m)$, $\lambda_a$:** freight + tariffs and harbor fee (imports) + insurance (cross-border) + carrying in transit. The value-based terms use the customs value $\hat V_i$.

$$
\lambda_a = f_a w_{c(a)}
+ \mathbb{1}[a\in\mathcal{A}^{\mathrm{imp}}]\Big(\theta_{o(i)c(a)} + \eta\,\mathbb{1}[m=\text{ocean}]\Big)\hat V_i
+ \mathbb{1}[a\in\mathcal{A}^{\times}]\,\iota \hat V_i
+ \rho\,\frac{\tau_a}{365}\,\hat V_i
$$

**Objective:**

$$
\min\ Z=\sum_{i\in\mathcal{K}}\sum_{t\in\mathcal{T}_i}\kappa_{it}\,q_{it}
+\sum_{i\in\mathcal{K}}F^{\mathrm{set}}_i\,z_i
+\sum_{a\in\mathcal{A}}\lambda_a x_a
+\sum_{k\in\mathcal{E}}\Big(c^{\mathrm{mpf}}_k+c^{\mathrm{bond}}_k+F_k\,\delta_k\Big)
$$

Each cost here is linear, or a fixed charge on a yes/no variable (L10), so the model stays a MILP. The price in each tier is a constant, and the tier yes/no variables pick which constant applies (C18–C20).

**Cost per robot:** $Z/N$, reported with every plan.

## 5. Constraints

**Derived constants:**
- **Flow bound:** $U_a=\bar U_i$ for $a=(i,j,m)$, the most choice $i$ could ever ship.
- **Timing bound:** $M_a=H+\tau_a+m_j$, the smallest valid big-M for timing, since $t\in[0,H]$ (L10).

### Flow and recipe

**(C1) Demand.** The plant builds exactly N robots (L19, min-cost flow demand).
$$q_r=N$$

**(C2) Everything bought is shipped to the buyer.** Flow conservation (L19). Spares travel with the order, so they pay freight and duty.
$$q_i=\sum_{a\in\mathcal{A}^{\mathrm{out}}_i}x_a\qquad \forall i\neq r$$

**(C3) Recipe at consigned choices.** Each input arrives in at least the recipe's amount (L3, product–resource recipe). The excess is spares, bought only when a price break makes it pay. With spares switched off, this is an equality. Turnkey choices receive nothing.
$$\sum_{a\in\mathcal{A}^{\mathrm{in}}_{j,c}}x_a\ \ge\ b_{p(j)c}\,q_j\qquad \forall j\in\mathcal{K}^{\mathrm{C}},\ c\in\mathcal{C}(p(j))$$

### Yes/no links

**(C4) No shipment on an unused option** (L9 linking, big-M).
$$x_a\le U_a\,y_a\qquad\forall a\in\mathcal{A}$$

**(C5) An option ships only from a used choice** (L8 implication).
$$y_a\le z_i\qquad\forall a=(i,j,m)\in\mathcal{A}$$

**(C5b) An option ships only to a used choice** (L8 implication; added by the final code review, D-038). Without it, spares bought to reach a break could be sent to a maker that builds nothing, nearby and free of duty.
$$y_a\le z_j\qquad\forall a=(i,j,m)\in\mathcal{A}$$

**(C6) Nothing bought from an unused choice** (L9 linking).
$$q_i\le \bar U_i\,z_i\qquad\forall i\in\mathcal{K}$$

**(C6b) A used choice builds something** (L9 linking, the other direction; D-038). With C5b, spares can only travel to a maker with a real order. $\underline{q}_i$ is a token amount, $10^{-3}\min(1,U_{p(i)})$, well above the solver's tolerances.
$$q_i\ge \underline{q}_i\,z_i\qquad\forall i\in\mathcal{K},\ i\ne r$$

**(C7) One path per maker** (L8 incompatibility).
$$z_{(s,\mathrm{T})}+z_{(s,\mathrm{C})}\le 1\qquad\forall s\ \text{offering both paths}$$

**(C8) One supplier, and one mode, per input** (L8, a setting, on by default).
$$\sum_{a\in\mathcal{A}^{\mathrm{in}}_{j,c}}y_a\le 1\qquad\forall j\in\mathcal{K}^{\mathrm{C}},\ c\in\mathcal{C}(p(j))$$

### Price tiers (L10: tiered prices, the car price tiers and the espresso bulk discount; minimum orders as $Ku\le x$)

**(C18) Units bought are split by tier.**
$$q_i=\sum_{t\in\mathcal{T}_i}q_{it}\qquad\forall i\in\mathcal{K}$$

**(C19) Units in a tier lie inside it, and only in a tier that applies.** In tier 1, the lower bound is the minimum order.
$$L_{it}\,\sigma_{it}\ \le\ q_{it}\ \le\ \bar L_{it}\,\sigma_{it}\qquad\forall i\in\mathcal{K},\ t\in\mathcal{T}_i$$

**(C20) A used choice has exactly one tier.**
$$\sum_{t\in\mathcal{T}_i}\sigma_{it}=z_i\qquad\forall i\in\mathcal{K}$$

How the tier rules work together:
- All units bought from a choice pay its one tier's price.
- At a break, both neighbouring tiers are allowed, and minimizing picks the cheaper one.
- Buying up to the next break pays when $L_{i,t+1}V_{i,t+1}<q\,V_{it}$. C3 lets the extra units through as spares.
- Splitting a part across makers can drop each one into a dearer tier. Consolidation is rewarded, as in real buying.

### Timing (MTZ style, L20)

**(C9) A turnkey part is ready on its quote.**
$$t_i\ge Q_i\,z_i\qquad\forall i\in\mathcal{K}^{\mathrm{T}}$$

**(C10) A consigned part is ready after its last input arrives, plus its make time.** There is one rule per option; the binding one is the latest arrival. Own-plant make times grow with order size (§2).
$$t_j\ge t_i+\tau_a+m_j-M_a\,(1-y_a)\qquad\forall a=(i,j,m)\in\mathcal{A}$$

**(C11) Raw materials ship from stock.** Only when consigned paths at tier 4 are switched on.
$$t_i\ge d\,z_i\qquad\forall i\ \text{in tier 5}$$

*Not built (D-038).* The fill rules (D-033) give every tier-5 material a turnkey quote $Q_i$: its own, its market value's, or the `lead_times.csv` tier-5 fallback of 4 weeks. C9 then covers it, and C11 would add nothing.

**(C12) Deadline.**
$$t_r\le D$$

### Budget and import fees

**(C13) Budget** (L8, knapsack style).
$$Z\le B$$

**(C14) Using an import option opens its customs entry** (L8 implication).
$$y_a\le\delta_{k}\qquad\forall k\in\mathcal{E},\ a\in\mathcal{A}_k$$

**(C15) Processing fee: a rate with a minimum.** Two lower bounds. This is exact when minimizing, with no extra yes/no variable. The \$670.86 cap is checked after solving.
$$c^{\mathrm{mpf}}_k\ge\mu\sum_{a\in\mathcal{A}_k}\hat V_i x_a,\qquad c^{\mathrm{mpf}}_k\ge\underline F^{\mathrm{mpf}}\,\delta_k\qquad\forall k\in\mathcal{E}$$

**(C16) Bond: a rate on value plus duty, with a minimum.**
$$c^{\mathrm{bond}}_k\ge\beta\sum_{a\in\mathcal{A}_k}\big(1+\theta_{o(i)c(a)}\big)\hat V_i x_a,\qquad c^{\mathrm{bond}}_k\ge\underline F^{\mathrm{bond}}\,\delta_k\qquad\forall k\in\mathcal{E}$$

### Optional

**(C17) US-content floor** (D-041: on by default at $\alpha=0.65$, modules level, for HUM and AMR; off for COB; `--us-floor` sets $\alpha$, 0 turns it off).
- **Modules level:** $L$ = the choices supplying $r$, with $\nu_{it}=V_{it}$ (own-plant modules use their roll-up value).
- **Full-trace level:** $L=\mathcal{K}$, with $\nu_{it}=\kappa_{it}$.

$$\sum_{i\in L}u_i\sum_{t\in\mathcal{T}_i}\nu_{it}\,q_{it}\ \ge\ \alpha\sum_{i\in L}\sum_{t\in\mathcal{T}_i}\nu_{it}\,q_{it}$$

**Domains:** as in §3.

## 6. Variants solved from the same model

| Variant | Change | Gives | Course piece |
|---|---|---|---|
| LP relaxation | $y,z,\delta,\sigma\in[0,1]$ | the starting bound (approach A); shows how weak big-M timing and tiers are | L17–L18 |
| Main MILP | as above | the cheapest plan | branch and bound, L17–L18 |
| Tie-break (D-043) | with $Z^*$ the optimum: add $Z\le Z^*(1+10^{-9})+10^{-6}$ and minimize $t_r$, giving $t^*$; then add $t_r\le t^*(1+10^{-6})$ and minimize $Z$ again | among equally cheap plans, the earliest ready day; the last step removes fee slack that the time objective leaves | lexicographic (preemptive) objectives, as in the ε-constraint method, L4 |
| Fixed-choice LP | fix $y,z,\delta,\sigma$ at the optimum | shadow prices (one more robot, each module input) and reduced costs (how much cheaper an unused option into a used maker must get). At an unused maker or entry the LP's duals are undetermined, so such an option is costed directly: the maker's price at the need's tier (plus its inputs at reference value on the consigned path), $\lambda_a$, the entry's rate-based fees, less the input's shadow price (D-038) | L7, L16 |
| Fastest plan | minimize $t_r$; drop C12 (and C13) | the shortest possible deadline | |
| Cost-vs-deadline curve | re-solve for about 12 values of $D$ | price of speed | |
| Order-size comparison (optional) | rebuild with other values of $N$ (new $U_p$, $\bar U_i$, $\hat V_i$, own-plant $m_j$) and re-solve | cost per robot $Z/N$ at each size, and how the plan changes | |
| "No plan fits" | re-solve with C12 or C13 (or C17) removed in turn | which limit fails, and by how much | Phase-I idea, L15 |

**What-if values with tiers fixed.** The shadow price of one more robot is valid only while the tiers stay as chosen. A larger change in N goes through the order-size comparison instead.

**Checks after solving:**
- Recompute the plan's timeline and cost step by step, and compare with $t_r$ and $Z$.
- Check that units shipped into each consigned choice equal recipe × units made, plus any spares the report shows.
- Run the reality checks (D-023), including a chosen maker's quantity above its listed capacity.

## 7. What the data must supply: checklist for the research

Coverage is measured on the tables as of 2 Dec 2026, after research round 1 (R-021 to R-025). It covers the parts any of the 3 robots uses (59 parts, 324 outside supplier sites).

Research round 2 is done (R-026 to R-035), and the required grades are set (D-035, D-036, R-036, R-037). Every gap is filled with real data where it was found, and otherwise with a labeled best guess; no value the model needs is left blank. Every value is labeled sourced, derived or simulated (D-031). The labels are listed per value in `data/network/provenance.csv`, with counts in `provenance_summary.csv`; the write-up is `docs/research/pass1-data2/merge-and-checks.md`.

**After round 2** (counts are sourced / derived / simulated):

| Parameter | Now |
|---|---|
| Price tiers $V_{it}$, $L_{it}$ | Site prices 217 / 36 / 76, each with its quoted quantity; 461 price breaks (373 sourced); volume curves for 34 parts (171 points) |
| Minimum orders and setup charges | Sites: 190 and 163 values, mostly simulated; market level for most parts |
| $Q_i$ quotes | Every tier 1–4 site: 128 / 19 / 171 |
| $m_j$ and $V^{\mathrm{make}}$ (consigned path) | Every part with the consigned path has a market-level value; 220 sites say which paths they offer (10 sourced) |
| $\theta$ tariffs | 74 rows, including the 13 Section 301 rows proposed on 2 Dec 2026 (pending) |
| Own plant | All 17 rows (the frame row added by D-036): wages sourced, hours, batches and setups simulated |
| $b_{pc}$ recipe | 193 lines: 55 / 17 / 121 |
| $w_c$ weights | 14 / 14 / 37 |
| $\tau_a, f_a$ lanes | Costs 26 / 119 / 12; times 6 / 75 / 76 |
| Capacity (warning only) | 41 / 14 / 273 |
| Product class $\gamma(s)$, $\Gamma_{Rp}$ (O-012, resolved by D-035, D-036) | 128 sites tagged, for 15 parts, including the own plant's hand and frame. `inputs/required_class.csv`: 39 rows over 28 robot–part pairs (3 sourced, 28 derived, 8 simulated). `network/check_grades.py`: every robot keeps at least one site per graded part |

The tables below are the checklist as it stood after round 1.

**Priority 1: decides which plan wins**

| Parameter | Have now | Gap | Why it matters |
|---|---|---|---|
| $V_{it}, L_{it}$ prices by quantity | 187 of 324 sites have a price, but only 37 are medium or high confidence. Every part has at least a market value (`inputs/part_values.csv`, 44 rows), except the own-plant modules and robots (roll-up). All 44 market values state their quantity; only about 17 maker prices do (in their notes) | The quantity each maker price was quoted at. Price breaks per maker: the distributor break tables (DigiKey, Mouser, Arrow; these pages block automated reads, so this needs a pass in your Chrome). A volume curve per part family. Minimum orders | Sets cost at each order size, and decides consolidation and region |
| $F^{\mathrm{set}}_i$ setup charges | Boards only: stencil and programming fees, folded into the board market value | Setup or tooling charges for boards, machined parts and cable assemblies. Where a price already folds them in, split them out | Dominates small orders |
| Spread within one part | 13 parts have a price spread above 10× (O-012) | Which product class each price belongs to | A spread this wide lets the model buy the wrong product |
| $Q_i$ quotes | 85 of 229 tier 1–3 makers; 38 of 77 tier-4 makers; 7 market-level quotes. The board figure (32.5 weeks) is one market-wide number | Per-maker quotes, especially boards, compute, actuators and hands | Sets the fastest plan and the deadline curve |
| $m_j$ consigned make times | No maker has one. Market level: boards 1–2 weeks, packs 5 weeks | Assembly-only times for motors, actuators and modules | Decides when the consigned path is worth it |
| $\theta$ tariffs | Researched (R-021): 61 rows covering China, Japan, EU, Mexico, Korea, Taiwan and others | Rates still `pending`; check for changes before each milestone | Decides which region wins |
| Own-plant cost and time | Wage rates for all 16 rows (BLS). Humanoid only: 48 labor-hours per robot (pilot line; 12 on a volume line) and 14 days per 10 robots | Hours and batch times for the cobot, the AMR and the modules | Part of every plan; sets the last weeks before the deadline, and now grows with order size |

**Priority 2: shifts the numbers, rarely the choice**

| Parameter | Have now | Gap |
|---|---|---|
| $b_{pc}$ recipe | 159 lines in the plan; 108 are estimates; known conflicts (R-019: hand motors, bearing count) | Teardown or bill-of-materials counts for the reference robots |
| Which makers offer which path | 1 of 324 (all others assumed to offer both) | Whether each key maker sells assembly-only |
| $V^{\mathrm{make}}$ assembly-only prices | Market level for boards in 4 regions; none per maker | Assembly-only quotes for motors, actuators and packs |
| $w_c$ weights | all 59 estimated | Datasheet weights for heavy parts (frames, batteries, drive units) |
| $\tau_a, f_a$ lanes | 157 lanes; 25 medium or high, 132 derived from index rates | Lane-specific rates where the blended index hides differences (Japan vs China into the US) |
| Capacity (for the warning only) | 26 of 324 sites | Capacity of the makers a large order would use |

**Priority 3: small effect, keep the current values**

| Parameter | Have now |
|---|---|
| Import fees $\mu, \eta, \beta, F_k$ | R-009 values |
| $\iota, \rho, \varphi, d, \Lambda$ | labeled assumptions and settings |
| $u_i$ US-made | 362 of 376 outside sites known |

## 8. How this maps to the design

- **Constraints:** C1–C20 are rules 1–13 of design §5.4. The customs-entry rules (C14–C16) are spelled out here, and the price-tier rules (C18–C20) are design rule 13.
- **Objective:** §4 is design §5.5.
- **Notation:** the design's $e_k$, $mpf_k$ and $bond_k$ are $\delta_k$, $c^{\mathrm{mpf}}_k$ and $c^{\mathrm{bond}}_k$ here.
- **Defaults:** placeholder rules and settings are in design §5.6–5.7.
- **Change one, change both:** any change to a symbol here is made in the design too, and logged.
