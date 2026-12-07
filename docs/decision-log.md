# Decision Log

Every decision point in the project: what was decided, who decided it, what else was considered, and why. Open items are decisions still to make.

**Status key**
- **Decided (you)**: you made this call
- **Decided (Claude)**: a process call Claude made. Correct it if you disagree.
- **Proposed**: Claude's suggestion, waiting for your OK
- **Open**: not decided yet

Research behind these decisions is in [research-log.md](research-log.md). Entries reference it as R-xxx.

## Summary

| ID | Date | Decision | Status |
|----|------|----------|--------|
| D-001 | 2026-12-02 | Problem domain: robot-parts logistics network | Decided (you) |
| D-002 | 2026-12-02 | Two algorithms: one from the course, one exploratory | Decided (you) |
| D-003 | 2026-12-02 | Goal: meet endpoint demand under each endpoint's own cost/time preferences | Decided (you) |
| D-004 | 2026-12-02 | Represent the whole chain, raw materials to final robot, as one network | Decided (you) |
| D-005 | 2026-12-02 | Keep research and decision logs as markdown in `docs/` | Decided (Claude) |
| P-001 | 2026-12-02 | Use a scoped, realistic-but-synthetic instance | Accepted in part → D-006 (synthetic vs real still open, O-002) |
| D-006 | 2026-12-02 | Scope: 3 robot types, 5 supplier tiers | Decided (you) |
| D-007 | 2026-12-02 | Model the geopolitical environment: tariffs, US-content limits, hidden import costs | Decided (you) |
| D-008 | 2026-12-02 | Keep the model design catalog as a live doc | Decided (Claude) |
| P-002 | 2026-12-02 | The 3 robots: humanoid, collaborative robot arm, autonomous mobile robot | Decided (you): used as the basis for the network sketch |
| P-003 | 2026-12-02 | Tier definitions, 6 regions, all endpoints in the US | Decided (you): tiers and regions used as the basis for the network sketch; endpoint is the Bay Area (D-011) |
| P-004 | 2026-12-02 | Four endpoint profiles (lab, startup, defense contractor, factory integrator) | Not adopted: one buyer only → D-042 |
| P-005 | 2026-12-02 | Objective: deadline per endpoint + shortfall penalty, one central planner | Withdrawn from design doc; objective deferred to modeling passes (D-009, D-010). One-planner assumption kept as proposed |
| P-006 | 2026-12-02 | Build in layers: LP → integer choices → deadlines → scenarios | Deferred to modeling pass 1 (D-009, D-010) |
| P-007 | 2026-12-02 | Origin = maker's country first; path-based origin later | Deferred to the modeling passes (D-009, D-010) |
| P-008 | 2026-12-02 | US-content test at module (Tier 1) level, full trace as comparison | Folded into open question O-008 |
| P-009 | 2026-12-02 | Single snapshot first; scenario analysis for uncertainty | Scenarios kept as a design item; how to solve under them deferred to the modeling passes (D-010) |
| P-010 | 2026-12-02 | Add/defer/leave-out verdicts for 19 unmodeled real-world factors | Decided with changes → D-013 |
| O-001 | 2026-12-02 | Which algorithms did the course cover? | Answered: lecture folder (R-012) |
| O-002 | 2026-12-02 | Real data, synthetic data, or a mix | Decided → D-031, D-032 (a mix: real data where found, a labeled best guess otherwise) |
| O-003 | 2026-12-02 | What the model gets to choose (routes only, or also suppliers/sites) | Design answer in the doc's "What a plan must decide"; modeling deferred (D-010) |
| O-004 | 2026-12-02 | One snapshot or several time periods; fixed or uncertain inputs | Milestone 1 is one order (doc's Time section); modeling deferred (D-010) |
| O-005 | 2026-12-02 | Deliverables, deadline, team | Open |
| O-006 | 2026-12-02 | Arc-based or path-based formulation | Deferred to the modeling passes (D-009) |
| O-007 | 2026-12-02 | Japan, EU and Mexico tariff rates | Decided → D-027 (researched tariff table) |
| D-009 | 2026-12-02 | Model twice: course models first, then the best advanced models | Decided (you) |
| D-010 | 2026-12-02 | Design doc holds design considerations only; modeling suggestions removed | Decided (you) |
| D-011 | 2026-12-02 | Milestone 1: user picks robot type, max deadline, max cost; location defaults to the Bay Area | Decided (you); order size added by D-028 |
| D-012 | 2026-12-02 | Milestone 1 result: visualized network route map | Decided (you) |
| D-013 | 2026-12-02 | 11 factors marked Add now, but not added yet | Decided (you); volume discounts brought in by D-029; lead-time variability by D-047 (pass 2) |
| P-011 | 2026-12-02 | Other result forms for milestone 1 (10 proposed, core set of 8) | Decided (you) → D-014 |
| O-008 | 2026-12-02 | US-content test level, and whether the FCC rule applies to milestone-1 requests | Decided → D-041 |
| O-009 | 2026-12-02 | Which approach for modeling pass 1 (A: LP, B: MILP with timing, C: time-expanded) | Decided (you) → D-015 |
| D-014 | 2026-12-02 | Milestone 1 results: route map + 7 more confirmed; 3 set for later | Decided (you) |
| D-015 | 2026-12-02 | Modeling pass 1 uses approach B: MILP with yes/no choices and timing constraints | Decided (you) |
| D-016 | 2026-12-02 | Pass 1 defaults: cheapest plan within deadline and budget; quantity is a setting (default 10); Python + gurobipy | Decided (Claude); quantity replaced by D-028 |
| D-017 | 2026-12-02 | Next step: research and sketch the network for the 3 robots across the 5 tiers | Decided (you) |
| O-010 | 2026-12-02 | Regions beyond the six: Taiwan, South Korea, Australia; does "EU" include the UK and Switzerland? | Open, to ask |
| D-018 | 2026-12-02 | Network data: 6 linked tables, reference designs, per-robot recipes, labeled estimates | Decided (Claude) |
| P-012 | 2026-12-02 | Data uses the proposed region grouping for now (Taiwan, South Korea, rest of world; UK and Switzerland in Europe) | Proposed, pending O-010 |
| D-019 | 2026-12-02 | Merging choices: brakes and proximity sensors folded in; country-only sites placed; recipes kept despite conflicts | Decided (Claude) |
| O-011 | 2026-12-02 | How to fill the price gaps (steels, power chips, boards, structure, AMR drive parts, assembly) before pass 1 | Open |
| D-020 | 2026-12-02 | Lead times in pass 1: materials (tiers 4–5) ship from stock; tiers 3–0 are made after their inputs arrive | Decided (you); replaced by D-021 and D-022 |
| P-013 | 2026-12-02 | Pass-1 model design (docs/pass1-model-design.md): two paths per maker, value-added cost on the consigned path, placeholder rules, default tariffs and fees, outputs, reality checks, tests | Decided (you) → D-024 |
| D-021 | 2026-12-02 | Each maker can be bought turnkey (it sources its own inputs; full price; ready on its quote) or consigned (we send inputs; we pay for its work; ready after inputs arrive + make time); the model picks | Decided (you) |
| D-022 | 2026-12-02 | Tier-4 parts use their quoted lead time where the research has one; tier 5 and unquoted tier-4 parts ship from stock | Decided (you) |
| D-023 | 2026-12-02 | Working rule: question any result that wins by an implausible margin (artifact or real opportunity?) before reporting it; built into every run as reality checks | Decided (you) |
| D-024 | 2026-12-02 | Pass-1 model design approved | Decided (you) |
| D-025 | 2026-12-02 | Order of work: model skeleton (formulation) first, then research real data, then code | Decided (you) |
| D-026 | 2026-12-02 | How research values enter the tables: staged per track, merged by script, provenance per field, higher confidence wins, inputs/ folder | Decided (Claude) |
| D-027 | 2026-12-02 | Tariffs: researched table replaces the design placeholders; rates combine by program with exclusions; origin is the maker's country | Decided (Claude) |
| O-012 | 2026-12-02 | One part number holds very different products (IMU, SoC, compute, lidar, hands, frame): split them or tag a class per robot? | Resolved → D-035 |
| O-013 | 2026-12-02 | Prices come at different volumes (1-unit retail vs bulk benchmarks): which price basis for a 10-robot pilot? | Resolved → D-028, D-029 |
| D-028 | 2026-12-02 | Order size N is one of your inputs, with robot type, deadline and budget | Decided (you) |
| D-029 | 2026-12-02 | Prices depend on the quantity bought: price breaks inside the model (all-units tiers, minimum orders, setup charges, spares up to a break) | Decided (Claude) |
| D-030 | 2026-12-02 | Own-plant build time grows with the units built; parallel lines are a setting (default 1) | Decided (Claude) |
| D-031 | 2026-12-02 | Label every value: sourced, derived or simulated; per-value list in provenance.csv for the appendix | Decided (you: label all data; Claude: the three labels and how they are set) |
| D-032 | 2026-12-02 | Research round 2: fill every gap, with real data where found and a labeled best guess otherwise; eight parallel tracks | Decided (you: fill everything; Claude: the tracks) |
| D-033 | 2026-12-02 | Fill rules settled at the round-2 merge: which break table a site uses, curves held flat past their ends, an EV-scale point on the pack curve, no synthetic price default, fallback lead and make times by tier | Decided (Claude) |
| D-034 | 2026-12-02 | Reconciling the round-2 tracks: hand weight, drive-unit price per wheel, tariff origins by country, proposed Section 301 rows pending, Hitbot kept at low confidence, TW→US kept at the all-sailings median | Decided (Claude) |
| D-035 | 2026-12-02 | Each robot buys a graded part only in the product classes its reference design accepts (`inputs/required_class.csv`); gaps this opened filled with 5 new sites | Decided (you: tag the required grade; Claude: the class lists and fills) |
| D-036 | 2026-12-02 | Frames can be built in the own plant from bought structural parts; own-plant sites carry the class their recipe builds; per-kg structure and frame prices read per robot set; welded rows at 195.5 kg per AMR | Decided (you: integrate the frame fix; Claude: how) |
| D-037 | 2026-12-02 | Data fix: the 50% Section 232 duty on structure and frames applies by default (the row was mislabeled `alternative`) | Decided (Claude) |
| D-038 | 2026-12-03 | Pass-1 code: rules settled in the code (tiers and Ū, factory-gate conversion, make price by schedule, own-plant setup per batch, C11 not built, pruning, idle charges left out, report need, exit codes, `cost_ranges.csv`); final-review fixes (spares only to used makers: C5b, C6b; reduced costs; exclusion codes; diagnosis rows; error message) | Decided (Claude) |
| D-039 | 2026-12-03 | Solve to the proven best plan: MIP gap 0 instead of Gurobi's default 1e-4 (`--mip-gap` to loosen) | Decided (you: tighten the gap; Claude: how) |
| D-040 | 2026-12-03 | Milestone-1 cases pass (138 checks); every reality-check flag marked artifact or finding; milestone 1 closed. Fix found by the cases: with spares off, a curve schedule keeps its tier starting at the need | Decided (you: wrap up if everything works; Claude: the cases and the fix) |
| P-014 | 2026-12-03 | Break ties between equally cheap plans by the earliest ready day (one extra solve; no cost change) | Accepted → D-043 |
| D-041 | 2026-12-03 | US-content rule: count it at the modules level (the Buy American component test); apply 65% by default to the humanoid and the mobile robot, not the cobot. Resolves O-008; built 2026-12-03 | Decided (you: "US content rule you will decide"; Claude: the call) |
| D-042 | 2026-12-03 | One buyer only: the Bay Area assembler of milestone 1, whose cost/time preference is each request's deadline and budget. The four buyer profiles (P-004) are not modeled | Decided (you) |
| D-043 | 2026-12-03 | Equally cheap plans are broken by the earliest ready day: at the cheapest cost the ready day is minimized, then the cost again at that day (P-014) | Decided (you: tighten the loose ends; Claude: how) |
| D-044 | 2026-12-03 | Loose ends of milestone 1, data: Swiss tariff row; minimum orders and setups for every site the code had filled silently; loader labels for the own plant's minimum, the 15% floor and the 25% markup; each value's written reason in `provenance.csv` | Decided (you: tighten the loose ends; Claude: the values) |
| D-045 | 2026-12-03 | Label shares count each piece of cost under its own label: a duty summed over many parts no longer takes the weakest label of any one of them. Simulated share at N = 10: HUM 31% (was 46%), COB 50% (60%), AMR 75% (77%); no plan changes | Decided (Claude: a reporting fault found while updating the report, A-009) |
| P-015 | 2026-12-03 | Pass 2: a two-stage stochastic MILP (pass 1's choices now; each world's timeline, expediting and days late after), solved by SAA around multi-cut branch-and-Benders-cut in gurobipy. Compared with the extensive form (course algorithm and check) and an adjustable-robust deadline model. Hinges on bringing in lead-time variability (D-013) | Accepted → D-046, D-047 |
| D-046 | 2026-12-03 | Pass-2 approach as proposed in P-015: a two-stage stochastic MILP solved by SAA around multi-cut branch-and-Benders-cut, compared with the extensive form and an adjustable-robust deadline model | Decided (you) |
| D-047 | 2026-12-03 | Lead-time variability comes into pass 2: lane days and supplier quotes vary by world. Pass 1 stays on typical days | Decided (you) |
| P-016 | 2026-12-03 | Pass-2 formulation (`docs/pass2-formulation.md`): defaults for your open calls (deadline as a penalty per day late, duty by entry date, average cost) and Claude's modeling calls (continuous expediting priced on the need, bond per tariff state, promise kept in every sampled world, average world per tariff state in the master) | Accepted → D-048 |
| D-048 | 2026-12-03 | Pass-2 formulation approved with its defaults: deadline as a penalty per day late (swept), duty by entry date, average cost; Claude's modeling calls as listed in P-016. World data research starts | Decided (you) |
| D-049 | 2026-12-03 | Pass-2 world data assembled from four research tracks into `data/network/inputs/worlds/` (8 tables, 141 sources, every value labeled), with rulings R1–R3 and R5–R8 that tie linked events together (China's export-control lapse tied to the tariff states: 0.24 within the year) | Decided (Claude: reconciling the tracks) |
| O-014 | 2026-12-03 | Pass 1's ocean `days_typ` are planned schedules, about the 15th to 21st percentile of real transit; the median shipment takes 3 to 5.5 days longer. Keep pass 1 as it is, or re-base it? | Decided (you) → D-050: keep pass 1 |
| P-017 | 2026-12-03 | Pass-2 formulation changes the world data ask for: a start day per duty event; buy back only delay known before shipping; two expediting price segments; the ψ grid; event timing at a departure day that does not depend on the plan | Accepted → D-051 |
| D-050 | 2026-12-04 | Pass 1 keeps its ocean days as planned schedules (O-014, option a). Its docs say so; pass 2 shows what the optimism costs | Decided (you) |
| D-051 | 2026-12-04 | P-017 accepted: start day per duty event, buy back only delay known before departure, expediting in price segments, the ψ grid, event timing at a plan-free departure day. Written into the formulation; pass-2 code may start | Decided (you) |
| D-052 | 2026-12-04 | World data made machine-readable for the pass-2 code (rulings R9–R13): lane events known before departure; quote-event draw rules and hit table; correlations table; expediting per lane in US$ per kg. R1 corrected: China's later lapse brings the same effects as the day-38 one (E01a–E01d: 0.24, was 0.15) | Decided (Claude: data assembly) |
| P-018 | 2026-12-04 | Pass-2 code plan (`docs/superpowers/plans/2026-12-04-pass2-model.md`): 15 tasks, reusing pass 1 through one `stage1` switch on its model (pass-1 results unchanged), and 14 calls the formulation leaves open (lane groups and fits as columns, service roles, quote copula, rush filing per option, ψ anchors × N, worlds per state, hard promise rows past ψ^p 1e8, robust bad cases, out-of-sample duty step, reality-check thresholds, the real runs, the reproduction set) | Accepted → D-053 |
| D-053 | 2026-12-04 | P-018 accepted: the pass-2 code plan and its 14 calls; built natively in this session (Native execution), with one fresh review at the end | Decided (you) |
| D-054 | 2026-12-04 | The late penalty rises with each day: day k costs ψ·g^(k−1), g = 1.65 from your example (1 day 20 → 10 days about 4,570). Written as one-day LP pieces with rising prices; each day's cost capped at $10 million for numerical safety. Linear (g = 1) kept as a comparison | Decided (you: the shape; Claude: g from your example, the cap) |
| D-055 | 2026-12-04 | Distributions where pass 2 still used an average or a loose fit (A-012): expediting prices surge ×1.2–1.5 in worlds where an origin's ocean lanes run late (P-017's "not adopted" reversed; the average-world block priced at the lowest price keeps the bound); lane days follow all four researched quantiles; out-of-sample intervals also by bootstrap. Kept as averages because exact (linear): carrying, duty, freight. Kept fixed: make times (D-047, no researched spread) | Decided (you: the direction; Claude: where) |
| D-056 | 2026-12-04 | SAA runs use S = 100 worlds per replication, solved as the extensive form: the largest pilot S that solved to optimal in under 300 s for every robot (A-015). A run asked to use Benders switches to the extensive form when its cuts would carry coefficients above 10⁹, where the pilot saw Benders close above the true optimum ($300.3M against $210.5M); at growth 1.65 that is every real run | Decided (Claude: within the plan's rule; raising S is yours) |
| D-057 | 2026-12-04 | Final review of the pass-2 code: the SAA gap prices both bounds under the model's own duty rule, and the real duty step's cost is reported beside it as the number to plan around; out-of-sample pricing no longer charges kept promises and honors `--duty-mode every_import`; Benders runs only up to a cut scale of 4 × 10⁸, where it was checked; runs say why no plan fits (budget or deadline, and which states need a promise) and flag a budget met only on paper | Decided (Claude: rulings in the plan's fix pass; three spec questions are yours, A-016) |
| D-058 | 2026-12-04 | A linear late penalty, ψ per day, up to a ceiling of 15% of the order's value (13 of 14 real contracts charge a flat rate, and all cap it); the rising penalty stays as `--growth 1.65`; 5%, 10%, 20% and no ceiling as sensitivities | Decided (Claude, under your instruction of 2026-12-04) |
| D-059 | 2026-12-04 | Every delay stops at the worst real case found: supplier slips capped per family (270 days at most, about the worst 2021–22 chip slip), lanes at P50 plus the mode's worst real added days; crisis-level P90s lowered to 90 days; Taiwan quarantine and blockade split | Decided (Claude, under your instruction of 2026-12-04) |
| D-060 | 2026-12-05 | The open calls after A-016: S stays 100; with hard promise rows the SAA gap is read as a comparison; the robust model checks the budget at the mean duty; no hard row for a budget met only on paper | Decided (Claude, under your instruction of 2026-12-04) |
| D-061 | 2026-12-05 | The SAA upper bound is priced on worlds apart from those that chose the plan, and a replication stopped by the time limit is named | Decided (Claude, under your instruction of 2026-12-04) |
| D-062 | 2026-12-05 | A flow whose binary is off (left by the solver's integrality tolerance) is dropped from the plan and reported | Decided (Claude, under your instruction of 2026-12-04) |
| D-063 | 2026-12-05 | HUM's order of 100 runs as the extensive form at S = 50, each solve stopped at a 1% MIP gap; its ψ sweep at S = 25 | Decided (Claude, under your instruction of 2026-12-04) |
| D-064 | 2026-12-05 | The extensive form prices each world as its own LP at the rounded plan, as Benders does; a promise missed by under 10⁻⁹ days is kept | Decided (Claude, under your instruction of 2026-12-04) |
| D-065 | 2026-12-05 | A replication stopped at a MIP gap above zero adds its proven bound, not its value, to the SAA lower bound (HUM's order of 100) | Decided (Claude, under your instruction of 2026-12-04) |
| D-066 | 2026-12-05 | The project report is a typeset PDF built by `report/build_report.py`: 4 pages of body, an appendix, seven figures drawn for their one idea, and every limit stated; the Claude Doc draft is kept as a draft | Decided (you): the typeset format; the layout calls are Claude's |
| D-067 | 2026-12-05 | A LaTeX edition of the report, typeset by Tectonic as a two-column paper (`report/latex/`): same text, numbers and figures as D-066's PDF, with numbered sections, equations and references; which PDF to keep is yours | Decided (you): try LaTeX, Tectonic via Homebrew; the layout calls are Claude's |
| D-068 | 2026-12-05 | The LaTeX paper is rewritten as an academic paper for a reader who did not do the work, and becomes the report of record: pass 1 and pass 2 are called Model 1 and Model 2, the data section explains its three labels and states the limitation, the results open with both models' optimal plans and their cost (Table 2) and a route map of the two humanoid plans (Figure 2), and the findings follow as side notes. The HTML edition (D-066) is frozen | Decided (you): the names, the tone, the data and results structure, the route map and its scope; the rest is Claude's |
| D-069 | 2026-12-05 | For the presentation: a scrolling web page (`report/talk/`, published as a private artifact) in place of slides; the code, data, results and paper in a private GitHub repository; the data tables in one Excel workbook (`data/robot-parts-network-data.xlsx`) | Decided (you): a scrolling page with motion instead of a PowerPoint, the GitHub upload, the data file; the rest is Claude's |
| D-070 | 2026-12-05 | The presentation page is rebuilt as a website: one continuous page in the paper's order with plain section titles, no full-height slides or dividing lines, a robotics theme (dark, with a light mode), and a line-drawn humanoid as the opening figure | Decided (you): a website and not slides, plain titles, model types as bullets without lecture numbers, a robotic and futuristic yet academic theme; the design is Claude's ("I'll trust your taste") |
| D-071 | 2026-12-05 | The web page is refitted for presenting: every part fits one computer screen with a balanced figure and a few bullets, figures gain buttons to click through while speaking (plan views, a part picker on the robot drawing, tariff plans, late-cost ranges), and the spoken words move to a speaker script (`report/talk/script.md`) | Decided (you): one screen per part, less text, bullets or visuals or interactions, and a script; the layout and the choice of interactions are Claude's |
| D-072 | 2026-12-05 | The project has five authors: Zelin Zhao, Hanao Zheng, Hong Hang, Zexi Xie and Chenglin Yang, named on the paper, the web page, the earlier HTML edition and the README | Decided (you): add the four names; the order (Zelin Zhao first, then the order you gave) is Claude's |
| D-073 | 2026-12-05 | The talk is 7 minutes: the speaker script is rewritten to about 890 spoken words with a running clock per screen; the page is unchanged | Decided (you): about 7 minutes; what was shortened is Claude's |
| D-074 | 2026-12-05 | The Problem screen separates decisions from inputs: the figure's rows are "Decisions" and "Inputs", and it states that lead times, transit days and duty rates are known values in Model 1 and uncertain in Model 2 | Decided (you): "can change later" was confusing, since change is Model 2's subject; the rewording is Claude's |
| D-075 | 2026-12-05 | The finding on planning for the average scenario (the value of the stochastic solution: 0.7% to 17.1%) is removed from the paper, the web page and the speaker script; the runs stay in `results/` | Decided (you): "This finding is too confusing. Delete it"; the replacement key result and conclusion card are Claude's |
| D-076 | 2026-12-05 | The paper's appendix states both models in full (sets, parameters, variables, objective, every constraint), each constraint explained, numbered as in the code (C1–C20, C13′, C16′, C21–C22, S1–S6) | Decided (you): "can I have the full goal to optimize and constraints, and have them explain in the appendix"; layout and wording are Claude's |
| D-077 | 2026-12-05 | Timing is explained as an assembly tree, not a tour, in the paper's body and appendix; Model 2 presents the model before the real-world uncertainty, in the paper and on the web page | Decided (you): "the construction of a robot is somewhat different to the net traveling problem"; "acknowledge our modeling before our acknowledgement of the real-world situation" |
| D-078 | 2026-12-05 | Web screens 3 and 4.1 show each model's formula with every part labelled; the ready-day example and the two-stage diagram leave the page to make room | Decided (you): "can we have the model formula, please? With parts labeled"; dropping the two diagrams is Claude's |
| D-079 | 2026-12-05 | Web screen 2 becomes "Optimization problem": objective, decision variables, constraints, parameters; "sourcing plan" is defined once, as the name of a solution | Decided (you): "what the hell is a plan decides for every part? ... Can we have something more professional and accurate?"; the wording is Claude's |
| D-080 | 2026-12-05 | The web page is rebuilt for a listening audience: each screen shows a plain title, one sentence and its figure; all explanation moves to the speaker script; one plain vocabulary throughout; checked by a reader who knows nothing about the project | Decided (you): "please don't be too text-heavy ... Just tell me what to say in the script"; the wording and the reader test are Claude's |
| D-081 | 2026-12-05 | The web page shows ideas as pictures and blocks instead of words: an assembly tree with a known/uncertain switch, technique and change blocks with pop-ups, switchable spreads, hover sources, per-model scorecard, a blueprint that swaps suppliers, a schedule with a delay slider | Decided (you): "reduce words, but change it to visualizing representations"; the designs, the Gantt over a separate tree for 6.3, and the data draws are Claude's |
| D-082 | 2026-12-05 | The paper is revised from a reader test (R-055): one name per thing (supplier), every term defined at first use, Table 2 and the map moved to the Results, the main comparison explained in two steps, self-contained limitations, appendix tables introduced; a second reader's findings applied (R-056); body kept at four pages | Decided (you): "apply it and keep style: professional, academic, and reading-friendly"; the wording, the cuts and what moved to the appendix are Claude's |
| D-083 | 2026-12-06 | The talk page's decision screen shows all three robots' assembly trees, and a new screen 2.1 shows the real-world factors: one part's landed cost (duties, customs fees, shipping) and the 22 factors screened, as blocks with pop-ups | Decided (you): "where are the three types of robot? ... Add them"; "add another section under decision, like 2.1, ... real-world factor acknowledgement"; the designs and the choice of part are Claude's |
| D-084 | 2026-12-06 | The talk page's results screens 6.1 to 6.5 get a robot switch (Humanoid, Collaborative arm, Mobile robot); each screen redraws both plans for the chosen robot's order of ten | Decided (you): "I thought we have three types of robot ... Can I add another button here to switch between robots types"; the designs and wording are Claude's |
| D-085 | 2026-12-06 | The robot switch extends to 4.2 (what can go wrong), 7.1 (cost of speed) and 7.2 (cost of a late day); one switch drives 4.2 to 7.2 | Decided (you): "Yes, add it"; the choice of inputs per robot and the designs are Claude's |

---

## D-001 · Problem domain: robot-parts logistics network
**Status:** Decided (you) · 2026-12-02

The project optimizes the logistics network that moves robot parts: raw materials → robot components (e.g. motors, the "robot engine") → labs, small shops and small companies that assemble parts or more complete sub-assemblies → further assemblers → final robots. Parts and their inputs are sourced across the US and abroad (e.g. China).

**Why (your reasoning):** the problem is naturally a network. It is large, demand is diverse across many robot types, and sourcing is global.

**Supporting research:** R-001 (it's a recognized problem class), R-003 (real 2026 robot supply chain structure).

---

## D-002 · Two algorithms: one from the course, one exploratory
**Status:** Decided (you) · 2026-12-02

1. An optimization algorithm taught in the course lessons (the assignment requires it).
2. An exploratory algorithm, which may come from outside the course.

**Follow-on:** which course algorithm(s) are allowed is still open (O-001). R-005 lists candidates for the exploratory track.

---

## D-003 · Goal: meet endpoint demand under each endpoint's own preferences
**Status:** Decided (you) · 2026-12-02

Endpoints are where final robots are assembled (labs or companies). The objective is to satisfy their demand. Each endpoint may value things differently: for example, all parts by a deadline, or lowest cost with less weight on time. The model must support these differing preferences.

**Supporting research:** R-004 (weighted sum vs ε-constraint / deadline; Pareto curves).

---

## D-004 · Represent the whole chain as one network
**Status:** Decided (you) · 2026-12-02

Label every participant from raw material to complete robot as a node in one network, then solve for the goal.

**Note from research (A-001):** assembly nodes combine several inputs into one output (bill of materials), so the network is not a plain flow network. This affects which algorithms apply directly. See O-001.

---

## D-005 · Keep research and decision logs as markdown in `docs/`
**Status:** Decided (Claude) · 2026-12-02

You asked for every piece of research and every decision point to be logged. They go in two files:
- `docs/research-log.md`: numbered entries (R-xxx) with the question, search, findings, confidence, implications and sources. Analysis entries (A-xxx) hold reasoning that isn't from a source.
- `docs/decision-log.md` (this file): numbered decisions (D-xxx), proposals (P-xxx) and open questions (O-xxx).

**Alternatives considered:** one combined log (harder to scan for decisions); a doc tool outside the project folder (splits the record from the project). Plain markdown in the project is easy to read, edit and hand in.

---

## P-001 · Use a scoped, realistic-but-synthetic instance
**Status:** Proposed · 2026-12-02

**Proposal:** rather than "all robots, all parts, worldwide", build one instance we can actually populate and solve:
- 2–3 robot types (e.g. a humanoid, a robot arm, a mobile base)
- about 4–5 tiers: raw materials → components → sub-assemblies (actuators, battery packs, hands, compute) → final assembly
- tens to low hundreds of nodes, with suppliers in US / China / Japan / EU
- a handful of endpoints with different cost/time preferences
- costs, lead times and sourcing shares grounded in R-003; structure checked against the Willems dataset (R-002) if it turns out usable

**Why:** real robot supply chain data is mostly proprietary, and an unbounded network can't be filled with numbers or compared fairly across two algorithms.

**Alternatives:** use a Willems real-world chain directly (real, but not robots); fully invented numbers (easy, but weak "real-world" claim).

**Waiting on:** O-001 and O-002.

---

## O-001 · Which algorithms did the course cover?
**Status:** Answered 2026-12-02. You attached the lecture folder (24 PDFs); summary in R-012.

**Why it matters:** it determines how the network has to be formulated. For example, plain network-flow algorithms can't handle assembly nodes directly, while LP/MILP can (A-001). The exploratory method should then be compared against the course method on the same instance.

---

## O-002 · Real data, synthetic data, or a mix
**Status:** Decided → D-031, D-032 (2026-12-02): real data where found, a labeled best guess otherwise, every value labeled sourced, derived or simulated. Summary row brought up to date 2026-12-03.

Options so far: the Willems real-world dataset (R-002), robot-specific figures from industry reporting (R-003), or synthetic numbers. P-001 proposes a mix.

---

## O-003 · What the model gets to choose
**Status:** Open

Only how much flows along each link (routing and quantities)? Or also which suppliers or assembly sites to use (yes/no choices)? Yes/no choices make it a mixed-integer problem.

---

## O-004 · One snapshot or several time periods; fixed or uncertain inputs
**Status:** Open

Single period with known demand and lead times is simplest. Multiple periods, or uncertainty (demand swings, tariffs, disruptions), is more realistic and harder.

---

## O-005 · Deliverables, deadline, team
**Status:** Open

What has to be handed in (report, code, presentation), when, and by how many people. This sets how ambitious the scope can be.

---

## D-006 · Scope: 3 robot types, 5 supplier tiers
**Status:** Decided (you) · 2026-12-02

You agreed with the smaller scope (P-001) and set it at **3 robot types** and **5 tiers of suppliers**. Which three robots and how the tiers are defined are proposed in P-002 and P-003.

---

## D-007 · Model the geopolitical environment
**Status:** Decided (you) · 2026-12-02

The model must include:
- **Tariffs**, as a measurable cost
- **US-content limits**, e.g. a minimum % of parts that must be produced in the US
- **Implicit (hidden) costs of importing**

**Supporting research:** R-006 (tariffs), R-007 (US-content rules), R-008 (rare-earth export controls, added as a related supply limit), R-009 (hidden import costs), R-010 (how models handle these), A-002 (implications).

---

## D-008 · Keep the model design catalog as a live doc
**Status:** Decided (Claude) · 2026-12-02

You asked to list every design element of the model "into a doc". It lives here: [Robot-Parts Logistics Optimization: Model Design Catalog](https://claude.ai/artifact/BY7Aysdqg9TF5u5SQ2e6jA).

**Why a live doc and not another markdown file:** you can comment on any line and edit in place, and it exports to Word, PDF, Markdown or Google Docs for hand-in. The research and decision logs stay here in `docs/`, as the trail behind the doc.

**Alternative:** `docs/model-design.md` in the project folder. Easy to switch if you prefer files only.

---

## P-002 · The 3 robots: humanoid, collaborative robot arm, autonomous mobile robot
**Status:** Decided (you) · 2026-12-02. You asked to build the network "based from the robot type and the tiers we discussed".

**Why these three:** they share parts (actuators, compute, batteries) but have different recipes, so shared suppliers matter. They also fall on different sides of the FCC rule (R-007): humanoids and mobile robots are covered, fixed arms are exempt.

---

## P-003 · Tier definitions, regions, endpoint location
**Status:** Decided (you) for tiers and regions · 2026-12-02. You asked to build the network from "the tiers we discussed". The endpoint is narrowed to the Bay Area by D-011.

- Tier 5 raw materials (rare-earth oxides, steel, aluminum, copper, lithium, silicon)
- Tier 4 processed materials (magnets, castings and forgings, battery cells, chips)
- Tier 3 components (motors, reducers, encoders, torque sensors, cameras and lidar, circuit boards)
- Tier 2 sub-assemblies (joint actuators, battery packs, hands and grippers, compute units)
- Tier 1 modules (arms, legs, torso, mobile base, sensor head)
- Endpoints: final robot assembly (labs and companies)

**Regions:** US, Mexico, China, Japan, EU, Southeast Asia. **Endpoints:** all in the US, so only the US border is taxed at first.

**Why:** matches the robot supply-chain structure in R-003, and keeps the instance at tens to low hundreds of nodes.

---

## P-004 · Four endpoint profiles
**Status:** Proposed · 2026-12-02 · not adopted 2026-12-03: one buyer only (D-042)

| Endpoint | Builds | Priority | Rules |
|---|---|---|---|
| University lab | Humanoid | Cost first | None for small research imports |
| Robotics startup | Mobile robot | Deadline first | FCC US-content rule |
| Defense contractor | Humanoid | Deadline + compliance | FCC rule + no China-linked suppliers |
| Factory integrator | Robot arm | Cost first | None |

**Why:** each geopolitical rule bites somewhere, and the profiles cover the "different sorts of demands" you described.

---

## P-005 · Objective: deadline per endpoint + shortfall penalty, one central planner
**Status:** Proposed · 2026-12-02

Minimize total cost subject to each endpoint's deadline (ε-constraint), with a penalty for unmet demand so the model always solves. Sweep deadlines to get cost-versus-time curves. **Alternatives:** weighted sum (one solve, weights hard to pick); endpoints competing for suppliers (a game, possibly an exploratory extension). Research: R-004.

---

## P-006 · Build the model in layers
**Status:** Proposed · 2026-12-02

1. LP: flows, recipes, linear costs, fixed-rate tariffs, US-content floor
2. Add integer choices: supplier and lane selection, fixed costs, dual sourcing
3. Add deadlines with lane choice (big-M)
4. Add scenarios (stochastic)

**Why:** each layer is a working checkpoint and a fair comparison point for the two algorithms.

---

## P-007 · Origin = maker's country first; path-based origin later
**Status:** Proposed · 2026-12-02

Rules of origin depend on the whole sourcing path (R-010). Start by treating each assembly as a change of origin, then move to the path-based formulation (Ohmori et al. 2019) if the course and time allow. Linked to O-006.

---

## P-008 · US-content test at module level; full trace as comparison
**Status:** Proposed · 2026-12-02

Apply the >65% test the way the rule does, to the parts built directly into the robot (Tier 1 modules). Separately trace content through all five tiers, to show how much foreign content sits inside "US-made" modules. The Buy American component definition (48 CFR 25.101) is still to be checked.

---

## P-009 · Single snapshot first; scenario analysis for uncertainty
**Status:** Proposed · 2026-12-02

One build batch per endpoint, with known inputs. Uncertainty is handled by solving named scenarios with dated triggers (rare-earth controls return 10 Jan 2027, robotics Section 232 update 26 Apr 2027, 1260H component bar 30 Jun 2027, metal duty rises 1 Jan 2028, content threshold rises 2029). A two-stage stochastic version is an option later.

---

## O-006 · Arc-based or path-based formulation
**Status:** Open · 2026-12-02

Arc-based: a flow per lane per part. Smaller, but origin and slowest-input time need extra variables. Path-based: a flow per complete sourcing path. Origin, content and delivery time are precomputed and the model stays linear, but the number of paths explodes and needs column generation. Depends on O-001.

---

## O-007 · Japan, EU and Mexico tariff rates
**Status:** Decided → D-027 (2026-12-02): the researched tariff table covers Japan, the EU and Mexico. Summary row brought up to date 2026-12-03.

Not found in the pages read (R-006). Next: the US tariff schedule (HTS) for the relevant part codes, plus the current status of post-IEEPA deals.

---

## P-010 · Verdicts for 19 real-world factors not yet modeled
**Status:** Proposed · 2026-12-02

You asked which real-world considerations are missing and whether each matters or is noise. The full table, with an impact rating and a verdict per factor, is in the design catalog's section *Not yet modeled: what matters and what is noise*. The Impact and Verdict columns are dropdowns, so you can change any call there.

- **Add now (9):** Mexico's duties on Chinese inputs; UFLPA forced-labor ban; realistic US capacity; lead-time variability; Section 232 chip tariff; 45X battery credit; battery air-shipping rules; yield/defect rates; US export controls on chips to China.
- **Add later (2):** volume discounts and container fill; supplier qualification and switching.
- **Scenario or data check (4):** critical-minerals tariff or price floor; anti-dumping and countervailing duties; demand swings; exchange rates.
- **Leave out (4):** FTZs and drawback; income tax and transfer pricing; carbon/ESG; IP, political and labor factors.

**Test used:** include a factor only if it differs between the options the model chooses among and is big enough to flip a choice or make a plan illegal.

**Effect on other items:** P-003 (only the US border taxed) would change, because lanes into Mexico would also be taxed. P-007 / O-006: Mexico's duties and UFLPA are both path-dependent, which strengthens the case for path-based origin tracking.

**Research:** R-011, A-003.

---

## D-009 · Model twice: course models first, then the best advanced models
**Status:** Decided (you) · 2026-12-02

**Decision:** the network will be modeled in two separate passes.
1. **Pass 1** uses only the models covered in the course (the lecture folder you attached). The applications can be more complex than the lecture examples.
2. **Pass 2** explores more complex methods and the best optimization models available, beyond the course.

**Effect:** this lines up with D-002 (one course algorithm, one exploratory). The open formulation questions (P-006, P-007, O-006) are answered separately in each pass, not in the design doc.

## D-010 · Design doc holds design considerations only
**Status:** Decided (you) · 2026-12-02

**Decision:** remove the modeling suggestions from the design catalog and keep only design considerations, so the high-level design isn't constrained by any one model.

**What was removed or reworded in the doc:**
- Formulas in Assembly, Time, Tariffs and US-content.
- "Linear?" columns in Direct costs and Capacity.
- The objective-methods table and "deadline + shortfall penalty" (now *Buyer preferences*).
- The "Ways to handle uncertainty" table.
- The variables table, model layers and the arc-vs-path formulation table. *What the model decides* became *What a plan must decide*.
- The "How to add it" column in *Not yet modeled*.
- Modeling rows in the decision-status table.

**What stayed:** each consideration's facts, why it matters, and what is still open. The full modeling trail stays here in the decision log (P-005 to P-009, O-006), marked deferred.

**Alternatives considered:** keeping modeling notes in a separate "Modeling notes" section of the doc. Not done, because you asked for a design-only doc. The notes are not lost: they are in this log and the research log.

## D-011 · Milestone 1 scope
**Status:** Decided (you) · 2026-12-02

**Decision:** in the first milestone the user picks:
- one of the 3 robot types,
- a maximum deadline,
- a maximum cost.

The location defaults to the Bay Area. The algorithm then returns a plan, with results in several forms.

**Amended by D-028:** the user also picks the order size N.

**Effect:**
- Milestone 1 has one buyer, so the four buyer profiles (P-004) move to later milestones.
- Final assembly is in the Bay Area, which narrows P-003's "all endpoints in the US".
- The budget and the deadline are limits a plan must meet; they now appear in the doc's *Capacity and other limits*.

**Claude's call, flagged in the doc:** "max cost" is read as the total landed cost, including tariffs and import costs. Correct this if you meant something else.

## D-012 · Milestone 1 result: visualized network route map
**Status:** Decided (you) · 2026-12-02

The confirmed result form is a visualized route through the network: which suppliers, lanes and modes the plan uses, from raw materials to the Bay Area build. Other forms are proposed in P-011.

## D-013 · 11 factors marked Add now, but not added yet
**Status:** Decided (you) · 2026-12-02

You set the verdict dropdowns in *Not yet modeled* (resolves P-010):
- **Add now: 11.** These are the 9 Claude proposed, plus the 2 Claude proposed as "Add later": volume discounts and container fill, and supplier qualification and switching.
- **Scenario or data check: 4.**
- **Leave out: 4.**

You also said not to add them yet. They are recorded and will be brought into the modeling passes later.

**Since then:** volume discounts came in with order size (D-029). Lead-time variability comes into pass 2 (D-047). Container fill and the other 9 are still held back.

## P-011 · Other result forms for milestone 1
**Status:** Proposed · 2026-12-02

Proposed alongside the route map (D-012). The full table, with "for the academic report" and "for business insight" columns and a status dropdown per row, is in the doc's *Milestone 1* section.

**Core set (first eight):**
1. Route map (confirmed)
2. Sourcing plan: which supplier makes each part, and its country
3. Landed-cost breakdown: product, freight, duty, fees and hidden costs, by part and by tier
4. Delivery timeline: when each part is ready, with the critical path to the deadline
5. Cost-versus-deadline curve: the cheapest plan at each deadline, showing where faster gets expensive
6. What-if values: what one more day, or one more dollar of budget, is worth; which unused options are close to winning (shadow prices and reduced costs)
7. "No plan fits" explanation: which limits clash when the deadline and budget can't both be met
8. Solver report: problem size, run time, optimality gap

**Later:** US-content and risk scorecard, scenario comparison, robot-type comparison.

**Reasoning:** A-004.

## O-008 · US-content test level, and whether the FCC rule applies to milestone-1 requests
**Status:** Decided → D-041 (2026-12-03) · opened 2026-12-02

**Question:** the FCC rule covers humanoids and mobile robots, not fixed arms. Should a milestone-1 request for a humanoid or a mobile robot be held to it by default, or only when the user says the robot will be sold in the US market under FCC authorization? Separately: at what level is US content counted, modules only (P-008) or a full trace to materials?

**Why it matters:** if the rule applies by default, two of the three robot types face a 65% US-content floor. That can make tight deadlines or budgets impossible.

**Evidence from the milestone-1 cases (R-039, 2026-12-03):**
- At the modules level (the sources supplying the robot, own plant counted as US-made), a 65% floor never binds. The US share is already 98.7% (HUM), 100% (COB) and 100% (AMR) at N = 10, so the cost does not move.
- At the full trace (every choice, valued at κ), the base US share is 24.8% (HUM), 55.3% (COB) and 43.7% (AMR). A 65% floor costs +27.0%, +20.1% and +7.3%.
- So the level, not the floor, decides whether the rule costs anything. The question stays open.

## O-009 · Which approach for modeling pass 1
**Status:** Open, asked · 2026-12-02

**Options (A-005):**
- **A.** LP network with recipes.
- **B.** MILP with yes/no supplier, lane and mode choices and timing constraints, solved by branch and bound.
- **C.** Time-expanded network.

**Claude recommends B.** It handles the robot type, deadline and budget faithfully. A comes free as B's LP relaxation, and C can be pass 2's comparison.

**Defaults proposed with B:**
- Minimize landed cost within the deadline and budget, and explain which limits clash when no plan fits.
- Order quantity is a setting (default 10 robots).
- Python + gurobipy.

**Research:** R-012, A-005, [course-models.md](course-models.md).

## D-014 · Milestone 1 results
**Status:** Decided (you) · 2026-12-02

You said you like the proposed result presentations: "note them done". In the doc's Milestone 1 table:
- **Confirmed (8):** route map, sourcing plan, landed-cost breakdown, delivery timeline, cost-versus-deadline curve, what-if values, "no plan fits" explanation, solver report.
- **Not now (3):** US-content and risk scorecard, scenario comparison, robot-type comparison. These are set for later milestones, as proposed (P-011).

## D-015 · Modeling pass 1 uses approach B
**Status:** Decided (you) · 2026-12-02 (resolves O-009)

Pass 1 is a mixed-integer program built only from course pieces (course-models.md):
- min-cost-flow conservation with recipe balances for assembly
- yes/no choices for suppliers, lanes and modes, linked to flows by big-M
- fixed charges
- ready-time constraints in the MTZ style: a node is ready no earlier than each input's arrival
- final ready time ≤ deadline; total landed cost ≤ budget
- solved by branch and bound (Gurobi)

Its LP relaxation (approach A) is reported as the starting bound. The time-expanded network (C) is a candidate comparison for pass 2.

**Alternatives considered:** A (LP only: can't enforce the deadline or one-supplier choices) and C (exact timing, but large and not course material). See A-005.

## D-016 · Pass 1 defaults
**Status:** Decided (Claude) · 2026-12-02. Correct any of these if you disagree.

- **Goal:** the cheapest plan that meets the deadline and the budget. When nothing fits, explain which limits clash. The cost-versus-deadline curve covers "fastest within budget".
- **Order quantity:** a setting, default one pilot batch of 10 robots. *Replaced by D-028: order size is now your input.*
- **Tools:** Python + gurobipy, as in the course.

## D-017 · Next step: research and sketch the network
**Status:** Decided (you) · 2026-12-02

Build the network for the 3 robot types across the 5 tiers and 6 regions:
- what each robot is made of (bill of materials)
- which kinds of suppliers make each part, and in which countries
- the lanes and transport modes that connect them

Then sketch it.

## O-010 · Regions beyond the six
**Status:** Open · 2026-12-02

**Why it came up:** all five research tracks (R-013 to R-017) found large shares outside our six regions:
- **Taiwan:** advanced chips (TSMC 72.5% of foundry), compute integrators, ball screws and linear guides (Hiwin, PMI).
- **South Korea:** battery cells (LGES supplies humanoid makers), electrical steel.
- **Australia:** rare-earth mining (Lynas), lithium, bauxite, iron ore.
- **Switzerland and the UK:** not in the EU, but home to key roller-screw (GSA, Rollvis), motor (maxon) and sensor makers.

**Options:**
- Keep six regions, mapping these countries to "other".
- Add Taiwan and South Korea as regions; widen EU to "Europe" (EU + UK + Switzerland); treat Australia and the other mining countries as raw-material sources only.
- Add all of them as full regions.

The data files store each supplier's country, so the region grouping can change later without redoing the research.

## D-018 · Network data: tables, reference designs and conventions
**Status:** Decided (Claude) · 2026-12-02. Correct any of these if you disagree.

**Where:** `data/network/` (layout in its README). `network/check_network.py` checks the tables against each other; `network/merge_staging.py` merges the extraction tracks.

**Tables:** regions, parts, recipes (bom), supplier sites, lanes, sources. Every number carries a `confidence` label and a `source_ref`.

**Reference designs** (from R-013):
- Humanoid: Optimus Gen 2 class. 14 rotary + 14 linear actuators, 2 hands, 2.3 kWh battery.
- Cobot: UR5e / FANUC CRX-10iA class. 6 joints, control box, pendant.
- AMR: OTTO 600 / MiR250 class. 2 drive units, 2 safety lidars, 1.08 kWh LFP battery.

**Choices made while building:**
- **67 parts over tiers 0–5.**
  - The dexterous hand is a tier-1 module, bought whole or built.
  - Left out: the AMR's top module (it varies by customer) and RV reducers (none in the three reference designs).
- **Recipes are per robot.** The same part can hold different things: a humanoid's battery pack holds NMC cells, an AMR's holds LFP cells. So cells are split into NMC and LFP.
- **Units:** battery packs and cells are per kWh. Frames, structure, harnesses and cables are per kg.
- **Claude's estimates, labeled `estimate`:**
  - which humanoid module holds which actuators (the totals are sourced)
  - material content of components (e.g. 0.12 kg of magnet per frameless motor, which gives the sourced ~3.5 kg per humanoid)
  - tier-4 → tier-5 recipes (e.g. lithium and nickel per kWh)
  - every part's weight
- **Supplier prices, in order of preference:**
  1. the company's own price
  2. a regional market price applied to the company (confidence `low`)
  3. a price derived from a ratio stated in the research (`estimate`)
  4. blank
- **Lane costs per kg,** so modes can be compared:
  - ocean: US$ per 40-ft container ÷ 10,000 kg
  - truck and rail: cost per load ÷ 10,000 kg
  - air: as quoted per kg
- **Own plant:** the Bay Area build site assembles the tier-1 modules and the robots. Its location is a placeholder, and assembly cost and time are not yet estimated (`synthetic`).

## P-012 · Region grouping used in the data for now
**Status:** Proposed, pending O-010 · 2026-12-02

The data follows O-010's middle option:
- Taiwan (`TW`) and South Korea (`KR`) are regions.
- UK, Swiss and Norwegian sites sit in `EU`.
- Australia, Chile, DR Congo, Canada, Israel, India and others go in `ROW` (rest of world).

Each is marked `proposed` in `regions.csv`. Every supplier row keeps its country, so if you choose differently, only the region column changes.

## D-019 · Choices made while merging the network data
**Status:** Decided (Claude) · 2026-12-02. Correct any of these if you disagree.

- **Brakes and proximity sensors are not separate parts.** No maker of either was researched, so a cobot joint's brake and an AMR's wheel brake count as bought with the motor. The AMR's 8 proximity sensors count as bought within its sensor assembly. This is noted on the recipe lines.
- **Rows with only a country got a location.** 76 sites were placed at the company's headquarters, or at a main city of the country when the HQ isn't known. Each is labeled in its notes. Locations only affect the map; lanes are between regions.
- **Recipes kept as they were, despite the conflicts in R-019:** 6 hand motors (Inspire class), about 70 bearings per humanoid, cobot joints bought as modules. Changing them is a design choice for the modeling passes.
- **Network sketch:** a page that draws the tables: https://claude.ai/artifact/JMXjqcVDX2dnXPAAFk2ssS

## O-011 · Filling the price gaps before pass 1
**Status:** Open · 2026-12-02

Pass 1 needs a cost for every option it can choose. Several parts have no price at any site (R-019), and the build site has no assembly cost.

**Options:**
- Fill gaps from the cost shares in the research (e.g. structure 8–12% of a humanoid's cost), labeled `synthetic`.
- Research those parts further, using the user's Chrome where pages are blocked.
- Both: synthetic now, replaced as research comes in.

## D-020 · Lead times in pass 1: materials from stock
**Status:** Decided (you) · 2026-12-02. **Replaced the same day by D-021 and D-022.**

You chose option B ("yes B").
- Tiers 4–5 (processed and raw materials) ship from stock.
- Components, sub-assemblies and modules (tiers 3 → 0) are made after their inputs arrive.
- Materials still set cost, origin and tariffs, but don't drive time.

**Alternatives considered:**
- **A. Full chain back to the mine.** It double-counts quoted lead times, which already include a supplier's own sourcing; few deadlines under about six months would be possible.
- **C. Quoted lead time only.** The simplest, but the deadline can't see a slow maker behind another.

## P-013 · Pass-1 model design
**Status:** Decided (you) → D-024 · 2026-12-02 (revised the same day: see D-021 to D-023)

The full design is in [pass1-model-design.md](pass1-model-design.md). The calls I made in it are listed in its §9. The most important:
- **Value-added cost.** Each maker is paid its price minus its inputs' reference value, so nothing is counted twice.
- **Quoted lead times used as make time.** They are used as is, with a scale setting to test the overstatement above tier 3.
- **Default tariff stack:**
  - Section 301 China 25%
  - forced-labor duty 12.5% China / 10% elsewhere
  - Section 232 metals 15%
  - 2.5% placeholder for other origins
  - 0% Mexico

**Resolves O-011 for now:** placeholder rules fill the price gaps (your call that data collection follows the modeling).

## D-021 · Two ways to buy from a maker: turnkey or consigned
**Status:** Decided (you) · 2026-12-02 (replaces D-020's lead-time stacking)

**Background:**
- A builder check of the first pass-1 design found a problem with stacking quoted lead times on top of input arrival. It counted each maker's own sourcing twice.
- The result was a fastest plan of about 412 days for every robot. It was driven by circuit boards (32.5 weeks) and compute modules (24 weeks).
- I offered three readings of a quote: stack, promised date, or scaled.

**Your idea:** these are really separate paths, each with its own cost and time:
- **Turnkey.** The maker sources its own inputs. We pay its full price, and the part is ready on its quote. We send nothing.
- **Consigned.** We buy the inputs and ship them to the maker, which only assembles. We pay for its work, and the part is ready when the last input arrives plus its make time.

The model picks a path for each maker. This is how contract manufacturers sell. A quote is used only on the turnkey path, where it means exactly what it says.

## D-022 · Lead times of materials
**Status:** Decided (you) · 2026-12-02 (replaces D-020's "tiers 4–5 from stock")

**What I found when applying D-021:**
- Treating chips, power chips and cells as "from stock" let the consigned path skip the very shortage that makes turnkey quotes long.
- One compute module came out ready on day 39 by the consigned path, against day 168 by turnkey.

**You agreed:**
- Tier-4 parts use their quoted lead time where the research has one: chips 40–56 weeks, power chips 50–85, NMC cells about 20, magnets 8, image sensors 26, steels and alloys 6–12.
- Tier-4 parts with no quote (copper wire, LFP cells) ship from stock.
- Tier-5 raw materials ship from stock.

## D-023 · Question results that look too good
**Status:** Decided (you) · 2026-12-02

**Your rule:** when a result shows an abnormal, clearly differentiating gap, ask whether the model fails to capture something about the real world, or whether it is a true opportunity nobody has found.

**Example:**
- A part was ready on day 39 by one path and day 168 by the other.
- In the real world, a gap that large wouldn't go unused, so it pointed to a flaw in the model.
- The flaw was chips "from stock" on one path only.

**How it is applied:**
- **In every pass-1 run.** The report flags any chosen option more than 2× faster or 30% cheaper than the best alternative of the other kind. It also flags any cost per robot outside the research ranges, and any plan resting mostly on placeholders.
- **Each flag lists the numbers the win rests on.** I go through every flag before reporting results and mark it either way:
  - artifact: fixed, and the fix logged;
  - finding: reported, with its evidence.

## D-024 · Pass-1 model design approved
**Status:** Decided (you) · 2026-12-02 (resolves P-013)

You approved [pass1-model-design.md](pass1-model-design.md) ("Sure"). That includes the calls listed in its §9.

## D-025 · Order of work: formulation, then data, then code
**Status:** Decided (you) · 2026-12-02

You restated the order:
1. Build the model's skeleton: the mathematical formulas, and how every constraint is written.
2. Research real-world data for it.

I had proposed going straight to a plan for writing the code. That is set aside until after the data research.

The skeleton is [pass1-formulation.md](pass1-formulation.md). Its parameter list is the checklist for the data research.

## D-026 · How research values enter the tables
**Status:** Decided (Claude) · 2026-12-02. Correct any of these if you disagree.

- **Staging.** Each research track writes to `data/network/staging/research2/`: sources, new sites, field updates, market-level values, tariffs and own-plant rows.
- **Merging.**
  - `network/merge_research.py` applies the staged files after `merge_staging.py`, so rerunning it is safe.
  - When two tracks set the same field, the higher confidence wins.
  - Ties are reported. The one tie so far, Apex's planetary lead time, was kept at 3.5 weeks: made-to-order, the more cautious figure.
- **New supplier columns:** `offers`, `make_weeks`, `make_price_usd`.
- **Provenance:** one row per researched value in `field_sources.csv`.
- **The `inputs/` folder** holds part values, tariffs and own-plant data. It replaces the design's `placeholders/`, since these files now hold researched values as well as placeholders, each labeled.

## D-027 · Tariffs from the research table
**Status:** Decided (Claude) · 2026-12-02. Correct any of these if you disagree.

- **Source.** `inputs/tariffs.csv` (R-021) replaces the placeholder tariff table in the design. Three of the design's defaults were wrong: metal parts, the forced-labor rates, and copper wire.
- **Combining rates.** For a part from an origin, take every `default` row that applies, drop any program another applicable row excludes, and add up the rest.
- **Rows not applied by default:**
  - `alternative`: classification choices
  - `pending`: rate not announced
  - `held-back`: the Section 232 chip duty (D-013)
- **Origin.**
  - Origin is the maker's country (P-007), since rates differ inside regions.
  - The region is used only where the table has no country split.
  - The formulation's tariff symbol becomes θ_{o,c}, where o is the country.

## O-012 · One part number holds very different products
**Status:** Resolved · 2026-12-02 → D-035. You chose to tag the required grade.

**Examples:**
- an IMU at $4.50 (consumer MEMS) or $505 (navigation grade)
- a SoC at $90 or $4,999
- compute at $1,630 or $12,193
- lidar at $419 or $6,809
- hands with 6 or 22 joints
- a frame of machined aluminium (humanoid) or welded steel (AMR chassis)

The model would pick the cheapest number whatever it buys. That is an artifact (D-023).

**Options:**
- Split such parts into separate part numbers per class.
- Or tag each maker's class, and each robot's required class, on its recipe line.

**Update after round 2 (R-035):**
- Round 2 tagged a product class (`spec_class`) on 121 sites of the 15 parts concerned.
- The price check shows the cost of leaving this open: 22 of the 41 flagged sites are cheaper or dearer classes of the same part. Examples: a Rockchip SoC at $59 against Jetson Thor at $4,999, and consumer IMUs at $5 against industrial modules at $400–505.
- With no class rule, the model buys the cheapest class every time.
- The tags are in place, so either option above can now be built.

## O-013 · Which price basis for a 10-robot pilot
**Status:** Resolved · 2026-12-02. Your order-size instruction (D-028) settles it: every maker is priced at the quantity the order actually buys from it (D-029).

Prices on file range from single-unit distributor retail to bulk market benchmarks. For the same part, the gap is 3–12×: cells, bearings, ball screws. Mixed bases make whichever region has a bulk price look cheap. That is an artifact (D-023).

**Options:**
- Price everything at pilot volume (tens of units), adjusting bulk benchmarks upward.
- Price everything at production volume, adjusting retail downward.
- Keep both, labeled, and compare the plans they give.

## D-028 · Order size is one of your inputs
**Status:** Decided (you) · 2026-12-02

**Your words:** "Just about the order size, I think we completely forgot about that. It is one of the choices we make as well side types of robot cost and time, etc. So add that in as well."

**Decision:** each request names four things:
- the robot type;
- the order size N;
- the deadline;
- the budget.

N is required. It replaces the fixed default of 10 (D-016) and adds to the milestone-1 inputs (D-011).

**Effect:**
- Every need in the plan scales with N.
- Prices depend on N (D-029), and so does own-plant build time (D-030).
- Results are reported in total and per robot.
- Results can compare a few order sizes side by side.

**Docs updated:** the design (§1, §5.1, §6–§8) and the formulation (§2, §6).

## D-029 · Prices depend on the quantity bought
**Status:** Decided (Claude) · 2026-12-02. Correct this if you disagree.

**Why:**
- Once order size is a choice, one price per part no longer works. Pilot and production quantities differ by 3–12× on the same part (O-013).
- Mixing quantity bases made whichever region had a bulk price look cheap. That is an artifact (D-023).

**Decision:** price breaks inside the model (L10's tiered prices).
- **Tiers.** Each maker has tiers, each with a starting quantity and a unit price. All units bought pay the price of the tier their total falls in (an all-units discount).
- **Minimum orders and setup charges.** A minimum order is the start of the first tier. A one-time setup charge is a fixed charge on using the maker (L10).
- **Spares.** The model may buy up to the next break when that is cheaper. The spares ship with the order and pay freight and duty.
  - Allowed by default; a setting can turn them off.
  - The most it may buy is the first break at or above the need.
- **Customs value.** Duty, fees, insurance and carrying use the maker's price at the tier for the full need. This keeps the model linear. It slightly understates duty when an order is split.
- **Filling the tiers:**
  - first the maker's own breaks (to be researched: a new `inputs/price_breaks.csv`);
  - otherwise its single price, placed at its quoted quantity and scaled by the part family's volume curve (labeled `estimate`);
  - otherwise a flat price, flagged.
- **One-time charges** already spread over a quoted price are split out where known, so they are counted once.

**Considered:**
- **One price per maker, looked up at the order's need before solving.** Rejected: an order split across makers looks free.
- **A setup charge plus one unit price.** Rejected: it can't use the published price breaks.

**Note:** this brings in one of the 11 held-back factors, "volume discounts and container fill" (D-013), but only the volume-discount half. I read your order-size instruction as asking for it. Container fill stays held back.

**Data effect:** price breaks, the quoted quantity of each price, minimum orders and setup charges become Priority 1 in the formulation's checklist (§7). The Chrome pass on distributor break tables (DigiKey, Mouser, Arrow), which was waiting on O-013, is now needed.

## D-030 · Own-plant build time grows with order size
**Status:** Decided (Claude) · 2026-12-02. Correct this if you disagree.

**Why:** the research gives the humanoid build as 14 days per 10 robots, one robot per working day. Using that figure unchanged for 1,000 robots would be an artifact (D-023).

**Decision:**
- Own-plant make time = base days × max(1, units / (batch size × lines)).
- "Lines" is the number of own-plant lines working in parallel: a setting, default 1.
- It is computed before solving, so the model's form doesn't change.

**Kept as limits (design §11):**
- Outside makers' quotes and make times don't change with order size.
- Own-plant hours per unit don't fall with volume (48 h pilot vs 12 h volume line).
- Extra lines cost nothing in pass 1. Plant capacity is held back (D-013).

## D-031 · Every value is labeled sourced, derived or simulated
**Status:** Decided (you), with the labels set by Claude · 2026-12-02

**Your words:** "ensure that, for parts of the data, for the best simulated data and the real-world-sourced data, have them labeled. We will later clarify in the appendix."

**Decision:** three labels (`data_kind`), one per value:
- **sourced:** read from a cited real-world source. Confidence is high, medium or low, and says how reliable the source is.
- **derived:** calculated from sourced numbers by a stated method. Confidence is `estimate`.
- **simulated:** Claude's best guess where no source gives the number, with its reasoning. Confidence is `synthetic`.

**Why three, not two:** a lot of the data is real numbers combined by a rule. Examples:
- a 1-unit price scaled to 1,000 units by a sourced curve;
- labor hours × a BLS wage.

Calling these "sourced" overstates them, and calling them "simulated" understates them. The appendix can group them either way.

**How it's applied:**
- `network/label_data.py` writes `data/network/provenance.csv` (one row per value) and `provenance_summary.csv` (counts).
- New research rows must carry the label, and the merge rejects a label that doesn't match its confidence and source.
- Older rows are labeled by rule from their confidence and source. A row with a confidence level but no source counts as simulated.
- Run reports total the share of cost resting on each label (design §5.6, §6).

**Baseline, before round 2:** 1,332 sourced, 668 derived and 300 simulated values.

## D-032 · Research round 2: fill every gap
**Status:** Decided (you), with the tracks set by Claude · 2026-12-02

**Your words:** "try your best to collect all of the data. If not possible, make the best guess."

**Decision:** eight research tracks run in parallel, on one shared brief (`data/network/staging/research3/BRIEF.md`). Six cover supplier parts:
- electronics and compute;
- sensing;
- actuators and motors;
- transmission and wheels;
- structure and power;
- processed metals.

The other two:
- own plant and recipes;
- lanes, import fees and tariffs.

**What each supplier site gets:**
- the quantity basis of its price;
- price breaks, minimum order and setup charge;
- a price, lead time and capacity;
- the consigned path (offers, make time, assembly-only price);
- a product class for the parts in O-012;
- weights.

**Rules:**
- Every remaining gap gets a labeled best guess.
- Pages that block automated reads are read afterwards in your Chrome, read only.
- Tier-5 raw materials are left out, because the plan buys tier 4 turnkey by default (design §9).

## D-033 · Fill rules settled at the round-2 merge
**Status:** Decided (Claude) · 2026-12-02. Correct any of these if you disagree.

These close details in design §5.6 that the round-2 data made concrete. Each came from a reality check (R-035).

1. **Which break table a site uses.**
   - Some sites carry several tables: other products of the same maker, or other sellers of the same product.
   - A site uses the table whose price at the site's quoted quantity is closest to the site's own price, and only if it is within ½–2×.
   - The site's quoted price joins that table as a break.
   - Why: tables for other products (Jetson Orin under the Thor site, a smaller Faulhaber motor) would otherwise set the price.
2. **Past a curve's first or last point, the ratio is held flat.**
   - Why: extrapolating a power law far past the data gives absurd prices. One example: the Sanhua quote at 640,000 units would imply $7,700 per actuator at 100.
   - The risk is the opposite artifact, a price quoted far past the curve looking too cheap. The price check (`network/check_prices.py`) flags every site quoted outside its curve. Where the flag mattered, a point was added (next item).
3. **An EV-scale point on the battery-pack curve** (1,000,000 kWh, ratio 0.2365, derived from the sp track's note and TrendForce). Without it, EV pack benchmarks priced a pilot pack at about half its level.
4. **No `inputs/prices.csv`.** Every bought part already has a price. If one ever has none, the loader stops rather than inventing one.
5. **Fallbacks by tier:**
   - `inputs/lead_times.csv`: medians of the sourced quotes, derived.
   - `inputs/make_times.csv`: the design's placeholders, simulated.
   - No part reaches either today.
6. **Blanks carry a reason in `provenance.csv`:** n/a, fill (a rule supplies it), or gap. There are 0 gaps.

## D-034 · Reconciling the round-2 tracks
**Status:** Decided (Claude) · 2026-12-02. Every edit is listed in `data/network/staging/research3/RECONCILE.md`.

- **HAND weight 0.54 kg** (ac: sourced, medium) over 0.6 kg (op: sourced, low). The better-ranked value wins, as for every other conflict.
- **DRIVE-UNIT priced per wheel.**
  - The round-1 $1,920 priced a two-wheel unit, and the recipe counts two units per AMR. It is removed.
  - The ac track's $960 (`*`) and $684 (CN) stand.
- **Proposed Section 301 actions (2 Dec 2026)** are 13 tariff rows with `use` = pending, so the default plan leaves them out.
  - Origins are set by country (D-027), so a notice reaches only its own country's makers. For example, the EU notice does not cover the UK hand maker.
- **Hitbot eHand-6 at $420** is kept, at low confidence.
  - It is the same class as the RH56, at 0.09× the median, and it is a launch price.
  - Capping it would replace a real listing with a guess. Instead, the report flags any plan that buys it.
  - A quote, or your call, can change this.
- **TW→US ocean stays at the all-sailings median** (32 days), for consistency with the other lanes. A direct service would take 20–24 days, so Taiwan is about a week slower in the model than a shipper booking direct would find. A sensitivity run can test this.
- **Lane labels.** Each lane carries one label for its times and one for its costs, as the ln track gave them.

## D-035 · Each robot buys a graded part only in the classes it accepts
**Status:** Decided · 2026-12-02. You: tag the required grade, not split the parts (resolves O-012). Claude: the class lists, labels and fills. Notes: `docs/research/pass1-data2/required-grade.md` (R-036).

- **The rule.** `data/network/inputs/required_class.csv` lists, for each robot and each of the 15 graded parts in its recipe, the classes it accepts.
  - There is one `reference` class per pair: the class the reference design uses.
  - `alternative` classes are those the research tracks name for the same robot.
  - A site whose class a robot does not accept is left out of that robot's model. Own-plant sites were exempt at first; D-036 gives them the class their recipe builds.
  - In the formulation this narrows the site set $\mathcal{S}$ through $\Gamma_{Rp}$; it adds no constraint.
- **Why tag rather than split:**
  - The tags were already on every site.
  - Splitting would add part numbers to the recipes and the price data for the same flows.
  - The rule reads straight off the recipe's reference designs.
- **One list per robot and part.** A part under several parents (the humanoid's drivers in the joints and in the hand) has one set of classes. That keeps it one flow.
- **Left out on purpose:**
  - the cobot's ARM SoC, because its COMPUTE is an Orin system;
  - Atlas's 46-series cells, GaN power chips, thin-section bearings, larger hands and research-grade tactile sensors, each a different design.
- **Fills for the gaps the rule opened** (labeled; `RECONCILE.md`):
  - an NVIDIA Orin SoC site, split from the Thor site;
  - a Hokuyo UAM safety-scanner site, split from Hokuyo's non-safety site;
  - three welded-steel frame makers: Prince Manufacturing in the US and Mexico, and Yijin Solution in China, at simulated prices with their own break tables.
- **Fills never cross a class.** Every graded site has its own price. At graded sites, fills supply only minimum orders, setup charges, paths and assembly time and price (design §5.6).
- **Checks.**
  - `network/check_grades.py` stops if any robot is left without a site for a part, or an open site has no price of its own. On 2 Dec 2026: 28 pairs, 0 errors.
  - `check_prices.py` now compares prices within each class: 23 flags, down from 41.
- **Effect.** The largest corrections are the humanoid's SoC (Rockchip $59 → Jetson Thor $4,999 at 100) and the cobot's and AMR's SoC (→ Orin NX $999). The AMR's safety lidar rises 6.6× and its drive 11×.

## D-036 · Frames built in the own plant
**Status:** Decided · 2026-12-02. You: integrate the frame fix. Claude: how. Notes: `docs/research/pass1-data2/required-grade.md`, "Frames built in the own plant" (R-037). Edits: `RECONCILE.md`.

- **The problem (R-036, R-037).** Every machined or cast frame maker's minimum order is 2,100 kg or more. A 10-humanoid order would have paid about $58,000 of frame per robot, buying 100 sets to use 10.
- **The fix: the own plant can assemble frames from bought STRUCT parts.**
  - This is what the research notes say robot makers mostly do, and the recipe already builds FRAME from STRUCT.
  - New own-plant row: 0.19 labour-hours per kg (simulated), so $8.06/kg; 5 days per 210 kg batch; $322 setup per batch.
  - New site `FRAME.OWN.BAY-AREA`.
- **Own-plant sites carry a class** (this amends D-035, which exempted them).
  - The own plant's frame is machined aluminium, so the AMR, which needs welded steel, cannot use it.
  - The own plant's hand is the RH56-class 6-DoF linkage hand its recipe describes.
- **Job shops take one set.** The RJC and Fictiv STRUCT minimum falls from 21 kg to 7 kg (one cobot set).
- **Per-kg structure and frame prices are read per robot set** (design §5.6).
  - The tables count pieces per part number, i.e. robot sets: 21 kg humanoid sets for machined and cast, 195.5 kg AMR sets for welded steel.
  - A robot reads them at the same number of its own sets. Without this, a 10-cobot frame would price at the one-set tier, about 3.8 times too high.
- **Welded-steel rows** are restated at the recipe's 195.5 kg per AMR (the op track's mass balance), with the per-kg prices kept.
- **Result.** Frame for 10 humanoids costs about $4,500 per robot from Shenzhen parts before tariffs, $7,900 after them, or $8,000 from Fictiv. `check_grades.py` shows no minimum-order warnings.
- **Docs updated:** design (status, §3, §5.2, §5.6, §11), formulation (status, §1, $L_{it}$, §7), data README, the research note, both logs, memory.

## D-037 · Section 232 on structure and frames applied by default
**Status:** Decided · 2026-12-02. Claude, a data fix found while writing the pass-1 code plan. Edit: `RECONCILE.md`.

- **The error.** In `inputs/tariffs.csv` the 50% Section 232 row for STRUCT and FRAME was labeled `use` = `alternative`, so the model would have left it out.
- **Why it is wrong.** The tariff research applies the duty to both parts:
  - `tariffs.md` §"Section 232 metals" and its totals table give 77.5% for China (2.5% + 25% + 50%) and 52.5% elsewhere;
  - the row's own note says the steel line 7326.90.86 is also 50%, so the duty applies whichever line is used;
  - the design (§5.6) and the frame cost in D-036 already count it.
  - Only CASTER and HAND were meant as alternative rows.
- **Fix.** `use` set to `default` in round 1's file (`staging/research2/tariffs.csv`). 52 rows now apply by default.
- **Effect.** Every imported STRUCT or FRAME now pays the 50% on its full value; Chinese parts stack 77.5%. US-made structure is untouched.
- **Docs updated:** this log, `RECONCILE.md`, the tariff note. The design, the formulation and the frame note already stated the duty.

## D-038 · Pass-1 code: rules settled in the code
**Status:** Decided · 2026-12-03. Claude, while building the pass-1 code from the approved plan (`docs/superpowers/plans/2026-12-02-pass1-model.md`). First runs: R-038, `docs/research/pass1-code/first-runs.md`.

The code needed rules the design and formulation did not state. Each is now written into them.

- **From a price schedule to tiers** (design §5.6, formulation §2):
  - Tiers start at the minimum order and at each break up to Ū. Where the schedule has a volume curve, the need also starts a tier, so buying exactly the need pays the curve's price there.
  - A tier starting below every quantity the schedule states is priced at the first one, held flat as at the curve's ends (D-033).
  - Ū = the larger of the minimum order and the first break at or above the need (the need when none lies above). With spares off, a choice whose minimum order is above the need is dropped.
  - Quantities are compared with a relative tolerance of 10⁻⁹.
- **Per-robot-set reading (D-036):** a minimum order is a real quantity of kg and is not rescaled.
- **Factory gate** (design §5.6):
  - A duty-paid price p becomes (p − freight)/(1 + θ), and a delivered price becomes p − freight.
  - Freight is the part's kg at the per-kg rate of the site region's lane to the US, by air where there is one.
  - A site whose converted price is not positive is left out with a note.
- **Assembly-only (make) price** moves with the site's own price schedule: κ_it = make price × V_it / (the site's price at the make price's quantity) (design §5.5, formulation §4).
- **Own-plant setup is paid per batch:** `setup_usd` × ⌈need / batch_units⌉.
- **C11 is not built.** Every tier-5 material has a quote (its own, a market value or the 4-week `lead_times.csv` fallback), so C9 covers it.
- **Fills:**
  - "any region" in `part_values.csv` means the part's `*` row, else the median of its regional rows;
  - a median quote filled from other makers is taken within the same product class (D-035);
  - all of a choice's tiers carry one label, the weakest of the price, table and curve they come from.
- **Pruning:** before solving, choices nobody can use are dropped, and customs entries with no option left go too. If the robot itself is dropped, the loader stops and names the parts with no maker left.
- **Idle fixed charges.** Within Gurobi's default gap a plan can keep a customs entry open with nothing shipped, or a setup on a choice that buys nothing.
  - Found at N = 10,000: $359.58.
  - These charges change no shipment, so they are left out of the plan's cost, and `solver.json` reports the amount removed.
- **The report's "needed" units** are the plan's own requirement (recipe × units made at the consigned makers it uses), not the full-recipe count.
- **Exit codes and folders:**
  - exit 0: a plan was written;
  - exit 1: the recompute found problems (the files are still written);
  - exit 2: no plan fits, or the data cannot give a model.
  - Folders are named `<robot>-N<n>-D<d|none>-B<b|none>-<YYYYmmdd-HHMMSS>`.
- **New input `inputs/cost_ranges.csv`:** the researched cost per robot, for the range check, labeled like any value. HUM $15,000–150,000, COB $5,000–30,000, AMR $5,000–20,000.
- **Documented limits** (design §11):
  - own-plant steps don't overlap;
  - the need count includes parts inside turnkey-bought parents;
  - the MPF cap is applied after solving.
- **Review fixes.** A fresh reviewer read the whole code against the plan and the design. Each fix below has a test that failed first:
  - **Spares only travel with a real order** (Critical).
    - Before: the model could send spares bought to reach a minimum order to an unused maker nearby, which avoided duty: $10,750 against brute force's $13,000 on a toy.
    - On the real data, 3 of 15 default runs did this, worth $2.59 to $49.61.
    - Fixed with two new constraints: C5b, an option ships only to a used choice (y_a ≤ z_j); C6b, a used choice builds at least a token amount (q_i ≥ 0.001 · min(1, U_p) · z_i).
    - `verify` now flags any shipment to a maker that builds nothing.
  - **Reduced costs of unused makers.**
    - At an unused maker or customs entry, the fixed-choice LP's duals are undetermined, so the reported values left out the maker's price (−$4,999 for a SoC).
    - Such options are now costed directly: price at the need's tier, plus inputs at reference value on the consigned path, plus λ and the entry's rate fees, less the input's shadow price.
    - Only options into used makers are listed. The few negative values left come from fixed charges the reduced cost leaves out, or from the solver's gap.
  - **Exclusions:** region codes are read in any case, and an unknown region or company stops the run with its name.
  - **Other order sizes:** a size the data cannot build is reported in its row instead of stopping the run.
  - **"No plan fits" rows.**
    - The row without the US-content floor shows that plan's recomputed ready day, not the model's free time variable.
    - The fastest-within-the-budget row shows the cheapest plan at that day.
  - **"No maker left" message:** it names only the parts that block the robot (found by walking down from the robot through blocked parts) and adds the loader's reasons, e.g. minimum orders above the need with spares off.
  - **Deferred minors:** listed in the ledger (`.superpowers/sdd/2026-12-02-pass1-model/progress.md`) and in the report to you.
- **Docs updated:**
  - design: status, §5.4, §5.5, §5.6, §6, §8, §11;
  - formulation: status, §2, §4, C5b, C6b, C11, §6;
  - data README;
  - research note `pass1-code/first-runs.md`;
  - both logs and memory.

## D-039 · Solve to the proven best plan (gap 0)
**Status:** Decided · 2026-12-03. You: tighten the gap. Claude: how. Analysis: A-006. Supersedes the "Gurobi's default gap" setting in design §5.7.

- **The problem.**
  - Gurobi stops once a plan is proven within its gap of the best possible cost; the default is 0.01%. That is about $64 on a $640,000 order and $31,000 on a $309 million one.
  - Near-tied plans inside that band are picked by where the search stops, not by the data. At the default:
    - **A worse plan was reported.** HUM at N = 10 came out $38.84 above the best and ready on day 253 instead of 200. A small code change swapped makers (BAK for EVE batteries) and the flag count.
    - **Runs contradicted each other.** A curve point cost less than the "cheapest" plan, and adding the US-content floor lowered the cost.
    - **Charges were left on with nothing behind them.** Empty customs entries cost $359.58 at N = 10,000 (D-038's workaround).
  - Milestone 1 compares runs and explains every flag, so this noise would read as model errors.
- **The change.**
  - The new setting `mip_gap` defaults to 0 and is passed to Gurobi on every MILP solve (plans, the fastest plan, the curve, "no plan fits", other sizes).
  - The command line gains `--mip-gap` to loosen it for large cases. The 300 s time limit stays, and each report shows the gap reached.
- **Effect** (A-006):
  - No measurable solve time. All 12 first runs still finish at the root node, in under 0.3 s.
  - Only three costs moved:
    - HUM N = 10: $640,771 → $640,732, ready day 253 → 200;
    - HUM N = 1: −$1.40;
    - AMR N = 1: −$1.40.
  - No idle charges remain.
  - Each curve now falls steadily to the cheapest plan.
- **Kept:** D-038's removal of idle charges stays as a safety net for a search stopped by the time limit.
- **Test:** `test_plans_are_solved_to_the_proven_best` (gap ≤ 1e-9; no curve point below the cheapest plan; the US floor never lowers the cost). It failed first at the default gap.
- **Docs updated:**
  - design §5.7, §6, §8 and the decision list;
  - data README;
  - first-runs note;
  - research log: A-006, R-038;
  - memory and the ledger.

## D-040 · Milestone-1 cases pass; milestone 1 closed
**Status:** Decided (you: "if everything works fine, we're just going to wrap up the first milestone"; Claude: the cases and the fix) · 2026-12-03

- **What ran** (R-039): `network/pass1/cases.py` runs every case of design §7 for HUM, COB and AMR. Each case is checked against its expected answer.
  - Cheapest and fastest plan at N = 10.
  - Loose limits (D = 270; B = $800k for HUM, $250k otherwise): must equal the cheapest plan.
  - Tight deadline (halfway between the fastest and the cheapest plan's ready day): must cost more and be earlier.
  - Impossible deadline (D = 30): no plan; the diagnosis names the deadline and the days short.
  - Budget too low (80% of the cheapest): no plan; the diagnosis names the budget and the dollars short.
  - Deadline and budget together: each alone fits, together they don't; the diagnosis says so.
  - N = 100 (D = 270); N = 500 with 1 and with 4 own-plant lines (4 lines: earlier, no dearer).
  - The cost-versus-deadline curve (falls steadily to the cheapest plan); 12 order sizes from 1 to 10,000 (cost per robot falls).
  - What-ifs: 65% US floor at both levels, China excluded, no spares, more than one supplier per part.
  - On every solved run: the cost recomputed outside the solver ties, the gap is 0, the LP bound is at or below the cost, the plan is on time and within budget.
- **Result:** 138 checks, 0 failed. Output in `results/pass1/milestone1-cases/`.
- **Flags:** 68 distinct reality-check flags across the runs, each marked (detail in R-039 and the report doc).
  - No model artifact remains.
  - Artifacts fixed during this work: the solver gap (D-039), spares sent to makers that build nothing (D-038), and the no-spares pricing bug below.
- **Fix found by the cases.**
  - With spares off, Ū equals the need. A curve schedule then had no tier starting at the need, so buying exactly the need paid the price at the break below it.
  - Example: Keli FT-SENS for HUM paid $1,300 (the price at 0) instead of $1,057.60 (the price at 40).
  - Fix in `prices.build_tiers`: the need gets its own tier start whenever it lies above the minimum order and at or below Ū (was: strictly below Ū).
  - Test `test_curve_tiers_without_spares_still_price_the_need_at_the_need` failed first, then passed; the suite is 121/121.
  - Effect: only runs with spares off change. At N = 10 with spares off: HUM $686,197 → $664,557, COB $170,512 → $168,931, AMR $160,284 → $154,548. Default plans are unchanged.
- **Milestone 1 is closed.** The report is the Claude Doc "Pass 1, milestone 1: test cases and results" (https://claude.ai/artifact/XKLM28py37SNRG5YCXog4T).
- **Carried forward, not blocking:** P-014 (tie-break), O-008 (US-content level), and the data questions in R-039.
- **Docs updated:** design status, §1, §5.6, §7, §8, §11 and the decision list; formulation (L_it and Ū rows, status); data README; first-runs note; research log R-039; memory and the ledger.

## P-014 · Break ties between equally cheap plans by the earliest ready day
**Status:** Proposed · 2026-12-03 · accepted 2026-12-03 → D-043

- **What the cases showed** (R-039): when two plans cost exactly the same, the solver returns either one. Their ready days can differ.
  - COB at N = 10 and N = 100 is ready 28 days later than it needs to be. Leaderdrive and Leadshine sell the same part at the same $720 benchmark price, with 16 and 12 weeks' lead time. The plan picked Leaderdrive (day 131.5); Leadshine gives day 103.5 at the same cost.
  - The cost is right; only the reported ready day, and which supplier is named, depend on the solver's path.
- **Proposal:** after the cheapest plan is found, solve once more: fix the cost at that optimum (within 1e-9) and minimize the ready day. This is the same two-stage method `fastest()` already uses in the other order.
  - Cost: one extra solve per plan (each solve is under 0.3 s now).
  - No cost changes; the ready day can only come earlier.
- **Your call.** Not built, because it changes what the model reports.

## D-041 · US-content rule: modules level, on by default for the humanoid and the mobile robot
**Status:** Decided (you: "US content rule you will decide"; Claude: the call) · 2026-12-03 · resolves O-008

- **The rule** (R-007):
  - FCC Public Notice DA 26-786 puts "foreign-produced advanced robotic devices" on the Covered List, so new models can't get FCC equipment authorization.
  - "Foreign-produced" means not a domestic end product under the Buy American rule (48 CFR 25.101(a)). The robot must be made in the US, and over 65% of the cost of its components must be domestic (75% for deliveries from 2029).
  - It covers humanoids and mobile robots (AMRs); fixed arms such as our cobot are excluded.
- **Level: modules.**
  - The Buy American test counts the components built directly into the end product (48 CFR 25.003, "component"). A component made in the US counts as domestic whatever its own inputs are.
  - That is the model's modules level: the robot's direct inputs, with own-plant modules counted as US-made.
  - The full trace is stricter than the rule and stays as a what-if (R-039: +7% to +27% at 65%).
- **Default: on for HUM and AMR at 65%; off for COB.**
  - The order is built in the Bay Area, and a new humanoid or mobile robot can't be sold in the US without FCC authorization. A plan that fails the test would be unsellable, so the safe default is to require it.
  - The cobot is a fixed arm, outside the rule.
  - The threshold stays a setting (`--us-floor`), so 75% can be tested for deliveries from 2029, and 0 turns it off.
- **Effect today: none.** At the modules level the US share is 98.7% (HUM) and 100% (AMR) at N = 10, and the 65% what-if cost +0.0% (R-039).
  - It starts to matter when a plan would buy finished modules from abroad instead of building them in the own plant.
- **Known gap, small:** the model values each component at its price. The Buy American rule values a bought component at its landed cost (freight and duty in), and a self-made one at its cost without profit, so the 25% roll-up markup on own-plant modules should not count. With a 98.7–100% share this doesn't change the outcome.
- **Confidence:** high on the Buy American component test (the regulation's own definitions). Medium on the FCC notice: one secondary source, and the primary text has not been read (R-007).
- **Built 2026-12-03.**
  - The loader resolves the robot's default (`US_FLOOR_DEFAULT` in `data.py`).
  - `--us-floor` sets another share, and 0 turns the floor off; a resolved setting survives a rebuild at another order size.
  - The report states the floor applied.
  - Tests first: `test_us_content_floor_defaults_by_robot`, `test_us_floor_of_zero_adds_no_constraint`, `test_us_floor_flag_accepts_zero_to_turn_it_off`, `test_report_states_the_us_content_floor`.
  - Cases re-run (R-041): no plan changes, as expected.

## D-042 · One buyer only
**Status:** Decided (you: "for the buyer profile we will just use one") · 2026-12-03 · closes P-004

- **The buyer:** the one in milestone 1. A robot assembler in the Bay Area places one order: robot type, order size N, deadline and budget (D-011, D-028).
- **How D-003 is met:** the buyer's cost-versus-time preference is the deadline and budget of each request. The cost-versus-deadline curve shows every trade-off the buyer could pick from.
- **Not modeled:** the four buyer profiles of P-004 (lab, startup, defense contractor, factory integrator), and several buyers competing for the same suppliers. The "several buyers" milestone is dropped.
- **What stays as settings rather than profiles:** the rules a profile would have carried. The US-content floor is `--us-floor` (default D-041), and excluding China-linked makers is `--exclude-regions` / `--exclude-companies`.
- **Design catalog (Claude Doc) updated 3 Dec:** the buyer section now names one buyer, and the four profiles stay as a record marked not adopted. Its status table was also brought up to date: order size as an input (D-028), US-content level and default (D-041), real data with labeled best guesses (D-031), tariffs researched (D-027), and the one planner. All 13 items now read Decided.

## D-043 · Equally cheap plans: take the earliest ready day
**Status:** Decided (you: "can we have those thing tightened then?", on the loose ends that listed P-014; Claude: how) · 2026-12-03 · from P-014

- **Rule:** after the cheapest plan is found, the same model is solved twice more.
  1. The cost is held at the cheapest value (within 1e-9 of it, plus $0.000001) and the ready day is minimized, giving t*.
  2. The ready day is held at t* and the cost is minimized again.
  - The cost rises by at most one part in a billion, and the ready day can only come earlier.
- **Why step 2:** the first build stopped after step 1, and COB at N = 10 reported $0.00017 more than the cheapest plan. Recomputed outside the solver, both plans cost exactly $168,920.89522. Under the time objective, a bond on an unused customs entry had floated up inside the tie window; step 2 pushes it back down.
- **Where it applies:** every cost solve (requests, the curve, order sizes, what-ifs, diagnosis rows). It does not apply to the fixed-plan solves behind the what-if values, nor to the time objective.
- **What is reported:** the cost bound and gap of the first solve (the cost is the proven best); the nodes and seconds of both solves added.
- **Setting:** `Settings.tie_break` (on by default).
- **Built and tested 2026-12-03:**
  - Tests first: `test_equal_cost_plans_take_the_earliest_ready_day` (real data, COB N = 10: day 131.5 before) and `test_equal_cost_makers_tie_break_to_the_earlier_one` (toy, refereed by brute force).
  - Result (R-041): COB is ready on day 103.5 instead of 131.5, at the same cost.
  - Plans equal in both cost and ready day are still named arbitrarily (e.g. NVIDIA's China or Vietnam site).

## D-044 · Loose ends of milestone 1: data fixes and labels
**Status:** Decided (you: "can we have those thing tightened then?"; Claude: the values and labels) · 2026-12-03 · from A-007, R-040, A-008

- **Swiss tariff:** a country row, S301-FL CH at 12.5% all-in (9903.05.74, R-021), added to `staging/research3/tariffs_added.csv`. The EU row for BMS and torque sensors goes back to the EU's 10% (`tariff_changes_fx.csv`); no current site changes.
- **Minimum orders and setups, track `fx`:** every offered site now has a researched or labeled minimum order and setup. No code default fills one any more. Values and reasons are in R-040 and `docs/research/pass1-data2/fx.md`.
  - The three sites in the plans: Kunwei 1 (sourced, low), Keli 1 and Orbbec 1 (simulated, reason written).
  - All three equal the old "no minimum" in effect, so no plan changes.
- **Loader labels (`load.py`):**
  - The own plant's "no minimum order" is a design rule: derived, not simulated.
  - A consigned make price set by the 15% floor is simulated, not derived.
  - The own-plant roll-up (inputs × 1.25) is simulated.
  - Tests first: `test_labels_of_design_rules_and_guessed_settings`.
- **Written reasons:** `provenance.csv` gains `note` and `note_scope` (A-008). Every simulated value the three plans use has a reason written for it.
- **Results:** R-041. The COB case without China costs $1,367.68 more (Bota's Swiss rate); nothing else changes.
- **Docs updated:** design (status, §5.4 rule 12, §5.5 ties and φ, §5.6 markup and stock days, §5.7, §7, §8, §9, §11), formulation (status, C17, φ, tie-break row), data README, RECONCILE, the fx notes, research log (A-007 correction, R-040, A-008, R-041), memory, the ledger and the report doc.

## D-045 · Label shares count each piece of cost under its own label
**Status:** Decided (Claude: a reporting fault, found while updating the milestone-1 report) · 2026-12-03 · from A-009

- **Fault:** the recompute summed each cost line by (component, detail), and a summed line took the weakest label of its parts. A duty program's line sums over every part it taxes, so one simulated customs value marked the whole program's duty as simulated.
  - Example: COB's China duty, $13,790, counted as simulated because one force-sensor maker (Kunwei) has a simulated price; with Keli named instead, the same duty counted as sourced. The two plans tie on cost and ready day, yet reported 60% and 41% simulated.
- **Fix (`recompute.py`):** one line per (component, detail, label), so each part's duty keeps its own label. `landed_cost.csv` can now show a program on two lines, one per label. Totals and every component sum are unchanged.
  - Test first: `test_label_shares_count_each_cost_under_its_own_label` (RED: $625 of duty counted simulated where only $125 was). Suite: 130 passed.
- **Effect (cases re-run, A-009):** no plan, cost or ready day changes. Simulated share at N = 10: HUM 46% → 31%, COB 60% → 50%, AMR 77% → 75%. The "over half the cost rests on simulated values" flag now fires in 8 runs, not 14. Cases: 150 checks, 0 failed.
- **Still true:** plans equal in cost and ready day are named arbitrarily (D-043 breaks only cost ties). For COB the naming moves the simulated share between 41% (Keli, sourced price) and 50% (Kunwei, simulated price). No rule is added for this.
- **Docs updated:** design §6 (landed-cost row), first-runs page, research log (A-009, with pointers at R-038's shares and R-039's flag count), the ledger, memory and the report doc.

## P-015 · Pass 2: which model and which algorithm
**Status:** Accepted → D-046, D-047 (you: "Yes, go ahead", 2026-12-03) · proposed 2026-12-03 · report: Claude Doc "Pass 2: which algorithm, and why", https://claude.ai/artifact/SZNB7tVGweDxpb9qWPiN8F

**The proposal**
- **Model:** a two-stage stochastic MILP.
  - **First stage:** pass 1's choices: supplier and path, price tier, lane and mode, quantities. All pass-1 rules stay.
  - **Second stage, one copy per world:** an LP of ready days, expediting at c_a per day and days late at π per day.
  - **Duty:** enters at its average rate. A budget row per tariff world. "Clear customs before day 144" as a first-stage choice per import lane.
- **Algorithm:** sample average approximation around multi-cut branch-and-Benders-cut. The cuts enter one Gurobi branch-and-bound tree as lazy constraints.
  - The average-world timeline sits in the master as a lower bound (Jensen).
  - Critical-path cuts and Magnanti–Wong strengthening are added.
  - Integer L-shaped cuts are kept in reserve.
- **Comparisons:**
  - the extensive form in Gurobi: the course algorithm, as D-002 asks, and the correctness check;
  - an adjustable-robust deadline model: "on time unless more than Γ lanes slip", using a layered graph or one constraint per path, never row by row.
- **Baselines:** the pass-1 plan, the average-world plan (VSS), A-010's six candidates, and the wait-and-see plans (EVPI).
- **Checks:**
  - one world at today's values reproduces pass 1 on all 150 cases;
  - Benders agrees with the extensive form at small S;
  - toy networks by brute force;
  - SAA confidence intervals;
  - step-by-step recompute;
  - out-of-sample and heavier-tailed tests.

**Why**
- **A-010:** planning on average values already gives the cheapest plan on average, because cost is linear in the duty rate and transit days. That plan is late in 3 of 6 worlds, so the stochastic part is the timeline.
- **A binary first stage over an LP recourse** is the case where Benders cuts are exact. In Luedtke's 2025 benchmark it solved 20 of 20 instances with continuous recourse, against 0 of 12 with integer recourse (R-042).
- **Course fit:** the cuts are LP duals, the tree is branch and bound, and the timeline LP's dual is a flow. Stochastic programming itself was not taught (D-009).
- **Not chosen** (R-042 to R-044):
  - progressive hedging and dual decomposition: built for integer recourse or clusters;
  - row-by-row Bertsimas–Sim: collapses to every lane at its worst;
  - C&CG: the runner-up; drops the odds and needs KKT;
  - chance constraints: big-M on big-M;
  - DRO: no samples;
  - learning, heuristic and LLM methods: no win against a solver that proves the optimum in 1.6 s.

**Open with it (your calls, listed in the doc):**
- bring in lead-time variability (a held-back factor, D-013);
- deadline as a penalty, a robust guarantee or a probability;
- duty by entry date or on every import;
- average cost or CVaR too;
- what the worlds hold (to be researched as labeled simulated best guesses).

**What could overturn it:**
- without lead-time variability, Benders has nothing to decompose;
- the extensive form may be faster;
- cut weakness on a longest-path timeline is untested;
- the guarantees rest on assumed inputs.

**Next, on approval (D-025):** `docs/pass2-formulation.md`, then data research for the worlds, then code.

## D-046 · Pass-2 approach: SAA around branch-and-Benders-cut
**Status:** Decided (you: "Yes, go ahead") · 2026-12-03 · accepts P-015

- **Model:** a two-stage stochastic MILP. Pass 1's choices are made now; each world's timeline, expediting and days late come after.
- **Algorithm:** sample average approximation around multi-cut branch-and-Benders-cut, built in gurobipy as lazy cuts in one branch-and-bound tree.
- **Comparisons:** the extensive form (the course algorithm, and the correctness check) and an adjustable-robust deadline model.
- **Still your calls:** the deadline treatment, duty timing, risk, and what the worlds hold. The formulation proposes defaults for the first three (P-016); the worlds are researched next.
- **Next (D-025):** the formulation, `docs/pass2-formulation.md`; then the world data; then code.

## D-047 · Lead-time variability comes into pass 2
**Status:** Decided (you: "Yes, go ahead", to bringing it in) · 2026-12-03 · lifts one of the factors held back by D-013

- **What varies by world:** door-to-door lane days (each lane's typical and bad-case days in `lanes.csv` are the anchors) and turnkey quotes (for example China quotes after the rare-earth controls return).
- **What does not:** make times at makers and in the own plant; pass 1, which stays on typical days.
- **Labels:** every world value is a simulated best guess with its reason written down, as in pass 1 (D-031).
- **Still held back (D-013):** container fill and the other 9 factors.

## P-016 · Pass-2 formulation: defaults for the open calls, and Claude's modeling calls
**Status:** Accepted → D-048 (you: "Yes, start research", 2026-12-03) · proposed 2026-12-03 · `docs/pass2-formulation.md`

**Defaults for your open calls** (the report's recommendations; each has a setting for the other options):
- **Deadline:** a penalty ψ per day late, swept to trace cost against lateness. Settings: hard (on time in every sampled world) and chance (late in at most a share ε of worlds). The robust Γ model is the comparison.
- **Duty timing:** by entry date. A first-stage promise w_k per customs entry: "this entry clears before the new duty starts". Setting: the new duty on every import.
- **Risk:** average cost. CVaR of cost as a what-if.

**Claude's modeling calls** (correct any you disagree with):
- **Expediting is continuous:** up to ē days bought back on a used lane, at χ per day, where χ is a straight-line share of the cost of moving the whole need to the lane's fastest mode. A yes/no mode switch would put binaries into the second stage, and Benders cuts would no longer be exact. This under-prices small buy-backs.
- **Expediting is priced on the need, not the shipment:** a cost per day that depends on the quantity shipped would put first-stage variables into the second stage's objective, where Benders cuts are not valid.
- **A promise must hold in every sampled world:** a broken promise costs more than the duty it saves, so the model promises only what it can keep. Out of sample, a broken promise is charged the real duty.
- **Bond and budget per tariff state:** the bond (rate with a minimum) and the budget row are written once per tariff state in the first stage; expediting spend sits inside each world's budget.
- **Carrying cost at mean transit days:** exact on average, since it is linear in the days.
- **Lower bound in the master:** the average world of each tariff state, with its own timeline. This is partial Benders' scenario creation (Crainic et al. 2021, R-046). It is valid here because the worlds differ only in the second stage's right-hand side.
- **Worlds sampled by tariff state** (stratified), so each state gets its exact share.

**Why now:** the formulation comes before the world data and the code (D-025). Your OK settles what the data research must find (formulation §10).

## D-048 · Pass-2 formulation approved; world data research starts
**Status:** Decided (you: "Yes, start research") · 2026-12-03 · accepts P-016

- **Approved:** `docs/pass2-formulation.md` as written, with its defaults:
  - the deadline as a penalty ψ per day late, swept (hard and chance modes remain settings);
  - the duty by entry date, through a first-stage promise per customs entry (on every import remains a setting);
  - average cost (CVaR remains a what-if).
- **Also approved:** Claude's modeling calls listed in P-016: continuous expediting priced on the need, promises kept in every sampled world, the bond and budget per tariff state, carrying at mean days, the average world per tariff state in the master, and worlds sampled by tariff state.
- **Next (D-025):** the world data in formulation §10, researched in four tracks: tariff states, lane-day spread, quote delays, and expediting with the lateness cost. Every value is labeled (D-031). Then code.

## D-049 · Pass-2 world data: reconciling the four tracks
**Status:** Decided (Claude: how to reconcile the tracks) · 2026-12-03 · follows D-048 · rulings in `data/network/staging/pass2_worlds/RECONCILE.md`

- **What was done:** four research tracks (R-047 to R-050) filled the formulation's data checklist (§10).
  - `network/merge_worlds.py` checks them and writes 8 tables to `data/network/inputs/worlds/`.
  - It appends the tracks' 141 sources to `sources.csv`.
- **Checks:** the merge stops and writes nothing if anything below is wrong. A test with one bad label stopped it as it should.
  - every value's label, confidence and source;
  - the written reason on each simulated value;
  - part ids, regions and families;
  - state probabilities;
  - lane coverage (all 157 lanes);
  - quantile order;
  - links between events.
- **Labels (D-031):**
  - tariff events: 10 sourced, 1 derived, 13 simulated;
  - expediting: 1 sourced, 85 derived, 21 simulated;
  - lateness anchors: 19 sourced, 20 derived, 11 simulated;
  - everything else simulated: the six tariff states and every spread, odds and correlation, each anchored on dated sources with its reason written.
- **Rulings:**
  - **R1:** China's export-control lapse and the truce's failure are one political event. The tracks priced it at 0.15 (tariffs) and 0.32 (quotes). The lapse is now tied to the tariff states: 0.05 in W0 and W1, 0.15 in W2 and W3, 0.90 in W4 and W5. That gives 0.24 within the year. A lapse falls on day 38 or later, never both.
  - **R2:** a maker's delay in a world = its own slip + the largest event delay that hits it.
  - **R3:** all expediting rows are kept; which ones the model uses waits on P-017.
  - **R5:** the Taiwan quarantine is one event across quotes and lanes.
  - **R6:** the Taiwan drills count once, on the lanes.
  - **R7:** the Red Sea re-diversion needs the Suez return.
  - **R8:** the US port fees on Chinese ships return with the truce lapse (0.90 in W4 and W5).
- **The event columns** give each event's marginal chance, its chance by tariff state, its trigger and its exclusive group. A scratch sampler that reads them reproduced every event's chance within sampling noise.
- **Not applied:** R4 (event timing) changes the model, so it is item 5 of P-017. Expediting prices that rise in bad worlds are left out, to keep the average-world bound (D-048); the expected expediting cost is biased low.

## O-014 · Pass 1's ocean days are planned schedules
**Status:** Decided → D-050 (you: "Keep pass one as it is", 2026-12-04) · raised 2026-12-03 · from R-048

- **Finding:** the ocean `days_typ` in `lanes.csv` come from carriers' planned schedules. With 47 to 53% of vessels on time and late ones 6 to 7 days late, the real median is 3 to 5.5 days longer.
  - `days_typ` is about the 15th to 21st percentile.
  - `days_bad` is about the 90th.
  - Air and truck `days_typ` sit near the median.
- **Effect:** pass 1 plans ocean timelines that most shipments miss. It can call a slow ocean plan on time when the typical shipment would be late.
- **Options:**
  - **(a) Keep pass 1 as it is,** and say plainly that its ocean days are planned schedules. Pass 2 tests the pass-1 plan in its worlds and shows what the optimism costs.
  - **(b) Re-base pass 1's ocean days to the median** from `lane_spread.csv`, and re-run milestone 1's cases (150 checks).
- **Claude's recommendation:** (a). Milestone 1 is closed and its cases are pinned to these days, and pass 2 measures the gap anyway. Choose (b) if pass 1's plans should stand on their own.

## P-017 · Pass-2 formulation: changes the world data ask for
**Status:** Accepted → D-051 (you: "And approve", 2026-12-04) · proposed 2026-12-03 · from R-047, R-048 and R-050 · summary in `docs/pass2-formulation.md` §10.1

1. **A start day per duty event, not per state** (R-047).
   - Most tariff states hold two or three new duties with different start days (W3: days 112, 202 and 210).
   - With one start day per state, a promise would be tested against the wrong day for most duties.
   - **Change:** $T^{\mathrm{eff}}_{e\xi}$ per duty event, and a promise $w_{ke}$ per entry and event. C21, C22 and S5 are written per entry and event (at most three events per entry).
2. **Buy back only delay known before shipping** (R-050, R-048).
   - A container at sea cannot be switched to air. As written, the second stage sees the whole world, so it could "switch" exactly in the worlds where the ship turns out late.
   - **Change:** each world's extra lane days split into a part known before departure (named events such as blank sailings, port closures, strikes, canal limits and blockades, to be tagged in `lane_events.csv`) and the rest (vessel lateness, exams, dwell).
   - The bound becomes the switch days + the known part + 1 to 2 destination days. Cautious by design.
3. **Two price segments per option, cheapest first** (R-050).
   - On China and SE Asia to the US, premium ocean buys the first 5 to 13 days at about a twelfth of the straight-line price per day, and air the rest. The straight line over-prices a 13-day buy-back about 12-fold.
   - **Change:** two expediting variables per option, each with its own bound and price. The cost stays convex, each world stays an LP, and the cuts stay valid.
   - Air and truck options gain a short premium segment (express air, team trucking: 1 to 2.5 days).
   - Matson's 13 days include landing at Long Beach instead of Oakland; the code counts the truck leg to the Bay Area in them.
4. **The ψ grid** (R-050). Sweep ψ in fine steps from 0 to about \$150 per robot per day, then the three anchors per robot (HUM \$46 / \$279 / \$730; COB \$12 / \$97 / \$493; AMR \$11 / \$66 / \$365). A rough check puts the humanoid order of 100 switching plans near \$29.
5. **Event timing (Claude's call; R4 in RECONCILE.md).**
   - A lane event's window is tested at a departure day that does not depend on the plan: the origin site's earliest ready day, from a forward pass with the fastest upstream options.
   - If lane days depended on the plan, the worlds would stop being fixed data, and the Benders cuts and the average-world bound would fail.
   - Cost: a shipment that leaves much later than its earliest day can be tested against the wrong window.

**Not proposed:** expediting prices that rise in bad worlds. The worlds would then differ in costs, not only in right-hand sides, and the average-world bound would fail. The bias is recorded in the formulation's §11.

**Why now:** the code follows the formulation (D-025). These change the code's world sampler, constraints C21, C22, S3 and S5, and the expediting variables.

## D-050 · Pass 1 keeps its ocean days
**Status:** Decided (you: "Keep pass one as it is") · 2026-12-04 · resolves O-014

- **Decision:** pass 1 keeps `days_typ` from `lanes.csv`. For ocean lanes these are carriers' planned schedules, about the 15th to 21st percentile of real transit (R-048).
- **What follows:**
  - milestone 1's results and its 150 checks stand;
  - the pass-1 docs say what the ocean days are;
  - pass 2 prices the pass-1 plan in its worlds, which shows what the optimism costs (formulation §7).

## D-051 · P-017 accepted: the formulation follows the world data
**Status:** Decided (you: "And approve") · 2026-12-04 · accepts P-017

- **Accepted:** all five changes:
  1. a start day per duty event;
  2. buy back only delay known before departure, plus a few destination days;
  3. expediting in price segments, cheapest first;
  4. the ψ grid;
  5. event timing at a departure day that does not depend on the plan.
- **Done:** written into `docs/pass2-formulation.md` §1–§9 (§10.1 now records them as accepted).
- **Next (D-025):** the pass-2 code, from an implementation plan.

## D-052 · World data in columns the code can read; R1 corrected
**Status:** Decided (Claude: data assembly) · 2026-12-04 · follows D-049 and D-051 · rulings R9 to R13 in `data/network/staging/pass2_worlds/RECONCILE.md`

- **Why:** the accepted formulation (D-051) draws worlds from rules that lived only in the tracks' notes: hit shares, start-day draws, correlations, and which lane delays are known before departure. The code should read columns, not prose.
- **R9:** `known_before_departure` on the 22 lane events. 11 yes (sailings, canals, routings, blockades, quarantine); 11 no (arise on the way, short notice, or mixed). Mixed events are marked no, to stay cautious.
- **R10:** quote events gain `start_day_high`, `start_lag_days`, `delay_draw` and `occurrence`. The new `quote_event_hits.csv` lists which sites each event hits.
- **R11:** wq's earthquake-or-fire event is split into Japan (0.10) and Taiwan (0.08).
- **R12:** `correlations.csv` holds the lane-group correlations and the quote copula's loadings. The lane matrix was checked to be a valid correlation matrix.
- **R13:** `expedite_lanes.csv` holds each service the model uses on each lane, in US$ per kg over the option's own freight (10,000 kg per container or truckload, as in `lanes.csv`).
- **R1 corrected:** D-049 tied China's magnet, battery and graphite effects (E01a to E01d) to the day-38 lapse only. wq's note says the later lapse brings them too. Their chance rises from 0.15 to 0.24 (the chance of any lapse within the year).
- **Labels:** every new row is labeled. Transcriptions of the tracks' guesses are simulated; conversions of derived rows stay derived.

## P-018 · Pass-2 code plan and the calls it makes
**Status:** Accepted → D-053 (you: "All decisions, we'll go with your recommendations", 2026-12-04) · proposed 2026-12-04 · implements `docs/pass2-formulation.md` (D-048, D-051) on the data of D-049 and D-052

**The plan:** `docs/superpowers/plans/2026-12-04-pass2-model.md`, 15 tasks in order:
1. world-table columns the code can read;
2. the `stage1` switch on pass 1's model;
3. data types, table reader and a chain toy;
4. the scenario (duties per entry, expediting segments and prices);
5. the world sampler;
6. the second stage as rows, the world LP, its cut and critical path;
7. each world recomputed;
8. first stage and the extensive form, refereed by brute force;
9. branch-and-Benders-cut;
10. out-of-sample pricing;
11. the baselines (EV/EEV, WS, the pass-1 plan, robust Γ);
12. SAA statistics, the pilot and the ψ sweep;
13. reality checks, report and command line;
14. pass 1 reproduced, and Benders against the extensive form on real data;
15. real runs and the docs.

**Pass 1 stays as it is (D-050).** Its one code change is a `stage1` switch on `network/pass1/model.build` that leaves out the timeline, the bond and the budget. With the switch off, the model must be identical: checked by an `.lp` file diff and the pass-1 suite.

**The 14 calls** (the plan's "Calls this plan makes"; logged as D-053 when Task 1 starts, unless you change them):
1. `lane_spread.csv` gains `group`, `fit_shift`, `fit_mu`, `fit_sigma`, read from the notes (all 157 hold them; they reproduce P10/P50/P90 within 0.25 days). The three-quantile closed form fails on 10 rows with rounded quantiles.
2. Service roles: destination levers, premium services, and switch rows (not priced: the switch uses the straight line).
3. The cheapest premium service is the lowest price per day saved.
4. The quote copula as wq writes it; the days late use their own normal draw.
5. A triggered lane event starts its window at the later of its own start and its trigger's.
6. The rush customs filing is priced per option, so an entry with two used options can pay its \$150 twice.
7. The ψ grid uses the per-robot anchors times N (F§8). `lateness.csv`'s own order rows differ at N = 100 (HUM low: \$3,497 against \$4,577), probably a damages cap; they are not used.
8. Worlds per tariff state by largest remainder, at least one each; S < 6 refused; S = 100 until the pilot.
9. Hard promise rows when ψ^p > 1e8.
10. Robust bad cases: `days_bad`; quote + late-days P90 + the largest likely event (wq); no promises.
11. Out of sample, a new duty is paid when goods arrive after its start day, and the bond uses the duty paid.
12. Reality-check thresholds: VSS above 7.9% of RP (A-010's largest spread), EVPI near 0, expediting on 90% of used options in the median world, any promise broken.
13. Real runs: each robot at N = 10 with milestone 1's tight deadline and budget; HUM at N = 100, D = 270.
14. Reproduction set: every cost-minimizing solve in milestone 1's `cases.json`, plus the no-plan cases.

**Not built:** Magnanti–Wong cuts (only if the pilot shows a slow tree, F§6.3) and integer L-shaped cuts.

## D-053 · P-018 accepted: the pass-2 code plan, built natively
**Status:** Decided (you: "All decisions, we'll go with your recommendations") · 2026-12-04 · accepts P-018

- The 14 calls in P-018 stand as written (the plan's "Calls this plan makes").
- **Execution:** Native. Claude builds every task in this session, test first, keeping a progress ledger so the work survives a context reset. One fresh reviewer on the strongest model checks the whole build at the end.
- The plan is updated for D-054 and D-055 before the build starts.

## D-054 · A late penalty that rises with each day
**Status:** Decided (you: the shape, "exponential instead of linear… the longer the delay, the greater the penalty gradient"; Claude: the growth from your example, and the cap) · 2026-12-04 · changes P-016's linear penalty ψ·ℓ

- **The penalty:** being ℓ days late costs f(ℓ) = ψ·(g^ℓ − 1)/(g − 1). Day k costs ψ·g^(k−1), so each day costs g times the day before.
  - ψ is the first day's cost, for the whole order (N times the per-robot value, as before).
  - g = 1.65 from your example: with ψ = 20, ten days cost 20 × 228.6 ≈ 4,570 (you said 4,000 to 5,000). Fourteen days cost about 1,700 times the first day, twenty days about 34,000 times.
- **How it is solved:** the lateness is split into one-day pieces in [0, 1], each priced at its day's cost. The prices rise, so the LP fills them in order. The penalty is convex, so each world's problem stays an LP, the Benders cuts stay valid, and the average-world bound still holds.
- **Cap:** once a day's cost passes $10 million, every later day costs the same. This keeps the numbers in a range Gurobi handles well. With HUM's middle anchor (N = 10, $2,795 for the first day) the cap is reached after day 17, when the penalty already totals about $21 million.
- **Linear kept:** g = 1 gives P-016's linear penalty; the real runs show both.
- **What to expect:** with this growth, a 10-day delay of a 10-humanoid order costs about $640,000 at the middle anchor, close to the order's own cost. The model will pay a lot for expediting, and for safer plans, to keep any world from running more than a week or two late.

## D-055 · Distributions in place of averages where it matters
**Status:** Decided (you: the direction, "integrate a normal distribution or their corresponding correct, accurate distribution"; Claude: where, from A-012) · 2026-12-04 · reverses P-017's "not adopted" on expediting prices

A-012 went through every place pass 2 uses a number for something uncertain.
- **Already a distribution:**
  - lane days (fitted to the researched quantiles, with correlated group factors);
  - quote lateness (a copula, then lognormal days);
  - event delays (triangular);
  - tariff states and event occurrence;
  - the out-of-sample estimate (5,000 fresh worlds, with a normal interval).
- **Changed:**
  1. **Expediting prices surge in bad worlds.** In a world where an origin's ocean lanes run past their bad case, its premium and switch prices are multiplied by a draw uniform in [1.2, 1.5] (the expediting research's suggestion, R-050: air rates jump when ocean is disrupted, Matson sells out). Destination levers keep their price. Before, one fixed price was used and the expected expediting cost was biased low. The average-world block now prices expediting at the lowest price any world has (multiplier 1), which keeps its bound valid, a little weaker. New table `inputs/worlds/expedite_surge.csv` (simulated, reason written).
  2. **Lane days follow all four researched quantiles** (P10, P50, P90, P99), not a lognormal fitted to three. The three-point fit missed P99 by up to 0.7 days short (local truck lanes) and 2.1 days long (transpacific ocean). With a penalty that rises each day, the tail matters.
  3. **Out-of-sample intervals also by bootstrap.** The rising penalty gives the per-world costs a long tail, where the normal interval can be too narrow. The wider of the two is used for the gap target.
- **Kept as averages, because they are exact:** carrying cost, the new duties and freight rates. Cost is linear in each, so the average gives the exact expected cost. They would matter only under the CVaR setting.
- **Averages by design:** the average-world plan (EV, a baseline) and the average-world blocks (a bound).
- **Still fixed:** make times (D-047). There is no researched spread for them. Adding one would need a research track and your say (D-013).
- **Build ruling on the surge's trigger (2026-12-04, Claude, within "Claude: where"):** the plan read "an origin's ocean lanes run past their bad case" as *any* of the origin's ocean options. Measured on 4,000 HUM worlds, that fired in 30 to 64% of worlds per origin and in 97% of worlds somewhere, so surged prices would have been the normal price, not a bad world's. A "most of its lanes" reading fired in 0.1 to 3%. Adopted instead: the multiplier is drawn per route (origin and destination regions) and an option pays it when the ocean option with its own source and destination, its own departure day, runs past its bad case. A lane alone does that in 8 to 18% of worlds; 15% of US-bound ocean premium and switch segments are surged in a world, a mean price factor of 1.05. The bound argument is unchanged (the average-world block still prices at multiplier 1). Formulation §1 step 5 and §2, README and RECONCILE R15 updated.

## D-056 · S = 100, and the extensive form when the numbers are too large for Benders
**Status:** Decided (Claude, by the plan's rule: "the largest S in the pilot whose solve stays under 300 s per replication for every robot, using the faster method"; raising S is your call) · 2026-12-04 · from A-015

- **The pilot** (A-015, `results/pass2/pilot/pilot.json`): at growth 1.65, the extensive form solved S = 100 to optimal in 17 s (HUM), 69 s (COB) and 29 s (AMR). At S = 200 it took 69 s and 193 s for HUM and COB, but AMR did not finish in 300 s.
- **Benders was faster where it worked, but not reliable.** It matched the extensive form in 5 of 12 pilot solves. In the rest it reported a costlier plan as optimal, or stopped at the time limit.
  - The cause is the size of the numbers. A cut carries the dearest late day's price ($13.9 million) times a big-M of over 1,000 days, set by the quote-slip tail (A-014). Every cut was valid, but at that scale Gurobi's search discarded the region holding the optimum.
  - With the linear penalty both methods agreed.
- **Rule in the code:** when a sample's cut scale (dearest late day × largest big-M) passes 10⁹, the level at which Gurobi itself warns, a Benders request is solved as the extensive form and `summary.md` says so. Benders stays available for smaller scales, such as the linear penalty. The final review lowered the limit to 4 × 10⁸, the largest scale checked (D-057).
- **What would change this:** a bound on the quote-slip tail, a lower day cap or a ceiling on the total penalty would shrink the numbers and may bring Benders back. Those are your calls (A-014).

## D-057 · Final review fixes: one cost rule for the SAA gap, Benders only where checked, and saying why no plan fits
**Status:** Decided (Claude, rulings in the fix pass of the plan's final review; ledger `.superpowers/sdd/2026-12-04-pass2-model/progress.md`, "Final:" lines) · 2026-12-04 · from A-016

- **The review:** a fresh reviewer read the whole pass-2 build. It found one critical bug and six important issues. Two of its minors were raised to important because a person reading the results would be misled. Each was fixed test-first (a test that failed, then passed; full suite 310/310).
- **Pricing fixes:**
  - A promise kept by expediting to arrive on the duty's start day itself was charged the whole new duty: a strict comparison read the arrival as $10^{-14}$ days late. Kept promises now pay nothing, and an unpromised arrival must beat the start day by more than float noise.
  - Out-of-sample pricing ignored `--duty-mode every_import`, so the model and its pricing used different rules there.
- **The SAA gap now prices both bounds the same way.** The lower bound is the model's optimum, where an entry without a promise pays the new duty in every world of a duty state. The upper bound had priced the plan under the real step, which is cheaper, so the "gap" went negative (HUM, linear penalty: −\$22,145, reported as "target met").
  - Both bounds now use the model's rule, so the gap measures distance from the model's optimum.
  - The same plan's cost under the real step is reported beside them (`ub_real`). That is the number to plan around.
  - **Cost if wrong:** the gap judges the cautious model, not the real step; a plan the real step would rank better is not seen by it.
- **Benders runs only where it was checked.** The limit falls from 10⁹ to 4 × 10⁸. At the linear penalty with ψ raised up to 100 times (scale up to 4 × 10⁸), Benders matched the extensive form in 6 of 6 solves; at 1,000 times (3 × 10⁹) it missed once (`results/pass2/pilot/benders_scale_check.jsonl`). None of the evidence runs changes method.
- **Saying why:**
  - When the solve finds no plan and a budget is set, the run names the tariff states that need a promise to fit it and says a hard promise must hold in every sampled world. Before, it printed only "infeasible".
  - A robust Γ with no plan says whether the budget or the deadline broke it.
  - A new flag catches a budget met only on paper: with soft promise rows, a sampled world misses a promise the plan fits the budget with.
  - `summary.md` states the solve's status and MIP gap.
  - An SAA replication with no plan is left out and reported, instead of ending the run.
- **Open for you (A-016):**
  - The robust model keeps the budget in every tariff state and makes no promises, so HUM's \$800,000 makes every Γ infeasible. Should it check the budget at the mean duty, or keep promises that hold at the bad-case days?
  - With soft promise rows, should a promise the budget relies on become a hard row?
  - With hard promise rows (HUM), the SAA lower bound estimates a model where every promise holds in every world, while the upper bound lets promises break and pay duty. On HUM one replication's sample forced a costlier plan and put the lower bound above the upper (A-016, finding 4). Should those runs report the gap as a comparison rather than an optimality gap, or should the model price a broken promise at its real duty (a yes/no recourse, no longer an LP)?


## D-058 · A linear late penalty with a ceiling, in place of the rising one
**Status:** Decided (Claude, under your instruction of 2026-12-04: "if linear penalty is better, just go with the linear penalty… All of the design should be tailored to the real world… make your own decisions") · 2026-12-04 · changes D-054's default; from R-052

- **What the real world does** (R-052, `docs/research/pass2-reality/wp-late-penalty.md`):
  - 13 of 14 supply and equipment contracts found charge a flat rate per day or week; the one exception rises about 15% per 30-day band (Gesner v Bombardier, 2010). None compounds. Courts enforce flat liquidated damages that match a real loss.
  - The buyer's real loss per day is about the rent of a substitute robot. That is ψ's middle anchor.
  - Every contract caps delay damages, usually at 5–15% of the price. At the cap the buyer may terminate after a final notice and buy elsewhere; Orgalime S2012 caps total compensation, termination included, at 15%.
- **Why D-054's penalty failed the real-world test:** at g = 1.65 a delay of 20 days cost about 34,000 times the first day, up to \$10 million a day. HUM's runs priced plans at \$191 million for an order worth about \$1 million (A-016). No contract or loss behaves like that.
- **The penalty now:** ψ per day late (the robot's middle anchor × N), up to a ceiling C per world.
  - C = 15% of the order's value = `late_cap_share` × N × `sale_price_per_robot` (`lateness.csv`, R21). At N = 10: HUM \$150,000, COB \$60,000, AMR \$52,500. At ψ's middle anchor the ceiling is reached after 53.7 days (HUM), 61.9 (COB) and 79.8 (AMR).
  - Sensitivities: 5% (ABB/ZVEI), 10% (the centre of the sourced LD caps), 20% (Jotun's buyer-side amendment); `--late-cap-share`.
  - Sale prices are simulated guesses inside public ranges: HUM \$100,000 (\$30k–250k), COB \$40,000 (\$30k–60k), AMR \$35,000 (\$25k–80k).
- **How it is solved:** min(ψℓ, C) is concave, so the ceiling needs one binary per world, in the first stage: the world either pays its late days or pays C with its lateness row switched off (S4). Each world's problem stays an LP, so the cuts stay valid; the average-world block uses the state's weighted share at the ceiling; a path cut is switched off in a world at the ceiling; out of sample each world is priced both ways and the cheaper kept. Tested against brute force, the extensive form and Benders on toys (343 tests then).
- **Kept as settings:** `--growth 1.65` (D-054) for comparison; it is capped at C too. `--no-late-cap`; `--late-cap` in US\$. The ceiling belongs to the penalty mode only.
- **Found in the final runs (A-017):** once every plan a request can choose would pass the ceiling, a late day costs nothing more, and the model takes the cheapest plan however late it runs.
  - HUM's tight request does this at a 5% or 10% ceiling, at ψ's high anchor, and under g = 1.65: about 99 days late against 25.
  - That is how a capped delay clause works, with the ceiling standing for the seller's whole exposure. A seller who would also lose reputation or follow-on orders should read the 20% or no-ceiling runs.
  - COB's and AMR's plans do not change with the ceiling.
- **Cost if wrong:** a buyer whose loss really jumps (a line launch, a peak season) is under-priced; ψ's high anchor is the scenario for that. If real sale prices differ, C moves with them.

## D-059 · Every delay stops at the worst real case found
**Status:** Decided (Claude, under your instruction of 2026-12-04: "there should definitely be a capped delay… I don't want to see those off-grade data") · 2026-12-04 · from R-051, R-053; rulings R16 to R21

- **The fault** (A-014, A-017): a late supplier's slip was an uncapped lognormal through P50 and P90. For the 35/120-day rows its P99.9 was 683 days and its P99.99 1,250; across 5,000 worlds one draw reached 2,551 days, and 12% of worlds held some delay over a year. No source shows a buyer waiting that long: past a few months buyers re-source, redesign or cancel (R-051, R-053).
- **Supplier caps (R16):** a site with a quote of Q days stops at min(max, max(floor, 1.5 Q)) for the ordinary slip and min(max_all, max(floor_all, 2 Q)) with events. Maximums (floors): electronics and silicon 180 (45), 270 (90); power, sensing, motion 150 (45), 270 (60); battery 120 (30), 180 (60); metals 90 (30), 180 (60); structure 60 (30), 120 (60). A draw past the cap sits on it: the part was re-sourced at the cap.
  - **Two tracks disagreed:** wr asked 365 days for chips with events (backed by 9–12-month slips in 2021–22); we asked a flat 180 for everything (the longest real waits, Renesas 2011 and the 2022 MCU stretch). Chose 270: about the worst 2021–22 chip slips, and once the blockade is a re-source (below) no single event needs more than 240.
- **Crisis-level P90s (R17):** 13 rows with P90 of 109–120 days described a 2021-type crisis in a baseline with no named event, and overlapped the memory squeeze. Lowered to 90 (low confidence).
- **Taiwan (R18):** a quarantine (0.015; 7/30/90 days; chips still fly) and an exclusive blockade (0.005) in which Taiwan supply is lost and the plan's Taiwan parts are re-sourced, written as 90/150/240 days. Spillovers 0/7/30 (hit share 0.3) and 60/120/240 (0.7). Lane rows E18 (ocean 3/10/30) and E18A (air 1/3/10) fire with either.
- **Events (R19):** reducer crunch 14/30/90; LNY blank sailings, typhoon and peak rolls high 14; West Coast port stoppage 1/5/21; border rail lanes 1/5/12.
- **Lanes (R20):** each lane stops at max(P50 + the mode's worst real added days, P99): ocean +60 (the 2021–22 record), air +14, truck to or from Mexico +7, other trucks +5, rail +15. Base days and base plus events both stop there; the part known before departure counts only days actually added.
- **Result** (A-017): the longest supplier delay in 5,000 worlds is 270 days (was 2,551); no world holds a delay over a year (was 12%); the longest lane delay is about 64 days over typical. Across all candidate sites, 2.3–5.4% of late quote draws sit on the ordinary cap and 0.3–0.6% on the total cap; for the shortest electronics quotes (PCBA, 14–21 days, capped at 45) it is 14–19% of worlds, below the row's researched P90. That is the cap's intent: a short quote is re-sourced before it slips as far as a long-lead chip.
- **Not modeled:** the re-sourcing premium at a cap (+5–20% chips, +10–30% motion and sensing, +25–100% structure). Its expected cost on the final plans is \$2,122 (HUM), \$1,235 (COB) and \$344 (AMR) per order of 10: 0.4–1.0% of the turnkey makers' spend, 0.2–0.7% of expected cost (A-017). It stays out of the model: it is below the SAA's 1% resolution, and the premiums are mid-points of wide ranges. *Corrected 2026-12-05 (A-017): this line first said "about 0.1% of parts spend" and "0.3–0.6% of late quote draws sit on a cap"; both counted only the total cap, not the ordinary one.* The blockade's lanes keep the quarantine's days.
- **Cost if wrong:** caps too low hide a real long wait; too high bring back off-grade worlds. Every cap is in the data with its reason, and the merge reruns in a second.

## D-060 · The open calls after A-016, settled: S stays 100, HUM's gap read as a comparison, the robust budget at the mean duty, no hard row for a paper budget
**Status:** Decided (Claude, under your instruction of 2026-12-04: "for the rest, go with your recommendations… make your own decisions") · 2026-12-05 · from A-016, A-017; settles D-057's open items and calls 3–6 of the 2026-12-04 list

- **S stays at 100 (call 3).** On the final runs (A-017) the 95% end of the SAA gap is 0.01–0.24% (HUM 0.17%, COB 0.24%, AMR 0.01%), all under the 1% target. The ten replications' plans cost within 0.2–1.5% of one another out of sample. S = 200 would make each solve about four times slower (69 s against 17 s for HUM's extensive form, A-015) for a gap already under target. The lower bound's own interval (± 0.3–0.6%) now limits the gap, not the plan; more replications (M) are the cheaper way to narrow it, each one more solve of the same size.
  - **Cost if wrong:** a request whose per-world costs spread more (a looser deadline, a larger order) may need more; the run reports its own gap, so a miss shows.
- **HUM's gap is read as a comparison (call 4).** With hard promise rows the lower bound solves a model where every promise holds in every sampled world; out of sample a promise can break and pay its duty. When the best plan broke a promise on the fresh worlds, `summary.md` says the gap is a comparison, not an optimality gap, and names the promises broken. Pricing a broken promise at its real duty instead would make the world problem a yes/no recourse, not an LP, and the cuts would no longer hold (F§6.2).
  - **Cost if wrong:** the gap of such a request overstates nothing but cannot certify the plan; the out-of-sample cost and the pass-1 comparison still stand.
- **The robust Γ model checks the budget at the mean duty (call 5):** Σ P Z ≤ B, the same mean the model's cost is. A state whose cost runs past B is reported with its overrun. Promises that hold at bad-case days were not added: the robust model has no expediting, so it would promise only what its bad-case timeline keeps anyway. HUM's tight request is still infeasible at Γ = 0, now because even the mean cost of the cheapest on-time plan (\$817,469) is above \$800,000.
  - **Cost if wrong:** in a bad tariff state the robust plan can spend past B, as pass 1's does; the overrun is reported.
- **No hard row for a budget met only on paper (call 6).** The `budget_on_paper` flag stays a flag. No final run raised it. A hard row would make the sample's worst world set the plan for a promise the duty may never test.
  - **Cost if wrong:** a plan can fit B in the model and overrun it in a world where a promise breaks; the flag names such worlds.

## D-061 · The SAA upper bound is priced on worlds apart from those that chose the plan, and a stopped replication is said
**Status:** Decided (Claude, under your instruction of 2026-12-04; question-too-good rule D-023) · 2026-12-05 · from A-017

- **The fault:** the best of the M plans was chosen by its mean on the 5,000 shared fresh worlds, and that same mean was reported as the upper bound. The least of M noisy estimates flatters the chosen plan, so the upper bound was biased low (the "winner's curse"). SAA's upper bound needs the chosen plan priced on an independent sample (Mak, Morton and Wood 1999). All three requests had the lower bound above the upper (D-023).
- **The fix:** the best plan is still chosen on the shared worlds (seed + 1000); its upper bound and its cost under the real step are priced on a second set of 5,000 (seed + 2000). `saa.json` gives `ub_worlds` and `ub_broken`. Test-first; suite 399.
- **What it changed:** little. HUM's upper bound moved from \$772,388 to \$772,003, AMR's from \$160,880 to \$160,783, COB's from \$179,714 on the worlds that chose it to \$179,941; all within the interval. The crossed bounds come from hard promise rows (D-060) and noise, not from the choice.
- **A replication stopped by the time limit is now said.** Under load, COB's extensive form stopped at 300 s in 5 of 10 replications with the proven plans; their bounds, up to \$2,397 below the optimum, loosened the lower bound to \$179,519 (proven: \$180,414). `summary.md` now names such replications with their found value and bound (`saa.json` `time_limited`). COB was rerun alone with `--time-limit 1200`. Test-first; suite 400.
- **Cost if wrong:** none for the plan; the second pricing adds two runs over 5,000 worlds per SAA run (about 1–2 minutes).

## D-062 · A flow whose binary is off is no flow
**Status:** Decided (Claude, under your instruction of 2026-12-04; question-too-good rule D-023) · 2026-12-05 · from A-017

- **The fault:** HUM N100's first run (Benders, stopped at 300 s under load, MIP gap 18.8%) priced its own plan at \$7.07M on the very worlds where the model valued it at \$6.05M. Its incumbent bought 0.0002–0.005 units at four makers whose open binary was 0 (FRAME Jabil, STRUCT Fictiv, Minth, Nemak): a quantity left in a big-M row (q ≤ cap·z) within the solver's integrality tolerance. The model charged no setup for them; pass 1's recompute, which the pricing uses, counts any quantity above 10⁻⁹ and charged each one's whole setup (\$972k in all), and the pricing put their quotes on the timeline.
- **The fix:** pass 2's plan builder (`first_stage.plan_from`, through which the extensive form, Benders and the robust model all pass) drops any quantity whose maker's binary is off and any lane flow whose lane's binary is off, and records what it dropped (`plan.extra["leaks"]`); `summary.md` says so. Pass 1's own extraction is unchanged (D-050: pass 1 stays as it is; its 150 checks met no leak). Test-first; suite 402.
- **Reach:** of the 15 saved plans, only HUM N100's leaked. The N = 10 runs' numbers are unchanged; they were rerun on the final code so every quoted run comes from one code.
- **Cost if wrong:** none: a dropped flow is at most cap × the integrality tolerance, below one unit, and the model never paid for it.

## D-063 · HUM's order of 100: the extensive form at S = 50, stopped at a 1% MIP gap
**Status:** Decided (Claude, under your instruction of 2026-12-04) · 2026-12-05 · from A-017; for N = 100 only, the N = 10 runs keep D-056 (S = 100, gap 0)

- **Why:** at N = 100 the first stage is far harder. Benders stopped at 300 s with an 18.8% MIP gap on a plan late in every world; the extensive form at S = 100 reached 1.7% in 30 minutes on a loaded machine. Ten replications at gap 0 would take many hours, and the SAA cannot resolve cost differences below about 1% anyway (D-060).
- **Settings:** `--method ef --mip-gap 0.01 --time-limit 1800`, S = 50, M = 10, S′ = 5,000; the ψ sweep at S = 25. A replication stopped by the time limit, or at the MIP gap, adds its proven bound, not its value (D-061, D-065).
- **Cost if wrong:** a plan within 1% of the sample optimum, not at it; at S = 50 the sample gap is wider. Both are stated in the run's `summary.md` (`--mip-gap`, `--S`), and the SAA gap measures the result.
- **Result (A-017 finding 11; after D-065):** \$5,210,167 ± \$11,043 expected out of sample, late in 28.0% of worlds, 6.95 days on average; pass 1's plan costs 4.2% more and the average-world plan 11.4% more. SAA gap \$95,516 (1.8%, at most 2.8%): the 1% target is not met at these settings, and about half the gap is the solvers' 1% stop. Each replication took 8–10 minutes on a loaded machine; none hit the time limit.

## D-064 · The extensive form's worlds are the plan's own LPs, and a promise missed by floating-point noise is kept
**Status:** Decided (Claude, under your instruction of 2026-12-04; question-too-good rule D-023) · 2026-12-05 · from A-017

- **The fault:** two COB sensitivities (ceiling 5% and 20%) ended with recompute problems. In 13 of 100 worlds the extensive form had the robot ready 0.0009 days before the plan's own timeline, about \$0.9 a world.
  - Re-solving showed why: 14 first-stage binaries ended within 10⁻⁶ of 0 or 1, inside Gurobi's integrality tolerance (10⁻⁵). One used option's binary sat at 1 − 9.6 × 10⁻⁷, which loosened its big-M timeline row (M of 920–1,037 days) by about 0.0009 days.
  - The extensive form read each world's timeline from its own copy in the MILP. Benders already priced each world at the rounded plan.
  - It is D-062's tolerance leak, seen in the timeline instead of the flows.
- **The fix:** the extensive form now takes each world's solution from the world's own LP at the rounded first stage, as Benders does. The plan's in-sample cost is the first stage plus those worlds; `plan.extra["mip_objective"]` keeps the solver's value. The plan itself is unchanged.
- **A second, smaller fault it uncovered:** the recompute's timeline walk counted a promise missed by 9.9 × 10⁻¹⁴ days, which is floating-point noise, and priced it at the promise price of \$2.3 × 10⁸ a day: \$0.00002.
  - Misses below 10⁻⁹ days now count as noise, as the out-of-sample pricing already treated them.
  - The broken-promise counts in the reports never used the walk, so they are unaffected.
- **Tests:** both fixes test-first. The first test forces used binaries into [0.99, 1] on a toy with roomy capacities, as on the real data. Suite 404.
- **Reach:** no plan and no out-of-sample cost changes; in-sample costs, the SAA lower bound and WS move by cents. Every quoted run was rerun on the final code, and the earlier ones are in `superseded/before-D064/` folders.
- **Not done:** Gurobi's `IntegralityFocus`, or a tighter tolerance, would curb such values at the source, but would change solve paths and times everywhere. Pricing at the rounded plan makes the reported numbers exact whatever the solver leaves.
- **Cost if wrong:** none for the plan. The first stage's own cost is still read at the solver's values: at most a setup × 10⁻⁶, a few cents.

## D-065 · A replication stopped at a MIP gap adds its proven bound, not its value, to the SAA lower bound
**Status:** Decided (Claude, under your instruction of 2026-12-04; question-too-good rule D-023) · 2026-12-05 · from A-017 (finding 11)

- **The fault:** HUM's order of 100 stops each replication at a 1% MIP gap (D-063). Gurobi reports a solve that reaches the gap as optimal, so the SAA averaged the replications' found values into its lower bound. A found value can sit up to the gap above its sample's optimum, and a mean of such values is no lower bound: it read \$5,207,803 and a gap of \$50,177 (1.0%).
  - D-061 already put a time-limited replication's proven bound in. A solve stopped by its MIP gap is short of proof in the same way.
- **The fix:** a replication is proven when the solver says optimal and the run asked for a MIP gap of zero, or the gap reached is under 10⁻⁹. Any other replication adds its proven bound, and `summary.md` names it with its found value and bound (`saa.json` `stopped_at_gap`).
  - The N = 10 runs ask for gap 0, so they take the same path as before by construction: their numbers do not change.
  - Test-first: a replication marked optimal at a 0.8% gap with its bound \$7 below its value adds the bound, and a run at gap 0 adds its values. Suite 406.
- **What it changed:** the order of 100 was rerun. Its plans, out-of-sample costs and upper bound match to the dollar. All 10 replications had stopped at the gap (0.71–0.98%).
  - The lower bound is now \$5,162,464 ± \$40,081, and the gap \$95,516 (1.8% of the upper bound; at most \$146,628, 2.8%).
  - The 1% target is not met. About \$45k of the gap is the solver's stopping gap, and the rest is sampling at S = 50 and the hard promise rows (D-060). The earlier run is in `results/pass2/runs/superseded/before-D065/`.
- **Not done:** running the ten replications to a 0.1% gap, or at S = 100, would narrow the gap but take many hours a run (D-063). The order of 100 is a sensitivity on order size, and its out-of-sample cost and comparisons do not depend on the lower bound.
- **Cost if wrong:** none for the plan. The order-of-100 plan is certified within about 2–3% of the model's optimum, not 1%; the run says so.

## D-066 · The project report: a typeset PDF with 4 pages of body, an appendix and seven figures drawn for their one idea
**Status:** Decided (you): "Typeset PDF", 2026-12-05, after seeing the Claude Doc draft's pages; the layout and figure calls below are Claude's · 2026-12-05

- **What you asked for:** a report of the whole experiment, 4 pages of content plus an appendix, in six parts (why, factors, pass 1, pass 2, data, results), with graphs designed for the idea each one shows and readability first. The code goes to GitHub, so the appendix outlines it. Four limits must be said: the N = 100 SAA gap of 1.8% (2.8% at the 95% end) misses the 1% target; two cobot sweep points hit the time limit; ψ, the sale prices, expediting prices and tariff-state chances are simulated best guesses; there is no backup sourcing.
- **Why not the Claude Doc:** the draft ran to 11.5 pages of body with empty half pages, LaTeX shown as source and captions that named file paths. A doc cannot set two columns, place a figure beside its text or keep a figure from splitting. It stays as the earlier draft (https://claude.ai/artifact/8tEHA8MjBV8zTouoJXfpzb); the PDF replaces it.
- **How it is built:**
  - `report/build_report.py` writes `report/report.html`: the text, three tables and seven SVG figures. Each figure's numbers are typed in, with the run or file they come from named in a comment.
  - `report/print_report.py` prints it with the installed Chrome to `report/Building robots under uncertainty.pdf` (letter, two columns, serif body, page numbers), and saves `report/page/index.html`, the same page with its formulas already typeset, for the web copy.
  - On screen the page is one column of paper; in print it is two columns.
- **Layout calls (Claude):**
  - Every figure is one column wide. Chrome balances the columns ahead of a figure that spans both, which left a blank band at the foot of a page; column figures let the text run to the foot.
  - Each figure's title states its finding, and its subtitle says what is plotted. One accent blue marks the thing to look at; grey is context.
  - Figure 1, the factor screen, was dropped to fit 4 pages; its groups are in section 2's text and appendix B.
- **The seven figures:** pass 1's anatomy, each piece labelled with its lecture; the two stages of pass 2; the three data labels by kind of value; China–US ocean days with pass 1's day at P21; the cost of speed by robot; what planning for the spread saves; the humanoid's days late as the late cost rises.
- **Limits stated:** a "What is not perfect" box at the end of the results names all four you listed, plus two more: the humanoid and AMR gaps are comparisons, not proofs (D-060), and pass 1's US-content rule is checked per module and its own-plant steps cannot overlap.
- **Checked:** every number against the run summaries, A-017 and this log. A fresh reviewer then read the PDF pages and the source, and each finding below was checked against the run files before it was fixed:
  - The cobot and AMR plans do move with the cost of a late day (by at most 1.2% up front across their three anchors; the ceiling leaves them unchanged). The draft had said they do not move.
  - Figure 7's note said $7.5M per robot-day; the sweep tops out at $747,848 per robot-day ($7.48M a day for the order).
  - Appendix E said every tariff rate and date is sourced; only the Section 301 rates and their day 112 are.
  - Table 2 gave the Benders master as 18,500 variables; the AMR's has 11,770.
  - "Saves 4–17%" now reads "the average-world plan costs 4–17% more": the 17% is measured on the pass-2 plan's cost.
  - ψ's $279 middle value is derived (rental × 12 / 365), so it no longer serves as the derived-value example. The text now says the anchor is a judgment and the $730 high value a guess, and that the expediting surge and the tariff-state chances were not varied.
  - Also: the reason pass 2 samples time (a part waits for its slowest input), "3 levers" not "3 legs" in Figure 2, terms defined (MTZ, LP, Sections 301 and 232, UFLPA, recourse, project crashing), every figure and table referenced in the text, and how conflicting research values were settled.
- **Published:** the web copy is a private page, https://claude.ai/artifact/WFWJngpj3qFemnJweEkKWW (owner only until you share it).
- **Cost if wrong:** none for the model. A number typed into a figure could drift from its run if a run is redone; the source comment names the run to recheck.

## D-067 · A LaTeX edition of the report: a two-column paper typeset by Tectonic
**Status:** Decided (you): "can we just try the LaTeX for PDF? Make the report look like a professional thesis. Two columns", 2026-12-05, and "Tectonic via Homebrew" for the install; the layout calls below are Claude's · 2026-12-05

- **What it is:** the D-066 report set as a two-column academic paper, `report/latex/Building robots under uncertainty.pdf`: 4 pages of body, then references and the appendix on pages 5–7. D-066's PDF stays as it was, so the two can be compared.
- **Toolchain:** Tectonic 0.17 (`brew install tectonic`), a self-contained XeTeX that downloads only the LaTeX packages a document uses (cache about 48 MB in `~/Library/Caches/TectonicProject.Tectonic`). Homebrew also installed its libraries (freetype, graphite2, harfbuzz, icu4c, libpng), about 130 MB in all.
- **How it is built:** `python3 report/latex/make_pdf.py [--png DIR]`.
  - `export_figures.py` draws the seven figures with the same `fig_*` functions as the web page, sets their labels in Libertinus Sans (`report/latex/fonts/`, SIL Open Font License) and prints each with Chrome to a vector PDF in `report/latex/figures/`. A number changed in `build_report.py` changes both editions.
  - `report.tex` holds the text; Tectonic typesets it. The script reports the page count, the page where the references start (it must be 5), overfull lines and float warnings, and can write page previews with Quick Look (sips draws some pages on black).
  - The text is written twice, in `report.tex` and in `build_report.py`: an edit to one belongs in the other.
- **Layout calls (Claude):**
  - Letter, 10 pt Libertinus Serif with Libertinus Math, two columns; the figure labels use Libertinus Sans, so text, maths and figures are one type family.
  - Title block across both columns: title, subtitle, author and date, the abstract (D-066's summary) with keywords, and the four key results in a tinted panel beside it.
  - Numbered sections; section 6 has subsections 6.1 pass 1, 6.2 pass 2 and 6.3 Limitations, whose six points sit in a tinted box; section 7, Conclusion, holds the closing paragraph. Equations are numbered, and figure and table references link.
  - Figures are one column wide with captions below (finding in bold, then what is plotted); tables use booktabs rules with captions above. Table 1 spans both columns.
  - Thirteen numbered references replace appendix K, cited where each claim is made (China share, the FCC rule, tariffs, freight and supplier delays, late-delivery contracts, algorithm choice). Their titles were written from the links and not re-read on each page.
  - The appendix keeps D-066's content; its tables are numbered by section (Table G.1), the decisions list became Table I.1, and the pass-2 results table spans both columns.
- **Text differences from D-066's PDF:** headings only (Limitations, Conclusion), keywords, citations, one lead-in sentence in 6.2 ("Table 3 and Figure 6 price every plan on the same 5,000 fresh worlds. Four findings stand out."), and "Consigned make terms" in Table E.1, as in Figure 3. No number changed.
- **Checked:** every page looked at; no overfull lines and no float warnings; the body ends on page 4.
- **Before open-sourcing:** add the Libertinus licence (OFL.txt, from the font's home at github.com/alerque/libertinus) next to the fonts.
- **Cost if wrong:** none for the model. Two copies of the text can drift; `report.tex` names `build_report.py` in its header to keep them together.

## D-068 · The paper is rewritten for an outside reader: Model 1 and Model 2, plans and cost first, a route map
**Status:** Decided (you), 2026-12-05, from your review of the LaTeX paper; the calls marked Claude's are mine · 2026-12-05

- **Your instructions:**
  - "Change all of the pass 1 to model 1."
  - Drop "All 150 checks pass" from the paragraph on what goes beyond the lectures: "that's just confusing".
  - "This report is for someone else who hasn't done the experiment to read. Be professional and academically toned." The parts read as confusing because "the words are very tightly connected".
  - Data: explain why values are sourced, derived or simulated best guesses, and acknowledge it as a limitation.
  - Results: present "the optimal path and the corresponding cost" first, then the findings as side notes, "such as shrinking the time adds more cost".
  - "Ideally, the result can show an intuitive map of the route, the optimum route we picked. Two models in one map, but different color comparison." You chose one humanoid map with the cobot and AMR plans in a table, and approved the download of the land outline.
  - "Check again and again to ensure it is to an academic paper standard."
- **Names (yours, extended by Claude):**
  - Pass 1 is **Model 1** everywhere in the paper and its figures.
  - Claude's call: pass 2 is **Model 2**, for the same reason, and a world is a **scenario**, the standard term in stochastic programming.
  - Code folders (`network/pass1`, `network/pass2`), result folders, the logs and the design documents keep the working names. Each formulation document carries a one-line note, and Appendix J says so.
- **The report of record is the LaTeX paper** (`report/latex/report.tex`, built by `python3 report/latex/make_pdf.py`). Claude's call:
  - The HTML edition (D-066: `report/report.html`, its PDF and the published page) is frozen as it stood. Its text still says pass 1, pass 2 and world.
  - Its `fig_*` functions in `report/build_report.py` stay live, because the paper's figures are drawn from them. They now use the paper's names and colours, so a rebuild of the HTML page would mix new figures with old text. This replaces D-067's rule that a text edit belongs in both files.
- **Structure of the paper (Claude's layout, on your outline):**
  1. Introduction: the buyer's decision, two numbered questions, and a roadmap.
  2. Problem setting: robots and network; decisions, objective and constraints; which factors are modelled.
  3. Model 1: built from course models (Table 1: course model, role, adaptation); timing as a scheduling constraint (eq. 1); what goes beyond the course. The 150 checks are no longer mentioned.
  4. Model 2: why uncertainty matters; two stages (Figure 1); what is uncertain; a deadline priced rather than imposed (eq. 2); solution method; how plans are compared.
  5. Data: why three labels, with one example of each; how the data were assembled; the limitation, with the share of each plan's cost that rests on best guesses.
  6. Results: 6.1 experimental setup; 6.2 the optimal plans (Table 2 and Figure 2, then humanoid, cobot and AMR, then cost on the same scenarios); 6.3 four further findings.
  7. Limitations: estimated inputs; no backup sourcing; solution accuracy (the humanoid order of 100 has a 1.8% gap, 2.8% at the 95% end, against the 1% target; two cobot sweep runs reached the time limit; two gaps are comparisons).
  8. Conclusion.
- **Table 2, the optimal plans and their cost** (numbers from the run files by script, A-018): for each robot and each model, the deadline and budget, outside makers (in China, elsewhere), makers shipping by air, sea and truck; Model 1's own cost and ready day under nominal conditions; then both plans priced on the same 5,000 scenarios: expected cost, Model 1's extra cost, share of scenarios late, mean days late.
- **Figure 2, the route map** (`fig_map` in `report/build_report.py`, full width):
  - The humanoid order of ten, both models. Model 1 only in orange, Model 2 only in blue, lanes both use in grey; air solid, sea dashed, truck dotted.
  - A key inside the map lists the four parts whose maker changes. The function asserts that key against the run files, so it cannot drift from the plans.
  - Lines show which maker ships to the plant, not the route travelled, and the caption says so.
  - Land outline: Natural Earth 1:110m, public domain, `data/maps/ne_110m_land.geojson` (138 KB, downloaded with your permission).
- **Colours (Claude):** Model 1 orange `#c4581b`, Model 2 blue `#1b64be`, shared grey `#6f7782`, in every figure that compares the two.
- **Kept to four pages of body (Claude):** four supporting figures moved to the appendix (the anatomy of Model 1 to C, the data labels and ocean days to E, the cost of speed to F, the value figure and late-cost sweep to G), and so did the note on how the data were assembled (E). The body keeps the two-stage diagram and the map. Each table and figure sits on the page of the section that discusses it: Table 1 above Model 1, Table 2 above the results, the map on the facing page. The paper is 9 pages: body 1–4, references and appendix 5–9.
- **New appendix material:** glossary entries for scenario, tariff state and landed cost; a table of how Model 2 differs from Model 1 (D.1); rows for scenarios late and mean days late in Table G.1.
- **Supporting work:**
  - `report/latex/price_model1_plans.py` prices each Model 1 plan on Model 2's 5,000 scenarios and writes `results/pass2/model1-plans-priced.json`; it checks each expected cost against the saved run first.
  - Model 1's three tight requests re-solved so their plans exist as files (`results/pass1/*-20261205-1429*`).
  - `export_figures.py` exports each figure at its own width; `make_pdf.py --no-figures` skips the export. The package `flafter` keeps a figure from appearing above the text that introduces it.
- **A correction:** the cobot's two plans are nearly the same, not the same. Model 2 buys ten circuit boards from JLCPCB (Zhuhai) instead of PCBCart (Thailand). Earlier notes said the plans were identical.
- **Not shown, and why:** a split of each plan's cost into "day 0" and "later". A scenario's cost includes a carrying term that can be negative, so the split is not clean (A-018 finding 5). The humanoid paragraph gives each plan's cost by tariff state instead, which is defined the same way for both models.
- **Checked, twice:**
  - Every page looked at after each build; no overfull lines and no float warnings; the body ends on page 4.
  - A fresh reviewer with no knowledge of the project then read the PDF as an outside reader and returned 61 findings. Each was checked against the run files and logs before it was acted on. Fixed:
    - **Wrong or unsupported statements.** "Model 2's plans cost 0.7–13.6% less" used the wrong base: Model 1's plans cost 0.7–13.6% *more* (Model 2's cost 12.0% less for the humanoid). "A humanoid order of 100 ranks the plans in the same order" was false (at 100, Model 1's plan beats the average-scenario plan; at 10 it is the reverse) and is gone. "Even at millions of dollars per robot-day" was tested at \$100,000 per robot-day and across the sweep, so it now reads "however high ψ is set". "We estimate the missing option [backup sourcing] at 0.2–0.7%" misdescribed A-017 finding 10: the figure is the uncharged premium for buying elsewhere when a delay reaches its cap, and the text now says that.
    - **"One typical scenario" is now "nominal conditions"** (today's tariffs, scheduled transit days, quoted lead times). The paper's own Figure E.2 puts the planned crossing at P21, so "typical" was wrong.
    - **The headline comparison is explained.** The paper now says that Model 1's plan differs from Model 2's in more than uncertainty (scheduled transit days, a hard deadline, the budget at today's duties only), that the average-scenario plan is Model 2 with every uncertain quantity at its mean, so the VSS isolates uncertainty, and that Model 2 is expected to win on scenarios from its own generator, so the result is the size of the gap.
    - **Why the humanoid gap is 13.6%.** Model 2's plan costs \$697,618 to \$783,478 by tariff state against Model 1's \$778,482 to \$914,236, and is less late (25 days against 34). No plan that fits the budget in every tariff state is on time even under nominal conditions (the robust Γ = 0 model is infeasible within the budget), so Model 2 spends less and accepts a late cost capped at C.
    - **Terms and symbols defined:** price tier, the duty promise (the customs bond is no longer listed as a decision), the three expediting levers, every symbol of eq. 1, lecture codes (L), C in dollars, why the ceiling needs a first-stage binary, how the tariff state enters the objective (exactly) beside the sampled scenarios.
    - **Tables and figures:** Table 2 names the deadline and budget, counts makers by mode (one sea maker, as in the text and map; the old row counted shipments to each of the plant's module lines), and says what expected cost includes. The map legend's line-style swatches are black, so "air" no longer looks like "both models". Table E.1 has an "Other fields" row, so its rows add up to 6,023. Appendix G says why EVPI is not a difference of two table rows (it is measured in sample), why the SAA upper bound differs from the Model 2 row (best of ten sample plans on a second scenario set), and what the robust rows are. Appendix F explains the 30-day row.
    - **Smaller:** the budgets' origin (round figures above the cheapest plan's cost), the derived-value example no longer quotes 21 weeks beside a 144-day deadline, the US-content rule counts own-plant modules as domestic and did not bind, citations moved to the claims they support, "14 algorithm families" matched to Table D.2.
  - Left as they are, on purpose: the key-results panel and the shaded limitations box (your layout); the label "simulated best guess" (your term); the fault list in Appendix H, written as a record of fixes.
  - Not fixed, and worth knowing: references [1], [2] and [3] are trade press and a third-party summary of the FCC notice, not primary sources; the 1,038 data sources are in the project's data files, not in the reference list.
- **Still open, as in D-067:** the reference titles were written from the links and not re-read on each page; the Libertinus licence file is still to be added before open-sourcing.
- **Cost if wrong:** none for the models; no result changed. The paper and the frozen HTML edition now differ in wording, which is intended.

## D-069 · The presentation is a scrolling web page; the code goes to GitHub; the data go into one workbook
**Status:** Decided (you), 2026-12-05; the calls marked Claude's are mine · 2026-12-05

- **Your instructions:** "I'm about to do a presentation on this poster, and instead of doing a PowerPoint, I want a website, an artifact. While I scroll down, it's sort of like a presentation but has more things moving and better visuals." "Upload and put every coding we had into a GitHub repository, and then also give me the data file in Excel or CSV."
- **The presentation** (`report/talk/`):
  - `build_talk.py` reads the run files and data tables, checks the figures the page quotes against them, and writes them into `template.html` to give `index.html`, one self-contained page. Published as a private artifact: https://claude.ai/artifact/LccK7VytLJDjJodmiesgk6.
  - Claude's calls:
    - A page of its own and not the slide-deck type, because you asked for scrolling and motion.
    - Seventeen full-height steps, moved through by scrolling, the arrow keys or space, with a rail of section ticks and a full-screen button.
    - The order of the talk: the question, Model 1, its humanoid plan and schedule, why nominal conditions are optimistic (sea crossings, tariff states), Model 2, the data labels, Model 2's plan, cost on the same scenarios, three findings, limitations, summary. The plans and their cost still come before the findings (D-068).
    - One light theme, made to be projected. Model 1 is orange and Model 2 blue, as in the paper. Simulated best guesses are hatched in the data chart, so blue stays Model 2's.
    - "Collaborative arm" and "mobile robot" are written out; the paper's "cobot" and "AMR" are not used on the page.
  - Motion carries information: the map's dots travel at each mode's pace (one second is 2.5 days), the schedule fills day by day, the 100 sea crossings arrive on their own days.
  - Shown on the page and not in the paper (A-019): Model 1's schedule part by part, the 100 crossings, the 76% of probability in the four over-budget tariff states, the 52% to 100% range of quotes met on time, and the network's counts (392 offers, 299 companies, 38 countries).
  - Checked in the browser at 1440 × 810, every step, and at phone width for sideways overflow. Not checked on a projector or in Safari.
- **The repository:** https://github.com/Asherzzz8688/building-robots-under-uncertainty, private (Claude's call: you did not say public or private; private can be opened later, public cannot be taken back).
  - Holds the code, data, saved results, docs and logs, the paper and the presentation. Left out by `.gitignore`: `.venv`, caches, `.superpowers`, `.claude`, LaTeX build files.
  - New files: `README.md` (what the project is, where things are, how to run it), `requirements.txt`.
  - The absolute path of this computer's project folder was replaced by a neutral one in two plan files and one research-log line. No secret or licence file was found.
  - Commits carry your GitHub name and GitHub's no-reply address, not your email.
  - **Before making it public:** add the Libertinus licence text (OFL.txt) to `report/latex/fonts/` (open since D-067), and note that `docs/course-models.md` summarises the course's lecture notes.
- **The workbook:** `data/robot-parts-network-data.xlsx`, written by `data/make_workbook.py`: a Contents sheet, then one sheet per table (6 network, 10 Model 1 inputs, 12 Model 2 scenario tables, 5 label and check tables). Every sheet's size and sampled cells were compared with its CSV: no difference. The CSV files stay the tables of record.
- **Cost if wrong:** none for the models; no result changed. If the repository should be public, that is one setting, after the licence file is added.

## D-070 · The presentation page becomes a website in the paper's order, with a robotics theme
**Status:** Decided (you), 2026-12-05; the design calls are Claude's, at your word ("I'll trust your taste") · 2026-12-05

- **Your instructions:** "Think of it as a website. People scroll down, and each part comes up. It's not a presentation." "There shouldn't be any lines between each slide." Titles such as "Who makes each part, how many, and how does it travel" should give way to wording that says what the part is about ("the first part can be 'Intro'"). For Model 1, "we don't need to specifically lay out what kind of lecture for each thing we used. We can put things in bullet points on which kind of models we used instead." "I really want to have a robotic theme... a futuristic theme, but while keeping it academic." Look at online references first.
- **What replaced what** (supersedes the page layout of D-069; the artifact link, the build script and the checked figures are unchanged):
  - Seventeen full-height steps, their dividing lines, the rail of ticks, the full-screen button and the arrow-key stepping are gone. The page is one continuous article with a top bar of section links, a progress line, and a light or dark switch.
  - Sections follow the paper: 1 Introduction, 2 Problem, 3 Model 1: deterministic model, 4 Model 2: two-stage stochastic model, 5 Data, 6 Results, 7 Further findings, 8 Limitations, 9 Conclusion. Sub-headings are plain labels ("Sources of uncertainty", "Schedule of Model 1's plan", "Cost of speed"). The sentences that were headings moved into the prose.
  - Model 1 lists its model types as six bullets with no lecture numbers: minimum-cost network flow with recipes; binary selection and logical constraints; big-M constraints and fixed charges; the Miller–Tucker–Zemlin ordering constraints adapted to ready days; LP duality with the binaries fixed; Phase I for infeasible requests (the paper's Table 1).
  - Each block rises into place as it enters the window, and each figure plays once. Prose stays in view while its figure scrolls past.
  - Figures are numbered and captioned, as in a paper (14 figures).
- **Claude's calls:**
  - Theme: gunmetal surfaces (`#141a22`), drawing-sheet corner marks on figure panels, a faint grid behind the opening, Saira for headings and chart text, Source Serif 4 for prose. Dark by default because you asked for a futuristic look; a "Light mode" button for bright rooms and projectors.
  - Opening figure: a line-drawn humanoid, front view, that draws itself and labels the nine purchased parts. It replaces the world map, which moved to the Introduction.
  - One map for the humanoid plans with three views (Model 1, Model 2, Both) in place of two maps; the four changed makers are an ordinary table under it.
  - One tariff-state chart with both plans, in place of two.
  - The sea-crossing figure and the tariff states now sit in Model 2's section as "Sources of uncertainty", since they are the reason for the second model.
  - Chart colours come from the page's colour variables, so every chart follows the light and dark modes. Dark-mode orange `#e27d3a` and blue `#4b97e6` pass the colour-vision and contrast checks on the panel colour; light mode keeps `#c4581b` and `#1b64be`.
- **References looked at** (R-054): Distill's interactive articles and the AI 2027 report for the form of a report as a web page; Figure, 1X and Hello Robo for how robotics companies look.
- **Checked:** every section in the browser at 1440 × 810 in dark mode; the opening, Data, the plan map, the schedule and the tariff chart in light mode; phone width for sideways overflow (none). No console errors. Not checked on a projector or in Safari.
- **Cost if wrong:** none for the models; no figure on the page changed. The earlier slide-like page is in the repository's history (commit `f8c34b2`).

## D-071 · One screen per part, bullets in place of prose, presenter buttons, and a speaker script
**Status:** Decided (you), 2026-12-05; the layout and the choice of interactions are Claude's · 2026-12-05

- **Your instructions:** "Each section can be fitted on a computer screen." "The ratio of the graph to the text is unbalanced." "It's too text-heavy. Give me a script for the presentation, and then, beside that, for each section or each part I'm presenting, make sort of bullet points or visually, or just allow me to interact and show what each part is."
- **What changed** (the theme, section order and titles of D-070 stay; the artifact link is unchanged):
  - **One screen per part.** The page has 17 screens: the opening, then 1, 2, 3, 4.1, 4.2, 5, 6.1 to 6.5, 7.1 to 7.3, 8, 9. Each is at least one window high, centred, and settles into place when scrolled (scroll snap, on screens wider than 900 px). Figures are capped by the window height, so nothing runs below the fold.
  - **Balance.** Text takes one third of the width and the figure two thirds. The Introduction is the exception: the world map runs full width with four short bullets under it.
  - **Less text.** Paragraphs became bullets with a bold lead and one fact each. The sentences that explained them moved to the script.
  - **Presenter interactions.** 6.1: three views of the plan map (Model 1, Model 2, Both). 6.2 (new): the robot drawing as a part picker; selecting a part highlights it and shows its maker under each model and Model 1's lead and transit days. 6.4: the tariff chart opens with Model 1 alone and adds Model 2 on "Both plans". 7.3: buttons for the three ranges of the late cost (cheapest plan, buys speed, pays the ceiling). 4.1 keeps its Replay button.
  - **Limitations and Conclusion** are three cards each, with one headline figure per card.
  - **Speaker script:** `report/talk/script.md`, one entry per screen with what to click and what to say; about 1,460 spoken words, about 11 minutes; it names the screens to skip for an 8-minute talk.
- **Claude's calls:**
  - The makers table under the map (D-070) became the part picker, so the four changed makers are shown on the robot and not read from a table.
  - Sub-parts are numbered 4.1, 6.1 and so on, so a listener can follow where the talk is.
  - The script is a separate file and is not shown on the page, so the audience sees bullets while the speaker has full sentences.
  - Talk length: you gave none, so the script is written for about 11 minutes, with cuts marked.
- **New check in the build script:** `parts()` reads Model 1's makers, lead times and transit modes from the saved humanoid run and Model 2's replacements from the paper's own table, and asserts that five makers are kept, four change, and the head camera is 126 days plus 5.5 days by air.
- **Checked:** every screen in the browser at 1440 × 810 and 1280 × 720 (no screen taller than the window), all buttons clicked, light mode on the part picker and Limitations, phone width for sideways overflow (none). No console errors. Every figure in the script was compared with the page. Not checked on a projector or in Safari.
- **Cost if wrong:** none for the models; no result changed. The longer-text website is in the repository's history (commit `81e92d6`).

## D-072 · Five authors on the project
**Status:** Decided (you), 2026-12-05; the order of names is Claude's · 2026-12-05

- **Your instruction:** add Hanao Zheng, Hong Hang, Zexi Xie and Chenglin Yang to the project.
- **Where the names now appear:** the paper's author line and PDF author field (`report/latex/report.tex`, PDF rebuilt: 9 pages, body still fits on 4, no overfull lines); the web page's opening and footer (`report/talk/template.html`, rebuilt and republished); the earlier HTML edition's author line (`report/build_report.py`, `report/report.html`, `report/page/index.html`, a text change only, the edition stays frozen otherwise); an Authors line in `README.md`.
- **The speaker script** says "we" in place of "I" in its two first-person sentences.
- **Claude's call:** Zelin Zhao stays first, then the four names in the order you gave. Spellings are as you typed them.
- **Not changed:** the GitHub repository's collaborators and the commit author. Adding people to the repository is an account setting.
- **Cost if wrong:** none for the models. A different order or spelling is a one-line change in each file.

## D-073 · The talk is 7 minutes; the speaker script is rewritten to that length
**Status:** Decided (you), 2026-12-05; what was shortened is Claude's · 2026-12-05

- **Your instruction:** "The presentation is going to be around 7 minutes long."
- **What changed** (supersedes the length in D-071, which assumed about 11 minutes): `report/talk/script.md` went from about 1,460 to 892 spoken words, about 6 minutes 20 seconds at 140 words a minute, leaving about 40 seconds to scroll, click and let figures draw. Each screen's heading gives its time and the running clock; the times add up to 7:00.
- **Claude's calls:**
  - All 17 screens stay in the talk, so nothing on the page is skipped in silence. Two get one sentence each: 6.3 (schedule: ready on day 142.5, 1.5 days before the deadline) and 7.1 (cost of speed: +21.5% and +36%). Data gets two sentences.
  - The most time goes to Model 1, the two Model 2 screens, the plan map, the tariff chart and the 5,000-scenario comparison, since these carry the main result.
  - On 6.2 only one part is clicked (rotary actuators); on 7.3 the three range buttons are kept, one sentence each.
  - If the speaker runs late: drop the sentences on 6.3 and 7.1 first, then Data.
- **Not changed:** the page and every figure on it. The 11-minute script is in the repository's history (commit `8d6f80f`).
- **Cost if wrong:** none for the models. A different length is a rewrite of one file.

## D-074 · The Problem screen separates decisions from inputs, and says which model treats the inputs as uncertain
**Status:** Decided (you), 2026-12-05; the rewording is Claude's · 2026-12-05

- **Your comment** (first of a review of the page part by part): on the Problem screen, "can change later" looks confusing; that is for the second model to solve, and the first is static planning only.
- **That reading is right.** Model 1 takes lead times, transit days and duty rates as known values. Only Model 2 lets them vary. The old figure put "can change later" in the common problem statement, before either model was introduced.
- **What changed on the page** (screen 2):
  - The figure's rows are now "Decisions" (maker, quantity and price tier; lane and mode) and "Inputs" (lead time, transit days, duty rates; deadline, budget). A bracket under the first three inputs reads "Model 1: known values" in orange and "Model 2: uncertain" in blue.
  - The old row "The plan fixes" also listed the deadline and the budget, which the plan does not choose. They are now inputs.
  - Bullets: "A plan decides, for every part…", "It must meet a deadline and a budget", "Its inputs are lead times, transit days and duty rates: known values in Model 1, uncertain in Model 2."
  - Caption: "The path of one part: what the plan decides, and the inputs it is given."
- **The speaker script** follows: screen 2 now says the bottom row shows the inputs, which Model 1 takes as known and Model 2 treats as uncertain.
- **Checked:** the screen at 1440 × 810 and 1280 × 720 (fits), phone width (no sideways overflow), no console errors.
- **Cost if wrong:** none for the models; wording and one figure only.

## D-075 · The average-scenario finding is removed from the paper, the web page and the script
**Status:** Decided (you), 2026-12-05; the replacements are Claude's · 2026-12-05

- **Your instruction:** "This finding is too confusing. Delete it from the report and the website. And the GitHub repository."
- **What the finding was:** a third plan, built by Model 2's rules on one scenario with every delay at its average (EV), priced on the same 5,000 scenarios (EEV). Its extra cost over Model 2's plan is the value of the stochastic solution (VSS): 4.2% humanoid, 0.7% cobot, 17.1% AMR, 11.4% humanoid of 100.
- **Removed from the paper** (`report/latex/report.tex`, PDF rebuilt: 9 pages, body on 4, no overfull lines): the 17.1% key result; the sentence in "Why uncertainty matters" on averages and the slowest input; the VSS benchmark in "How plans are compared"; further finding 2; the Limitations sentence on the AMR's 17.1%; the Conclusion sentence on the spread of delays; the glossary entry EV, EEV, VSS; the EEV and VSS rows of the Model 2 results table; the figure of extra cost over Model 2's plan (`figures/fig6-value.pdf`, deleted, and its line in `export_figures.py`).
- **Removed from the web page:** screen 7.2 and its chart (the page has 16 screens; "Cost of a late day" is now 7.2); the `value` data in `build_talk.py`; the Limitations bullet on the 17.1%.
- **Claude's calls on what replaces it:**
  - Paper key result: "86% of the 5,000 scenarios in which Model 1's humanoid plan is late, by 34 days on average" (already in the body).
  - Web Conclusion, third card: "The price of a late day decides the plan: $100 to $730 per robot-day, the range in which Model 2 pays for speed" (finding 7.2 on the page, finding 2 in the paper).
  - Speaker script: the freed 30 seconds go back to the schedule (6.3), the cost of speed (7.1) and the Conclusion; about 940 spoken words, still 7:00 on the clock.
- **Kept:** the runs and their numbers in `results/pass2/` (the comparisons files still hold EV, EEV and VSS), the formulation's §7 definition, and the earlier HTML edition (`report/page/`, frozen since D-066), which still shows the finding.
- **Checked:** the paper's first and fourth pages by eye; the web page at 1440 × 810 and 1280 × 720 (no screen taller than the window, no sideways overflow), no console errors.
- **Cost if wrong:** none for the models. The finding is in the repository's history (commit `613b11a`) and can be restored.

## D-076 · The appendix states both models in full, every constraint explained
**Status:** Decided (you), 2026-12-05; layout and wording are Claude's · 2026-12-05

- **Your instruction:** "For the appendix, can I have the full goal to optimize and constraints, and have them explain in the appendix?"
- **What changed** (`report/latex/report.tex`): Appendix C "Model 1 in outline" became "Model 1: full formulation": a short setting (choices, turnkey and consigned, options), a table of sets, a table of parameters, the decision variables, the objective with each term labelled, the cost per unit shipped (eq. C.2), and every constraint grouped as flow and recipe, linking and logic, timing, budget and import fees, US content, price tiers, each group followed by plain sentences. The tie-break rule and the anatomy figure stay. The old summary table of constraints is replaced by the rows themselves.
- Appendix D "Model 2 in outline" became "Model 2: full formulation": scenarios and their weights, first- and second-stage variables, the objective, the plan's cost per tariff state, the scenario LP Q_ω with labelled terms, first-stage rows (C13′, C16′, C21, C22), second-stage rows (S1–S6) with the expediting segments explained, and why the structure suits Benders (an LP per scenario, the ceiling switch in the first stage, every scenario feasible). The SAA bounds, the comparison table, the algorithms table and the note on the earlier late cost stay.
- **Numbering follows the code and the formulation docs** (`docs/pass1-formulation.md`, `docs/pass2-formulation.md`): C11 is not built (raw materials are turnkey choices with a quote, covered by C9), and the appendix says so. The late days are written as one variable ℓ_ω; the code's split into one-day pieces gives the same cost under the linear late cost.
- **Body:** Sections 3 and 4 point to the appendices.
- **Checked:** PDF 10 pages, body on 4, 0 overfull lines; appendix pages read by eye.
- **Cost if wrong:** none for the models; text only.

## D-077 · Timing is an assembly tree, not a tour; Model 2 shows the model before the uncertainty
**Status:** Decided (you), 2026-12-05 · 2026-12-05

- **Your instructions:** "the construction of a robot is somewhat different to the net traveling problem we had seen in the lecture ... different parts that can travel simultaneously, and then two parts are made up into one. We need to explain the logic ... Both in the report's main content and the appendix"; "we should acknowledge our modeling before our acknowledgement of the real-world situation, such as tariffs and delayed traveling time".
- **Paper body, Section 3:** the paragraph "Timing as a scheduling constraint" became "Timing: an assembly tree, not a tour". It says no vehicle visits stops; parts are made and shipped in parallel and joined; a maker waits for its slowest input; the robot's ready day is the critical path through the tree. Only the MTZ device is borrowed (a big-M precedence row per lane), and the rows together give t_j ≥ max(t_i + τ_a) + m_j. Table 1's row now reads "MTZ ordering rows: order of stops becomes precedence in time"; the glossary says Model 1 has no tour.
- **Paper appendix:** the timing rows (C9, C10, C12) are explained the same way, and no subtour can arise because the recipe has no cycles.
- **Order in Model 2:** in the paper, Section 4 now runs Two stages, A deadline priced, What is uncertain (with the ocean-voyage fact from the former "Why uncertainty matters"), Solution method, How plans are compared. On the web page, 4.1 is now "Model 2: two stages" and 4.2 "Model 2: sources of uncertainty"; the solution-method steps move to 4.2, after the scenarios they sample. The speaker script follows (940 words, 7:00).
- **Claude's reading:** "modeling before the real-world situation" is taken to mean the Model 2 section and screens; the Introduction and Problem still name the uncertainty first, as the motivation.
- **Cost if wrong:** text and order only.

## D-078 · Web screens 3 and 4.1 show each model's formula, with every part labelled
**Status:** Decided (you), 2026-12-05; the layout is Claude's · 2026-12-05

- **Your instruction:** "when we're introducing models 1 and 2, can we have the model formula, please? With parts labeled, what's for what?"
- **Screen 3 (Model 1):** the objective with each term labelled under a brace (parts by price tier, setups, freight, duty and insurance, customs entries), then seven labelled rows: demand and recipe, lane needs a chosen maker, one supplier per input, price tiers, ready day, deadline and budget, US content; a key to the symbols. The bullet on MTZ now reads "Ready days on an assembly tree".
- **Screen 4.1 (Model 2):** the objective with braces (plan's cost over six tariff states, over sampled scenarios, expediting, late cost capped), then Stage 1 rows (Model 1's rows without timing; budget in every state) and Stage 2 rows (ready day less days bought back, expedite used lanes only, days late); a key to the symbols.
- **Removed to keep each screen within one window:** the worked ready-day example (actuators day 84, arms day 124.5) on screen 3 and the two-stage diagram on screen 4.1, with their scripts. Both are in the repository's history.
- **Checked:** every screen fits at 1440 × 810 and 1280 × 720; no sideways page overflow on a phone (the formulas scroll inside their box); no KaTeX errors. Artifact republished (version 1796527159-a89a).
- **Cost if wrong:** none for the models; either diagram can be restored on a screen of its own.

## D-079 · Web screen 2 states the optimization problem in standard form
**Status:** Decided (you), 2026-12-05; the wording is Claude's · 2026-12-05

- **Your feedback:** the opening bullet "A plan decides, for every part" used "plan" before defining it, read oddly in bold, and the title "Problem" did not say what the problem was.
- **What changed** (`report/talk/template.html`): the title is "Optimization problem". The bullets are now the parts of the problem, each with its standard name in bold:
  - **Objective:** minimize the total landed cost of an order of ten robots (parts, setups, freight, duty and customs fees).
  - **Decision variables:** for each purchased part, the maker, the quantity, and the lane and mode to the plant.
  - **Constraints:** deadline, budget, recipe; 65% US content for the humanoid and mobile robot only (the earlier wording implied all three).
  - **Parameters:** lead times, transit days, duty rates; known in Model 1, uncertain in Model 2.
  - One closing line defines **sourcing plan** as a solution, because the results screens compare the two models' plans.
- The figure's row labels read "Decision variables" and "Parameters", matching the bullets.
- **Speaker script:** screen 2 rewritten to walk through objective, variables, constraints and parameters; 0:30 (from 0:20), with 5 s each from 6.2 and 7.1. About 960 words, 7:00.
- **Checked:** every screen fits at 1440 × 810 and 1280 × 720; no sideways overflow on a phone. Artifact republished (version 1796527740-0b88).
- **Cost if wrong:** text only.

## D-080 · The web page is rebuilt for a listening audience
**Status:** Decided (you), 2026-12-05; the wording and the reader test are Claude's · 2026-12-05

- **Your instructions:** the presentation was confusing because it threw many concepts on screen without regard for how a listener follows a talk; "please don't be too text-heavy, or sometimes you don't even need the text. Just tell me what to say in the script"; the reasons behind modelling techniques belong in the script, not on the screen; "ensure the layout is good and on point".
- **Cause, in the way the page was made:** the page was written by shrinking the paper, so it kept the paper's density and private words; fixes were local and added words; checks measured fit and errors, not understanding; no list said where each concept is introduced.
- **What changed** (`report/talk/template.html`, `build_talk.py`):
  - Every screen: a plain title, one large sentence (sometimes a short second line), and the figure. All bullet lists are gone.
  - Hero: the research question replaces the three-line summary.
  - Titles: The decision; Model 1: plan for quoted times; Model 2: plan for many futures; What can go wrong; Results: the two plans, which parts change, Model 1's schedule, cost if tariffs change, average cost over 5,000 futures.
  - Removed from the screens: the three order cards (screen 2), the list of course techniques (screen 3), the solution-method list (4.2). They are said instead.
  - One vocabulary on screens, figures and formulas: supplier (not maker), route (not lane), quoted times (not nominal conditions), possible future (scenario), tariff outlook (tariff state), rushing (expediting), cap (ceiling), tariffs (not duty), total cost (not landed cost), best guess (not estimate). The first tariff outlook is labelled "No change" (it is today's tariffs; the paper calls it the quiet year).
  - Limitations and Conclusion: one number and one line per card; the optimality gap is named as such.
- **Speaker script** (`report/talk/script.md`): carries every explanation; opens with the story in one paragraph and a table of where each term is first explained. About 960 words, 7:00 (4.1 now 0:40, 4.2 0:25, title 0:20).
- **Reader test:** a fresh agent, told it knows optimization but nothing of the project, read only what the audience sees and hears. Fixes made from its report:
  - Model 2's lack of a hard deadline is now said (4.1), and why it is cheaper yet always late (6.4, 6.5).
  - The tariff outlooks are placed in stage one, and the plan's cost averaged over them (4.1).
  - The Benders sentence moved from the screen of 100 ships to 4.1, so 100 futures and 100 ships are not confused.
  - "Today's tariffs" now matches the "No change" column (6.4).
  - The late cost is said per robot ($279), matching the formula's key.
  - The four costs are named the same way on screens 2 and 3; the US-content row is said.
  - The 35-of-100 limitation says it counts sampled futures; the order of 100 humanoids is introduced before its gap.
  - "Orange chain" on screen and in speech.
- **Checked:** every screen by eye at 1440 × 810; heights at 1280 × 720 and 1440 × 810; no sideways overflow on a phone; no errors. Artifact republished (version 1796528683-8e7e).
- **Left as is:** the formulas on screens 3 and 4.1 (you asked for them); the 7.2 figure's 26 days (the late-cost sweep, on the 100 sampled futures) beside 6.5's 25.0 (5,000 futures).
- **Cost if wrong:** presentation only; the earlier screens are in the repository's history.

## D-081 · Pictures and blocks in place of words on the web page
**Status:** Decided (you), 2026-12-05; the designs and the choice for 6.3 are Claude's · 2026-12-05

- **Your instructions:** the D-080 rebuild removed words "relevant or not"; instead, replace words with visual representations, "because we understand things as a block". Screen by screen: an assembly tree for the decision with suppliers and routes on it and a known/uncertain switch; technique blocks pointing at Model 1's formula; small blocks beside Model 2's formula, one per change from Model 1, each opening a closable pop-up that shows more than it says; 4.2 given over to the distributions, one switch per uncertain input, a "logic behind it" link, Model 1 a line and Model 2 a spread; hover sources on the data chart; a side visual per model on 6.1; a blueprint for 6.2 whose parts break away and return in the new supplier's colour; Claude's choice for 6.3; "make the same change to the rest of it".
- **New data** (`report/talk/draw_talk_data.py` → `results/pass2/talk-draws.json`): the saved runs keep only averages, so the script rebuilds the humanoid scenario with the saved run's seed and settings, re-solves Model 2 (asserting the saved objective), draws the same 5,000 futures, and keeps per future the sea crossing, the camera flight and the camera supplier's lead time, each plan's ready day with no rushing, and each plan's cost (priced by the paper's code; asserts $877,268 and $772,404). It also counts each part's candidate suppliers and keeps each plan's suppliers, modes and quoted-time ranges.
- **What changed, by screen** (`report/talk/template.html`, `build_talk.py`):
  - 2: the humanoid's assembly tree: each part's candidate suppliers (dots), the chosen supplier by name, its route and mode through US customs, the plant's modules and final assembly. "Uncertain" turns every time into its 10th to 90th percentile range, the tariff label into six outlooks, and the moving shipments into three per route.
  - 3: six technique blocks (flow and recipe, fixed charges with big-M, assignment, quantity discounts, precedence in MTZ form, knapsack and ratio limits), wired to the formula rows they build; pointing at one lights its rows; each opens a drawn pop-up.
  - 4.1: six change blocks beside the formula (two stages, 100 futures, six tariff outlooks, rushing, a price per late day, Benders), each naming what Model 1 did instead and opening a drawn pop-up.
  - 4.2: "Model 1 plans on one number. Model 2 plans on a spread." Five switches (sea crossing, air freight, supplier lead time, tariffs, robot ready day); 100 futures as dots against Model 1's single orange line; "How it is drawn" opens the method for the input on screen (fitted lognormal from the lane's percentiles plus disruption events and a cap; on-time chance plus a capped skewed delay; six outlooks with chances; the assembly walk for the ready day).
  - 5: pointing at a row shows where its sourced, derived and best-guess numbers come from, with an example of each rule.
  - 6.1: a scorecard beside the map: how each part travels, cost at today's tariffs against the budget, quoted ready day and its 8-in-10 range against the deadline; the model not selected is dimmed.
  - 6.2: the humanoid blueprint with each part's supplier and mode; switching to Model 2 breaks the four changed parts away and brings them back in blue with the new supplier.
  - 6.3: kept as a schedule (Gantt), because time is what it shows; it now draws the assembly tree in time (waiting lines from each arrival to the step that uses it), recomputes the orange chain live, and has a delay slider for any purchased part. A separate tree graph would repeat screen 2.
  - 6.4, 6.5, 7.1, 7.2: hover details; 6.5 adds the cost histogram of the 5,000 futures beside the three-robot averages; 7.2 adds a pop-up for why the cap flips the choice.
  - 8, 9: each card's number has a small picture.
- **Numbers that changed in the talk:** the sea crossing is now drawn with its disruption events, as in Model 2's sampler, so 9 of 100 crossings meet Model 1's 33.5 days (the D-080 animation drew the base curve only: 21). Model 2's plan is ready on day 159.5 even on quoted times; the script says so.
- **Speaker script:** rewritten for the new clicks; about 970 words, 7:00.
- **Checked:** every pop-up's drawing stays in its frame; every screen by eye at 1440 × 810, heights at 1280 × 720 and 1440 × 810, mobile width; no errors in the console. Artifact republished (version 1796531450-30fb).
- **Cost if wrong:** presentation only; D-080's page is in the repository's history.

## D-082 · The paper is revised from a reader test
**Status:** Decided (you), 2026-12-05; the wording, the cuts and what moved to the appendix are Claude's · 2026-12-05

- **Your instructions:** have a reader with no context read the paper part by part, never seeing ahead (R-055); then "apply it and keep style: professional, academic, and reading-friendly".
- **One name per thing** (`report/latex/report.tex`, and the labels of Figures 1 and C.1 in `report/build_report.py`):
  - *Supplier* is the only word for a company that makes a part. Maker, outside maker and production site are gone from the paper.
  - The buyer is "a robot manufacturer"; the party that may cancel a late order is "the customer".
  - *Level* is a level of the parts tree; *price tier* is a price step. *Lane* is a transport link; *shipping option* is defined once and tied to Appendix C's option. Sea, not ocean.
- **Defined where first used:** plan, recipe, lead time, turnkey and consigned, tariffs (import duties), US-content rule, nominal conditions, tariff state, scenario, extensive form, cut, SAA gap, in sample, EVPI. The glossary is alphabetical and has seven new entries.
- **Order:** Table 2 and the route map now sit at the top of the Results page, after the text that introduces them (they were six paragraphs ahead of it). Section 6.1 explains how the deadlines and budgets were set before the table shows them. Tariff states and scenarios are introduced before they are used.
- **Results rewritten:**
  - 6.1 gives what speed costs in Model 1 and how the deadlines follow from it.
  - 6.3 "Cost on the same scenarios" makes its argument in two led paragraphs. Model 1 pays for a schedule that does not hold: 1.5 days of slack on a chain through the head camera, a sea leg that 79% of voyages exceed, over budget in four of six tariff states. Model 2 buys less speed: cheaper suppliers, late in every scenario by 25 days, at a late cost that averages less than half the ceiling.
  - 6.4 "The price of a late day" holds the late-cost regimes. The lateness that cannot be bought off moved, with its numbers, to the Limitations; the EVPI result moved to 6.3.
- **What the 13.6% measures** is said in four places: the abstract, "How plans are compared" (Model 1 differs in three ways at once), the Limitations and the Conclusion. No new run separates the three; the average-scenario benchmark stays out (D-075).
- **Limitations:** four bullets that need no appendix to be understood. New in them: the humanoid result depends on the ceiling (at 10% of sale value Model 2 returns to the cheapest plan, 99 days late), and the delay caps are explained in place.
- **Promised and now delivered:** the value of one more robot from LP duality ($17,606, $7,533 and $4,944, against average costs per robot of $77,848, $17,273 and $15,738) and the Phase I shortfalls are in Appendix F. Figure C.1 is cited for what it shows, not as a tree. The body says the cobot is solved in extensive form.
- **Appendix:**
  - C: constraint numbering explained; displays without a row number are unnumbered, so (C.1) cannot be read as (C1); (C11) explained; ties and the zero optimality gap (moved from the body).
  - D: a note on the ceiling switch; what a missed promise pays on fresh scenarios.
  - F and G: a paragraph before each table says how to read it. Table G.1 gains an in-sample block (optimum, foresight, and EVPI as their difference). New Table G.2 gives the SAA bounds. The ceiling table is introduced.
- **Fit:** the edits ran to five pages. The body is back to four by tightening every section; no finding was removed. Cuts of substance: Table 1's cells fit one line each, the optimality-gap story is in Appendix C, the data-label examples are shorter. The paper is 11 pages (was 10).
- **Layout rule added:** a list stays on the page of the line that introduces it.
- **Second reader (R-056):** a fresh reader read the revised paper, and its findings were applied in the same style:
  - The Key Results box and Section 6.2 now say that Model 2's humanoid plan is late in every scenario by choice, before Table 2 shows "100%".
  - "34 days late" is stated as the average over all scenarios. A late day is "about $2,800" ($279 x 10 robots).
  - "Two stages" states the objective in words (up-front cost weighted by the tariff-state probabilities, plus the average expediting and late cost) and uses the appendix's word *promise* for a customs date. *Promise* replaces *recourse* in the glossary.
  - "Solution method" says what Benders keeps (the plan and an estimate of each scenario's cost) and why the SAA bound is a lower bound; "ten further samples" was wrong and is now "ten such samples", the main sample among them.
  - "How plans are compared" says how a plan is priced: day-0 choices fixed, each scenario's LP expedites within what is left of the budget and pays the late cost on top.
  - Section 6.1 states the deadline rule first. SAA gaps are quoted one way, at the upper end of their 95% interval (0.24%; 2.8% for the order of 100, point gap 1.8%).
  - Section 6.4 says $730 is the next value tested after $279. Limitations: delay caps in plain words; why the humanoid and AMR gaps are estimates.
  - Figure 1's labels use words only (no "recourse", psi or C); its caption says the scenarios are the 100 sampled ones. Figure C.1 says "sea, air, truck or rail" and "One supplier per input". Figure 2's caption reads "each by a supplier in China".
  - Appendix: a turnkey part's ready day and "days to assemble" in Section 3; own-plant steps cover a batch of N units; W1 against W0 under Table E.2; the bad case in Figure E.2 and the glossary; the cost-per-robot sentence has a subject; in Appendix G the SAA table is explained before it, and the 14 and 35 late scenarios are reconciled with the 5 and 10.
  - Cuts made to stay at four pages: shorter wording only. The reason the cobot is solved in extensive form is now only in Appendix D.
  - Not done from the second reader's list: an up-front-cost row in Table 2, moving Figures F.1 and G.1 or Table D.1 into the body, the fourth small difference between the models (capital in transit priced at mean transit days), a table for the cost per robot by order size, renaming "priced" or "simulated best guess".
- **Left as is:**
  - Symbols reused in two roles ($u_i$, $M$, $C$).
  - No assembly-tree figure in the paper (the talk page has one, D-081).
  - The design documents and the code keep "maker" as a working word, like the folder names `pass1` and `pass2`.
  - The frozen HTML edition is not rebuilt; its two figure functions now carry the new labels.
- **Cost if wrong:** wording and layout only; no model, data or result changed. The earlier text is in the repository's history.

## D-083 · All three robots on the decision screen; a real-world factors screen (2.1)
**Date:** 2026-12-06 · **Status:** Decided (you asked for both; the designs are Claude's) · **Republished:** artifact version 1796581528-0c69

**What you asked:** screen 2 showed only the humanoid ("where are the three types of robot? I think we just left that out"), and the talk had no place that acknowledges the real-world factors, tariffs above all ("add another section under decision, like 2.1").

**Done:**
- **Screen 2:** a robot switch (Humanoid, Collaborative arm, Mobile robot) above the known/uncertain switch. Each robot's tree is drawn from Model 1's plan for its order of ten: humanoid day 144 and $800,000 (9 purchased parts), cobot day 78 and $250,000 (6), mobile robot day 100 and $250,000 (8). The plant steps, candidate counts, routes and the 10th-90th percentile spreads come from the solver, not from hand-typed values. A part a supplier builds from parts we also buy (the cobot's and AMR's compute, the AMR's circuit boards) reads "built in", and pointing at a row names those inputs and their suppliers. Each robot has its own layout so lines stay apart.
- **New screen 2.1, Real-world factors:** sentence "Tariffs, customs fees and supplier terms are in every cost."
  - **One part, landed** (default): the humanoid's 14 rotary actuators from Leadshine, Shenzhen, by sea, per robot. The price is $10,080. Section 301 duties add $2,520 (China, 25%) and $1,260 (forced labor, 12.5%), which is 37.5% of the price. Customs fees add $279 and shipping, insurance and capital in transit $207, for $14,346 landed. Pointing at a bar breaks it down.
  - **All 22 factors:** five blocks are in both models (tariffs, the US-content rule, import costs, volume discounts, minimum orders), four in Model 2 (transit delays, supplier delays, tariff changes, disruption events). Nine are recorded for later (two named) and four are left out. Each block opens a pop-up. New pop-ups cover today's duties, the US-content rule, import costs, minimum orders and disruption events (47 events, seven shown with window and chance). The others reuse the existing pop-ups for quantity discounts, spreads and tariff outlooks.
- **Data:** a new script, `report/talk/draw_talk_trees.py`, writes `results/pass2/talk-trees.json`; it takes about 15 seconds. It solves Model 1 for the three orders, draws the 5,000 fresh futures with the saved runs' seed, and asserts each ready day (142.5, 61.5, 93.6). `build_talk.py` asserts that the humanoid's spreads equal those in `talk-draws.json` and that the rotary actuators' numbers match the pass-1 run's `landed_cost.csv`: 140 units, $3,780 of duty and $14,346 landed per robot.
- **Script:** screen 2 gains the robot clicks, and 2.1 has 25 seconds. To stay at 7:00, sentences were cut from the title, the introduction, Model 2's Benders line, 6.4 and 7.1. The talk now runs to about 1,000 spoken words. The term table adds "landed cost" at 2.1.
- **Why the rotary actuators:** they are Model 1's largest import by value and its one sea route. They are also the part that changes supplier in Model 2 (6.2), so the same part runs through the talk.
- **Not changed:** the paper, the models and the results.
- **Cost if wrong:** presentation only; the earlier page is in the repository's history.

## D-084 · A robot switch on the results screens (6.1 to 6.5)
**Date:** 2026-12-06 · **Status:** Decided (you asked; the designs are Claude's) · **Republished:** artifact version 1796582428-7d7c

**What you asked:** the results screens showed only the humanoid, so they looked like "only one path for models 1 and 2" although the project has three robots: "Can I add another button here to switch between robots types".

**Done:**
- **The switch:** each results heading (6.1 to 6.5) has Humanoid, Collaborative arm and Mobile robot buttons. They are one switch: choosing a robot on any screen changes all five. The page opens on the humanoid, which looks as before.
- **What each screen shows for the chosen robot:**
  - **6.1:** the scorecard (how each part travels, cost at today's tariffs against the budget, ready day against the deadline) and the map of both plans' routes. The heading reads "for ten humanoids / collaborative arms / mobile robots", and the sentence is the robot's own (see A-022). *(Corrected in D-086: the cobot's sentence said both plans were the same; they differ in who makes the compute's circuit boards.)*
  - **6.2:** the humanoid keeps its drawing. The other two robots show a list of their purchased parts with each plan's supplier and route; changed parts turn blue. A part a supplier builds from parts we buy reads "built from parts we supply", so the mobile robot's circuit boards, bought finished in Model 2, count as a change.
  - **6.3:** Model 1's schedule for the robot, with the delay slider. The chart recomputes the schedule from each route's own transit time (a part can ship two ways: the mobile robot's chips take 2 days by truck to Shenzhen and 3 to Thailand), and lands on the saved ready days 142.5, 61.5 and 93.6.
  - **6.4:** cost in each of the six tariff outlooks, with the axis fitted to the robot.
  - **6.5:** cost in each of the 5,000 futures for the robot. The averages view for all three robots is unchanged.
- **Data:** `draw_talk_data.py` takes `--robot COB` or `--robot AMR` and writes `results/pass2/talk-draws-COB.json` and `talk-draws-AMR.json`. It re-solves each saved Model 2 run (the cobot's with its extensive-form method), asserts the saved objective and the paper's expected costs, and records each part's supply path and the share of late futures. The humanoid file was redrawn and matches the earlier one field for field. `build_talk.py` adds `robot_results()` for all three robots, asserts that the schedule's ready day equals the tree's, and takes the routes and places for the map from the supplier table.
- **Script:** one optional "If asked" line at 6.1 and a note on the robot buttons; the timed talk still uses the humanoid and stays at 7:00.
- **Not changed:** the paper, the models, the results, 4.2 and the findings screens (7.1, 7.2), which remain the humanoid's.
- **Cost if wrong:** presentation only; the earlier page is in the repository's history.

## D-085 · The robot switch on 4.2, 7.1 and 7.2
**Date:** 2026-12-06 · **Status:** Decided (you: "Yes, add it"; the designs are Claude's) · **Republished:** not yet: the page link is now public, so it waits for your go-ahead

**What you asked:** after D-084, screens 4.2, 7.1 and 7.2 were still the humanoid's alone; you asked for the switch there too.

**Done:**
- **One switch:** 4.2, 6.1 to 6.5, 7.1 and 7.2 share one robot switch; choosing a robot on any of them changes all. Screen 2 keeps its own.
- **4.2, What can go wrong:** each robot shows the inputs on its own slowest chain, as 100 evenly spaced futures. Cobot: the compute's flight from Taipei and NVIDIA's lead time for the SoC modules; it ships nothing by sea, so the Sea crossing button hides. Mobile robot: the drive units' sea crossing from Shenzhen, the compute's flight and GigaDevice's lead time for the chips. Robot ready day uses each robot's deadline (78, 100). The "How it is drawn" pop-ups follow: each lane's own fit (Taiwan to the US by air for the compute) and the robot's own lead-time split.
- **7.1, Cost of speed:** the chosen robot's curve turns orange with its deadline mark (cobot day 78, +2.3%; mobile robot day 100, +5.1%) and its steps on hover; the sentence below names its fastest plan's premium (+5%, +15%).
- **7.2, Cost of a late day:** drawn from each robot's saved late-cost sweep. The cobot and the mobile robot have two ranges, not three: the cheapest plan below about $7 and $10 per robot-day, then a plan that buys speed and keeps it. "Pays the cap" and "Why the cap flips it" hide for them, and a second line says why (speed costs $2,900 and $5,600 against caps of $60,000 and $52,500).
- **Data:** `draw_talk_data.py --robot COB|AMR` now also keeps those inputs' per-future values (re-run; expected costs asserted again). `build_talk.py` reads the sweeps' `sweep.csv` and `summary.md` (cap asserted), finds the range break from the data, builds each robot's cost-of-speed steps, and asserts that the humanoid's dots, lead-time split, steps and sweep equal what the page showed before.
- **Script:** the robot note covers the new screens, and 7.2's "If asked" adds the other two robots.
- **Not changed:** the paper, the models and the results.
- **Cost if wrong:** presentation only; the earlier page is in the repository's history.

## D-086 · Each robot's results in the paper's appendix
**Date:** 2026-12-06 · **Status:** Decided (you asked; the content is Claude's) · **Republished:** not yet: the page link is public, so it waits for your go-ahead

**What you asked:** "Have those included in the appendix of the poster as well?" The project has no poster, so this was read as the paper of record (`report/latex/report.tex`): the cobot and mobile-robot results the talk page now shows go into the paper's appendix.

**Done:**
- **Paper, new Appendix H "Results for each robot"** (A-024), after Appendix G:
  - **Table H.1:** every part whose supplier, route or make terms differ between the two plans, for all three robots.
  - **Table H.2:** each plan's cost in each tariff state, before expediting and lateness, with each robot's budget.
  - **Paragraphs:** what sets Model 1's ready day (the slowest chain, supplier on-time shares, the share of futures ready by the deadline), and how Model 2's plan responds to the cost of a late day.
- **Paper, other changes:** the main text's "removing three Chinese suppliers" points to Table H.1. In Appendix G, "the cobot and AMR plans change their up-front cost by at most 1.2%" (three anchor points, not the whole sweep) becomes a pointer to Appendix H. The main text stays at four pages.
- **Talk page, a correction found while checking the tables:** 6.1 and 6.2 compared only the parts that reach the plant, so they said the cobot's plans were the same and that the mobile robot's differed in two parts. Each part made from parts we supply now names who makes its boards. The cobot's sentence reads "The plans nearly coincide: Model 2 buys ten circuit boards in China, not Thailand"; the mobile robot's reads "Model 2 changes three parts". `build_talk.py` reads each plan's shipments between suppliers to find the board makers.
- **Script:** the 6.1 "If asked" line is corrected the same way.
- **Logs:** A-022 finding 1 and 2 and D-084's 6.1 description carry correction notes.
- **Writing check of Appendix H (same day, no number changed):**
  - **Terms matched to the rest of the paper:** "make terms" and "built from chips we buy / bought finished" become "consigned" and "turnkey" (the glossary's words); "cost before expediting and lateness" becomes "up-front cost, before expediting and late cost"; "crosses its budget" becomes "exceeds its budget, in four of the six states"; "accepting the ceiling" becomes "paying the ceiling"; "quoted ready on day 69.9" becomes "ready on day 69.9 under nominal conditions" ("quoted" is kept for supplier lead times); "we" is kept for the authors, so the chips are ordered by "the buyer".
  - **Names:** "the compute" becomes "the compute unit", and "computer modules" becomes "processor modules", so the two are not confused.
  - **Clearer claims:** "rise with the state" (the costs are not in order from W3 to W4) becomes "cheapest at today's duties (W0) and most expensive under escalation (W5)". The ready-by-deadline shares now say why Table 2 counts fewer late scenarios (there the plans expedite). The late-cost paragraph points to Section 6.4 for the three regimes.
  - **Layout:** the two tables are placed right after the appendix's opening paragraph in the source, so they print on the page of their text (page 11), not alone on the last page. Table H.1 gains a note on how to read an entry. The paper stays at 12 pages with a four-page main text.
  - **Left as is:** "orders of ten" in sentences and "orders of 10" in appendix table captions, the paper's existing pattern; "Chance" as the column head, as in Table E.2; the lead "The price of a late day", which matches Section 6.4's title.
- **Not changed:** the models and the results.
- **Cost if wrong:** the paper gains two pages of appendix; the main text and its results are unchanged.

## D-087 · The three links at the top of the paper; the repository made public
**Date:** 2026-12-06 · **Status:** Decided (you asked; the layout is Claude's)

**What you asked:** put three links at the very start of the report (the presentation website, the data folder and the GitHub repository), and open-source the repository.

**Done:**
- **Repository public:** https://github.com/Asherzzz8688/building-robots-under-uncertainty. All 18 commits were checked first for keys, tokens, passwords, personal email addresses and local paths; none were found, and every commit carries the GitHub no-reply author. The repository has no licence file yet, so the code is visible but not yet licensed for reuse.
- **Font licence:** `report/latex/fonts/OFL.txt` now holds the SIL Open Font License 1.1 with the copyright notice embedded in the Libertinus Sans files, as the README required before publishing.
- **Paper, page 1:** under the authors, two lines in small type: Presentation website (claude.ai/artifact/LccK7VytLJDjJodmiesgk6), Code and results (the repository) and Data files (the Google Drive folder you gave). Each link is clickable and its address is printed for paper readers. To keep the main text at four pages, the title block's vertical spacing was tightened by about 20 points; no text was cut.
- **Paper, Appendix K (Code):** "The code will be published on GitHub" now says the code, data and results are public in the repository linked on page 1, and the data files also in the data folder there.
- **README:** the three links under the paper's link; the licence note now points to `OFL.txt`.
- **Writing check of the two paper changes (same day):** page 1's link block is kept as built: the labels read clearly, the three addresses fit on two lines with no overfull line, and the main text still ends on page 4. In Appendix K the first sentence had a clause with no verb ("and the data files also in the data folder linked there"); it now reads "The code, the data and the results of every run are public in the GitHub repository linked on page 1; the data files are also in the data folder linked there." Labels and addresses are unchanged.
- **Not changed:** the models, the results and the talk page, whose closing screen already links the repository.
- **Cost if wrong:** layout only; the earlier paper is in the repository's history. Making the repository private again is one setting on GitHub.

## D-088 · MIT licence; the data folder marked Berkeley-only
**Date:** 2026-12-06 · **Status:** Decided (you: "Yes, at MIT"; you asked for the note)

**What you asked:** release the public repository under the MIT License, and note in the report that the data-files link opens only for Berkeley accounts.

**Done:**
- **`LICENSE`:** MIT, copyright 2026 the five authors. The README's licence notes say it covers the code and the project's own files; the fonts stay under the SIL Open Font License (`report/latex/fonts/OFL.txt`), and the map outline is public domain.
- **Paper, page 1:** the label reads "Data files (Berkeley accounts only):".
- **Paper, Appendix K:** the data folder "only Berkeley accounts can open"; "The code is released under the MIT License." The repository holds the same data for everyone else.
- **README:** the data link carries the same note and points to `data/` and `results/` in the repository.
- **Pushed with it:** the other session's writing-check commit 296f243 (Appendix K's first sentence reworded, under D-087), which had waited for your go-ahead because the repository is public.
- **Writing check of the two paper changes (same day, not yet pushed):** "Berkeley accounts" becomes "UC Berkeley accounts" on page 1, in Appendix K and in the README, so a reader outside the university knows which accounts are meant. In Appendix K two sentences in a row began "The code is"; the passage now reads "...public in the GitHub repository linked on page 1, and the code is released under the MIT License. The data files are also in the data folder linked there, which only UC Berkeley accounts can open; the repository holds the same data for other readers." Both facts are kept, and a reader who cannot open the folder is told where the data is. The main text still ends on page 4, with 0 overfull lines.
- **Not changed:** the models, the results and the talk page.
- **Cost if wrong:** a licence can be changed for future versions; copies already taken under MIT keep it.

## D-089 · A more informative Key results box
**Date:** 2026-12-06 · **Status:** Decided (you asked; the choice of results is Claude's)

**What you asked:** make the Key results box beside the abstract more informative.

**Why:** the box gave two humanoid figures, the cost of speed, and the 42% best-guess share, which the abstract already states. It said nothing about the other two robots, the tariffs and budget, or the cost of a late day.

**Done:** four results, each from the main text:
- **13.6%:** more expected cost for Model 1's humanoid plan than Model 2's on 5,000 scenarios (cobot 0.7%, AMR 5.3%). Section 6.3, Table 2.
- **86%:** of scenarios find Model 1's humanoid plan late, though it meets its deadline on paper. Section 6.3.
- **4 of 6:** tariff states put Model 1's humanoid plan over its budget; Model 2's fits in all six. Section 6.3, Table H.2.
- **$730:** per robot-day late: from here on, Model 2's humanoid plan buys no speed and pays the late-cost ceiling. Section 6.4.

Dropped from the box: 36% (the cost of speed; still in Section 6.1 and the conclusion) and 42% (still in the abstract and Section 5). Each item is held to three lines, so the box stays no taller than the abstract and the main text still ends on page 4.

**Writing check (same day, not yet pushed):** the four results and their numbers are kept, and each item still takes three lines. The box now reads:
- **13.6%:** higher expected cost for Model 1's humanoid plan than Model 2's on 5,000 scenarios (cobot 0.7%, AMR 5.3%). "More expected cost" became "higher expected cost".
- **86%:** of scenarios find Model 1's humanoid plan late, though it meets its deadline when quoted times hold. "On paper" was an idiom; the new words say what the plan assumes.
- **4 of 6:** possible tariff states put Model 1's humanoid plan over its budget; Model 2's fits in all six. "Possible" tells a new reader what a tariff state is.
- **$730:** late cost per robot-day, the lowest tested at which Model 2's humanoid plan pays the ceiling, not for speed. "From here on" read as an exact threshold, but no value between $279 and $730 was run (the point the second reader caught in Section 6.4, R-056), so the item now says "the lowest tested". It also names the number as a late cost before it mentions the ceiling.
- **Left as is:** "cobot" and "AMR" appear in the box before Section 2 defines them; spelling them out would take a fourth line.

**Not changed:** the abstract's text, the models and the results.
**Cost if wrong:** layout and emphasis only; the earlier box is in the repository's history.

## D-090 · Key results lead with the routes; the box aligned with the abstract
**Date:** 2026-12-06 · **Status:** Decided (you asked; the layout is Claude's)

**What you asked:** the key results should report what the project set out to find, the routes. Keep 13.6% and 4 of 6, drop 86%, and line the box up with the abstract. The box ended above the keywords, leaving a gap.

**Done:**
- **Routes first:** the box opens with "Humanoid: four of nine suppliers change" and a small table of those four parts: each model's supplier country and mode. Model 1 is in the figures' orange and Model 2 in their blue. The table shows the one sea leg in bold (rotary actuators from Shenzhen). A note below says that the other five suppliers are the same in both, that each new supplier is in China and that Model 2 flies every import. It also gives the cobot (1 of 6 parts changes) and the AMR (3 of 8), pointing to Table H.1.
- **Kept:** 13.6% (cobot 0.7%, AMR 5.3%) and 4 of 6 tariff states.
- **Dropped:** 86% (you asked) and $730, which no longer fit once the route table was in. The late-cost result stays in Section 6.4.
- **Alignment:** the abstract is measured first, and the box is made exactly as tall. Its top meets the abstract's heading and its bottom the keywords' last line; the three results are spaced evenly within it. To keep the main text at four pages, the space around the rule under the block went from 6 pt to 5 and 3 pt.
- **Writing check (same day, not yet pushed):** the heading, the table, the layout, the results and the numbers are kept. One change, in the note under the table: "Each new supplier is in China, and Model 2 flies every import. Cobot: 1 of 6 parts changes" becomes "The cities are all in China, so each new supplier is Chinese; Model 2 flies every import. Cobot: 1 of 6 parts differs". The table mixes countries (Vietnam, Germany) with Chinese cities, and a reader new to the paper cannot tell that Model 1's Shenzhen and Huizhou are in China too. "Differs" matches Table H.1, where the cobot's part keeps its supplier and only its boards move. The note still takes three lines, so the box and the four-page main text are unchanged.
- **Not changed:** the abstract's text, the models and the results.
- **Cost if wrong:** layout and emphasis only; the earlier box is in the repository's history.

## D-091 · The talk website is republished; the earlier edition's PDF is reprinted
**Date:** 2026-12-07 · **Status:** Decided (you): "Yes, both"

- **Website:** the public talk artifact is republished from `report/talk/index.html` (version 1796672190-fdb6). It carries the changes of D-085 and D-086, which had not been published before.
- **Earlier edition's PDF** (`report/Building robots under uncertainty.pdf`): reprinted from `report/report.html`, so its author line names the five authors. Every other line of its text is the same.
- **Not changed:** the paper, the models and the results.
- **Cost if wrong:** none for the models; the earlier website versions are kept in the artifact's history.
