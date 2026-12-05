# Pass-2 world data: reconciling the tracks (D-049)

**Date:** 2026-12-03. **Tracks:** `wt` (tariff states), `wl` (lane days), `wq` (quote delays), `wx` (expediting and lateness). **Merge:** `network/merge_worlds.py` writes `data/network/inputs/worlds/`.

## Review

| Check | wt | wl | wq | wx |
|---|---|---|---|---|
| Every row labeled, simulated rows with a written reason | yes | yes | yes | yes |
| Part ids exist in `parts.csv` | yes | n/a | yes | n/a |
| Source codes resolve | yes | yes (merge run) | yes | yes |
| Coverage | 6 states, probabilities sum to 1 | every lane in `lanes.csv` | all 62 region × family pairs with a site | all 72 route pairs with a slower mode |
| No downloads or browser use reported | yes | yes | yes | yes |

## Rulings applied in the data

**R1: China's export-control lapse is tied to the tariff states.** The tracks priced the same political event twice, with different odds:
- **wt:** the truce fails, and the US goes to 40% on China (states W4 and W5): 0.15.
- **wq:** China lets its export-control suspension lapse on day 38 (WQ-E01): 0.20, or later in the year (WQ-E01e): 0.12. Together 0.32.

Sampled independently, these would give worlds where Washington and Beijing escalate on their own, as often as not. The ruling ties them:
- the chance of a lapse within the year depends on the tariff state: W0 and W1 0.05, W2 and W3 0.15, W4 and W5 0.90;
- within a lapse, 62.5% happen on day 38 and 37.5% later (wq's own split, 0.20 : 0.12). The two never happen in the same world (`exclusive_group` CN-LAPSE);
- the effects WQ-E01a to E01d and the gallium and germanium ban (WQ-E02) come with either lapse, from its start day. (Corrected 2026-12-04, D-052: the first version tied E01a to E01d to the day-38 lapse only, but wq's note says the later lapse applies them too.)
- **The resulting chance of a lapse is 0.24 within the year.** This sits between the two tracks (0.15 and 0.32). Every value is a simulated best guess, with this reason.

**R2: quote delays combine as in wq.** A site's delay in a world = its own slip (baseline table) + the largest event delay that hits it. Using the largest, not the sum, avoids counting overlapping events twice (wq notes).

**R3: expediting rows are kept whole.** Both the straight-line switch (76 derived rows) and the premium services (31 rows) are kept. Which ones the model uses depends on the formulation change proposed with this data (P-017).

**R5: the Taiwan quarantine is one event.** wq's WQ-E08b (Taiwan makers) and WQ-E08c (chips everywhere) and wl's E18 (Taiwan lanes) describe the same quarantine, each at 0.02. Drawn separately, quotes could be hit without the lanes. Now WQ-E08c and E18 fire with WQ-E08b, on its drawn start day.

**R6: the Taiwan drills count once.** wq's own note says to drop WQ-E08a (drills, 0.85, 0 to 7 days on quotes) if the lane track models drills; wl's E17 does. WQ-E08a stays in the table with `prob` 0 and its track value in `prob_track`.

**R7: the Red Sea re-diversion needs the Suez return.** wl's E06 (0.10) is drawn only in worlds with E05; its marginal is 0.065.

**R8: the US port fees on Chinese ships return with the truce lapse.** wl's E08 (0.25 from day 38) is the US half of the same truce as W4/W5. It is now 0.90 in W4 and W5 and 0.135 in the other states, which keeps wl's 0.25 overall.

**How the event columns read** (both event tables; `network/merge_worlds.py`, comment at `BY_STATE`):
- `prob_by_state`: a root event whose chance depends on the tariff state;
- `exclusive_group`: events of one group never happen together;
- `trigger`, `prob_given_trigger`: the event can happen only after one of its triggers (which may sit in the other table), then with this chance;
- `prob`: always the marginal chance per world; `prob_track` keeps the track's own value; `ruling` names the ruling that changed the row.
- Check (scratch, 400,000 worlds, two seeds): a sampler that reads these columns reproduces every `prob` within sampling noise (largest z about 3 over 42 events). The two China lapses never coincide; the quarantine always hits quotes and lanes together.

**R4 (accepted with P-017 item 5, D-051): event timing.** Lane events are windows of departure days, but a shipment's departure day depends on the plan. If the world's lane days depended on the plan, the worlds would no longer be fixed data, and the Benders cuts and the average-world bound (D-048) would fail. Proposed: test each option's window at a departure day that does not depend on the plan: the origin site's earliest ready day, from a forward pass with the fastest upstream options. The merged tables keep the windows as researched.

**R9 to R13 (2026-12-04, D-052): the data the pass-2 code reads, out of the tracks' notes and into columns.** The code reads no prose. Each is transcribed from the track's notes, labeled simulated unless the source row was derived, and listed in `network/merge_worlds.py`.
- **R9: `known_before_departure` on lane events** (formulation §2, P-017 item 2). Yes for 11 events: blank or rolled sailings (E01, E02, E13), Panama (E04), the Suez routing (E05), port-fee service changes (E08), Mexico blockades and border slowdowns (E15, E16), the Taiwan quarantine (E18), slow steaming (E19), the China–Vietnam border (E21). No for 11 that arise on the way, come at short notice, or mix origin and destination (air backlogs, the re-diversion at sea, European port congestion, the West Coast stoppage, a shutdown, typhoons, Taiwan drills, storms, an air traffic outage). Mixed events are marked no, to stay cautious.
- **R10: how quote events are drawn.** New columns on `quote_events.csv`: `start_day_high` (start drawn uniformly up to it), `start_lag_days` (a triggered event starts at the later of its own start day and its trigger's start plus the lag; 30 days for E01a, the magnet stock makers hold), `delay_draw` (common or per site) and `occurrence` (per world, per site, or one random site). New table `quote_event_hits.csv`: which sites each event hits (regions, a country, parts or families, the share of sites hit, a window of quote due days), first matching row wins.
- **R11: the earthquake or fire event is two.** wq's WQ-E09 holds Japan (0.10) and Taiwan (0.08), drawn separately; the Taiwan half is now WQ-E09t.
- **R12: correlations** in `correlations.csv`: the lane-group factor correlations (0.7 within the transpacific, 0.5 among other ocean groups and between the air groups, 0.2 ocean–air, 0.6 across the Mexico border, 0.3 US truck with Mexico-to-US truck) and the quote copula's loadings (family 0.3, or 0.4 for electronics and silicon; region 0.15). The matrix was checked to be a valid correlation matrix. Same-company links (wq: about 0.6) are left out.
- **R13: expediting per lane** in `expedite_lanes.csv`: each service the model uses, on each lane it applies to, with its extra cost in US\$ per kg over the option's own freight (per container and per truckload at the 10,000 kg `lanes.csv` uses; a share of the air rate times that lane's air rate; team trucking at the miles in wx's notes) and, for the rush customs filing, US\$ per entry. Next-flight-out, charter and priority loading stay in `expedite.csv` only.

**R14 and R15 (2026-12-04, D-053, D-055): two more for the code.**
- **R14: the lane fit in columns** on `lane_spread.csv`: `group` and the shifted-lognormal fit `fit_shift`, `fit_mu`, `fit_sigma`, out of each row's note (D-053 call 1). The merge stops if a note lacks either, a group is not in the lane-group correlations, the fit is more than 0.3 days off P10, P50 or P90, or P10 is less than 1 day above the shift. All 157 rows pass. The sampler draws lane days through all four quantiles (D-055).
- **R15: expediting prices surge in bad worlds,** new table `expedite_surge.csv` (D-055). Each route (origin and destination regions) draws a multiplier uniform in [1.2, 1.5] per world; an option pays it on its premium and switch prices when the ocean option with its source and destination runs past its bad case in that world. Destination levers keep their price. Simulated best guess with its reason written (R-050; WX-3). Per shipment, not per origin (2026-12-04, build ruling): with 3 to 7 ocean lanes per origin, "any of them late" fired in 30 to 64% of HUM worlds; per shipment, 15% of US-bound ocean premium and switch segments are surged in a world. This reverses the first "not applied" item below: the average-world block prices expediting at the lowest price (multiplier 1), which keeps its bound valid.

**R16 to R21 (2026-12-04, D-058, D-059): real worst cases.** Decided by Claude under the user's instruction of 2026-12-04 to tailor every part of the model to the real world. Research: R-051 (supplier delays, `docs/research/pass2-reality/wr-supplier-delay.md`), R-052 (the late penalty, `wp-late-penalty.md`), R-053 (event worst cases, `we-event-worst-cases.md`).
- **R16: quote caps** on `quote_delay.csv`. A late quote stopped nowhere: the slip was a lognormal through P50 and P90, so the 35/120-day rows reached 1,250 days at P99.99 and one draw reached 2,551 (A-014, A-017). Now a site with a quote of Q days stops at min(max, max(floor, 1.5 × Q)) for the ordinary slip and min(max_all, max(floor_all, 2 × Q)) for slip plus events: about a month to the contract's decision point plus a fresh order of about one quote, and events that ran 1 to 3 quote lengths (wr). Maximums (floors), ordinary then with events: electronics and silicon 180 (45) and 270 (90); power, sensing and motion 150 (45) and 270 (60); battery 120 (30) and 180 (60); metals 90 (30) and 180 (60); structure 60 (30) and 120 (60). A draw past its cap sits on it: the part was re-sourced at the cap. wr asked 365 days for chips with events and we a flat 180 for all: 270 is about the worst 2021–22 chip slips, and once the Taiwan blockade is a re-source (R18) no single event needs more than 240.
- **R17: crisis-level P90s.** Thirteen rows had P90s of 109 or 120 days (electronics and silicon on long quotes, EU power, TW motion). Their mean late, given late, equalled Microchip's 2021 crisis estimate, in a baseline with no named event, and overlapped the memory squeeze WQ-E05. Lowered to 90 days (wr; low confidence: no measured days-late data exists).
- **R18: the Taiwan quarantine or blockade is two exclusive branches** (group TW-XS; we section 5). Quarantine WQ-E08b, 0.015, 7/30/90 days: a coast-guard regime active for weeks, with chips still leaving by air; its spillover WQ-E08c, 0/7/30, hits 30% of chip-bearing sites. Blockade WQ-E08d, 0.005: Taiwan supply is lost to the plan, and a buyer re-sources rather than waits a year, so its days are re-source times, 90/150/240; its spillover WQ-E08e, 60/120/240, hits 70%. The lane rows E18 (ocean, 3/10/30) and E18A (air, 1/3/10) fire with either branch.
- **R19: event days re-set to the worst real cases found** (we sections 4 and 6): WQ-E07 reducer crunch 14/30/90; E01 Lunar New Year blank sailings, high 14; E09 West Coast port stoppage 1/5/21; E11 typhoon ocean, high 14; E13 peak-season rolls, high 14; the border slowdown's rail lanes split into E16R, 1/5/12, firing with E16.
- **R20: each lane's worst case,** `max_days` on `lane_spread.csv` = max(P50 + the mode's worst real added days, P99): ocean +60 (the 2021–22 transpacific record), air +14 (a gateway shutdown plus backlog), truck to or from Mexico +7 (a multi-day blockade), other trucks +5, rail +15 (the 2023 crossing closure plus backlog). Base days, and base days plus events, stop there.
- **R21: the late ceiling's anchors** on `lateness.csv` (D-058): `late_cap_share` 0.15 (Orgalime S2012's total including termination; derived) and `sale_price_per_robot` HUM \$100,000, COB \$40,000, AMR \$35,000 (simulated, inside public price ranges).

**Not applied (noted for the code and the report):**
- **Expediting prices that rise in bad worlds** (wx: scale χ by 1.2 to 1.5 where an origin's ocean runs past its bad case). *Since applied as R15 (D-055); the reason it was first left out follows.* That would make the second stage's costs differ by world. The average-world bound in the master needs worlds that differ only in their right-hand sides (D-048), so χ stays fixed. The expected expediting cost is therefore biased low; the report will say so.
- **Weaker links left independent:** the China–Japan magnet squeeze (WQ-E03) and the China lapse (wq: "mildly positive"); the front-loading rolls (E02, E03) and the Section 301 states. Each is small next to R1.
- **Negative switch prices** (US→MX, CN→SEA, SEA→CN): wx floored χ at 0 in the data. The code should drop options with no days saved.
- **Matson's 13 days** include a port switch (Oakland to Long Beach) that the network does not have; P-017 item 3 says how it is used.

## Findings that change the formulation (P-017, accepted 2026-12-04: D-051; now in the formulation)

1. **Start days per entry and event (wt).** Most tariff states hold two or three new duties with different start days (days 112, 202 and 210 in W3). The formulation has one start day per state. Proposed: a promise per customs entry and duty event, $w_{ke}$, with start day $T^{\mathrm{eff}}_{e\xi}$.
2. **Only delay known before shipping can be bought back (wx, wl).** A container already at sea cannot switch to air. Proposed: expediting can buy back the switch days, plus the part of a world's extra lane days known before departure (named events such as blank or rolled sailings, port closures, strikes, canal limits and blockades, to be tagged in `lane_events.csv`), plus 1 to 2 days at the destination. Vessel lateness, exams and dwell cannot be bought back.
3. **Two price segments (wx).** On China and SE Asia to the US, premium ocean buys the first 5 to 13 days at about a twelfth of the straight-line price per day; air buys the rest. Matson's 13 days include landing at Long Beach instead of Oakland, so the code counts the truck leg to the Bay Area in them. Proposed: two expediting variables per option, each with its own bound and price, cheapest first. The cost stays convex, the second stage stays an LP, and the Benders cuts stay valid. Air and truck options gain a small premium segment (express air, team trucking: 1 to 2.5 days).
4. **ψ grid (wx).** Anchors per robot per day: HUM \$46 / \$279 / \$730, COB \$12 / \$97 / \$493, AMR \$11 / \$66 / \$365 (low / middle / high). wx's check suggests the HUM N = 100 plan switches near \$30 per robot-day, so the sweep needs fine steps at the low end.
5. **Event timing (R4 above).** Each lane event's window is tested at a departure day that does not depend on the plan.
