# Pass 1 data: lead times, consigned make times, own-plant assembly (track TM)

**Date:** 2026-12-02 · **Track:** time-assembly · **Refs:** TM-1 … TM-34 in `data/network/staging/research2/sources_time-assembly.csv`

**Output files** (all in `data/network/staging/research2/`):
- `updates_time-assembly.csv`: 3 rows
- `part_values_time-assembly.csv`: 7 rows
- `own_plant.csv`: 16 rows

## Scope

This track serves the formulation's §7 checklist items $Q_i$ (turnkey quotes), $m_j$ (consigned make times), "which makers offer which path", and own-plant assembly cost and time.

Searches covered:
- turnkey lead times for tier 1–3 makers without one: boards, compute, actuators, hands, reducers, frameless motors, lidar, F/T sensors;
- consigned (assembly-only) times for boards, motors, actuators, packs and modules;
- whether EMS firms sell assembly-only;
- Bay Area assembly labor (hours, rates, burden).

It builds on R-019, R-020, `suppliers-motion.md`, `suppliers-electronics-power.md` and `chrome-pass.md`, and doesn't repeat them. The search budget of 25 was used up. Most other reads were direct page fetches, the BLS public API, and SEC EDGAR full-text search.

**Bottom line:** makers rarely publish lead times. For actuators, hands, boards (per maker), lidar and Western F/T sensors, every vendor page found says "request a quote" or "lead time confirmed per order". The hard numbers that do exist are:
- Bay Area wages and benefit load (BLS, primary)
- a few catalog-part makers (Apex, Allient, Neugart)
- quick-turn board shops and battery-pack makers, for assembly-only times

## Findings

### 1. Turnkey lead times

| Part / maker | Value | Evidence | Confidence |
|---|---|---|---|
| **RED-PLAN.APEX-DYNAMICS.TAICHUNG** | **1 week** | Standard products "usually take one week or even three days"; worldwide delivery from Taiwan within a week; popular models from stock (Bits&Chips, 2 Jun 2026, TM-19) | low |
| **MOTOR-CL.ALLIENT.US** | **6 weeks** (4–8) | "Typical lead time for a standard motor could be 4–8 weeks"; customized 8–10; fully custom ~12 (Allient FAQ, 2026, TM-18) | low |
| MOTOR-FL, US (market) | 6 weeks (4–10) | Same Allient FAQ; Allient also sells frameless torque motors. No 2026 figure found for Kollmorgen, Aerotech, TQ-RoboDrive or Celera | low |
| RED-PLAN, US (market) | 0.3 week (2 days); high 6 | Neugart USA: "most orders are ready to ship in as little as 2 days" (2026 page, TM-20), limited to select Economy Line volumes (2024, TM-21). SEW P2.e US-assembled units "as short as six weeks" (Jul 2025, TM-22) | low |
| FT-SENS, CN (market) | 3.5 weeks (3–8) | Link-touch cut its response cycle for customized six-axis sensors to 3–4 weeks "from the traditional six to eight weeks" (Yicai, 17 Jul 2025, TM-25). **2025 figure.** | low |
| SOC, * (Jetson T5000 module) | 24 weeks | Arrow listing for 900-13834-0000-000: no stock, manufacturer lead time 24 weeks (search snippet; listing undated, TM-23). The -0080 SKU is quote-only, 1 unit per order. Same as the 24 weeks already in suppliers.csv | low |

**Compute (Jetson Thor/Orin) through distributors:**
- No dated 2026 distributor lead time could be read: Arrow and Mouser timed out, and DigiKey returned 403.
- NVIDIA retired its LPDDR4 Jetsons (TX2, Xavier). The last-time buy was 1 Jul 2026 and the last shipments are due 15 Jul 2027.
- Orin and Thor (LPDDR5/5X) "are available", but prices are rising sharply (Wccftech, 1 May 2026, TM-24).
- **Keep the 24 weeks.** Memory is the risk: Samsung expects DRAM to be worse in 2027 than in 2026 (same source).

**Boards (PCBA), per maker:** none found.
- Jabil's FY2026 10-K says it "is currently impacted by the global memory component shortage" (TM-13).
- Kimball had open orders of $643M at 30 Jun 2026 against FY2026 sales of $1,431.4M (TM-14). That is 643 / 1,431.4 × 52 ≈ **23 weeks of sales on order**. This is an order-book cover, not a lead time, so it isn't used as a value. It does show that Kimball's order book runs months ahead, in line with the 32.5-week market figure.

**Humanoid actuators and hands: no quote found.**
- Inspire RH56 resellers list the hands as "special order", "On Demand" or backordered, with "lead time confirmed per order" (TM-31).
- Chinese reducer and actuator makers report order books "scheduled through 2027" (Leaderdrive, per TMTPost, 4 Jul 2026, already in suppliers-motion.md).
- **Cross-check:** finished Chinese humanoids had these lead times in Q1 2026 (TM-26):

  | Robot | Lead time |
  |---|---|
  | Unitree G1 | 4–8 weeks |
  | Unitree H1 | 6–12 weeks |
  | Booster T1 | 8–16 weeks |
  | EngineAI SE01 | 10–20 weeks |
  | Fourier GR-2 | 12–24 weeks |

  Figure, Apptronik and 1X sell pilots only.
- So the joints and hands inside Chinese robots reach their builders well within 24 weeks. A 10-unit outside buyer likely waits longer, but no figure was found.

**Harmonic reducers:**
- **HDS:** first-half FY3/2027 (Apr–Sep 2026) orders were ¥50.4B against sales of ¥36.1B. That is a book-to-bill of 1.40, so the backlog is growing (MINKABU snippet, TM-28).
- **No backlog figure, so no lead time derived.** Roland Berger (2026) names "extended lead times for critical components such as harmonic drives and high-torque motors" without a figure (TM-27).
- **HDS capacity:** 220,000 units/month in Japan by Aug 2022, from a 2021 notice (TM-29). That is 2.64M per year, entered as a capacity update, labeled `estimate` because it is ×12 of a 2021 target.

**Lidar:** no current figure found.
- Ouster's "two weeks or less" guarantee covers only the discontinued OS1-16/64. The page is undated and probably from 2019–20 (TM-30), so it isn't used.

### 2. Consigned make times (assembly only, inputs supplied)

| Part | make_weeks | Evidence | Confidence |
|---|---|---|---|
| PCBA, US | **2** (1–3) | Sierra Circuits (Sunnyvale): turns of 7, 10 or 15 days. "Day 0 begins when validation is done or the final consigned components are received, whichever is later" (TM-10). The 10-day turn is read as working days | low |
| PCBA, * | **1** (0.3–1) | "Ready for assembly: about 1 week"; fastest about 2 days; the clock "starts with material readiness" (Best Technology, 25 Aug 2026, TM-11) | low |
| BATT-PACK, * | **5** (4–6) | Li-ion prototypes and pilot packs take 4–6 weeks "pending cell availability" (Epec 2026, TM-15; Large Power Sep 2025, TM-17). Not included: production-and-test set-up of 6–8 weeks, and UN38.3 transport certification of 6–8 weeks + sample lot = 8–10 weeks for a new pack design (TM-16, 2015) | low |
| Motors (winding, assembly) | not found | Contract winders accept customer-supplied laminations (Windtech, TM-34), but publish no times. Allient: a winding change adds ~3–4 weeks to a turnkey quote (TM-18) | — |
| Actuators, modules, compute carrier boards | not found | Box-build pages say lead times are "quoted case by case" | — |

### 3. Which makers sell assembly-only (`offers`)

**No per-maker evidence, so no `offers` rows were written.** What the sources do show:
- **Definition** (IEC Electronics FY2015 10-K, TM-12): consignment is "in which the OEM supplies all materials and the EMS provider supplies labor".
- **Trend** (same 10-K): "OEMs increasingly require EMS providers to provide complete turnkey manufacturing and material handling services, rather than working on a consignment basis". IEC's revenue was "principally derived from turn-key services".
- **Jabil FY2026 10-K:** the only consignment it names is "consigned supplier-managed inventory" (suppliers' stock held at Jabil), not customer-kitted builds (TM-13).
- **Kimball FY2026:** a one-off "consigned inventory sale" in FY2025 (TM-14). Nothing about labor-only builds.
- **Company web pages:** Kimball's and Benchmark's pages mention only turnkey and procurement.
- **Where kitted builds are clearly offered:** quick-turn shops such as Sierra Circuits (TM-10) and Best Technology (TM-11), and contract motor winders (TM-34). None of them is in suppliers.csv.

**Implication:** for the large EMS firms in the table (Foxconn, Jabil, Luxshare, Kimball, Benchmark), "both" is an assumption, and the trend evidence points to turnkey-first. I recommend keeping "both" labeled as an assumption, and running a scenario with consigned turned off for large EMS.

### 4. Own plant, Bay Area

**Wages** (BLS OEWS May 2025, read through the BLS API, TM-1; $/hour):

| Occupation (SOC) | SF–Oakland–Fremont mean (median) | San Jose mean (median) | US mean |
|---|---|---|---|
| Electrical/electronic/electromechanical assemblers (51-2028) | **28.36** (27.11); 4,570 jobs | 27.74 (26.55); 7,320 jobs | 22.92 |
| Misc. assemblers and fabricators (51-2090; holds team assemblers, 51-2092) | 29.59 (28.97) | 27.48 (25.18) | 22.43 |
| Electro-mechanical and mechatronics technicians (17-3024) | **53.87** (52.88); 290 jobs | 41.42 (37.04); 540 jobs | 36.74 |
| Electrical and electronic engineering technicians (17-3023) | 44.47 (43.76) | 45.85 (45.81) | — |
| Inspectors and testers (51-9061) | 32.91 (29.97) | 31.45 (29.14) | — |

**Benefit burden** (BLS ECEC, June 2026, released 9 Sep 2026, TM-2):

| Group | Total compensation | Wages | Benefits | Benefits ÷ wages |
|---|---|---|---|---|
| Manufacturing | $48.62 | $32.50 | $16.12 | **0.496** |
| Production occupations | $37.21 | $25.03 | $12.19 | 0.487 |

- `overhead_share` = 0.496 covers **benefits only**.
- Factory overhead (supervision, QA, facility, depreciation) "can be one to three times the amount of direct labor" (SPIE Press textbook, c. 2012, TM-3, low). It isn't put in the table.
- PMMI's 2026 burdened-rate survey is members-only. Its public summary gives $127/h fully burdened for controls engineers (TM-32).

**Assembly hours and batch time** (the weakest part of this track):
- **Humanoid, Leju/Dongfang line:** 24 assembly stages, one robot per 30 min, 77 inspection points (Fox News, 9 Apr 2026, TM-4). A secondary report gives 2 h per robot on the Roban 2 pilot line, with 41 tests per robot (TM-5).
  - **ROBOT-HUM labor = 48 h (estimate):** 24 stages × 2 h, one worker per stage, pilot-scale. The floor is 24 × 0.5 = 12 h on the volume line.
  - These hours likely include the module builds. Don't add module hours on top.
- **Boston Dynamics:** "about a day to build a robot" (15 Oct 2026, TM-6). So **batch_days = 14** for 10 humanoids (estimate): 10 working days.
- **Humanoid test time:** UBTECH runs >4 h of stress testing per robot (Sep 2026, TM-7). Figure runs a burn-in with >80 functional tests and has >150 workstations at about 1 robot/h (Apr 2026, TM-8).
- **Cobot (Universal Robots, Dec 2020, TM-9):**
  - each joint is tested 19 h before arm assembly;
  - each full arm gets ">three hours of testing" at end of line;
  - fitting the 28 screws of a UR3 joint takes about 4 min.
  - No total hours, so the cobot row is left blank. Test alone for 10 arms is about 30 test-station hours.
- **Unitree (2026 prospectus, per a secondary summary, TM-33):** assembly is mainly manual with outsourced labor, and materials are ~82% of cost. No per-unit figures.
- **AMR:** nothing found.

**Rates used in own_plant.csv:**
- module rows: 51-2028, SF $28.36;
- ROBOT-COB and ROBOT-AMR: 17-3024, SF $53.87 (integration and test work);
- ROBOT-HUM: $28.36 (assembly-dominated).
- **ROBOT-HUM cost** = 48 × 28.36 × 1.496 = **$2,036** (labor and benefits only).

## Reality checks

Peers are the other makers of the same part in suppliers.csv; "median" is over the values already there.

1. **Apex Dynamics planetary, 1 week, vs a peer median of 21 weeks** (peers 8, 8, 21, 21, 21): **21× shorter. Flagged, value kept.**
   - All five peer values are unsourced placeholders ("Chinese catalog 4–12 weeks" and "JP/EU precision in a tight market 16–26 weeks", suppliers-motion.md).
   - Every vendor source found for catalog planetary gearheads gives days to 6 weeks: Apex 3 days–1 week, Neugart US 2 days, SEW 6 weeks.
   - The tight-market evidence applies to harmonic reducers and screws, not servo planetary gearheads.
   - **Suggest replacing the 21-week placeholders for Neugart, Wittenstein and Nidec-Shimpo.**
2. **RED-PLAN US, 0.3 week, vs a median of 21: flagged**, same reasons. It is a best-case claim ("as little as") for select Economy Line volumes. Precision-line units were not quoted, so treat it as a floor.
3. **MOTOR-CL.ALLIENT, 6 weeks, vs a median of 8** (8 ×5, 21 ×3): within 2×. **MOTOR-FL US, 6, vs a median of 8** (8, 8, 8, 21): within 2×.
4. **FT-SENS CN, 3.5 weeks:** no F/T peer has a lead time.
   - Against other sensors in the table it is 4× shorter: IMU (ADI) 15.5, camera (Stereolabs) 14.
   - The gap fits a Chinese maker scaling custom sensors in 2025, against Western catalog parts in the 2026 chip shortage. **Flagged:** a 2025 figure for a maker that isn't in our table.
5. **SOC 24 weeks** equals the existing value. No conflict.
6. **Consigned PCBA, 1–2 weeks, against turnkey 32.5 weeks for the same 9 makers:** 16–33× shorter. Explained:
   - Assembly itself takes days. The turnkey quote is set by buying ICs and memory (25–52 weeks, R-020).
   - On the consigned path the model must still bring chips in at tier 4 with their own long quotes (D-022). The gap is real but not a free lunch.
   - **Against the design placeholder:** the tier-3 make time of 4 weeks is 2–4× longer than these quick-turn sources. The quick-turn class fits a 10-robot pilot, but large EMS firms publish nothing comparable. Flagged, not resolved.
7. **BATT-PACK make, 5 weeks, against the design placeholder of 3 weeks:** 1.7×, within 2×.
   - No pack maker in suppliers.csv has a turnkey quote to compare with.
   - UN38.3 certification (8–10 weeks) can add to the time for a new pack design before it can ship.
8. **HDS capacity, 2.64M/yr, against Leaderdrive 840k and Laifual 778k:** 3.1–3.4× higher. Explained:
   - HDS is the world's largest strain-wave maker, and the figure covers all uses across its Japan plants.
   - It is a 2021 target for Aug 2022. Flagged for its age.
9. **ROBOT-HUM, 48 h, against the 12 h floor (4×):** a pilot of 10 at a new plant runs at pilot pace, not volume pace.
   - **Batch time:** 14 days against the design placeholder of 1 week for the robot step (2×). Explained by the Boston Dynamics figure of "about a day" per robot.
   - **Wages:** Bay Area assemblers are 1.24× the US mean (28.36 / 22.92), and SF technicians 1.47× (53.87 / 36.74). Both within 2×.
   - **SF against San Jose technicians:** they differ by 30% ($53.87 against $41.42). SF has only 290 such jobs, so the estimate is noisy. San Jose is the lower bound.
10. **Existing values that look off** (not changed here):
    - **MOTOR-FL.LEADSHINE:** an 8-week placeholder, while its own notes report a backlog of over 1M units, about 8× its 2025 deliveries. A new buyer likely waits much longer.
    - **LIDAR.HOKUYO, 47 weeks:** from an undated RobotShop banner, while a US distributor says "stock to 2 weeks".
    - **HDS:** orders ran 1.40× sales in Apr–Sep 2026, so the 21-week placeholder may be optimistic.

## Couldn't access

| URL | Problem | What it likely holds |
|---|---|---|
| https://www.arrow.com/en/products/900-13834-0080-000/nvidia | Timeout (twice) | Jetson T5000 stock, lead time, price |
| https://www.mouser.com/ProductDetail/NVIDIA/900-13834-0080-000 | Timeout | Jetson T5000 factory lead time |
| https://www.digikey.com/en/products/result?keywords=jetson%20t5000 | HTTP 403 | Jetson module stock and standard lead time |
| https://www.hds.co.jp/english/ir/achievements/accounts/ and https://www.hds.co.jp/english/ir/data/consolidatedfinancialresults/ | Charts and document lists load by script; no values in text | HDS quarterly bookings, sales and order backlog (gives a lead-time estimate) |
| https://s.minkabu.jp/news/4658984 | HTTP 403 (snippet used) | HDS H1 FY3/2027 orders, sales, possibly backlog |
| https://humanoidalpha.substack.com/p/harmonic-drive-systems-the-reducer | HTTP 404 | HDS lead times and backlog |
| https://www.mckinsey.com/industries/industrials-and-electronics/our-insights/turning-humanoid-supply-chain-constraints-into-billion-dollar-wins | Timeout | Humanoid component lead times and capacity-expansion times |
| https://www.pmmi.org/report/fully-burdened-labor-costs-qs-2026 | Members only | Fully burdened rates for assembly technicians (2026) |
| https://fourweekmba.com/ai-unitree-built-31-748-robots-in-2025-with-13m-of-machinery/ | HTTP 403 (snippet used) | Unitree labor and outsourcing cost per robot |
| https://fabcon.com/articles/?p=833 | HTTP 404 | Electromechanical and box-build lead times |
| https://7pcb.com/PCB-Assembly-Turn-Time | Expired TLS certificate | Consigned vs turnkey assembly turn times |
| https://cellpacksolutions.co.uk/?p=3018 | HTTP 403 | Battery pack production lead time |
| https://www.psyonic.io/faq | HTTP 404 | Ability Hand lead time and price |
| https://www.ipesearch.co.uk/Apex-Dynamics-PFII-series-gearboxes | HTTP 404 | Apex PFII 2–3 week lead time (customer case) |
| https://www.tomshardware.com/maker-stem/nvidia-accelerates-end-of-life-for-some-jetson-ai-processors-due-to-memory-shortages-rampocalypse-sends-older-ddr4-based-modules-to-the-great-scrapheap-in-the-sky | Article body not served (Wccftech used instead) | Jetson EOL and Orin/Thor availability |

## Open gaps

1. **Per-maker turnkey quotes for boards, humanoid actuators and hands.**
   - Still missing for the 9 PCBA makers (all on the 32.5-week market figure), the 14 ACT-ROT/ACT-LIN makers and the 9 hand makers.
   - Nothing is published. These need RFQs or distributor quotes.
2. **Consigned make times for motors, actuators, external modules, compute carrier boards and harnesses.** No source at all. The design placeholders (4 weeks at tier 3, 3 weeks at tiers 1–2) stay synthetic for these.
3. **Own-plant hours:**
   - modules: none;
   - cobot and AMR robot assembly: none;
   - humanoid: one derived estimate;
   - factory overhead beyond benefits: only a 2012 rule of thumb.
4. **`offers` per maker.** Industry evidence leans turnkey-first for large EMS, but no maker states either way.
5. **Other quotes still missing:**
   - lidar (SICK, Hesai, RoboSense, Livox);
   - Western F/T sensors (ATI, Schunk, Robotiq, Bota);
   - frameless motors (Kollmorgen, Aerotech, TQ);
   - HDS backlog. The IR pages need a browser, so a Chrome pass could get them.
