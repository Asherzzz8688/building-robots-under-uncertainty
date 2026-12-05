# Pass 1 model design: the cheapest build plan for one robot order

**Name in the report:** pass 1 is called **Model 1** in the final paper (`report/latex/`, D-068). This document, the code and the logs keep the working name.

**Status:** Approved by you · 2026-12-02 (D-024). Updated the same day:
- order size became one of your inputs (D-028);
- prices now depend on how many units are bought (D-029);
- own-plant build time now grows with the units built (D-030);
- the researched tariffs replaced the placeholders (D-027);
- every value is labeled sourced, derived or simulated (D-031);
- fill rules settled when the round-2 data was merged: which break table a site uses, curves held flat past their ends, no synthetic price default (D-033);
- each robot buys a graded part only in the product classes its reference design accepts (D-035);
- the own plant can build frames from bought structural parts, and own-plant sites carry the class their recipe builds; per-kg structure and frame prices are read per robot set (D-036).

Updated 2026-12-03: the pass-1 code is built (`network/pass1/`). The rules it settled that this design didn't state are in D-038 and below (§5.5, §5.6, §6, §8, §11). The first runs are in [research/pass1-code/first-runs.md](research/pass1-code/first-runs.md); they are checks, not results, until their flags are resolved (D-023).

Updated 2026-12-03: the milestone-1 cases are run and pass, every flag is marked artifact or finding, and milestone 1 is closed (D-040, R-039). The report is the Claude Doc "Pass 1, milestone 1: test cases and results". One code fault found by the cases is fixed: with spares off, the need keeps its own price step (§5.6). Breaking ties between equally cheap plans by the earliest ready day is proposed (P-014).

Updated 2026-12-03, loose ends of milestone 1 closed:
- the US-content default is built: on at 65% for the humanoid and the mobile robot, off for the cobot (D-041, §5.4 rule 12, §5.7);
- equally cheap plans take the earliest ready day (D-043, §5.5 "Ties");
- one buyer only: the four buyer profiles are not modeled (D-042);
- data fixes: the Swiss tariff row, labeled minimum orders and setups where the code had filled them silently, and a written reason for every simulated value the plans use (D-044, A-007, A-008).
- the report's label shares count each piece of cost under its own label; a duty summed over many parts no longer takes the weakest one (D-045, A-009, §6).

The cases are re-run: 150 checks, none failed.

The formal skeleton is [pass1-formulation.md](pass1-formulation.md).

**Decisions behind it:**
- D-009: two passes
- D-011, amended by D-028: milestone-1 inputs
- D-013: 11 factors held back
- D-014: result forms
- D-015: approach B
- D-016: defaults
- D-021: two ways to buy from a maker
- D-022: lead times of materials
- D-023: check results that look too good
- D-027: tariffs
- D-029: price by quantity
- D-030: own-plant time by order size
- D-031: every value labeled
- D-033: fill rules settled at the round-2 merge
- D-035, D-036: required product grade per robot; frames built in-house
- D-038: rules settled in the pass-1 code
- D-039: solve to the proven best plan (gap 0)
- D-040: milestone-1 cases pass; milestone 1 closed; no-spares price fix
- D-041: US-content rule at the modules level, on by default for the humanoid and the mobile robot (resolves O-008; built)
- D-042: one buyer only (closes P-004)
- D-043: equally cheap plans take the earliest ready day (from P-014)
- D-044: loose ends of milestone 1: data fixes and labels (A-007, A-008)
- D-045: label shares count each piece of cost under its own label (A-009)

**Course pieces:** [course-models.md](course-models.md). **Data:** [data/network/README.md](../data/network/README.md).

## 1. What this is for

You choose four things:
- a robot type: humanoid, cobot arm or mobile robot;
- how many to build, the order size N;
- a deadline;
- a budget.

Pass 1 finds the cheapest way to build those N robots at the Bay Area plant. That means choosing:
- which maker supplies each part, and how many units to buy from it;
- whether each maker sources its own inputs (turnkey) or only assembles inputs we send it (consigned);
- which lane and mode each shipment takes.

The plan must meet the deadline and the budget, and it counts tariffs and hidden import costs. Every price is the price at the quantity actually bought: a pilot of 10 and a run of 1,000 pay different unit prices. When no plan fits, the model says which limit is the problem and by how much.

This is the course half of the project (D-009). It is built only from IEOR 240 pieces, so every part of it can be explained and checked with course tools. Pass 2 will try advanced methods on the same data and compare the results.

The order of work is formulation first, then data, then code (D-025). Both data rounds are merged (R-021 to R-035), the required grades are set (D-035, D-036, R-036, R-037), and the code is built and checked on the real data (D-038, R-038). The milestone-1 cases pass and milestone 1 is closed (§7, D-040, R-039).

Every value carries one of three labels (D-031):
- **sourced:** read from a cited real-world source;
- **derived:** calculated from sourced numbers by a stated method;
- **simulated:** a best guess where no source gives the number.

Real data can replace a simulated value without changing the model.

## 2. Goals, non-goals, anti-goals

**Goals**
- **One command per request.** It solves one milestone-1 request and writes the data behind all 8 result forms (D-014).
- **Every number can be traced.** It comes either from the tables or from a named fill rule, and it carries its label: sourced, derived or simulated (D-031).
- **Every result can be checked:**
  - recomputing the chosen plan's cost and timeline step by step gives the model's numbers;
  - every result that wins by a suspicious margin is flagged, with the numbers it rests on (D-023).

**Non-goals for this step**
- **The finished result pages.** This step writes their data and quick pictures for checking. Drawing them on the sketch page comes next.
- **The factors still held back (D-013).** These are realistic US capacity, lead-time variability, container fill, supplier qualification and switching, and the rest. The exception is volume pricing, which you brought in with order size (D-029). Lead-time variability comes into pass 2 (D-047); pass 1 stays on typical days. For ocean lanes these are carriers' planned schedules, about the 15th to 21st percentile of real transit (R-048); pass 1 keeps them (D-050, your call); pass 2 shows what that optimism costs.
- **Several time periods, uncertainty, and several robot types in one order.**

**Anti-goals: these count as failures even if the code runs**
- **Counting the same value twice.** Examples:
  - paying for a motor inside an actuator's price and again on its own;
  - a price that already includes duty, with the tariff added on top.
- **A simulated value that passes as real data.** Every number keeps its label through to the output.
- **Comparing prices quoted at different quantities as if they were alike.**
  - Example: one maker's 1-unit retail price against another's bulk benchmark.
  - Prices are compared at the quantity actually bought (D-029).
- **A result that wins by an implausible margin and is reported without being questioned (D-023).**
  - Before it is reported, it must be judged either a modeling artifact (then fixed) or a real opportunity (then reported with its evidence).
- **Methods from outside the course toolkit in the model itself.** Gurobi's branch and bound is the course's own solver.
- **A plan reported as on time that turns out late** when its timeline is recomputed step by step.

## 3. Constraints

- **Course pieces only** (course-models.md):
  - min-cost flow with recipe balances
  - yes/no choices linked to flows by big-M
  - "at most one of" rules
  - fixed charges
  - tiered prices (L10: the espresso bulk discount and car price tiers)
  - a knapsack-style budget
  - MTZ-style timing
  - branch and bound, with the LP relaxation as the bound
  - shadow prices and reduced costs
- **Tools:** Python with gurobipy 13.0.3, academic license (no size limit).
- **Data after research round 2 and the required grades (R-019 to R-037):**
  - 409 sites (392 outside makers, 17 own-plant) and 157 lanes.
  - 334 outside makers have a price, each with the quantity it was quoted at; 320 have a lead time and 333 a capacity.
  - Researched tariffs, market values, price breaks, volume curves, import costs, own-plant hours and the required grades are in `data/network/inputs/`.
  - Every value is labeled sourced, derived or simulated (`provenance.csv`), with no gaps.
  - Many values are still simulated: most capacities, setup charges, consigned make times and own-plant hours.
- **Lead-time quotes are current and long** (Oct–Nov 2026 shortage reporting):
  - MCUs: 40–60 weeks.
  - Power chips: 50–85 weeks.
  - Boards: 32.5 weeks. This is one market-wide figure.
  - Compute modules: 24–38.5 weeks.
- **Size:** about 7,900 options (supplier → user → mode) for the humanoid, 3,600 for the cobot and 4,700 for the AMR. Price tiers add a few yes/no variables per maker. That is still small for Gurobi.

## 4. Approaches

**Model type (D-015; you chose B)**
- **A. LP only:** can't enforce a deadline or one supplier per part.
- **B. MILP with yes/no choices and ready-time rules:** chosen. Its LP relaxation is still reported as the starting bound.
- **C. Time-expanded network:** exact timing, but large and not course material. It is a candidate comparison for pass 2.

**What a maker's quote means (D-021; your idea)**

Quoted lead times are not stacked across tiers. There are two ways to buy, each with its own cost and time:
- **Turnkey.** The maker sources its own inputs. We pay its full price, and the part is ready on its quoted lead time.
- **Consigned.** We buy the inputs and ship them to the maker, which only assembles them. We pay for its work, and the part is ready when the last input arrives plus the maker's make time.

The model picks a path, maker by maker.

**Lead times of materials (D-022; you agreed)**
- **Tier 4 (processed materials):** uses its quoted lead time wherever the research has one. A tier-4 part with no quote anywhere ships from stock.
- **Tier 5 (raw materials):** ships from stock. Tier 5 enters a plan only when tier-4 consigned paths are switched on (off by default). There, the D-033 fill rules give a raw material its own quote, else a 4-week fallback, in place of the 7-day stock dispatch, so the code builds no separate rule for it (C11, D-038).
- **Why:** treating chips as "from stock" let the consigned path skip the shortage itself. It produced a day-39 vs day-168 artifact.

**How price depends on order size (D-029; you added order size, I chose how)**
- **One price per maker, looked up before solving** at the order's total need. This is simple, but a maker that ends up supplying only part of the need is priced as if it got all of it, so splitting an order looks free.
- **Price tiers inside the model (my pick).**
  - Each maker has price breaks.
  - The model pays the tier its quantity falls in (L10's tiered prices).
  - It may buy up to the next break when that is cheaper.
  - It pays a maker's setup charge where there is one.
  - Consolidating at one maker is rewarded, as in real buying.
- **A setup charge plus one unit price.** This captures small-order cost with fewer variables, but can't use the published price breaks.

**How cost is counted (my call)**
- **Turnkey:** the maker's price at the tier bought.
- **Consigned:**
  - the maker's researched assembly-only price, where there is one;
  - otherwise its price minus the reference value of the inputs we send, with a floor (§5.5).
  - We pay for the inputs separately, so each dollar is counted once.
- **Rejected:** full price on both paths, because it double-counts.

## 5. The model

### 5.1 Inputs (yours)

- **Robot R** ∈ {HUM, COB, AMR}: required.
- **Order size N**, robots to build: required.
- **Deadline D**, in days from the order: optional.
- **Budget B**, in US$: optional.
- Settings are in §5.7.

### 5.2 What the model sees

- **Parts.** Walk R's recipe down from ROBOT-R.
  - b_pc = units of child c per unit of parent p (bom.csv).
  - U_p = N × units of p per robot: the need for the whole order.
  - By default the walk stops at tier 4, which is bought turnkey (§9). That leaves 41 parts for HUM, 27 for COB and 36 for AMR.
- **Choices.** Each maker of a needed part offers one or two choices i. A choice is a site plus a path, and it makes part p(i) in region g(i) and country o(i).
  - **Two choices (turnkey and consigned):** outside makers in tiers 1–3 whose part has a recipe. Until data says otherwise (the `offers` column), every such maker offers both. This is labeled as an assumption.
  - **Consigned only:** the own-plant sites (`*.OWN.BAY-AREA`). The robot site is r = `ROBOT-R.OWN.BAY-AREA`.
  - **Turnkey only:**
    - parts without a recipe;
    - tier-4 makers. A setting can open consigned paths at tier 4, which brings tier-5 suppliers in.
  - Sites in excluded regions or companies (a setting, default none) are left out.
  - **Required grade (D-035).** Makers of 15 parts sell products of very different classes: a Jetson Thor or a Rockchip SoC, a safety laser scanner or a 3D lidar. Each such site carries its class (`spec_class`). R may buy from a site only if `inputs/required_class.csv` lists that class for R and the part: the class R's reference design uses, plus any alternative the research names for that robot.
    - Other sites of the part are left out for that robot; they get no variables.
    - Own-plant sites carry the class their recipe builds and follow the same rule (D-036): the hand is a 6-DoF linkage hand; the frame, built from bought STRUCT parts, is tagged machined aluminium, so the AMR (welded-steel chassis) cannot use it.
- **Price tiers of a choice.** Tiers t = 1…T_i. Tier t covers quantities from L_it up to the next tier's start, at unit price V_it.
  - L_i1 is the maker's minimum order (0 if none).
  - A choice may also have a one-time setup charge F^set_i.
  - A choice with one known price has one tier.
  - Ū_i is the most a choice may supply: the first break at or above the need U_{p(i)}, or else the need itself. Tiers starting above Ū_i are dropped.
- **Options (arcs).** These run only into consigned choices. For every consigned choice j making p, every child c of p, every choice i making c, and every mode m with a lane g(i) → g(j), there is an option a = (i, j, m) carrying c.
  - **Same region:** the region's truck lane.
  - **Both ends in the own plant:** one internal option, 0 days and $0.
  - **Lane values:**
    - τ_a = `days_typ`
    - f_a = `usd_per_kg`
    - w_c = c's `kg_per_unit`
- **Import options (I):** g(i) ≠ US and g(j) = US. **Cross-border options:** g(i) ≠ g(j).

### 5.3 Decisions

| Variable | Meaning |
|---|---|
| q_i ≥ 0 | units bought from choice i (made, for the own plant); can exceed the need, to reach a price break |
| q_it ≥ 0, σ_it ∈ {0,1} | units bought in tier t, and whether tier t applies |
| x_a ≥ 0 | units shipped on option a |
| y_a ∈ {0,1} | option a is used |
| z_i ∈ {0,1} | choice i is used |
| t_i ∈ [0, H] | the day choice i's output is ready to ship (day 0 = all orders placed) |
| e_k ∈ {0,1} | customs entry k is used: one per supplier site, receiving place and mode |
| mpf_k, bond_k ≥ 0 | fee helpers per customs entry |

### 5.4 Rules

1. **Demand.** q_r = N.
2. **Everything bought is shipped to the buyer.** q_i = Σ_{a out of i} x_a for every i ≠ r.
   - Spares travel with the order, so they pay freight and duty. They can only go to a maker that is used and builds something (formulation C5b, C6b, D-038).
3. **Recipe, at consigned choices.** For every consigned choice j and every child c of p(j): Σ_{a into j carrying c} x_a ≥ b_{p(j)c} · q_j.
   - The excess is spares, bought only when a cheaper price break makes that pay. With spares switched off, this is an equality.
   - Turnkey choices have no inflow.
4. **Links** (big-M, L9–L10). Each bound is the smallest valid one from the data (L10).
   - x_a ≤ U_a · y_a, with U_a = Ū_i, the most choice i could ship.
   - y_a ≤ z_i, and y_a ≤ z_j: an option ships only from and to used choices (the second added by the final code review, D-038).
   - q_i ≤ Ū_i · z_i, and q_i ≥ q̲_i · z_i for i ≠ r: a used choice builds at least a token amount, q̲_i = 0.001 × min(1, U_{p(i)}) (D-038).
5. **One path per maker** (L8). z_turnkey + z_consigned ≤ 1 for each site.
6. **One supplier per input** (a setting, on by default). Σ_{a into j carrying c} y_a ≤ 1. This also fixes one mode.
7. **Ready time, turnkey.** t_i ≥ Q_i · z_i.
8. **Ready time, consigned** (MTZ style, L20). For every option a = (i, j, m) into consigned choice j:
   - t_j ≥ t_i + τ_a + m_j − M_a · (1 − y_a), with M_a = H + τ_a + m_j.
9. **Ready time, raw materials** (only when tier 5 is in the plan). t_i ≥ d_stock · z_i. Not built: tier-5 materials take a quote (rule 7, D-038).
10. **Deadline.** t_r ≤ D.
    - H = D when a deadline is set.
    - Otherwise H = the slowest possible plan's time, from a forward pass.
11. **Budget.** Total landed cost ≤ B (knapsack style, L8).
12. **US content** (D-041: on by default at 65% for the humanoid and the mobile robot, off for the cobot; `--us-floor` sets another share, 0 turns it off).
    - Σ_{i∈L, US-made} v_i ≥ α · Σ_{i∈L} v_i, where v_i is choice i's value in the plan.
    - **Modules level:** L = the choices supplying the robot site, valued at their price.
    - **Full-trace level:** L = all choices, valued at their making cost (value added).
    - α defaults to 0.65 (R-007). Own-plant choices count as US-made.
13. **Price tiers** (L10: tiered prices; minimum orders as Ku ≤ x).
    - q_i = Σ_t q_it.
    - L_it · σ_it ≤ q_it ≤ L_i,t+1 · σ_it, where the last tier's upper limit is Ū_i. In tier 1 the lower limit is the minimum order.
    - Σ_t σ_it = z_i.
    - So exactly one tier applies to a used choice, and all its units pay that tier's price (an all-units discount).
    - A choice with one tier and no minimum order needs none of this: rule 4's q_i ≤ Ū_i · z_i covers it.

### 5.5 Cost, which the model minimizes

Total landed cost = making + freight + tariffs + import fees + insurance + in-transit carrying.

**Ties (D-043).** Two plans can cost the same and be ready on different days. After the cheapest cost z* is found, the same model is solved twice more:
1. the cost is held at z* (within 10⁻⁹ · z* + $10⁻⁶) and the robot's ready day is minimized, giving t*;
2. the ready day is held at t* and the cost is minimized again.

The second step matters: under the time objective, a fee with only a "≥" floor (a bond on an unused entry) can float inside the tie window. The cost is the first solve's proven best, and the ready day is the earliest at that cost. Plans equal in both are still named arbitrarily.

- **Making:** Σ_i Σ_t κ_it · q_it + Σ_i F^set_i · z_i.
  - **Turnkey:** κ_it = V_it, the maker's price in that tier.
  - **Consigned (outside maker):**
    - κ_it = the researched assembly-only price, where there is one (`make_price_usd`: the site's own, else the part's market value). It moves across tiers with the site's own price schedule: κ_it = make price × V_it / (the site's price at the make price's quantity) (D-038);
    - otherwise κ_it = max(V_it − Σ_c b_pc · V̄_c, φ · V_it). V̄_c is the reference value of input c, its median price at the order's need, and φ = 15% is a floor and a simulated best guess: a maker keeps at least 15% of its turnkey price for its own work. No source; the values it sets are labeled simulated (A-007).
  - **Own plant:** assembly cost per unit, from `inputs/own_plant.csv`: hours × wage × (1 + burden). One tier.
- **Freight:** Σ_a f_a · w_c · x_a.
- **Customs value per unit** of choice i: V̂_i, the maker's price at the tier for the whole need U_{p(i)}. Tariffs, fees, insurance and carrying all use it. It is a fixed number per choice, so the model stays linear (§11).
- **Tariffs** (import options only): Σ_{a∈I} θ_{o(i),c} · V̂_i · x_a.
  - θ_{o,c} is the combined rate for part c made in country o (§5.6).
  - Duty is charged on full value on both paths, because US customs adds buyer-supplied inputs ("assists") to the value.
- **Import fees, per customs entry.**
  - **One entry** is one supplier site shipping by one mode to one receiving place.
    - All own-plant sites share one place.
    - y_a ≤ e_{k(a)} (L8).
  - **Merchandise processing fee:** mpf_k ≥ 0.3464% of the entry's value, and mpf_k ≥ $34.58 · e_k.
    - The $670.86 cap is checked after solving.
  - **Harbor maintenance fee:** 0.125% of value (ocean only).
  - **Customs broker:** $275 · e_k.
  - **Bond:** bond_k ≥ 0.75% · (value + duty), and bond_k ≥ $50 · e_k.
  - **Drayage:** $1,000 · e_k (ocean only).
- **Insurance:** 0.5% of value on cross-border options.
- **In-transit carrying:** ρ · τ_a / 365 · V̂_i · x_a, with ρ = 15% a year (R-009 method).

### 5.6 Filling numbers

Every number records its label (D-031) and, when a fill rule supplied it, the rule. A number from a fill rule is derived when the rule computes it from sourced values (a median, a volume curve from real breaks), and simulated otherwise. The report totals how much of the cost rests on each label. All of a choice's price tiers carry one label: the weakest of the site price, the break table and the curve they come from (D-038).

**Prices are factory-gate prices.**
- Every price is ex-works or FOB, before freight and duty.
- A price that includes delivery or duty (19 sites on 2 Dec 2026, mostly distributor prices) is converted back, so tariffs and freight are not counted twice (D-038):
  - duty-paid price p: (p − freight) / (1 + θ), with θ the site's combined tariff (see *Tariffs* below). A duty-paid price from a US site is used as quoted;
  - delivered price p: p − freight.
  - Freight is the part's kg × the per-kg rate of the lane from the site's region to the US, by air where there is one.
  - The converted price is labeled derived at best. A site whose converted price is not positive is left out, with a loader note.

**Every price keeps the quantity it was quoted for.** The research files record it (the `volume` column, or the note).

**Per-kg structure and frame prices are read per robot set** (D-036). A per-kg price falls with the number of pieces made of each part number, which counts robot sets, not kg.
- The machined and cast STRUCT and FRAME break tables and curves are stated in kg of 21 kg humanoid sets.
- The welded-steel frame tables are stated in 195.5 kg AMR sets.
- Robot R reads a table at the same number of its own sets: q kg is read at q × (the table's set mass ÷ R's kg of the part per robot). Example: 70 kg of cobot frame (10 cobots at 7 kg) is read at 210 kg on a humanoid-set table.
- A minimum order is a real quantity of kg, so it is not rescaled (D-038).

**One-time charges are counted once.** Some quoted prices already spread a one-time charge over their quantity: the board market value includes stencil and programming fees spread over 25 boards. Where the charge is known, it is taken out of the unit price and entered as the setup charge F^set_i. Otherwise the price is used as quoted, with no setup charge.

**Price tiers V_it of a choice**, in order of preference:
1. **The maker's own price breaks:** `inputs/price_breaks.csv`, the tables attached to the site (`node_id`) (D-033).
   - A site may carry tables for several products, or several sellers of one product. It uses the one whose price at the site's quoted quantity is closest to the site's own price, and only if it is within ½–2× of it.
   - The site's quoted price joins that table as a break at its quantity.
   - Below the table's first break, the curve scales the first break.
2. **The maker's single price** (`unit_price_usd`), placed at its quoted quantity (`price_qty`).
   - The other tiers follow the part's volume curve (`inputs/volume_curves.csv`), i.e. the ratio of price at one quantity to price at another, interpolated in log-log.
   - Past the curve's first or last point, the ratio is held flat (D-033).
   - Values from the curve are labeled `derived` when the curve is, and `simulated` otherwise.
3. **A market value for the part** (`inputs/part_values.csv`): same region first, then any region (the part's `*` row, else the median of its regional rows). Then the median of the part's makers, in the same region and then anywhere. Each is placed at its quoted quantity and scaled the same way.
4. **No synthetic default** (D-033). Every bought part has a price on 2 Dec 2026; if one ever has none, the loader stops with an error.
5. **Own-plant modules and the robot:** a roll-up of the inputs' values plus a 25% markup, a simulated best guess for assembly, overhead and margin (no source; labeled simulated, A-007). These are used only as reference values: customs value and the US-content valuation, never as a cost.

Where a part family has no volume curve, its price is flat (one tier), and the report flags that the price may not match the order size.

**From a price schedule to the model's tiers** (D-038):
- Tiers start at the minimum order and at each break up to Ū_i. Where the schedule has a volume curve, the need also starts a tier, so buying exactly the need pays the curve's price there. This holds also when Ū_i is the need itself, as with spares off (D-040: before the fix, buying exactly the need then paid the price of the break below it).
- A tier that starts below every quantity the schedule states is priced at the first one (held flat, as at the curve's ends, D-033).
- Neighbouring tiers with the same price are merged.
- **Ū_i, the most a choice may buy,** is the larger of the minimum order and the first break at or above the need (the need itself when no break lies above it). With spares off, Ū_i is the need, and a choice whose minimum order is above the need is dropped.
- Quantities are compared with a relative tolerance of 10⁻⁹, so per-set scaling never splits a break.

**A fill never crosses a product class** (D-035). Market values and makers' medians mix classes, so a graded site's price never comes from rule 3: on 2 Dec 2026 every graded site has its own price, and the loader stops if one has none. At graded sites, fills supply only minimum orders, setup charges, paths and assembly-only time and price, which the data does not split by class. A median quote filled from other makers is taken among sites of the same class (D-038).

**Turnkey quote Q_i** (days = weeks × 7), in order of preference:
1. The site's `lead_time_weeks`.
2. The part's market value (`inputs/part_values.csv`), or its median quote, in the same region.
3. The same, from any region.
4. The fallback:
   - **Tier 4:** stock dispatch (D-022).
   - **Tiers 1–3:** `inputs/lead_times.csv` by tier: the median of the sourced site quotes (25 weeks at tiers 1–2, 21 at tier 3; derived). Tier 5, used only when tier 4 is opened: 4 weeks (simulated). A tier-5 material takes its own or market quote, else this fallback, like any turnkey part; it does not ship from stock, so the formulation's C11 is not built (D-038).

Quotes do not change with order size in pass 1 (§11).

**Consigned make time m_j:**
- The site's `make_weeks`.
- Otherwise the part's market value (`inputs/part_values.csv`). Researched so far: boards 1–2 weeks, battery packs 5 weeks.
- Otherwise `inputs/make_times.csv`, which is synthetic: 4 weeks at tier 3, 3 weeks at tiers 1–2.
- m_j is never longer than the same maker's turnkey quote.
- **Own plant (D-030).** The base is the time to build one batch: `batch_days` for `batch_units` units, from `inputs/own_plant.csv`. Every own-plant part has a row (17 rows). Round 2 split the humanoid's 14 days per 10 robots into 7 days for each module batch and 7 days of final integration, still 14 days along the critical path.
  - The time grows with the units built: m_j = base days × max(1, U_{p(j)} / (batch size × lines)).
  - "Lines" is the number of own-plant lines working in parallel (a setting, default 1).
  - This is computed before solving, so the model stays the same.
  - **The setup charge is paid per batch:** `setup_usd` × ⌈U_{p(j)} / batch size⌉ (D-038).

**Stock dispatch d_stock:** 7 days, a simulated best guess: stocked material ships within a week. No source.

**Choices nobody can use are dropped before solving** (D-038).
- The loader repeats until nothing changes: it drops a consigned choice with an input that no option can bring, and any choice (other than the robot) whose output no option can carry. Customs entries left with no option go too.
- A part left with no choice is noted as not bought separately.
- If the robot itself is dropped (for example when exclusions remove every maker of a needed part), the loader stops and names the parts with no maker left.

**Tariffs:** `inputs/tariffs.csv` (R-021, D-027), read from the 2026 tariff schedule and the Federal Register.
- **Combining rows into θ_{o,c}.** Take every `default` row whose origin (country, then region) and part match. Drop any program that an applicable row `excludes`. Add the rest.
- **Rows not applied by default:**
  - `alternative`: classification choices;
  - `pending`: no rate announced yet;
  - `held-back`: the Section 232 chip duty (D-013).
- **Main rates on 2 Dec 2026:**
  - **China, Section 301:** 25% on most parts; 50% on chips, power chips and image sensors.
  - **Forced-labor duty:**
    - +12.5% for China, Thailand, Vietnam, Singapore, Israel and Brazil;
    - +10% for Mexico (non-USMCA), Canada, India, Malaysia and the UK;
    - all-in 12.5% for Japan, Korea and Switzerland, and 10% for the EU and Taiwan;
    - chips, compute, magnets, Section 232 metal goods and USMCA goods are exempt.
  - **Section 232 metals, on full value:** 50% on steels, aluminium, frames and structure; 25% on harnesses, cables and wheels.
  - **USMCA-originating goods** from Mexico and Canada enter free.

**Import fees and rates:** `inputs/import_costs.csv` (the R-009 values in §5.5).

### 5.7 Settings and defaults

| Setting | Default | Why |
|---|---|---|
| One supplier per input | on | D-015 |
| Paths offered | both at tiers 1–3; turnkey only at tier 4 | §9 |
| Spares to reach a price break | allowed | D-029 |
| Own-plant lines in parallel | 1 | D-030 |
| Transit days | typical | lead-time variability is held back in pass 1 (D-013); pass 2 varies it by world (D-047) |
| Stock dispatch | 7 days | synthetic |
| US-content floor | D-041: on for HUM and AMR (α 0.65, level: modules), off for COB; `--us-floor 0` turns it off | FCC DA 26-786 uses the Buy American component test (R-007, D-041) |
| Tariff rows | `default` only | D-027 |
| Carrying rate ρ | 15% a year | R-009 |
| Minimum value-added share φ | 15% | §5.5 |
| Reality-check thresholds | 2× in time, 30% in cost | D-023 |
| Excluded regions or companies | none | export-control and ban what-ifs (R-007, R-008) |
| Solver | 300 s time limit; gap 0, so the plan is the proven best (`--mip-gap` to loosen) | D-039: at Gurobi's default 1e-4, near-tied plans swapped and comparisons between runs contradicted each other |

## 6. What a run produces

Each run writes one folder, `results/pass1/<robot>-N<size>-D<deadline>-B<budget>-<timestamp>/`, with `none` where no deadline or budget is set and the time as YYYYmmdd-HHMMSS (e.g. `HUM-N10-Dnone-Bnone-20261203-115011`). It holds `report.md`, a plain-language summary, plus:

| Form | What the run writes |
|---|---|
| Route map | The chosen makers (company, place, lat/lon, path) and the shipments (from → to, mode, flow, days). A quick static map now; drawn on the sketch page in the next step |
| Sourcing plan | Per part: units needed and units bought (spares shown). "Needed" is the plan's own requirement: recipe × the units made at the consigned makers it uses, so parts inside a part bought turnkey are not counted (D-038). Also the maker, company, country, path, product class (reference or alternative, D-035), price tier and unit price, and the rule and confidence behind the price and time |
| Landed-cost breakdown | Total and per robot, split into making (including setup charges), freight, each tariff program, each fee, insurance and carrying; plus the share of cost resting on sourced, derived and simulated values. Each piece of cost keeps its own label: a program's duty summed over many parts is split by label, not given the weakest one (D-045) |
| Delivery timeline | Per used choice: inputs arrive, start, ready; and the critical path to the robot. Recomputed step by step from the plan |
| Cost-vs-deadline curve | The lowest cost at about 12 deadlines, from the fastest possible plan to the cheapest plan's time, and what changes at each point |
| What-if values | From the LP with the yes/no and tier choices fixed, so valid only for those choices: the cost of one more robot, and the marginal landed cost of each module input. Reduced costs show how much cheaper an unused option into a used maker must get, ignoring timing and fixed charges; they are labeled as such. An option from an unused maker is costed directly, since the LP's duals there are undetermined (D-038). Deadline and budget values come from the curve's slope. Optionally (`--sizes`), the cost per robot at a few other order sizes, each a separate solve, to show how the plan and unit cost change with N |
| "No plan fits" | Which limit fails, and by how much. Re-solves for: the fastest possible plan; the cheapest plan; the cheapest plan that meets the deadline; the fastest plan within the budget; and, when the US-content floor is on, the same with it off |
| Solver report | Model size; the LP relaxation bound (approach A) against the optimum; gap, nodes, seconds; the big-M range; the recomputation check. If the search stops before the proven best (a time limit, or a gap above 0), a plan can keep a fixed charge on with nothing flowing: a customs entry with no shipment, or a setup on a choice that buys nothing. Such charges change no shipment, so they are left out of the plan's cost and the amount is reported (D-038) |
| Reality checks (D-023) | See below |

**Files written:** `report.md`; `sourcing_plan.csv`; `shipments.csv`; `route_map.csv` and `.png`; `landed_cost.csv`; `timeline.csv` and `.png` (the critical path in orange); `whatif.csv`; `curve.csv` and `.png` (with `--curve`); `sizes.csv` (with `--sizes`); `reality_checks.csv`; `no_plan_fits.csv` (when no plan fits); `solver.json`.

**Exit codes** (D-038): 0, a plan was written; 1, the step-by-step recompute found problems (the files are still written); 2, no plan fits (the diagnosis is written) or the data cannot give a model (the loader names the parts with no maker left).

**Reality checks**
- **Comparing alternatives.** For every part, the chosen option is compared with the best option of the other kind (the other path, and the best other region), at the same quantity. A flag is raised when the chosen option is more than 2× faster or more than 30% cheaper.
- **Other flags:**
  - The cost per robot falls outside the research ranges (`inputs/cost_ranges.csv`).
  - The plan rests mostly on simulated values.
  - A flat price (no volume curve) is used at a quantity far from where it was quoted.
  - A chosen maker's quantity is above its listed capacity. The capacity itself stays held back (D-013), so this is a warning, not a rule.
- **What happens to each flag.**
  - Each flag lists the numbers the win rests on.
  - Before results are reported, I mark every flag as one of:
    - **artifact:** fixed and logged;
    - **finding:** reported with its evidence.

## 7. How we'll know it's right

- **Toy-network tests.** These are built inside the test, with no data files. Brute force tries every combination and checks the model matches.
  - **Deadline:** a loose deadline (the cheapest wins), a tight deadline (a faster plan wins), and an impossible deadline ("no plan fits" names the deadline).
  - **Budget:** a tight budget.
  - **Tariffs:** a tariff applies only on the import option.
  - **Paths:**
    - Consigned cost is counted once.
    - Turnkey is ready on its quote. Consigned is ready after its last input plus its make time.
    - One path per maker.
  - **Customs:** shipments to two own-plant lines form one customs entry.
  - **Price tiers:**
    - The model pays the tier its quantity falls in.
    - It buys up to a cheaper break when that pays (spares shown).
    - Splitting an order across makers costs more when tiers apply.
    - Changing N changes the chosen makers when breaks differ.
    - A minimum order above the need forces buying the minimum, or using another maker.
  - **Order size and time:** doubling N past the batch size doubles the own-plant build time. Doubling the lines halves it.
  - **Reality checks:** a planted too-good option raises a flag.
- **Real-data checks, per robot and for at least two order sizes (e.g. 10 and 500):**
  - The units shipped equal recipe × N.
  - Every maker chosen for a graded part sells a class R accepts (D-035).
  - Recomputing the plan gives the model's cost and ready time.
  - The LP bound ≤ the optimum.
  - Cost per robot is compared with the research ranges. Gaps are explained, not forced.
- **Milestone-1 cases** (done 2026-12-03, D-040, R-039). For each robot: the cheapest and fastest plans, a loose request, a tight deadline, an impossible deadline, a budget too low, both limits together, larger orders (N = 100 with a deadline; N = 500 with 1 and 4 lines), the cost-vs-deadline curve, order sizes 1 to 10,000, and the what-ifs (US floor off, US floor at both levels, no Chinese makers, no spares, several suppliers), plus the US-floor default per robot. 150 checks, none failed (re-run 2026-12-03 after D-041, D-043 and D-044; 138 at D-040); every flag marked artifact or finding. Run them with `.venv/bin/python -m network.pass1.cases`.

## 8. Files

The code is in `network/pass1/` (built 2026-12-03, D-038). Python 3.11 with Gurobi 13 (`gurobipy`), pytest and matplotlib, in the project's `.venv`.
- `prices.py`: price schedules (breaks and curves), the per-robot-set reading (D-036), the model's tiers and Ū.
- `data.py`: settings, parts, choices, shipping options, customs entries, the instance and the solution; the landed cost per unit shipped (λ).
- `tariffs.py`: combines tariff rows into θ (§5.6).
- `load.py`: reads the tables and `data/network/inputs/`, fills gaps (§5.6), builds choices, options and customs entries, and drops choices nobody can use.
- `model.py`: the MILP (C1–C20; C11 is not built) and its solve, with the earliest-ready-day tie-break (D-043).
- `variants.py`: the LP relaxation bound; the LP with choices fixed (what-if values); the fastest plan; the cost-vs-deadline curve; "no plan fits"; other order sizes.
- `recompute.py`: the step-by-step cost and timeline, and the checks of the model's plan against them.
- `checks.py`: the reality checks (D-023).
- `report.py`: the result files and quick pictures (§6).
- `run.py`: the command line, e.g. `.venv/bin/python -m network.pass1.run --robot HUM --n 10 --deadline 270 --budget 800000 [--curve] [--sizes 50,500] [--lines 1]`. Other settings: `--us-floor 0.75` (default per robot, D-041; 0 turns it off), `--us-level full`, `--no-spares`, `--multi-supplier`, `--exclude-regions CN,US`, `--exclude-companies`, `--tier4-consigned`, `--time-limit`, `--mip-gap` (default 0, D-039), `--out`.
- `cases.py`: the milestone-1 cases (§7), each checked against its expected answer; writes `results/pass1/milestone1-cases/cases.json` and exits 1 if a check fails (D-040).
- `tests/`: the toy-network tests, refereed by brute force (`brute.py`), and the real-data tests. Run `.venv/bin/python -m pytest -q` from the project root.
- `data/network/inputs/`:
  - researched (rounds 1–2): `tariffs.csv`, `part_values.csv`, `own_plant.csv`, `price_breaks.csv`, `volume_curves.csv`, `import_costs.csv`;
  - fallbacks: `lead_times.csv`, `make_times.csv` (D-033);
  - required grades: `required_class.csv` (D-035), checked by `network/check_grades.py`;
  - research ranges of cost per robot, for the reality check: `cost_ranges.csv` (D-038);
  - labels: `data/network/provenance.csv`, one row per value (D-031).

## 9. Calls I made (please check)

1. **Tier 4 is bought turnkey only, by default.**
   - Why: a small buyer doesn't send lithium to a cell plant.
   - The plan stops at processed materials, and raw-material origin is not traced unless the setting opens tier 4.
2. **Every tier 1–3 maker with a recipe offers both paths** until data says otherwise.
3. **Consigned make times.** Researched for boards (1–2 weeks) and packs (5 weeks). Simulated best guesses elsewhere: 4 weeks at tier 3, 3 weeks at tiers 1–2 (their reasons are in `inputs/make_times.csv`).
4. **Consigned cost** is the researched assembly-only price where there is one. Otherwise it is value added, with a 15% floor.
5. **Tariffs** come from the researched table, combined as in §5.6. Only the US border is taxed, and duty is on full value on both paths.
6. **Hidden import costs:**
   - fees per customs entry (one supplier, place and mode);
   - the processing fee and bond have their minimums;
   - insurance and in-transit carrying are percentages of value;
   - the processing-fee cap is checked after solving.
7. **One supplier per input, and one path per maker.**
8. **Typical transit days only, and no capacity rule.** Both factors are held back (D-013). Capacity overruns are flagged.
9. **US-content floor:** D-041 (modules level; on at 65% for the humanoid and the mobile robot, off for the cobot); built.
10. **All orders are placed on day 0.**
11. **"No plan fits" uses targeted re-solves.**
12. **An "exclude regions or companies" setting.**
13. **Reality-check thresholds:** 2× in time and 30% in cost.
14. **Price tiers inside the model, as an all-units discount** (D-029).
    - Spares are allowed, up to the first break above the need.
    - Spares ship with the order and pay freight and duty.
15. **Customs value, insurance and carrying use the maker's price at the full-need tier.** This keeps them linear; see §11.
16. **Prices must be factory-gate.** Delivered or duty-paid prices are converted or flagged. One-time charges folded into a price are split out where known.
17. **Own-plant build time grows in step with the units built** (D-030).
    - One line by default.
    - More lines cut the time but cost nothing extra in pass 1. Extra lines are a capacity decision, which is held back (D-013).
    - Outside makers' quotes and make times stay fixed (§11).

## 10. Left to the builder

- Code layout inside `network/pass1/` and the settings format.
- Gurobi parameters beyond the time limit, the spacing of the curve's deadlines, and the default order sizes for `--sizes`.
- Plotting library and file names.
- Starting values in the synthetic input files, within §5.6. Each is labeled `simulated` (confidence `synthetic`), with its reasoning in `notes`.

## 11. Known limits of pass 1

- **Outside makers' quotes and make times don't change with order size.** A quote for 10 units is used for 1,000. Only own-plant time grows with the order (D-030).
- **Own-plant hours per unit don't fall with order size.** The research found 48 labor-hours per humanoid on a pilot line, against 12 on a volume line. Pass 1 uses the pilot figure at every size.
- **Extra own-plant lines are free.** Setting more lines shortens the build, with no cost for the space, tools or crew.
- **No capacity rule** (held back, D-013). A large order can exceed a maker's real capacity. The report flags it where a capacity is listed.
- **Container fill is still held back.** Freight is per kg at any quantity.
- **Customs value per unit is the full-need price.** If the model buys fewer units at a pricier tier, duty is slightly understated.
- **The consigned path has no coordination cost.** That cost is close to supplier qualification and switching, which is held back.
- **Recipes leave out small parts** (passives, connectors) that can hold up a real consigned build.
- **No spot or broker market** for fast, expensive chips.
- **Quotes are market-wide in places.** All 9 board makers share one figure.
- **Tier 4 without any quote ships from stock:** copper wire and LFP cells.
- **One class list per robot and part** (D-035). Where a part sits under several parents (the humanoid's drivers in the joints and in the hand), every parent accepts the same classes.
- **Structural parts carry no class.** STRUCT, the frame's input, mixes machined aluminium, cast aluminium and cast magnesium.
  - The AMR's welded-steel frame makers therefore sell turnkey only.
  - The own plant's frame is tagged machined aluminium. At volume it could be built from magnesium castings, which the cobot does not accept. Those castings need 10,000 kg orders (1,400+ cobots).
- **Rare-earth export controls (R-008) are not a rule.** The exclude setting covers them as a what-if.
- **Own-plant steps don't overlap.** A module step finishes all its units before the robot step starts (C10), and batches run one after another. At large orders the own-plant time is the sum of the steps: day 14,201 for the humanoid at N = 10,000 on one line (first runs, R-038). `--lines` divides it.
- **The need count includes parts inside turnkey-bought parents.** The customs value per unit, the reference value and the curve's break at the need use a part's full-recipe count, even where the model buys the parent turnkey and never buys the part separately. Tiers still price the quantity bought. Milestone 1 measured it (R-039): the humanoid's structure counts 216 pieces where the plan uses 210, so default plans buy 6 spare pieces ($2,231, 0.35% of the cost at N = 10), and with spares off the plan pays $23,825 more.
- **Ties between equally cheap plans.** The earliest ready day wins (D-043): the cobot at N = 10 is now ready on day 103.5, not 131.5, at the same cost. Plans equal in both cost and ready day are still named arbitrarily: NVIDIA's China or Vietnam site, Keli or Kunwei force sensors, EVE or BAK packs share one price and one time.
- **The modules-level US-content floor never binds** while the own plant builds every module, because own-plant modules count as US-made at their roll-up value. Only the full-trace level changes the plan (+7% to +27% at 65%, R-039). D-041 settles on the modules level, the Buy American component test, on by default for the humanoid and the mobile robot. The model values components at price, not at the rule's landed cost (bought) or cost without profit (self-made); small at a 98.7–100% share.
- **The MPF cap is applied after solving.** At large orders the model's cost is above the capped total (by $1.29 million for the humanoid at N = 10,000); the report gives both.
