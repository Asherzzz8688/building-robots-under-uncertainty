# Pass 2 formulation: two-stage stochastic model

**Name in the report:** pass 2 is called **Model 2** in the final paper (`report/latex/`, D-068), and a world is called a **scenario**. This document, the code and the logs keep the working names.

**Status:** written 2026-12-03, after you approved:
- the approach: SAA around branch-and-Benders-cut (D-046, from P-015);
- bringing lead-time variability into pass 2 (D-047).

You approved it, with the defaults for your three open calls (deadline, duty timing, risk) and Claude's modeling calls, on 2026-12-03 (D-048, from P-016). The world data were researched the same day (R-047 to R-050) and are in `data/network/inputs/worlds/` (D-049; §10). On 2026-12-04, under your instruction to tailor every part to the real world, Claude replaced the rising late penalty with a linear one that stops at a ceiling (D-058) and capped every delay at the worst real case found (D-059); §1–§11 include both. They asked for five changes to this formulation (P-017), which you accepted on 2026-12-04 (D-051); §1–§9 include them (summary in §10.1). The same day you asked for a late penalty that rises with each day (D-054) and for distributions wherever the model still used an average (D-055, from A-012); §1–§11 include both. Order of work (D-025): this formulation, then the world data, then code. The code is in `network/pass2/` (built 2026-12-04 from `docs/superpowers/plans/2026-12-04-pass2-model.md`, D-053); its first real runs found two things this formulation did not foresee, written up in A-014 and A-015 and summarized in §6.2 and §11. A final review of the code then changed how the SAA gap and out-of-sample costs are priced (§6.1), the Benders limit (§6.2), and what a run says when no plan fits (§7, §9); D-057, A-016. On 2026-12-05 the final runs (A-017) settled the calls left open: $S$ stays 100, a gap is read as a comparison when the best plan breaks promises, and the robust model checks the budget at the mean duty (D-060; §6.1, §7). Questioning their results fixed five things: the SAA upper bound is priced on worlds apart from those that chose the plan, and a replication stopped by the time limit is named (D-061; §6.1); a flow whose binary is off is dropped from the plan (D-062; §9); and the extensive form prices each world at the rounded plan, as Benders does, so a binary left inside the solver's integrality tolerance cannot loosen a timeline row (D-064; §6.4, §9); and a replication stopped at a MIP gap adds its proven bound to the lower bound, not its value (D-065; §6.1). HUM's order of 100 runs as the extensive form at $S=50$, stopped at a 1% MIP gap (D-063; §9).

**What this is:** the math of pass 2, written out like [pass1-formulation.md](pass1-formulation.md):
- sets, parameters, variables, objective and every constraint;
- the algorithm, the comparisons and the checks;
- the data the worlds need.

Everything not restated here is as in pass 1: symbols, data, fill rules, and C1–C8, C14, C15, C17 and C18–C20.

**Scope:**
- the same request as pass 1: robot type R, order size N, deadline D, budget B, built in the Bay Area;
- day 0 is when all orders are placed. For the worlds researched now, day 0 is 3 Dec 2026, so 10 Jan 2027 is day 38 and 26 Apr 2027 is day 144;
- pass 2 needs a deadline D. Without one, lateness costs nothing, and pass 2 reduces to pass 1 on average values (A-010).

**The model in one paragraph.**
1. **Now (first stage):** commit pass 1's choices: makers and paths, price tiers, lanes and modes, quantities. Also choose which customs entries promise to clear before a new duty starts.
2. **Then a world is drawn:** a tariff state (which new duties come, at what rates, from what days: the Section 301 excess-capacity duties, a higher China rate if the truce fails, a robotics Section 232), each lane's door-to-door days, and each turnkey quote's delay.
3. **Within that world (second stage):** the timeline plays out. Days can be bought back by expediting on a used lane, at a price per day that rises in disrupted worlds. Each day late costs ψ, up to a ceiling C per world: 15% of the order's value, where a real buyer terminates and buys elsewhere (D-058). The rising penalty of D-054 is kept as a setting for comparison.

The aim is the lowest cost on average: today's cost, plus the expected new duty, plus expected expediting and lateness. Given the first stage, each world's problem is a linear program, the classic critical-path time–cost trade-off (§6.5).

---

## 1. Sets and indices

All pass-1 sets stay. New:

| Symbol | Meaning |
|---|---|
| $\Omega$ | the sampled worlds $\omega=1,\dots,S$ (sample average approximation, §6.1) |
| $\Xi$ | tariff states $\xi$: W0 to W5 in `inputs/worlds/tariff_states.csv` (from a quiet year to the truce failing) |
| $\mathcal{N}$, $\mathcal{N}_k$ | new duties $n$ (rows of `tariff_events.csv` that some state holds); the new duties that hit entry $k$'s part and maker's country in at least one state |
| $\xi(\omega)$, $\Omega_\xi$ | the tariff state of world $\omega$; the worlds in state $\xi$ |
| $\mathcal{E}^{\mathrm{new}}\subseteq\mathcal{E}$ | customs entries hit by at least one new duty ($\mathcal{N}_k\neq\emptyset$) |
| $\mathcal{S}_a$ | the expediting segments of option $a$, at most three: destination levers, a premium service, the switch to the fastest mode (§2) |
| $\mathcal{A}_k$ | as in pass 1: the import options of entry $k$. They leave one site by one mode, so the used ones share a ready day and a lane |

**Worlds are drawn by tariff state** (stratified sampling): $|\Omega_\xi|=P_\xi S$, rounded, so each state gets its exact share of worlds. Within a state, lane days and quote delays are drawn at random.

**How a world is drawn** (data in `data/network/inputs/worlds/`, D-049; columns in `data/network/README.md`):
1. **Tariff state** $\xi$, as above.
2. **Events.** Each quote and lane event happens or not as its columns say:
   - a chance by tariff state;
   - an exclusive group, with one draw for the group;
   - or a trigger: it can happen only after its trigger, then with its given chance.
   - **Start day:** fixed, or drawn uniformly in its range. A triggered event starts on the later of its own start day and its trigger's start plus a lag.
   - **Delay:** each event that happens draws one delay (triangular: low, mode, high), shared by everything it hits, unless its delay is drawn per site.
3. **Lane days.** Lane $\ell$ gets base days from its spread: a quantile curve through all four researched quantiles (P10, P50, P90, P99; D-055). In normal scores, $\ln(\text{days}-s_\ell)$ is linear between the four points and keeps its end slopes beyond them; $s_\ell$ is the shift of the lane's lognormal fit (`fit_shift`). A lognormal fitted to three quantiles missed P99 by up to 0.7 days short and 2.1 days long (A-012). The curve is read at
$$u_{\ell\omega}=\Phi\big(\sqrt{c_g}\,F_{g\omega}+\sqrt{1-c_g}\,\varepsilon_{\ell\omega}\big),$$
   where $g$ is the lane's group, $c_g$ its common share, and the group factors $F_{g\omega}$ are standard normals correlated across groups (`correlations.csv`).
   - An option then adds the days of each lane event that hits its lane and whose departure window holds the option's **earliest departure day** $\underline t_a$. That is the origin's earliest ready day by a forward pass over all candidate options, at typical days and with the fastest choices.
   - $\underline t_a$ does not depend on the plan, so each world stays fixed data, which the cuts and the average-world bound need (P-017 item 5).
   - **Worst case (D-059):** base days, and base days plus events, stop at the lane's `max_days`: its P50 plus the worst real added days for its mode (ocean +60, the 2021–22 transpacific record; air +14, a gateway shutdown plus backlog; truck to or from Mexico +7; other trucks +5; rail +15), never below its P99 (R-053). When the cap cuts an event's days, the part known before departure counts only the days actually added.
4. **Quote delays.** A choice with a quote ($\mathcal{K}^{\mathrm{T}}$, as in pass 1) is late with chance $1-p^{\mathrm{on}}$ of its region and family.
   - Lateness is drawn through a Gaussian copula with a family factor and a region factor (`correlations.csv`).
   - When late, it slips by a lognormal through the pair's late-days P50 and P90, cut at the site's ordinary cap $\bar L_i$ (D-059).
   - Each quote event that hits it adds a delay, and only the largest counts (R2). Hits are set by `quote_event_hits.csv`: region, part or family, share of sites hit, and a window of due days. A site is hit only if its quote comes due on or after the event's start day.
   - $Q_{i\omega}=Q_i+\min\big(\text{slip}+\text{largest event delay},\ \bar L^{\mathrm{all}}_i\big)$.
   - **Caps (D-059):** by its cap a real buyer has the part from elsewhere, so a draw past it sits on it ("re-sourced at the cap"); it is clipped, not redrawn. For family $f$ and a quote of $Q_i$ days, $\bar L_i=\min\big(A_f,\max(F_f,1.5\,Q_i)\big)$ and $\bar L^{\mathrm{all}}_i=\min\big(A^{\mathrm{all}}_f,\max(F^{\mathrm{all}}_f,2\,Q_i)\big)$: about a month to the contract's decision point plus a fresh order of about one quote; events ran 1 to 3 quote lengths (R-051). Maximums (floors) in days: electronics and silicon 180 (45), with events 270 (90); power, sensing and motion 150 (45), 270 (60); battery 120 (30), 180 (60); metals 90 (30), 180 (60); structure 60 (30), 120 (60). Before the caps a late quote could slip 2,551 days (A-014); now no draw passes 270 days, the worst 2021–22 chip slips.
5. **Expediting surge** (D-055). Each route $r$ (origin and destination regions) whose ocean lane runs past its bad case (`days_bad`) for some departure in world $\omega$ draws a multiplier $\mu_{r\omega}$, uniform in [1.2, 1.5] (`expedite_surge.csv`); otherwise $\mu_{r\omega}=1$. An option pays it on its premium and switch prices when the ocean option with the same source and destination (its own departure; itself if it is the ocean option) runs past its bad case. Per shipment, not per origin: with 3 to 7 ocean lanes per origin, "any of them late" fired in 30 to 64% of worlds (HUM, 4,000 worlds), while a lane alone runs past its bad case in 8 to 18%.

## 2. Parameters

**Inputs from you**

| Symbol | Meaning | Default |
|---|---|---|
| $R,N,D,B$ | as in pass 1 | as in pass 1 |
| $\psi$ | cost of the first day late, US\$ for the order | none: swept on the grid of §8 (P-017 item 4) |
| $g$ | growth of the daily late cost: day $k$ costs $\psi g^{k-1}$ | 1, the linear penalty (D-058); 1.65 (your example, D-054) as a comparison |
| $C$ | ceiling on one world's late cost | 15% of the order's value: `late_cap_share` × $N$ × `sale_price_per_robot` (`lateness.csv`; D-058). HUM \$150,000, COB \$60,000, AMR \$52,500 at $N=10$ |
| deadline mode | penalty (default), hard, or chance (share $\varepsilon$ of worlds allowed late) | penalty (P-016) |
| duty mode | by entry date (default) or on every import | by entry date (P-016) |
| risk | average cost (default), or average plus $\lambda^{\mathrm{cv}}\cdot$CVaR at level $\alpha^{\mathrm{cv}}$ | average (P-016) |

**Late penalty** (D-054, D-058). Being $\ell_\omega$ days late in world $\omega$ costs
$$f(\ell)=\min\big(\psi\,\ell,\ C\big)\qquad\text{at the default } g=1;\qquad \min\Big(\psi\,\frac{g^{\ell}-1}{g-1},\ C\Big)\ \text{with } g>1.$$
- **Why linear (D-058):** 13 of 14 real supply and equipment contracts found charge a flat rate per day or week, and the one exception rises by about 15% per 30-day band (Bombardier, Gesner v Bombardier 2010). None compounds (R-052). The buyer's loss per day is about the rent of a substitute robot, which is what ψ's middle anchor measures. At $g=1.65$ ten days cost about 229 times the first day and 20 days about 34,000 times, which no contract or loss supports; the rising penalty stays as a setting so its runs can be compared.
- **Why a ceiling (D-058):** contracts cap delay damages, usually at 5–15% of the price. At the cap the buyer may terminate after a final notice and buy or rent elsewhere; Orgalime S2012 caps total compensation, termination included, at 15% (R-052). So $C$ = 15% of the order's value; 5%, 10% and 20% are sensitivities. At ψ's middle anchor the ceiling is reached after 53.7 days (HUM), 61.9 (COB) and 79.8 (AMR) at $N=10$.
- **As rows:** $\min(\psi\ell, C)$ is concave, so the ceiling needs a yes/no choice: one binary $z^{\mathrm c}_\omega$ per world, in the first stage. Either the world pays its late days, or it pays $C$ and its lateness row is switched off (S4). Kept in the first stage, it leaves each world's problem an LP, so the cuts stay valid (§6.2); it is the same device as the chance mode's $z^{\mathrm{late}}_\omega$. A world past the ceiling then buys back no days: none of them would lower its cost.
- **With $g>1$:** the lateness is split into one-day pieces $\ell_{k\omega}\in[0,1]$ priced $c_k=\psi g^{k-1}$, plus a last open piece; the prices rise, so the LP fills the pieces in order, and the penalty is exact at whole days and a straight line between them. From the first day whose cost passes $C^{\max}=\$10^7$ (day $K$) every day costs $c_K$, for numerical safety. At $g=1$ there is one piece ($K=1$).
- **Why the shape matters to the algorithm:** below the ceiling the penalty is convex. Each world's problem stays an LP, the Benders cuts stay valid, and the average-world bound still holds (§6.3).

**World data** (researched, §10; D-049. Every value labeled, D-031)

| Symbol | Meaning |
|---|---|
| $P_\xi$ | probability of tariff state $\xi$ |
| $\theta^{\mathrm{new}}_{kn\xi}$ | new duty $n$'s rate on entry $k$'s part from its maker's country in state $\xi$, net of how it stacks with the duties already in $\theta$ and with the state's other new duties (the state's `event_rates`); 0 if $\xi$ does not hold $n$ or $n$ misses $k$ |
| $T^{\mathrm{eff}}_{n\xi}$ | the day new duty $n$ starts in state $\xi$. Goods entered before it do not pay it (P-017 item 1) |
| $\tau_{a\omega}$ | door-to-door days of option $a$ in world $\omega$: its lane's base days plus the lane events that hit it (step 3 above). Options on one lane share the base days, and lanes in one group move together |
| $\Delta^{\mathrm{pre}}_{a\omega}$ | the part of $\tau_{a\omega}$ known before departure: the days of the events that hit $a$ and are marked `known_before_departure` (blank or rolled sailings, port closures, strikes, canal limits, blockades). The rest (vessel lateness, exams, dwell) shows up only on the way |
| $Q_{i\omega}$ | turnkey quote of choice $i$ in world $\omega$: $Q_i$ plus that world's delay |
| $\bar e_{as\omega}$, $\chi_{as\omega}$ | the most days segment $s$ of option $a$ can buy back in world $\omega$, and its price per day there: $\mu_{a\omega}\chi_{as}$ for premium and switch segments, $\chi_{as}$ for destination levers (below) |
| $\mu_{a\omega}$ | expediting surge on option $a$ in world $\omega$: its route's draw $\mu_{r(a)\omega}$, uniform in [1.2, 1.5], when the ocean option with $a$'s source and destination runs past its bad case; else 1 (D-055, step 5 of §1) |

Make times $m_j$ do not vary by world (D-047).

**Expediting** (P-017 items 2 and 3, D-051; services and prices per lane from `inputs/worlds/expedite_lanes.csv`, in US\$ per kg over the option's own freight)

Each option $a$ has up to three segments $s\in\mathcal{S}_a$, each with a bound in days and a price per day:
- **dest:** destination levers that still work once the box is at sea, a pre-pull and a rush customs filing. US-bound ocean options only: $d^{\mathrm{dest}}=1.5$ days.
- **prem:** the cheapest premium service on the option's lane and mode: premium ocean or sea-air on an ocean option, express air on an air option, team trucking on a truck option. $d^{\mathrm{prem}}_a$ days, from the table. It is kept only if its price per day is below the straight line to the fastest mode, so that it is used before the switch.
- **sw:** the switch to the fastest mode $a^{\mathrm{f}}$ on the same route (lowest typical days from $g(i)$ to $g(j)$). Slower modes only.

**Bounds in world $\omega$.** A switch can buy back only delay known before departure (P-017 item 2):
$$
\bar e^{\mathrm{tot}}_{a\omega}=\max\big(0,\ \tau^{\mathrm{typ}}_a+\Delta^{\mathrm{pre}}_{a\omega}-\tau^{\mathrm{typ}}_{a^{\mathrm{f}}}\big)\ \text{on a slower mode},\qquad
\bar e^{\mathrm{prem}}_{a\omega}=\min\big(d^{\mathrm{prem}}_a,\ \bar e^{\mathrm{tot}}_{a\omega}\big),\qquad
\bar e^{\mathrm{sw}}_{a\omega}=\bar e^{\mathrm{tot}}_{a\omega}-\bar e^{\mathrm{prem}}_{a\omega}.
$$
- On the fastest mode, $\bar e^{\mathrm{prem}}_{a\omega}=d^{\mathrm{prem}}_a$ and there is no switch.
- $\bar e^{\mathrm{dest}}_{a\omega}=1.5$ on US-bound ocean options, else 0.
- Vessel lateness, exams and dwell can be cut only by the destination levers. This is cautious: a real switch would skip them too, but a planner cannot know them before departure.

**Prices.** Each segment's price is its extra cost per kg over option $a$'s own freight, $\pi_{as}$, spread over its typical days $d_{as}$ and charged on the need:
$$
\chi_{as}=\frac{\pi_{as}\,w_{c(a)}\,U_{c(a)}}{d_{as}}.
$$
- **prem:** $\pi^{\mathrm{prem}}_a$ = the service's `extra_usd_per_kg` (converted from per-container, per-truckload and share-of-air prices by the merge, D-052).
- **sw:** the rest of the straight line beyond the premium service, $\pi^{\mathrm{sw}}_a=f_{a^{\mathrm{f}}}-f_a-\pi^{\mathrm{prem}}_a$ over $d^{\mathrm{sw}}_a=\tau^{\mathrm{typ}}_a-\tau^{\mathrm{typ}}_{a^{\mathrm{f}}}-d^{\mathrm{prem}}_a$. With no premium segment, this is the single straight line of D-048.
- **dest:** the pre-pull per container on the need's containers, plus the rush filing per entry, over 1.5 days.
- Because a premium segment is kept only when it is cheaper per day than the straight line, $\chi^{\mathrm{prem}}_a<\chi^{\mathrm{sw}}_a$, so the cost is convex and the LP uses premium days first. The destination levers are a separate lever and can be used with either.
- **Priced on the need, not the shipment:** a price that depended on $x_a$ would put first-stage variables into the second stage's objective, where Benders cuts are not valid.
- **The straight line is a relaxation:** a real mode switch is all or nothing, so small buy-backs on the switch segment are under-priced (§11).
- Next-flight-out, charter and priority loading stay in the data but are not used (§11).
- **Surge (D-055):** in a world where the ocean option on an option's own route and departure runs past its bad case, its premium and switch prices are $\mu_{a\omega}\chi_{as}$. Air rates jump when ocean is disrupted, and premium ocean sells out (R-050). Destination levers keep their price. Both segments of an option scale together, so premium days are still bought first. On real HUM worlds, 15% of US-bound ocean premium and switch segments are surged in a world, a mean price factor of 1.05.

**Derived**

| Symbol | Meaning |
|---|---|
| $p_\omega$ | weight of world $\omega$: $P_{\xi(\omega)}/|\Omega_{\xi(\omega)}|$ |
| $\bar\tau_a$, $\bar\theta^{\mathrm{new}}_{kn}$ | means over the worlds: $\sum_\omega p_\omega\tau_{a\omega}$ and $\sum_\xi P_\xi\theta^{\mathrm{new}}_{kn\xi}$ |
| $\bar\lambda_a$ | pass 1's cost per unit shipped, $\lambda_a$, with the carrying term at $\bar\tau_a$. Carrying is linear in the days, so the mean is exact on average |
| $\bar V_k$ | the most customs value entry $k$ can carry: $\max_{i}\hat V_i\bar U_i$ over the site's choices |
| $H$ | horizon: the slowest possible plan's ready day in the slowest world, by a forward pass without expediting |
| $M_a$ | $H+\max_\omega\tau_{a\omega}+m_j$: as pass 1's C10, valid in every world |
| $M^{\mathrm{p}}_a$ | $H+\max_\omega\tau_{a\omega}-\min_{n,\xi}T^{\mathrm{eff}}_{n\xi}$: switches off a promise row |
| $\psi^{\mathrm{p}}$ | cost of one day a promise is missed: $\max_{k,n,\xi}\theta^{\mathrm{new}}_{kn\xi}\bar V_k\,/\min_\omega p_\omega$. Missing by one day in a single world, weighted by that world's $p_\omega$, then costs more than any promise can save, so the model promises only what it can keep in every sampled world. It can be large (tens of millions of dollars per day for a big order at $S=200$); if it causes numerical trouble, the code uses hard S5 rows and feasibility cuts instead (§8) |

## 3. Decision variables

**First stage** (decided once, before any news):
- all of pass 1's except the ready days: $q_i,\ q_{it},\ \sigma_{it},\ x_a,\ y_a,\ z_i,\ \delta_k,\ c^{\mathrm{mpf}}_k$;
- the bond, now one per entry and tariff state: $c^{\mathrm{bond}}_{k\xi}\ge0$;
- new:

| Variable | Domain | Meaning |
|---|---|---|
| $w_{kn}$ | $\{0,1\}$ | entry $k\in\mathcal{E}^{\mathrm{new}}$ promises to clear before new duty $n\in\mathcal{N}_k$ starts |
| $V^{\mathrm{new}}_{kn}$ | $\ge0$ | customs value of entry $k$ exposed to duty $n$: all of it unless promised |
| $z^{\mathrm c}_\omega$ | $\{0,1\}$ | world $\omega$ pays the ceiling $C$ instead of its late days (D-058; only with a ceiling) |

**Second stage** (one copy per world $\omega$):

| Variable | Domain | Meaning |
|---|---|---|
| $t_{i\omega}$ | $[0,H]$ | day choice $i$'s output is ready to ship |
| $e_{as\omega}$ | $\ge0$ | days bought back on option $a$ by segment $s$; $e_{a\omega}=\sum_{s\in\mathcal{S}_a}e_{as\omega}$ is shorthand |
| $\ell_{k\omega}$ | $[0,1]$ for $k<K$; $\ge0$ for $k=K$ | the $k$-th day the robots are late (D-054); $\ell_\omega=\sum_k\ell_{k\omega}$ is shorthand |
| $\ell^{\mathrm{p}}_{kn\omega}$ | $\ge0$ | days entry $k$ misses its promise for duty $n$ |

## 4. Objective

**Cash cost in tariff state $\xi$** (first stage):
$$
Z_\xi=\underbrace{\sum_{i}\sum_{t}\kappa_{it}q_{it}+\sum_iF^{\mathrm{set}}_iz_i+\sum_a\bar\lambda_ax_a+\sum_k\big(c^{\mathrm{mpf}}_k+F_k\delta_k\big)}_{Z^{\mathrm{base}}:\ \text{pass 1's cost without the bond}}
+\sum_{k\in\mathcal{E}}c^{\mathrm{bond}}_{k\xi}
+\sum_{k\in\mathcal{E}^{\mathrm{new}}}\sum_{n\in\mathcal{N}_k}\theta^{\mathrm{new}}_{kn\xi}V^{\mathrm{new}}_{kn}
$$

**Cost of world $\omega$ after the first stage** (the recourse, §5.2):
$$
\mathcal{Q}_\omega=\min\ \sum_a\sum_{s\in\mathcal{S}_a}\chi_{as\omega}e_{as\omega}+\sum_{k=1}^{K}c_k\,\ell_{k\omega}+\psi^{\mathrm{p}}\sum_{k}\sum_{n\in\mathcal{N}_k}\ell^{\mathrm{p}}_{kn\omega}
$$

**Objective (default: average cost):**
$$
\min\ \sum_{\xi\in\Xi}P_\xi Z_\xi+\sum_{\omega\in\Omega}p_\omega\big(C\,z^{\mathrm c}_\omega+\mathcal{Q}_\omega\big)
$$
The ceiling term is first stage; without a ceiling, $z^{\mathrm c}\equiv0$.

**Why the duty needs no world copies:** given the first stage, each state's duty and bond are fixed numbers. Only the timeline needs one copy per world. This is A-010's finding written as math: cost is linear in the duty rate, so the duty enters at its state averages; what does not average out is lateness.

**With CVaR (setting),** on each world's cost including the lateness penalty: add $\lambda^{\mathrm{cv}}\big(\zeta+\frac{1}{1-\alpha^{\mathrm{cv}}}\sum_\omega p_\omega\zeta^+_\omega\big)$, with $\zeta^+_\omega\ge Z_{\xi(\omega)}+C\,z^{\mathrm c}_\omega+\mathcal{Q}_\omega-\zeta$, $\zeta^+_\omega\ge0$ and $\zeta$ free (Rockafellar and Uryasev). This needs one cost estimate per world in the master, which the multi-cut algorithm already has.

## 5. Constraints

### 5.1 First stage

Pass 1's C1–C8, C14, C15, C17 and C18–C20 stay as they are. C9–C12 (the timeline) move to the second stage. C13 and C16 become one row per tariff state:

**(C13′) Budget in every tariff state** (when $B$ is set). It also keeps each world's second stage feasible (S6).
$$Z_\xi\le B\qquad\forall\xi\in\Xi$$

**(C16′) Bond per tariff state:** a rate on value plus duty, including the new duty, with a minimum.
$$
c^{\mathrm{bond}}_{k\xi}\ge\beta\Big(\sum_{a\in\mathcal{A}_k}\big(1+\theta_{o(i)c(a)}\big)\hat V_ix_a+\sum_{n\in\mathcal{N}_k}\theta^{\mathrm{new}}_{kn\xi}V^{\mathrm{new}}_{kn}\Big),\qquad
c^{\mathrm{bond}}_{k\xi}\ge\underline F^{\mathrm{bond}}\delta_k\qquad\forall k\in\mathcal{E},\ \xi\in\Xi
$$

**(C21) Promise only on a used entry** (L8 implication).
$$w_{kn}\le\delta_k\qquad\forall k\in\mathcal{E}^{\mathrm{new}},\ n\in\mathcal{N}_k$$

**(C22) Value exposed to each new duty** (L9 linking). Exact when minimizing, since $V^{\mathrm{new}}_{kn}$ has a positive cost in every state that holds $n$.
$$V^{\mathrm{new}}_{kn}\ge\sum_{a\in\mathcal{A}_k}\hat V_ix_a-\bar V_k\,w_{kn}\qquad\forall k\in\mathcal{E}^{\mathrm{new}},\ n\in\mathcal{N}_k$$

A state with several new duties (W3: days 112, 202 and 210) gets one promise per duty, so an entry can promise to beat the later duties but not the first. An entry is hit by at most three new duties.

With the duty on every import (setting), $w\equiv0$ and C21 is dropped.

### 5.2 Second stage, in each world $\omega$

Given the first stage $(z,y,w)$ and $Z_{\xi(\omega)}$:

**(S1) A turnkey part is ready on its quote in this world** (pass 1's C9).
$$t_{i\omega}\ge Q_{i\omega}\,z_i\qquad\forall i\in\mathcal{K}^{\mathrm{T}}$$

**(S2) A consigned part is ready after its last input arrives, less any days bought back, plus its make time** (pass 1's C10, MTZ style, L20).
$$t_{j\omega}\ge t_{i\omega}+\tau_{a\omega}-e_{a\omega}+m_j-M_a(1-y_a)\qquad\forall a=(i,j,m)\in\mathcal{A}$$

**(S3) Expediting only on a used option, up to each segment's limit** (L9 linking).
$$e_{as\omega}\le\bar e_{as\omega}\,y_a\qquad\forall a\in\mathcal{A},\ s\in\mathcal{S}_a$$

**(S4) Days late** (pass 1's C12, made soft and priced by the day, D-054), switched off in a world that pays the ceiling (D-058).
$$\sum_{k=1}^{K}\ell_{k\omega}\ge t_{r\omega}-D-(H-D)\,z^{\mathrm c}_\omega,\qquad \ell_{k\omega}\le1\quad(k<K)$$
With $z^{\mathrm c}_\omega=1$ the right side is at most 0, since $t_{r\omega}\le H$.

**(S5) A promised entry clears before each duty it promised to beat** (only for duties the world's state holds, $\theta^{\mathrm{new}}_{kn\xi(\omega)}>0$). The goods reach the plant $t_{i\omega}+\tau_{a\omega}-e_{a\omega}$ days after the order; customs clears a little earlier, so this is on the safe side.
$$t_{i\omega}+\tau_{a\omega}-e_{a\omega}\le T^{\mathrm{eff}}_{n\xi(\omega)}+\ell^{\mathrm{p}}_{kn\omega}+M^{\mathrm{p}}_a\,(2-w_{kn}-y_a)\qquad\forall k\in\mathcal{E}^{\mathrm{new}},\ n\in\mathcal{N}_k,\ a=(i,j,m)\in\mathcal{A}_k$$

**(S6) Expediting is paid within the budget** (when $B$ is set).
$$\sum_a\sum_{s\in\mathcal{S}_a}\chi_{as\omega}e_{as\omega}\le B-Z_{\xi(\omega)}$$

**Every world's second stage is always feasible:** with no expediting and the ready days set by the longest path, every row holds, because C13′ keeps the right side of S6 non-negative. So Benders needs only optimality cuts. In the hard and chance modes it also needs feasibility cuts (§8).

**Deadline modes:**
- **Penalty (default):** as written.
- **Hard:** $\ell_\omega=0$ in every world.
- **Chance:** $\ell_\omega\le(H-D)\,z^{\mathrm{late}}_\omega$, with binary $z^{\mathrm{late}}_\omega$ in the first stage and $\sum_\omega p_\omega z^{\mathrm{late}}_\omega\le\varepsilon$.
- **The ceiling** belongs to the penalty mode; the hard and chance modes have none (a ceiling there is refused).

## 6. Algorithm

### 6.1 Sample average approximation (SAA)

The true model takes an expectation over every possible world. SAA replaces it with the average over $S$ sampled worlds, then measures the error statistically (Kleywegt, Shapiro and Homem-de-Mello 2002; Mak, Morton and Wood 1999).

1. **Pilot:** solve at $S=25,50,100,200$ to time each method.
2. **Replications:** solve $M=10$ independent samples of $S$ worlds. The mean of their optimal values estimates a **lower bound** on the true optimum, with a $t$-interval.
3. **Out-of-sample:** price each replication's plan on a fresh sample of $S'=5{,}000$ worlds. Each world is one small LP on the plan's used options.
   - Promises are kept where expediting can keep them, with S5 as hard rows.
   - An entry whose promise cannot be kept drops its row and pays the real new duty on its value, not $\psi^{\mathrm{p}}$.
   - A promise still held after this was kept by its row and pays no new duty. Any other entry pays the new duty under the real step: only if its goods arrive after the start day, by more than float noise ($10^{-6}$ relative). With `--duty-mode every_import`, every import in a duty state pays, as in the model (final review, findings 1–2: a strict comparison had charged kept promises whose goods arrived on the start day itself, $10^{-14}$ days "late").
   - A plan made elsewhere can cost more than $B$ in a tariff state: pass 1's HUM plan does in W2–W5, since pass 1 checks the budget at today's duties only. S6 then has nothing left to spend, so that state's worlds are priced with no expediting, and the overrun is reported.
   - For the gap, each plan is priced under the **model's own duty rule**: an entry without a promise pays the new duty in every world of a duty state. The lower bound is the model's optimum under that rule, so the upper bound must price the same costs; priced under the real step instead, the "gap" went below zero (HUM, linear penalty: lower bound \$808,346, upper \$786,201). The only remaining difference from the model is a promise broken out of sample, which pays the duty and not $\psi^{\mathrm{p}}$; those are counted (final review, finding 5; D-057). With hard promise rows that difference can dominate: a replication whose sample holds a world where the usual plan cannot keep a promise is forced to another plan, so the lower bound estimates a model where every promise holds in every world while the upper bound lets promises break. On HUM's tight request this put the lower bound above the upper (A-016). So when the best plan broke a promise out of sample, the report reads the gap as a **comparison** between the model where every promise holds and the plan as it really runs, not as an optimality gap, and names the promises broken (D-060).
   - The **best plan** is the replication's plan cheapest under that rule on the shared fresh worlds. Its mean there is the least of $M$ noisy estimates and flatters it, so its **upper bound** is its mean on a second, independent set of $S'$ fresh worlds (seed + 2000; Mak, Morton and Wood 1999). Before A-017 the same worlds both chose and priced it. The interval is also found by bootstrap (2,000 resamples), because a capped or rising penalty gives per-world costs a long tail where the normal interval can be too narrow. The wider of the two is used (D-055).
   - The same plan is also priced under the real step on that second set. That is the expected cost to plan around, reported beside the bounds.
   - A replication whose sample has no plan (with hard promise rows, no plan may keep every promise in that sample) is left out and reported. Leaving it out can only lower the lower bound.
   - A replication stopped by the time limit adds its proven bound, not its value, so the lower bound stays valid but loosens; the run names each such replication with its value found and its bound (D-061; COB on a loaded machine: 5 of 10, lower bound \$179,519 against \$180,416 proven). So does one stopped at a MIP gap above zero (`--mip-gap`, used for HUM's order of 100): the solver calls it optimal, but its value can sit up to the gap above its sample's optimum, and a mean of such values is no lower bound (D-065).
4. **Gap:** upper minus lower bound, both under the model's duty rule, with a confidence interval. Raise $S$ until its 95% upper end is under 1% of expected cost; that target will be revisited after the pilot. An upper bound below the lower bound beyond both intervals is flagged (D-023).

### 6.2 Branch-and-Benders-cut (the exploratory algorithm)

One Gurobi branch-and-bound tree solves the master. Each world's LP is solved in a callback, and its cut enters as a lazy constraint (gurobipy `cbLazy`, `LazyConstraints=1`). Gurobi has no built-in Benders.

**Master:** the first stage (§5.1), plus one estimate $\widehat{\mathcal{Q}}_\omega\ge0$ per world (multi-cut), plus the average-world block (§6.3). Objective:
$$\min\ \sum_\xi P_\xi Z_\xi+\sum_\omega p_\omega\widehat{\mathcal{Q}}_\omega$$

**At each new incumbent** (`MIPSOL`): fix the first stage, solve each world's LP, and add a cut to every world whose estimate falls short by more than $10^{-6}$ relative.

**Optimality cut.** In this subsection only, $\hat u_i,\hat v_a,\hat g_{as},\hat h_{an},\hat b,\hat o,\hat k_i\ge0$ are the optimal duals of S1, S2, S3 (per segment), S5 (per option and duty), S6, S4 and $t\le H$ in world $\omega$, and $\hat s_k$ those of $\ell_{k\omega}\le1$. The rows are written as $\ge$, so S3 reads $-e\ge-\bar ey$. Each option belongs to one entry, so S5's rows are indexed by option and duty. The cut is the dual objective with the first-stage variables left free:
$$
\widehat{\mathcal{Q}}_\omega\ \ge\ \hat\alpha_\omega+\sum_{i\in\mathcal{K}^{\mathrm{T}}}\hat u_iQ_{i\omega}z_i+\sum_a\Big(\hat v_aM_a-\sum_{s\in\mathcal{S}_a}\hat g_{as}\bar e_{as\omega}+\sum_{n}\hat h_{an}M^{\mathrm{p}}_a\Big)y_a+\sum_{k}\sum_{n\in\mathcal{N}_k}\Big(\sum_{a\in\mathcal{A}_k}\hat h_{an}M^{\mathrm{p}}_a\Big)w_{kn}+\hat b\,Z_{\xi(\omega)}-\hat o\,(H-D)\,z^{\mathrm c}_\omega
$$
with the constant
$$
\hat\alpha_\omega=\sum_a\hat v_a(\tau_{a\omega}+m_j-M_a)+\sum_a\sum_n\hat h_{an}\big(\tau_{a\omega}-T^{\mathrm{eff}}_{n\xi(\omega)}-2M^{\mathrm{p}}_a\big)-\hat oD-\hat bB-H\sum_i\hat k_i-\sum_{k<K}\hat s_k.
$$

- **Why it is valid:** the first stage appears only on the right-hand sides of the world's LP, so the LP's dual region does not depend on it. Any dual solution gives a lower bound for every first stage (weak duality, L5–L7). At the candidate it is exact (strong duality). Checked on a toy network with one duty and one segment: 10,240 checks, no violation (A-011). Segments and duties only add rows of the same kind, so the argument is unchanged; the code's tests repeat the check with them (§9).
- **What the duals mean:** $\hat v_a$ is the price of one more day on option $a$ in world $\omega$, the shadow price of L7. The duals form a flow of at most $c_K$ units (the price of the dearest late day) from the turnkey quotes to the robot, along that world's critical paths (§6.5).
- **The known weakness:** a critical option carries $\hat v_aM_a$ on $y_a$. With $M_a$ in the hundreds of days, the cut says almost nothing about a plan that drops that option. §6.3 adds three remedies.
- **The ceiling's binary** sits on S4's right side like the other first-stage variables, so the argument is unchanged; its cut coefficient is $-\hat o(H-D)$. Checked against the extensive form and brute force on toys with a ceiling (§9).
- **Numerical limit (found in the pilot, A-015):** a cut's largest coefficient is about $c_K M_a$, the dearest late day times the largest big-M. With the rising penalty that is \$13.9 million a day times 1,000 to 1,400 days (the quote-slip tail sets $H$), about $10^{10}$. There Gurobi's lazy-cut master closed above the true SAA optimum (HUM, $S=25$: \$300.3M against the extensive form's \$210.5M), though every cut held at that optimum. Solver settings flipped the outcome both ways. With the linear penalty (scale about $4\times10^6$) the two methods agreed. So the code solves the extensive form instead whenever this scale passes $4\times10^8$ and says so in the run's summary. With the linear penalty and the D-059 caps the scale is far below it. That is the largest scale at which Benders was checked: at the linear penalty with ψ raised 1, 10 and 100 times (scale $3\times10^6$ to $4\times10^8$), Benders matched the extensive form in 6 of 6 solves, and at 1,000 times ($3\times10^9$) it missed once (final review, finding 7; D-057). The limit was $10^9$, where Gurobi itself warns, until the final review found nothing checked between $4\times10^6$ and $1.5\times10^{10}$.
- **Only the used options matter:** at a candidate, rows of unused options are slack and their duals are zero. Each world's LP can be solved on the plan's used options alone (tens of rows), and the zero duals of the rest are still a valid dual solution.

**Stop:** when the tree closes. The MIP gap is 0 by default, as in pass 1 (D-039); `--mip-gap` loosens it. Every cut is exact at the point it was built at and valid everywhere, so the tree's optimum is the SAA optimum.

### 6.3 Making the cuts stronger

In priority order:

**1. The average world of each tariff state, inside the master.** Add, for each state $\xi$, one copy of S1–S6 whose data are the state's averages: $Q^\circ_{i\xi}$, $\tau^\circ_{a\xi}$ and $\bar e^\circ_{as\xi}$, the means over $\Omega_\xi$. Give it its own variables $t^\circ_{i\xi},e^\circ_{as\xi},\ell^\circ_\xi,\ell^{\mathrm{p}\circ}_{kn\xi}$ and the row
$$
\sum_{\omega\in\Omega_\xi}p_\omega\widehat{\mathcal{Q}}_\omega\ \ge\ P_\xi\Big(\sum_a\sum_s\chi_{as}e^\circ_{as\xi}+\sum_kc_k\ell^\circ_{k\xi}+\psi^{\mathrm{p}}\sum_{k,n}\ell^{\mathrm{p}\circ}_{kn\xi}\Big).
$$
- **With a ceiling (D-058):** the block's S4 uses the state's weighted share of worlds at the ceiling, $\sum_{\omega\in\Omega_\xi}p_\omega z^{\mathrm c}_\omega/P_\xi$, in place of $z^{\mathrm c}_\omega$. It enters the right-hand side affinely, like the days, so the argument below holds unchanged.
- **Why it is valid:** within a state, the worlds differ in the right-hand sides of S1–S6, affinely, and in the expediting surge $\mu$ (D-055).
  - The block prices expediting at $\chi_{as}$, the lowest price any world has ($\mu\ge1$), so each world costs at least what it would cost at those prices.
  - At fixed prices, an LP's optimal value is convex in its right-hand side, so the worlds' average cost is at least the cost of their average world (Jensen).
  - This is why event windows use a departure day that does not depend on the plan. The surge makes the bound a little weaker, not invalid.
- **Where it comes from:** this is the "scenario creation" of partial Benders decomposition (Crainic, Hewitt, Maggioni and Rei 2021, R-046). The average world is the equal-weight mix of the state's worlds. The Jensen argument for our model is ours; a toy check found no violation (A-011).
- **What it gives:** before any cut, the master is pass 1 on average days with a soft deadline, one timeline per tariff state. Its optimum EV is therefore a lower bound on the SAA optimum RP (§7), where a master with no block starts from 0. Its timeline has the same big-M rows as pass 1, so the root LP relaxation is as weak as pass 1's; the bound holds at integer nodes.

**2. Critical-path cuts** (logic-based Benders; no big-M). Take a path $P$: a chain of options from a turnkey choice $i_0$ to the robot $r$. Its length in world $\omega$ is
$$d_{P\omega}=Q_{i_0\omega}+\sum_{a\in P}(\tau_{a\omega}+m_{j(a)}).$$
Let $\Phi_{P\omega}$ be the cheapest way to bring $P$ within $D$: buy back days in order of price $\chi_{as\omega}$, up to $\bar e_{as\omega}$ each, while a day's price is below the cost of the latest late day it removes, and pay the late penalty $f$ on the rest.
$$\widehat{\mathcal{Q}}_\omega\ \ge\ \Phi_{P\omega}\Big(\sum_{a\in P}y_a-|P|+1-z^{\mathrm c}_\omega\Big)$$
A world at the ceiling pays no late days, so its path cut is switched off (D-058).
- **Why it is valid:** if every option on $P$ is used, any recourse must meet $t_{r\omega}\ge d_{P\omega}-\sum_{a\in P}e_{a\omega}$. Its expediting on $P$ plus its lateness cost at least $\Phi_{P\omega}$, and its other costs are non-negative. Otherwise the right side is at most 0.
- **When:** at each incumbent, for each world's critical paths, read from the options with $\hat v_a>0$.

**3. Magnanti–Wong (Pareto-optimal) cuts.** The timeline LP often has many optimal duals, because ties between parallel paths are common. Among them, pick the one that gives the strongest cut at an interior "core point" of the first stage, by one extra LP per world (Papadakos's version, which needs no second solve at the candidate). Add it only if remedies 1 and 2 leave the tree slow.

**In reserve, not planned:** integer L-shaped cuts. They are needed only if the second stage gains yes/no switches (§11).

### 6.4 Extensive form (the course algorithm, and the check)

All $S$ worlds' copies of S1–S6 in one MILP with the first stage, solved by Gurobi's branch and bound (L17–L18). It is exact for the sample and needs no new algorithm, so it is both the course comparison (D-002) and the referee for Benders. It may simply be faster at small $S$; the report treats that as a valid result.

The plan is read from the solution with its binaries rounded, and each world's solution is then that world's LP at the rounded plan, as in Benders (D-064). The copies inside the MILP see the binaries as the solver left them: one at $1-10^{-6}$, inside Gurobi's integrality tolerance, loosens a big-M row of about 1,000 days by 0.001 days. The solver's own value is kept as `mip_objective`.

### 6.5 What each world's LP is

Once the first stage is fixed, S1–S4 are the critical-path time–cost trade-off LP of project scheduling ("crashing"):
- the used options are activities;
- the ready days are event times;
- the expediting days are the crashed amounts.

Fulkerson (1961) and Kelley (1961) showed that its dual is a minimum-cost flow, the network flow problem of L19 (R-046). S5 and S6 add a few side rows, so Gurobi's LP solver is used rather than a flow code. On the plan's used options each world's LP has tens of rows; its solve time will be measured in the pilot.

## 7. Comparisons and baselines

| Name | What it is | How it is found |
|---|---|---|
| RP | the stochastic solution: the SAA optimum | §6.2 or §6.4 |
| Pass-1 plan | pass 1's plan, typical days and today's duty, held fixed | priced in the out-of-sample worlds |
| EV, EEV | the average-world plan: the master with its average-world blocks and no cuts (days averaged within each tariff state). A-010's average-world plan is the cruder version, with the duty averaged too. EEV is the plan's cost averaged over the worlds | solve, then price out of sample |
| VSS | value of the stochastic solution: EEV − RP, both plans priced on the same worlds under one rule. In sample both are priced as out of sample, since a broken promise's ψᵖ is a deterrent, not a cost (Task 15: COB's average-world plan read \$389M in sample at ψᵖ, \$190,700 priced). Under the model's own rules VSS ≥ 0. Priced under the real step it can fall below 0, and not by noise: the real step is cheaper than the model's cautious rule for an entry left unpromised, and RP is optimal under the model's rule, not the real one (final review, finding 5) | §6.1 step 3 |
| WS, EVPI | each world solved with perfect foresight, averaged; EVPI = RP − WS ≥ 0, what perfect forecasts would be worth | one MILP per world |
| Robust Γ | on time whenever at most Γ lanes or quotes go to their bad case; cost at the mean duty; no expediting | below |

**The robust Γ model** (a deterministic MILP, solved by branch and bound): one copy of the timeline per number of slips used so far, $l=0,\dots,\Gamma$. The bad-case data are $\tau^{\mathrm{bad}}_a$ (`days_bad`) and $Q^{\mathrm{bad}}_i$, a bad-case quote from the quote research (§10).
$$
\begin{aligned}
&t^{[l]}_i\ge Q_iz_i,\quad t^{[l+1]}_i\ge Q^{\mathrm{bad}}_iz_i && i\in\mathcal{K}^{\mathrm{T}}\\
&t^{[l]}_j\ge t^{[l]}_i+\tau_a+m_j-M_a(1-y_a),\quad t^{[l+1]}_j\ge t^{[l]}_i+\tau^{\mathrm{bad}}_a+m_j-M_a(1-y_a) && a=(i,j,m)\in\mathcal{A}\\
&t^{[l+1]}_i\ge t^{[l]}_i,\qquad t^{[\Gamma]}_r\le D
\end{aligned}
$$
- **How it works:** $t^{[l]}_i$ is the latest day $i$ can be ready when $l$ slips have happened upstream. Over a chain of options this is the longest path with the worst $\Gamma$ slips on it, which is exactly the budgeted worst case (R-043).
- **What to avoid:** the row-by-row Bertsimas–Sim form protects every lane at once and is far too cautious on precedence rows.
- **Output:** sweeping $\Gamma=0,1,2,\dots$ gives a cost-against-protection curve, set beside the stochastic model's cost-against-lateness curve.
- **When no plan fits:** the robust model makes no promises and keeps C13′ in every tariff state, so a budget that only promises can meet (HUM's \$800,000) makes every $\Gamma$ infeasible. So the budget is checked once, at the mean duty: $\sum_\xi P_\xi Z_\xi\le B$, the same mean the model's cost is (D-060). Each tariff state whose cost $Z_\xi$ runs past $B$ is reported with its overrun, as the pass-1 plan's are. Promises that hold at the bad-case days were not added: the robust model has no expediting, so it would promise only what the bad-case timeline keeps anyway, and the stochastic model already prices promises. If no $\Gamma$ fits even at the mean duty, the run retries without the budget and says which broke it: the budget (with the cheapest on-time plan's mean cost) or the deadline (final review, finding 6).

## 8. Settings and variants

| Setting | Change | Algorithm impact |
|---|---|---|
| ψ sweep | ψ, the first day's cost, per robot on the grid 0, 5, 10, 15, 20, 25, 30, 40, 50, 75, 100, 150, then the robot's three anchors (`lateness.csv`: HUM 46 / 279 / 730, COB 12 / 97 / 493, AMR 11 / 66 / 365), and a last value where no sampled world is late; ψ for the order is $N$ times it (P-017 item 4). The fine low steps are where the humanoid order of 100 may change plans (about \$29, R-050) | gives the cost-against-lateness curve |
| Hard deadline | $\ell_\omega=0$ | some worlds' LPs can be infeasible: add **feasibility cuts** from the LP's infeasibility certificate (the Farkas ray of L5–L7), $0\ge\hat r^\top(\text{right-hand side})$ |
| Chance deadline | $\ell_\omega\le(H-D)z^{\mathrm{late}}_\omega$, $\sum_\omega p_\omega z^{\mathrm{late}}_\omega\le\varepsilon$ | big-M on big-M (R-043); feasibility cuts as above |
| Duty on every import | $w\equiv0$ | S5 and C21 drop out |
| CVaR | §4 | needs the multi-cut estimates; nothing else changes |
| Expediting off | $\bar e\equiv0$ | the second stage is a pure longest path |
| Penalty growth $g$ | default 1, the linear penalty (D-058); 1.65 (D-054) as a comparison | $g>1$ adds the rising pieces |
| Late ceiling $C$ | default 15% of the order's value (D-058); `--late-cap-share` 0.05, 0.10, 0.20 as sensitivities; `--late-cap` in US\$; `--no-late-cap` | one binary per world in the first stage; none without it |
| Surge off | $\mu\equiv1$: one expediting price in every world, as before D-055 | the average-world block is then exact at the worlds' prices |
| Straight-line expediting | one segment per option, the switch at the straight-line price (D-048's rule) | shows what the premium services are worth |
| $S$, $M$, $S'$ | sample sizes (§6.1) | |

## 9. Checks and size

**Checks:**
1. **Pass 1 reproduced:** one world at typical days and today's duty, expediting off, hard deadline. This must give pass 1's cost on all 150 milestone-1 cases, and its ready day once pass 1's tie-break (D-043) is applied.
2. **Benders equals the extensive form:** at $S\le10$, for all three robots, the optimal values agree to $10^{-6}$ relative.
3. **Toy networks by brute force:** every plan priced in every world, as in pass 1's tests, with two duties of different start days, two expediting segments, the rising penalty and the late ceiling $C$, so the per-duty promise, the segments, the penalty pieces and the ceiling choice are refereed too.
4. **Bounds in order:** EV ≤ RP ≤ EEV, and WS ≤ RP. With one world, which is its own average, the cuts add nothing.
5. **Each world recomputed:** walk the timeline with the world's days and the reported expediting (an extension of `recompute.py`); check the ready day, days late, every cost line, and each promise. Before the walk, the plan drops any flow whose binary is off: within its integrality tolerance the solver can leave a quantity of up to cap × 10⁻⁵ in a big-M row whose binary is 0, which the model never paid for but the walk would charge a whole setup and put on the timeline (HUM N100: \$972k of setups for 0.0002–0.005 units at four makers; D-062). For the same reason the extensive form's worlds are priced at the rounded plan (§6.4, D-064). The walk counts a promise as missed only past $10^{-9}$ days, as the out-of-sample pricing does: below that is floating-point noise, which the promise price would turn into cents (D-064).
6. **SAA statistics:** lower and upper bounds with confidence intervals; the gap target in §6.1.
7. **Reality checks (D-023):** question a VSS larger than A-010's spread between plans, a zero EVPI, a plan that expedites nearly everything, a promise broken out of sample, an SAA upper bound below the lower bound, or a budget met only on paper: with soft promise rows, a sampled world that misses a promise the plan fits $B$ with, where the duty then really paid takes the spend past $B$ (final review, finding 4).
8. **No plan:** when the solve is infeasible with a budget, name the tariff states that need a promise to fit it (their cheapest cost without one) and say that a hard promise must hold in every sampled world (final review, finding 3).

**Size** (HUM, the largest):
- **Per world:** about 200 ready days, up to three expediting segments on each of up to 1,422 options (most options have one or two), and the promise slacks per entry and duty. That is roughly 2,000 to 3,000 variables and 3,500 rows.
- **Extensive form at $S=200$:** about 330,000 variables on top of the first stage's 5,000 (2,400 binary).
- **Benders master:** the first stage, one average-world block per tariff state (about 1,650 variables each), $S$ estimates, and the bonds per state.
- **Each callback:** $S$ small LPs on the plan's used options.
- **Measured in the pilot** (A-015, HUM, N = 10, D = 144): the extensive form at $S=200$ has 396,162 variables and 775,716 rows (2,634 binaries) and solved in 69 s; the Benders master has 18,644 variables and 33,784 rows. At $S=100$ the extensive form solved in 17 s (HUM), 69 s (COB) and 29 s (AMR); AMR did not finish $S=200$ in 300 s. The runs use $S=100$ (D-056), with `--time-limit 1200` so a loaded machine does not stop them (A-017). HUM's order of 100 is far harder: Benders stopped at an 18.8% MIP gap after 300 s, and the extensive form reached 1.7% at $S=100$ after 30 minutes. It runs as the extensive form at $S=50$, stopped at a 1% MIP gap, with its $\psi$ sweep at $S=25$ (D-063).

## 10. What the world data must supply: checklist for the research

Researched on 2026-12-03 in four tracks (R-047 to R-050) and merged by `network/merge_worlds.py` into `data/network/inputs/worlds/` (D-049; rulings in `data/network/staging/pass2_worlds/RECONCILE.md`). Every value is labeled (D-031); a simulated best guess has its reason written in its `note`. The probabilities, spreads and links between events are all simulated best guesses, anchored on dated sources.

| Item | Symbols | Researched (tables in `inputs/worlds/`) | Still open |
|---|---|---|---|
| Tariff states | $\Xi$, $P_\xi$, $\theta^{\mathrm{new}}_{kn\xi}$, $T^{\mathrm{eff}}_{n\xi}$ | `tariff_states.csv` (6 states, W0–W5) and `tariff_events.csv` (24 duty changes). Base case W2 (0.46): the Section 301 excess-capacity duties on 14 economies from about day 112 (China 20%), and a China chip increase from day 202. Robotics 232: 0.22 in all, from about day 210 (no rate exists; simulated). Truce fails, China at 40%: 0.15 | the robotics 232's rate and scope; USTR's final rates after comments; re-check near day 38 (truce) and day 98 (USTR's deadline) |
| Lane days | $\tau_{a\omega}$, $\Delta^{\mathrm{pre}}_{a\omega}$ | `lane_spread.csv` (P10/P50/P90/P99 per lane, the share common to a lane group, a lognormal fit) and `lane_events.csv` (24 dated events since D-059 split the border slowdown's rail lanes and the Taiwan quarantine's air lanes into their own rows). Each lane has a worst case `max_days` (D-059). Ocean `days_typ` sits at about P15–P21 because it is a planned schedule; the median is 3 to 5.5 days later. `days_bad` is about P90 | transpacific-only reliability (paywalled); Oakland dwell; the CBP exam rate; the Panama odds in January |
| Turnkey quotes | $Q_{i\omega}$, $Q^{\mathrm{bad}}_i$ | `quote_delay.csv` (late share and late days by region and family; 0.69 on time across turnkey sites, against 0.665 measured) and `quote_events.csv` (22 events; D-059 split the Taiwan quarantine or blockade into a quarantine, 0.015, 7/30/90 days, and an exclusive blockade, 0.005, whose 90/150/240 days are re-source times, each with its spillover). Each row has its caps (§1 step 4; D-059), and P90s of 100 days or more came down to 90 (they described a 2021-type crisis in a baseline with no event; low confidence). China's rare-earth package may return on day 38 or later: 0.24 within the year, tied to the tariff states (R1). It hits makers outside China that use Chinese magnets most. $Q^{\mathrm{bad}}_i$ = quote + the pair's late-days P90 + the mode of the largest likely event | measured late-days distributions; which parts hold NdFeB magnets (assumed from part types) |
| Expediting | $\bar e_{as\omega}$, $\chi_{as}$ | `expedite.csv`: the §2 switch on 76 slower options (derived), plus premium ocean, air express, next-flight-out, charter, team trucking, sea-air and destination levers | premium-ocean prices (not published) |
| Lateness cost | $\psi$, $C$ | `lateness.csv`: anchors in US\$ per robot per day, low / middle / high: HUM 46 / 279 / 730, COB 12 / 97 / 493, AMR 11 / 66 / 365; the ceiling's share of order value (0.15) and the sale prices behind the order value (HUM \$100,000, COB \$40,000, AMR \$35,000; simulated, inside public price ranges) | your value of a day late; until then the sweep (§8); real sale prices |

Freight-rate and price swings are left out of the worlds: cost is linear in them, so their averages give the same plan as long as risk is not a concern.

### 10.1 Changes the data asked for (P-017, accepted: D-051)

Written into §1–§9 on 2026-12-04:
1. **A start day per new duty, not per state** (§1, §2, C21, C22, S5, §6.2). A promise $w_{kn}$ per entry and duty.
2. **A switch buys back only delay known before departure** (§2, Expediting). Lane events carry `known_before_departure`; at sea, only the destination levers (1.5 days) are left.
3. **Price segments, cheapest first** (§2, S3, §4, §6.2): destination levers, a premium service, the switch.
4. **The ψ grid** (§8).
5. **Event windows tested at the earliest departure day** (§1, "How a world is drawn"), so the worlds stay fixed data.

**First not adopted, then adopted (D-055):** expediting prices that rise in bad worlds (the expediting research suggests ×1.2 to ×1.5). P-017 left them out because the worlds would then differ in costs, not only in right-hand sides. The average-world bound survives if the block is priced at the lowest price any world has (§6.3), so D-055 brings them in.

## 11. What is left out, and why

- **A yes/no mode switch after the news** (ocean to air as a binary): yes/no recourse makes Benders cuts inexact (0 of 12 solved in Luedtke's 2025 benchmark, R-042). Continuous expediting is its LP relaxation and under-prices small buy-backs.
- **Re-ordering from another maker after a surprise:** makers are fixed in the first stage. Supplier switching is a held-back factor (D-013).
- **News arriving in steps** (day 38, then day 144): two stages treat all news as arriving at once, after the first stage. A multi-stage model would need nested decomposition, which is out of scope.
- **Varying make times**, at makers and in the own plant (D-047).
- **Exact duty timing:** the real rule is a step, since an entry pays the new duty only if it clears after the start day. The model is cautious: an entry pays the new duty in every world of a duty state unless it promises, and a promise must hold in every sampled world. An entry that would clear in time in most worlds is therefore charged as if it never did. Out-of-sample pricing uses the real step (§6.1).
- **Expediting prices in bad worlds** (D-055): the surge is a simulated rule, one uniform multiplier per route, paid by an option when the ocean option on its own route and departure runs past its bad case. Sell-outs, with no capacity at any price, are not modeled.
- **The late penalty's cap with $g>1$** (D-054): from the first day whose cost passes \$10^7, each further day costs the same. The default linear penalty does not need it.
- **What happens past the ceiling** (D-058): a world past $C$ pays $C$ and nothing else; the termination, the refund and the cover premium are folded into $C$, not modeled one by one. Selling the late robots at a discount, or a line-launch date after which a robot is worth nothing, are not modeled; ψ's high anchor is the scenario for the latter. Once every plan a request can choose would pass $C$, a late day costs nothing more and the model takes the cheapest plan however late it runs: HUM's tight request does so at a 5% or 10% ceiling, at ψ's high anchor and under $g=1.65$, about 99 days late against 25 (A-017). That is how a capped clause works; a seller whose loss runs past $C$ (reputation, follow-on orders) should read the 20% or no-ceiling runs.
- **The re-sourcing premium at a delay cap** (D-059): a quote clipped at its cap stands for a part bought elsewhere, which would cost more: +5–20% for chips in a moderate squeeze (2–20× in a 2021-type crunch), +10–30% for motion and sensing, +25–100% for structure (R-051). It is not charged. On the final plans it would add \$2,122 (HUM), \$1,235 (COB) and \$344 (AMR) per order of 10, 0.2–0.7% of expected cost, below the SAA's 1% resolution (A-017). Across all candidate sites 2.3–5.4% of late quote draws sit on the ordinary cap and 0.3–0.6% on the total cap; a short electronics quote (PCBA, 14–21 days, capped at 45) sits on it in 14–19% of worlds.
- **The Taiwan blockade as a delay** (D-059): in the blockade branch the plan's Taiwan parts are re-sourced, which the model writes as 90–240 extra days at the same price; the lanes from Taiwan keep the quarantine's days. A real buyer would also pay a premium or redesign.
- **Rush customs filing per option** (D-053, call 6): it is priced per option, not per entry, so an entry with two used options pays its \$150 twice.
- **Make times stay fixed** (D-047): no researched spread exists (A-012).
- **Next-flight-out, charter and priority loading:** in the data, not in the model. Next-flight-out and charter are priced per consignment or per flight, and are cheap per day only for a load that fills them; priority loading saves no typical days and only removes rollovers, so it would be a first-stage choice.
- **Event windows at the earliest departure day:** a plan whose shipment leaves much later than its earliest day can be tested against the wrong window (§1).
- **Per-container minimums on premium ocean:** a premium per container is cheap per kg only when the container is full; for a small need it works out close to air. Priced per kg, a small need's premium ocean looks cheaper than it is.
- **Side effects of expediting:** the carrying cost it saves, and the customs-fee change when a shipment moves from ocean to air (no harbor fee, no drayage). Both are small.
- **The other held-back factors** (D-013): still held back. One of them touches expediting: battery air-shipping rules are not modeled, so expediting can move a battery shipment toward air, just as pass 1 can ship batteries by air.

## 12. How this maps to pass 1 and the course

- **First stage:** pass 1 without C9–C12, with C13 and C16 written per tariff state, plus C21–C22.
- **Second stage:** pass 1's C9, C10 and C12 in every world, with the deadline made soft and expediting added.
- **Course pieces used:**
  - LP duality, shadow prices and infeasibility certificates (L5–L7) → optimality and feasibility cuts;
  - linking and big-M (L8–L10) → S2, S3, S5, C21, C22;
  - branch and bound (L17–L18) → the tree that holds the lazy cuts, and the extensive form;
  - min-cost flow (L19) → the dual of each world's timeline;
  - MTZ timing (L20) → S2.
- **Beyond the course (D-002, D-009):** stochastic programming, SAA, Benders decomposition, CVaR, and robust optimization.
- **Change one, change both:** a change to a symbol or rule here is made in P-016 (or the decision that replaces it), the model sketch and the report doc, and logged.
