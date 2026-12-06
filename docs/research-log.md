# Research Log

Every piece of research for this project, in order. Each entry records what we wanted to know, what was searched, what came back, how far to trust it, and what it means for the project.

**Confidence scale**
- **High**: primary or peer-reviewed source, read directly
- **Medium**: abstracts or snippets of credible sources, or several secondary sources that agree
- **Low**: a single blog or vendor source, or a claim not checked yet

Decisions that come out of this research go in [decision-log.md](decision-log.md).

---

## R-001 · 2026-12-02 · What is this problem called, and how is it usually formulated?

**Why we looked:** to check whether "robot parts from raw material to final assembly, modeled as a network" is an established problem class, and to borrow standard formulations.

**Search:** `multi-echelon supply chain network design bill of materials assembly optimization MILP formulation`

**Findings**
- The standard name is **multi-echelon (multi-tier) supply chain network design**. When a node combines several inputs into one output (an assembler), the extra ingredient is a **bill of materials (BOM)**: for each product, how many units of each input one unit needs. One arXiv paper models the production network as a directed graph with numbered echelons and a fixed BOM vector per product.
- **Agard & Penz (2016, *Int. J. Production Economics* 174:111–118)**: a MILP that designs the BOM and the supply network together, allowing product, sub-assembly and component substitution. Solved to optimality for medium-sized instances.
- **Montagna & Cafaro**: a multi-echelon, multi-product MILP in which the number of echelons depends on the product.
- **Yan et al. (2003)**: a strategic production–distribution MILP with BOM handled as logical constraints, plus supplier selection (per a UCL review).
- Typical constraint families: flow conservation at pass-through nodes, demand satisfaction at end nodes, and capacity tied to open facilities. (Per the SPORD preprint, arXiv 2607.21354, July 2026; snippet only, not verified.)
- None of the results showed a complete BOM-to-flow constraint set. For exact constraints, open Agard & Penz or Montagna & Cafaro.

**Confidence:** Medium (abstracts and snippets, not full papers)

**What it means for us:** our framing fits a known problem class, so we can build on standard formulations. Assembly nodes need BOM constraints, which take the model out of "pure network flow" and into LP/MILP.

**Sources**
- [Optimal Ordering Policies for Multi-Echelon Supply Networks (arXiv 2209.04789)](https://arxiv.org/pdf/2209.04789)
- [Agard & Penz 2016, IJPE (IDEAS record)](https://ideas.repec.org/a/eee/proeco/v174y2016icp111-118.html)
- [Montagna & Cafaro (repository record)](https://repositorioslatinoamericanos.uchile.cl/handle/2250/3042882)
- [UCL review mentioning Yan et al. 2003](https://discovery.ucl.ac.uk/10096677/1/SL_LGP_CAIE.pdf)
- [SPORD: Simulation-Propose-then-OR-Dispose (arXiv 2607.21354)](https://arxiv.org/pdf/2607.21354)

---

## R-002 · 2026-12-02 · Is there real data on multi-tier supply chains with assembly structure?

**Why we looked:** real robot-parts supply chain data is likely proprietary. A real benchmark would make the project more credible than invented numbers alone.

**Searches**
- `Willems "Real-world multiechelon supply chains used for inventory optimization" dataset 38 supply chains`
- `Willems 2008 MSOM supply chain dataset download stages lead time cost Excel stockpyl OR library`

**Findings**
- **Willems, S. P. (2008). "Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization." *M&SOM* 10(1):19–23.** 38 multi-echelon supply chains that were implemented in practice. Per the abstract, their structure can be used to build and test analytical models. The data were published on the journal's e-companion page (msom.pubs.informs.org/ecompanion.html, probably dead now); the INFORMS DOI page is the place to look for supplementary files.
- Not yet confirmed: file format, exact fields (stages, lead times, costs?), whether any chain is electromechanical or robot-like, and whether the Python library `stockpyl` bundles these instances (my recollection, unverified).
- Also found, not yet inspected: **Mendeley Data, "Optimisation model for multi-item multi-echelon supply chains with nested multi-level products"**. "Nested multi-level products" suggests a BOM structure.

**Confidence:** High that the dataset exists and is public. Low on what it contains and how to get it.

**What it means for us:** a possible real-world backbone or validation set. Next step: download it and check what's in it.

**Sources**
- [INFORMS DOI page: 10.1287/msom.1070.0176](https://pubsonline.informs.org/doi/fpi/10.1287/msom.1070.0176)
- [dblp record](https://dblp.org/rec/journals/msom/Willems08)
- [Mendeley dataset: multi-item multi-echelon, nested multi-level products](https://data.mendeley.com/datasets/pr3sdy5vp3/1)

---

## R-003 · 2026-12-02 · What does the robot-parts supply chain actually look like (late 2026)?

**Why we looked:** to ground the network in realistic tiers, components, countries and cost gaps.

**Search:** `humanoid robot supply chain components actuators reducers China sourcing 2026` (extended)

**Findings** (mostly industry press and blogs; figures vary by source)
- **The joints (actuators) are the critical sub-assembly.** An actuator combines a motor, a precision reducer (harmonic or planetary), encoders and torque sensors. Reducers and actuators are named as the main concentration points and the biggest vulnerability for Western makers.
- **Geography:** harmonic reducers are roughly 75% China-sourced; cycloidal reducers are almost entirely Japanese. Estimates of China's overall share of the humanoid supply chain range from about 50% to 70%. Morgan Stanley's figure of about 63% is widely cited.
- **Cost gap:** Morgan Stanley estimates about $46k per humanoid on a Chinese supply chain versus about $130k with non-Chinese components, mostly from harmonic reducers, servo motors and batteries.
- **Named suppliers (examples):** Leaderdrive / Suzhou Green Harmonic (reducers), Harmonic Drive Systems (Japan, reducers), Sanhua and Tuopu (actuators), Keli Sensing (torque sensors). Tesla Optimus is reportedly dual-sourced on harmonic drives. Some of these supply deals are not publicly confirmed.
- **Policy pressure:** a Chinese action plan targets 100,000 humanoids by 2027 with a fully domestic component chain. One source mentions a US FCC restriction on foreign-made humanoids. Tariffs and export controls push Western makers to diversify.
- The bottleneck for Western alternatives (EU, Japan) is described as scale and coordination, not technology.

**Confidence:** Low to Medium (secondary sources that broadly agree on the shape but conflict on percentages)

**What it means for us:** this gives a realistic skeleton for the network:
raw materials (rare-earth magnets, steel, copper, lithium, silicon) → components (motors, reducers, encoders, sensors, cells, chips) → sub-assemblies (actuators, battery packs, hands, compute units) → final robot.
The China / Japan / US / EU split creates a real cost-versus-time-versus-risk trade-off, which is exactly what the endpoint preferences are about. Use these figures as order-of-magnitude inputs, not facts.

**Sources**
- [TechTarget: Humanoid bottlenecks emerge amid US-China tensions](https://www.techtarget.com/news/Humanoid-bottlenecks-emerge-amid-US-China-tensions/833952/)
- [Humanoid.guide: Humanoid actuator supplier landscape 2026](https://humanoid.guide/humanoid-actuator-supplier-landscape/)
- [RoboSelect360: Humanoid robot supply chain risk (2026)](https://roboselect360.com/en/ressources/humanoid-robot-supply-chain-risk.html)
- [RobotAIGeek: Humanoid robot BOM teardown](https://www.robotaigeek.com/ai-robotics/robotics-platforms-ecosystems/humanoid-robot-bom-teardown-china-cost-advantage-2026)
- [RobotAIGeek: Harmonic reducer price drop](https://www.robotaigeek.com/news/harmonic-reducer-price-drop-china-suppliers-tesla-optimus-2026)
- [RobotTesters: The Chinese parts inside every humanoid robot](https://robottesters.com/article-china-humanoid-robot-supply-chain)
- [RoboticsChina: Humanoid robot BOM cost breakdown 2026](https://www.robotichina.com/humanoid-robot-bom-cost-breakdown.html)
- [ITES China: Humanoid robot parts suppliers buyer's guide](https://global.iteschina.com/en/news/details/3006/humanoid-robot-parts-suppliers-in-china-a-buyer-s-guide-to-the-supply-chain)

---

## R-004 · 2026-12-02 · How is the cost-versus-time trade-off usually handled?

**Why we looked:** endpoints weigh time and cost differently, so the model needs a principled way to trade them off.

**Search:** `multi-objective supply chain network cost lead time trade-off Pareto epsilon-constraint assembly network`

**Findings**
- The standard approaches are a **weighted sum** of objectives, or the **ε-constraint method**: minimize cost subject to "time ≤ ε", then sweep ε to trace the **Pareto front** (the curve of best possible cost at each deadline).
- **Bi-objective two-echelon distribution design** (core.ac.uk PDF): the choice of transport channel creates the cost-time trade-off. It compares constraint methods for generating exact Pareto fronts. Closest match to our need.
- **Sepehri et al. (2024, *Annals of OR*)**: a five-level, multi-product, multi-period MILP. Lagrangian relaxation plus an adaptive ε-constraint method. Objectives are cost, reliability and sustainability, not lead time.
- **Mastrocinque et al. (2013)**: cost versus lead time solved with the Bees Algorithm (a swarm metaheuristic). Reports better Pareto sets than its baselines.
- **Karimi & Ardalan (arXiv 1907.13206)**: multi-echelon network with several transport modes, solved with an augmented ε-constraint method.
- A Pareto genetic algorithm for supplier selection, assembly and distribution (cost, delivery time, quality) is cited in the Mastrocinque review. Not verified.
- No paper found yet that does cost-versus-time specifically on an assembly (BOM) network.

**Confidence:** Medium

**What it means for us:** per-endpoint preferences can be modeled either as weights or as a hard deadline (ε). Showing each endpoint's cost-versus-time Pareto curve would be a strong result. Cost-versus-time on an assembly network may be a modest gap we could fill.

**Sources**
- [Bi-objective two-echelon model with transport channel choice (core.ac.uk)](https://core.ac.uk/download/357309218.pdf)
- [Sepehri et al. 2024, Annals of OR](https://link.springer.com/article/10.1007/s10479-024-05961-2)
- [Mastrocinque et al. 2013, IJEBM](https://journals.sagepub.com/doi/10.5772/56754)
- [Karimi & Ardalan (arXiv 1907.13206)](https://web3.arxiv.org/pdf/1907.13206)
- [Risk-averse supply chain, multi-objective Pareto (arXiv 2004.13836)](https://arxiv.org/pdf/2004.13836)

---

## R-005 · 2026-12-02 · What newer methods could serve as the "exploratory" algorithm?

**Why we looked:** one of the two algorithms can come from outside the course, so we wanted what is current, not only classic metaheuristics.

**Search:** `learning to optimize supply chain network design graph neural network reinforcement learning beyond MILP 2026` (extended)

**Findings** (several are 2025–2026 preprints)
- **GNN-guided genetic algorithm** for Physical Internet supply chain optimization under cost uncertainty (arXiv 2608.10245, **August 2026**, recent): a graph neural network steers a genetic algorithm.
- **Meta-RL optimizer** (hierarchical policies + GNN + meta-learning) for the Sustainable Supply Chain Network Design Problem (Springer, 2026). Closest match to network design.
- **LLM + OR hybrid**: SPORD, "Simulation-Propose-then-OR-Dispose" (arXiv 2607.21354, **July 2026**, recent). A learned or LLM component proposes plans and an OR solver checks and fixes them.
- **GNN + multi-agent RL for inventory control** (arXiv 2410.18631). Notes that earlier GNN-RL work assumed deterministic lead times and centralized information.
- **Generative probabilistic planning for supply chain networks** (arXiv 2404.07511).
- **Survey:** Galande, Jozani & Büyüktahtakın 2025, "AI in Supply Chain" (Optimization Online). GNNs can exploit network structure, but performance depends on the problem.
- **Not found:** head-to-head benchmarks of learning-based network design against exact MILP. That makes "exact method vs exploratory method on the same instance" a fair, interesting comparison for this project.
- Classic options that are always available: genetic algorithms / NSGA-II (multi-objective), simulated annealing, swarm methods (cf. the Bees Algorithm in R-004).

**Confidence:** Low to Medium (preprints and abstracts)

**What it means for us:** there are credible, current options for the exploratory track. Which one fits depends on the course algorithm (O-001), because the exploratory method should be compared against it on the same instance.

**Sources**
- [GNN-guided GA for Physical Internet supply chain (arXiv 2608.10245)](https://arxiv.org/pdf/2608.10245)
- [Deep RL for sustainable supply chain (Springer 2026)](https://link.springer.com/article/10.1007/s44163-026-01054-0)
- [SPORD (arXiv 2607.21354)](https://arxiv.org/pdf/2607.21354)
- [GNN + multi-agent RL for inventory control (arXiv 2410.18631)](https://arxiv.org/pdf/2410.18631)
- [Generative probabilistic planning for supply chain networks (arXiv 2404.07511)](https://arxiv.org/pdf/2404.07511)
- [Optimizing supply chain networks with GNNs (arXiv 2501.06221)](https://arxiv.org/pdf/2501.06221)
- [AI in Supply Chain survey (Optimization Online, 2025)](https://optimization-online.org/wp-content/uploads/2025/12/GalandeJozaniBuyuktahtakin2025_AISupplyChain_OptOnline.pdf)

---

## A-001 · 2026-12-02 · Analysis: first take on the network framing

*Claude's reasoning from R-001 to R-005, not a source finding.*

1. **Assembly nodes are not ordinary network nodes.** In a plain flow network, what flows in flows out. At an assembler, for example, 1 motor + 1 reducer + 2 sensors → 1 actuator. That is a BOM constraint, so textbook min-cost-flow or shortest-path algorithms can't be applied to the whole network as is. Options: (a) LP/MILP with BOM constraints; (b) treat each component type as its own flow (multi-commodity flow) and link them at assemblers; (c) "flow with gains"-style generalized networks. Which one fits depends on what the course taught.
2. **"Arrive within time T" is a maximum, not a sum.** An assembler waits for its slowest input, so delivery time is the longest path through the assembly tree, while cost adds up along every path. Cost-only can be a plain LP. Deadlines plus route or supplier choice make it a mixed-integer problem (time variables at each node, yes/no route choices).
3. **Scope must be cut down to something we can solve and fill with numbers.** "Every robot, every part, worldwide" can't be populated with data or solved meaningfully. Proposal (P-001): a few robot types, about 4–5 tiers, tens to low hundreds of nodes, suppliers in US/China/Japan/EU, and a handful of endpoints with different cost/time preferences. Parameters grounded in R-003, structure checked against the Willems data (R-002).
4. **Per-endpoint preferences fit naturally as weights or deadlines** (R-004), and a cost-versus-time Pareto curve per endpoint is a clear, presentable result.

---

## R-006 · 2026-12-02 · Which US tariffs hit robot parts right now?

**Why we looked:** you asked to model the geopolitical environment, starting with the measurable cost of tariffs.

**Searches:** `US tariffs on robot components imports China Japan EU Mexico current rates late 2026 Section 232 robotics industrial machinery` (extended); `Supreme Court IEEPA tariffs ruling outcome 2026 reciprocal tariffs status Section 122 Section 301 China` (extended). Then a subagent opened four pages (WilmerHale, Baker Donelson, Wipfli, TariffPlus), and a second opened RobotToday and GingerControl.

**Findings** (verified on the pages unless marked)
- **IEEPA tariffs struck down:** Supreme Court, 20 Feb 2026, 6–3. The "reciprocal" tariffs and the China/Canada/Mexico fentanyl and immigration tariffs were voided. Not collected on entries from 24 Feb 2026. Sections 232, 301, 201 and AD/CVD remain. (WilmerHale, 20 Feb 2026; Baker Donelson, 5 Mar 2026)
- **Section 122 surcharge:** 10%, raised to 15% (the legal maximum), effective 24 Feb 2026 for 150 days. Exempted Section 232 goods and USMCA-compliant goods. GingerControl (updated 12 Oct 2026) says it applied only to entries 24 Feb – 23 Jul 2026. Its later status is not stated on the four primary-ish pages.
- **Section 301, China:** 25% on Chinese industrial robots and key parts (servo motors, drives, controllers) since 2018 (RobotToday, 25 Jul 2026).
- **Section 301 forced-labor duty:** 10% (12.5% for China) from 24 Jul 2026; Section 232 goods exempt (GingerControl). RobotToday also reports a new 12.5% Section 301 tariff from 24 Jul 2026. Two secondary sources agree; primary text not read.
- **Section 232 robotics and industrial machinery:** investigation opened Sept 2025. Proclamation 11077 signed 28 Oct 2026 (91 FR 69199, 2 Nov 2026). It found the imports threaten national security but set no rate, product list or date. Commerce and USTR owe a negotiation update within 180 days, by 26 Apr 2027. Tariffs, duties, quotas, fees and an investment-incentive program are reserved. (TariffPlus, 2 Nov 2026; Wipfli, 16 Nov 2026)
- **Section 232 metal derivatives:** many machinery components already pay duty on steel, aluminum or copper content. Some are at 15% (Annex III), rising to 25% on 1 Jan 2028 (Wipfli).
- **Japan, EU, Mexico rates:** not found. About 20 pre-ruling trade deals relied on IEEPA; their status is uncertain (WilmerHale).

**Confidence:** High for the IEEPA ruling and the Section 232 robotics proclamation. Medium for the Section 301 rates (secondary sources). Low for anything about Japan, EU and Mexico (not found).

**What it means for us:** the baseline tariff layer is Section 301 (China) + Section 232 metal content. The robotics Section 232 duty is the obvious scenario to sweep. Tariffs at fixed rates are linear, so they don't change the problem class.

**Sources**
- [WilmerHale: Supreme Court strikes down IEEPA tariffs](https://www.wilmerhale.com/en/insights/client-alerts/20260220-supreme-court-strikes-down-ieepa-tariffs-what-now)
- [Baker Donelson: IEEPA tariffs end, Section 122 begins](https://www.bakerdonelson.com/trade-policy-shifts-ieepa-tariffs-end-section-122-begins-and-sections-301-and-232-activity-grows)
- [Wipfli: Section 232 robotics tariffs delayed](https://www.wipfli.com/insights/articles/tariff-update-president-delays-new-section-232-tariffs-on-robotics-and-industrial-machinery)
- [TariffPlus: Section 232 robotics and industrial machinery](https://tariffplus.com/us/section-232-robotics-industrial-machinery)
- [RobotToday: US restrictions on Chinese humanoid robots](https://robottoday.com/article/us-restrictions-on-chinese-humanoid-robots-the-full-map)
- [GingerControl: How to estimate landed cost](https://gingercontrol.com/blog/how-to-estimate-landed-cost)

---

## R-007 · 2026-12-02 · What US-content rules and bans apply to robots?

**Why we looked:** you asked to model limits such as "a minimum % of parts must be produced in the US".

**Search:** `US domestic content requirement robots humanoid Chinese components ban NDAA Buy American threshold 2026` (extended). A subagent then opened IEEE Spectrum, There's A Robot For That (TARFT) and RobotToday.

**Findings**
- **FCC Public Notice DA 26-786 (28 Jul 2026)**, per TARFT (29 Jul 2026), the only page covering it in detail:
    - "Foreign-produced advanced robotic devices" (and power inverters) go on the FCC Covered List. New models can't get FCC equipment authorization. Already-authorized models can still be sold. Federal purchases and small development/test imports are exempt.
    - "Foreign-produced" = not a "domestic end product" under the Buy American rule (48 CFR 25.101(a)): made in the US **and** more than 65% domestic component cost for 2024–2028 deliveries, 75% from 2029.
    - **Covers** mobile ground robots over 4.4 lb with an environmental sensor, connectivity and navigation software: humanoids, quadrupeds, AMRs. **Excludes** fixed arms (industrial or medical), drones and connected vehicles.
    - Country-neutral: place of production decides, so Japanese and European robots are covered too. The Department of War can grant conditional approvals.
- **NDAA FY2027, Sec. 163:** passed the House 22 Jul 2026 (216–212). Bars the Defense Department from buying, leasing or operating humanoids linked to China, Russia or Iran. No Senate equivalent; conference pending (RobotToday, 25 Jul 2026).
- **Pentagon 1260H list:** 65 entities added 8 Jun 2026, including Unitree and RoboSense. From 30 Jun 2026 no direct DoD contracts with them. From 30 Jun 2027, DoD can't buy goods containing their components (RobotToday).
- **Bills in committee (as of Jul 2026):** American Security Robotics Act (S. 4235 / H.R. 8189), GUARD Act (H.R. 9129), Humanoid ROBOT Act (S. 3275). (IEEE Spectrum, 22 Apr 2026; RobotToday)

**Confidence:** Medium. The FCC details and 1260H come from single secondary sources. Primary texts (FCC notice, 48 CFR 25.101, DoD notice) not yet read. Nothing on these measures after late July 2026 was verified.

**What it means for us:** the US-content rule is a linear value-share constraint, so it keeps the problem an LP. It applies to the humanoid and the mobile robot but **not** the robot arm, a natural contrast between our three robot types. Defense bans become "closed supplier" constraints per endpoint.

**Sources**
- [There's A Robot For That: FCC DA 26-786 humanoid import guide](https://theresarobotforthat.com/blog/humanoid-robot-import-ban/)
- [RobotToday: US restrictions on Chinese humanoid robots](https://robottoday.com/article/us-restrictions-on-chinese-humanoid-robots-the-full-map)
- [IEEE Spectrum: US ban on Chinese robots](https://spectrum.ieee.org/chinese-robots-us-ban)
- Primary texts to read next: [FCC DA-26-786A1](https://docs.fcc.gov/public/attachments/DA-26-786A1.pdf), [48 CFR 25.101](https://www.ecfr.gov/current/title-48/chapter-1/subchapter-D/part-25/subpart-25.1/section-25.101)

---

## R-008 · 2026-12-02 · What is the status of China's rare-earth export controls?

**Why we looked:** robot joint motors depend on rare-earth magnets, and export controls are a geopolitical limit on supply, not just a cost.

**Search:** `China rare earth magnet export controls 2026 status robot motors servo impact` (extended). A subagent then opened Carra Globe and The Humanoid Group (THG).

**Findings**
- **In force since 4 Apr 2025:** MOFCOM/GAC Announcement No. 18 of 2025. Export licences for Sm, Gd, Tb, Dy, Lu, Sc and Y, including samarium-cobalt magnets and NdFeB magnets containing terbium or dysprosium (THG; Carra).
- **Suspended:** the October 2025 package (Announcements 2025 Nos. 55–58, 61, 62), suspended by No. 70 from 7 Nov 2025 to 10 Nov 2026. It includes the "0.1% rule": a licence for foreign-made magnets and magnet-bearing parts when Chinese-origin rare earths are ≥ 0.1% of the item's value.
- **Extension:** per Carra's 2 Dec 2026 update (single source), MOFCOM/GAC Announcement 2026 No. 58 (9 Nov 2026) keeps the suspension from 11 Nov 2026 to 10 Jan 2027.
- **Prices (Fastmarkets via THG, 27 Aug 2026):** Dy oxide $1,250–1,675/kg Rotterdam vs $270–330/kg FOB China. Tb oxide $4,200–5,000 vs $1,180–1,270.
- **Concentration:** China made 94% of the world's sintered permanent magnets in 2024 (IEA via Carra). A humanoid needs 3.5–4 kg of NdFeB magnets (RobotToday, single source).

**Confidence:** Medium on the in-force controls and the suspension. Low on the extension to 10 Jan 2027 (single source).

**What it means for us:** model as a capacity cap on Chinese magnet flow, a licence delay on lead time, and a "controls return" scenario dated 10 Jan 2027. The 0.1% rule is path-dependent, like rules of origin.

**Sources**
- [Carra Globe: China rare earth export controls 2026](https://carraglobe.com/china-rare-earth-export-controls-2026/)
- [The Humanoid Group: rare-earth export pause nears expiry](https://thehumanoidgroup.com/news/article/china-rare-earth-export-pause-nears-expiry)

---

## R-009 · 2026-12-02 · What are the hidden costs of importing?

**Why we looked:** you asked to include the implicit costs of importing, beyond the tariff.

**Search:** `total landed cost hidden import costs customs merchandise processing fee harbor maintenance fee in-transit inventory carrying cost customs delay`. A subagent then opened Flexport and GingerControl.

**Findings**
- **Merchandise Processing Fee:** 0.3464% of customs value; min $34.58, max $670.86 per formal entry for fiscal 2027 (from 1 Oct 2026), citing CBP Dec. 26-14 (GingerControl, updated 12 Oct 2026). Flexport (2018) gives older caps of $26.22–$508.70.
- **Harbor Maintenance Fee:** 0.125% of value, ocean imports only.
- **Customs broker:** $150–400 per entry. **Bond:** single-entry $5–10 per $1,000 (min $50); continuous $500–1,000+ per year.
- **Insurance:** 0.3–2% of cargo value. **Drayage and handling:** $500–3,000+ per container.
- **Freight:** full 20-ft container $1,700–5,000+; shared container $50–150 per m³; air $3–8+ per kg.
- **Customs exams:** random, cost on the importer (no amount given, Flexport).
- US duties are charged on FOB value, not CIF (GingerControl).
- No source gave a method for valuing inventory in transit or delay costs. The standard approach (value × carrying rate × days ÷ 365) is my own analysis, not sourced.

**Confidence:** Medium (one recent secondary page for most numbers; MPF figures cite a CBP decision not read directly).

**What it means for us:** most hidden costs are a % of value on each import lane (linear). Brokers and drayage are per shipment. Exams become an expected cost plus expected delay. In-transit inventory cost is what makes slow ocean lanes less cheap than they look.

**Sources**
- [GingerControl: How to estimate landed cost](https://gingercontrol.com/blog/how-to-estimate-landed-cost)
- [Flexport: Why customs costs aren't in the quote](https://www.flexport.com/help/customs-costs-not-quoted/)

---

## R-010 · 2026-12-02 · How do optimization models handle tariffs, rules of origin and local content?

**Why we looked:** to borrow tested formulations rather than invent them.

**Search:** `supply chain network design MILP tariffs local content requirement rules of origin constraint formulation reshoring`. A subagent opened the Zhong page. I extracted the Ohmori et al. PDF text locally because the subagent couldn't read it.

**Findings**
- **Ohmori, Huang & Yoshimoto (2019), JIEM 12(3):447–457**, "Global Supply Chain Network Design Problem with Rules of Origin" (read directly):
    - An assembly system with a BOM matrix Φ. Each part is made in one country per path.
    - Origin uses a value-added rule: a part is duty-free if the in-region (FTA) share of its cumulative value ρ_s ≥ threshold R (e.g. 40%).
    - The duty on part s = rate α_ij × cumulative value v_s × (1 − o_s).
    - Because origin depends on the whole path, they use a **path-based** model: enumerate every sourcing path, precompute its production, transport and duty cost, then solve an LP over path flows with demand and capacity constraints (Gurobi). With 9 countries and 5 parts, path indices ran into the hundreds of thousands.
    - Result: optimizing with duties included (TCM) vs adding duties afterwards (PTCM): duty 422 vs 1,913; production + transport 86,009 vs 85,541. Total cost lower with TCM, using fewer cross-border flows.
- **Zhong (Apr 2025)**, "Towards the Best Global Supply Chains Strategy under New Tariff Regimes": a MILP over 20 quarters and 4 countries with capacity expansion and new-facility binaries. The tariff is one rate per country applied as a multiplier on total cost, and only tier 1 is modeled. A simpler (and cruder) treatment than Ohmori's. Its tariff data are pre-2026, so they are stale.
- From search snippets only (not opened): **Dong & Kouvelis (2020, MSOM)** review tariffs and network configuration. **Kouvelis, Tan & Tang (2024)** find that tariffs on raw materials and components notably deter reshoring. **Chandran & Shanmuganathan (2026 preprint)** pair stochastic landed-cost simulation with MILP. A 2026 Politecnico di Milano thesis surveys 65 papers and names integrating tariffs into simulation models as a gap.
- No source found a published US-content-floor formulation; the value-share constraint in the design doc is my own (standard) construction.

**Confidence:** High for Ohmori (read directly). Medium for Zhong. Low for the snippet-only items.

**What it means for us:** for exact origin and content tracking, the path-based formulation plus column generation is the established route. An arc-based model with "origin = maker's country" is the simpler first step.

**Sources**
- [Ohmori, Huang & Yoshimoto 2019 (DOI)](https://doi.org/10.3926/jiem.2977)
- [Zhong 2025](https://josephzhong.github.io/writings/optimization/main.html)
- [Dong & Kouvelis 2020, MSOM](https://pubsonline.informs.org/doi/pdf/10.1287/msom.2019.0802)
- [WashU on Kouvelis, Tan & Tang](https://source.washu.edu/?p=701295)
- [Chandran & Shanmuganathan 2026 preprint](https://www.preprints.org/manuscript/202601.2128/v1)
- [Politecnico di Milano thesis summary 2026](https://www.politesi.polimi.it/retrieve/bd073334-4502-4db9-ad40-dacd82e4ac2d/2026_03_Sasso_Executive%20Summary.pdf)

---

## A-002 · 2026-12-02 · Analysis: design implications of the geopolitics research

*Claude's reasoning from R-006 to R-010, not a source finding.*

1. **The FCC rule splits our robot types.** Humanoids and mobile robots must be US-made with >65% US component cost; fixed arms are exempt. The same supply network therefore has to serve two regimes, a built-in comparison.
2. **Most geopolitical costs are linear.** Fixed-rate tariffs, % fees, insurance, in-transit inventory and the US-content floor all keep the base model an LP. What makes it harder: per-shipment fixed costs, yes/no supplier choice, deadlines with lane choice, and path-dependent origin.
3. **Origin and the 0.1% rule are path-dependent.** That favors a path-based formulation (Ohmori et al.) with column generation for a 5-tier network. Column generation could serve as the course algorithm or the exploratory one, depending on O-001.
4. **Trade rules have dated triggers** (10 Jan 2027, 26 Apr 2027, 30 Jun 2027, 1 Jan 2028, 2029). Named scenarios fit better than a single forecast.
5. **A strong presentable result:** the shadow price of the US-content constraint, and a cost-of-domestic-content curve from sweeping the share from 0 to 100%.

---

## R-011 · 2026-12-02 · Which real-world factors are still missing from the model, and how big are they?

**Why we looked:** you asked which real-world considerations we haven't modeled, and whether each matters or is noise.

**Searches** (6, in parallel)
- `Mexico tariffs on Chinese imports 2026 non-FTA countries up to 50% tariff lines effective date electronics machinery parts` (extended)
- `UFLPA high priority sectors 2026 aluminum polysilicon lithium batteries copper steel entity list update detentions` (extended)
- `Section 232 semiconductors tariff 2026 status rate; Section 232 processed critical minerals rare earth magnets tariff 2026 outcome` (extended)
- `45X advanced manufacturing production credit 2026 battery cells $35 per kWh prohibited foreign entity material assistance rules One Big Beautiful Bill`
- `foreign trade zone Section 301 Section 232 privileged foreign status required duty relief 2026`
- `IATA 2026 lithium ion battery state of charge 30% UN3481 cargo aircraft only UN3480 rules`

Two subagents then opened the key pages. Four pages failed: mexicobusiness.news (502), two thompsonhine.com pages (429), and a CRS PDF (unreadable).

**Findings** (verified on opened pages unless marked)
- **Mexico's duties on non-FTA imports** (TradeWay, 8 Jun 2026): decree published 29 Dec 2025, effective 1 Jan 2026. 1,463 tariff lines raised to 5–50%. China first; also India, South Korea, Brazil, Russia depending on the line. Auto parts 25–50%; steel goods up to 35%; plastics, paper and aluminum up to 35%; electronics "varies by line". USMCA-origin goods with a certificate keep preferential rates. PROSEC and "Rule Eight" can let Mexican manufacturers import inputs at preferential rates even from non-FTA origins. Electric motors, batteries and robot parts are not named; rates per line need the decree annex.
- **UFLPA** (Troutman, 3 Aug 2026): DHS added 43 entities on 31 Jul 2026 (effective 3 Aug), total 187, in aluminum, apparel, copper, cotton and tomatoes. Steel, lithium and caustic soda were added in the 19 Aug 2025 strategy update. Goods made wholly or partly in Xinjiang, or incorporating inputs from listed entities, are presumed barred; importers must rebut by "clear and convincing evidence". More than 24,300 shipments (~$1B) denied entry. Polysilicon as a priority sector came from search snippets only.
- **Section 232 semiconductors** (Sandler, Travis & Rosenberg, 2026): proclamation 14 Jan 2026; 25% on defined "semiconductor articles" from 15 Jan 2026; scope in an annex (fact-sheet title: "certain advanced computing chips"). Exceptions for "excepted circumstances", no drawback, FTZ admission in privileged foreign status. The narrow scope and civil-industrial exemption are from search snippets (CBP CSMS #67400472, HTS Hero), not verified on an opened page.
- **Section 232 processed critical minerals:** search snippets only (page failed). Proclamation 11001 (14 Jan 2026) imposed no tariff and started 180-day negotiations; minimum import prices possible; rare-earth magnets flagged as a possible later target; US "nearly 100%" reliant on imported magnets. **Unverified.**
- **45X credit** (IRS IR-2026-23, 12 Feb 2026): Notice 2026-15 gives interim rules on prohibited-foreign-entity "material assistance" for 45X, 45Y and 48E, under the One Big Beautiful Bill (enacted 4 Jul 2025). The credit amounts ($35/kWh cells, $10/kWh modules) and the 60%-in-2026 material-assistance threshold came from search snippets and the statute listing, not the opened page.
- **Foreign-trade zones** (trade.gov, undated): zones defer duty, exempt re-exports, and can allow the lower finished-good rate (inverted tariff) with FTZ Board approval. But goods under Sections 232, 201 or 301 must be admitted in "privileged foreign" status, which locks in the component's rate. So the inverted-tariff benefit doesn't apply to the duties that matter for us.
- **Battery air transport** (Lion Technology, 11 Dec 2025): from 1 Jan 2026 (IATA DGR 67th ed.), UN 3481 lithium-ion batteries packed with equipment (>2.7 Wh) must ship at ≤30% state of charge. "Batteries shipped alone are cargo-aircraft only" is from search snippets (IATA fact sheet), not the opened page.

**Confidence:** Medium for Mexico, UFLPA, FTZ and the semiconductor tariff's existence. Low for the critical-minerals action, the 45X amounts, and the semiconductor scope (snippet-only).

**What it means for us:** see A-003.

**Sources**
- [TradeWay: Tariffs on China and non-FTA countries](https://tradeway.mx/en/blog/tariffs-imports-china-non-fta-countries/)
- [Troutman: DHS adds 43 companies to UFLPA Entity List](https://www.troutman.com/insights/dhs-adds-43-companies-to-uflpa-entity-list-in-largest-ever-single-expansion-effective-august-3/)
- [Sandler, Travis & Rosenberg: Section 232 semiconductors](https://www.strtrade.com/trade-news-resources/tariff-actions-resources/section-232-investigation-semiconductors)
- [IRS IR-2026-23: PFE material assistance guidance](https://www.irs.gov/newsroom/treasury-irs-provide-guidance-for-certain-energy-tax-credits-regarding-material-assistance-provided-by-prohibited-foreign-entities-under-the-one-big-beautiful-bill)
- [trade.gov: About FTZs](https://www.trade.gov/about-ftzs)
- [Lion Technology: lithium battery state-of-charge limit](https://www.lion.com/lion-news/december-2025/new-lithium-battery-state-of-charge-limit-in-effect-jan-1)
- Snippet-only, to open later: [Thompson Hine: no Section 232 tariff on critical minerals](https://www.thompsonhine.com/insights/no-section-232-tariff-now-on-processed-critical-minerals-and-their-derivative-products/), [Covington on Proclamation 11001](https://www.cov.com/en/news-and-insights/insights/2026/01/trump-administration-announces-results-of-critical-minerals-investigation-under-section-232-and-directs-us-officials-to-initiate-negotiations), [IATA lithium battery fact sheet](https://www.iata.org/en/iata-repository/pressroom/fact-sheets/fact-sheet-lithium-batteries), [26 USC 45X](https://uscode.house.gov/us/usc/t26/s45X/)

---

## A-003 · 2026-12-02 · Analysis: which unmodeled factors matter, and which are noise

*Claude's reasoning from R-001 to R-011, not a source finding.*

**The test:** a factor belongs in the model only if (1) it differs between the options the model chooses among, and (2) it is big enough to flip a choice or make a plan illegal. A cost that every option pays equally changes the total, not the plan.

| Verdict | Factors | Why |
|---|---|---|
| **Add now** (9) | Mexico's duties on Chinese inputs · UFLPA forced-labor ban · realistic US capacity · lead-time variability · Section 232 chip tariff · 45X battery credit · battery air-shipping rules · yield/defect rates · US export controls on chips to China | Each can flip a route or mode, or make a plan illegal, and each is linear or a simple lane ban |
| **Add later** (2) | Volume discounts / full vs shared containers / minimum orders · supplier qualification and switching | Need integer variables (layer 2), or matter mostly over several periods |
| **Scenario or data check** (4) | Critical-minerals tariff or price floor · anti-dumping and countervailing duties · demand swings · exchange rates | Uncertain or product-specific; better as scenarios or a data step than as model features |
| **Leave out** (4) | FTZs and drawback · income tax and transfer pricing · carbon/ESG · IP, political and labor factors | Don't apply to our setting (PF status, US endpoints, independent firms), or can't be measured with available data |

**Biggest gaps:** Mexico's duties and UFLPA. Both can rule out whole routes: "China parts → Mexico assembly → US" and Xinjiang-linked aluminum, copper, steel and lithium. Both are path-dependent, which strengthens the case for path-based origin tracking (P-007, O-006).

**Assumption to state, not model:** the central planner. Results are a best-achievable benchmark, not a forecast of what uncoordinated firms would do.

---

## A-004 · 2026-12-02 · Analysis: what result forms milestone 1 should show

*Claude's reasoning, not a source finding. Decisions: D-012 (route map confirmed), P-011 (the rest proposed).*

**Question:** besides the route map, which outputs would make a milestone-1 run useful for both the academic report and business readers?

**Test used:** a result form earns a place if it answers a question one of the two readers will actually ask, and the solver can produce it without extra modeling.
- **Academic reader:** is the plan optimal, and why? How sensitive is it? How big and hard is the problem?
- **Business reader:** what do we buy, from whom, at what cost, and when does it arrive? What would it take to go faster or cheaper? What risk are we carrying?

| Result | Main reader | Why it earns a place |
|---|---|---|
| Route map (confirmed) | Both | The plan at a glance |
| Sourcing plan | Business | The "who makes what, where" table a buyer acts on |
| Landed-cost breakdown | Both | Shows how much tariffs and hidden import costs move the total; the core geopolitical story |
| Delivery timeline + critical path | Both | Delivery time is set by the slowest input chain, so the critical path shows which part to speed up |
| Cost-versus-deadline curve | Both | Solving the same request at several deadlines traces the trade-off. The bend where faster gets expensive is the key business insight; the curve is a standard figure in an academic report |
| What-if values | Academic first | Course duality gives the value of one more day or dollar (shadow prices) and how close an unused supplier is to winning (reduced costs). This ties results to course theory |
| "No plan fits" explanation | Both | When deadline and budget clash, say which limits conflict (an infeasibility certificate in course terms), not just "infeasible" |
| Solver report | Academic | Size, run time and gap, needed to compare the course method with the exploratory one (D-002) |
| US-content and risk scorecard | Business | US-content share, share from China, exposure to dated rule changes |
| Scenario comparison | Both | The same request under the dated scenarios (e.g. rare-earth controls returning) |
| Robot-type comparison | Business | The 3 robot types side by side under the same rules |

**Proposed core set:** the first eight. They come straight out of one solve, or a small sweep of solves, and together they cover both readers.
- The last three need scenario data or several runs, so they fit later milestones.
- Each also needs one of the 11 "Add now" factors (D-013) to say much.

**Caveat:** what-if values come straight from an LP. If pass 1 uses integer choices (which suppliers to open), they are only valid once the integer choices are fixed. Pass 1 must decide how to report them.

---

## R-012 · 2026-12-02 · What did the course (IEOR 240) actually teach?

**Why we looked:** you attached the lecture folder and said modeling pass 1 must use the course's models (D-009). This answers O-001.

**How:**
- A subagent read all 24 PDFs. pypdf extracted the typed notes (L1–L9) and the slide decks.
- The 16 handwritten Drawboard PDFs had no extractable text, and their ink is invisible in a normal render. The subagent flattened the annotation layer into scratch copies and read the page images.
- Claude spot-checked:
  - the min-cost flow page (L19 p4): one source, one sink, ship K units, with an example route from SF to NY;
  - the steel buy-then-make example (L15 slides);
  - the Gurobi mention (Day 1).
- The lecture folder was not modified.

**Findings:** the full toolkit, by lecture and by technique, is in [course-models.md](course-models.md). The points that matter for us:
- **Taught and directly usable:**
  - LP and duality: certificates, shadow prices, reduced costs, complementary slackness.
  - Simplex, including Phase I.
  - Binary selection, logical constraints, big-M linking, fixed charges, piecewise price tiers.
  - Branch and bound.
  - Max flow, min-cost flow, assignment.
  - TSP with MTZ timing constraints.
  - Unconstrained gradient descent.
- **Small steps beyond the notes:**
  - Min-cost flow with supply and demand at many nodes. The course has a single source and sink.
  - Combining flow conservation with recipe balances, for assembly.
  - Generalizing MTZ to ready times. Taking "the slowest input" as one ≥ constraint per input is not shown, but follows directly.
- **Not taught:** column generation, stochastic programming (on the roadmap, no notes), multi-commodity flow, Lagrangian relaxation, Benders, cutting planes, multi-period/inventory models, formal multi-objective methods, constrained nonlinear optimization.
- **Software:** Gurobi, with Python.
- **Gaps in the notes:** no notes for L11–12, L16 part 2 ("solving (M)ILPs"), or anything after Nov 12.
- **One inconsistency:** the printed branch-and-bound pseudocode's pruning inequality appears reversed against the handwritten rule.

**Confidence:** high for what is covered. Medium for "not covered", since some lectures have no notes.

**Implications:**
- A MILP built from big-M linking, fixed charges and MTZ-style timing, solved by branch and bound in Gurobi, is squarely course material and covers all three milestone-1 inputs.
- Path-based formulations with column generation (P-007, O-006) are not course material, so they belong to pass 2.

**Sources:** lecture PDFs in the course folder `UCB textbook/240 optimization/lecture/` (outside this project). Extracted text and page images are in the session scratchpad (temporary).

---

## A-005 · 2026-12-02 · Analysis: candidate approaches for modeling pass 1

*Claude's reasoning from R-012, D-009 and D-011. Not decided: see O-009.*

**Setting (milestone 1):** one Bay Area build. The user picks a robot type, a max deadline D and a max cost B. A plan picks suppliers, routes and modes, quantities, and assembly sites.

| Approach | Built from (course) | Handles the deadline? | What-if values | Main weakness |
|---|---|---|---|---|
| **A. LP network with recipes** | Min-cost flow + product-resource recipes (L3, L19); simplex and duality | Only roughly: you can drop slow lanes, but not chains of lanes | Exact (shadow prices, reduced costs, certificates) | Splits orders across suppliers in fractions; can't enforce the deadline properly |
| **B. MILP with yes/no choices and timing constraints** | A + binary selection, big-M linking, fixed charges (L8–L10), MTZ-style timing (L20), branch and bound (L17–L18) | Yes: ready time at each node ≥ every input's arrival time; final ready time ≤ D | Only after the yes/no choices are fixed | Choosing big-M; larger and slower than A |
| **C. Time-expanded network** | Min-cost flow on copies of the network, one per day, + recipes | Yes, exactly, with no big-M | Exact if kept as an LP | Much larger; time in whole days; time expansion isn't taught |

**Dropped:** path-based with column generation (not taught; pass 2 candidate); gradient descent (the problem is linear with yes/no choices; nothing to gain).

**Claude's pick: B.**
- It handles all three inputs faithfully.
- It uses most of the course's integer-programming material.
- A comes free as B's LP relaxation (the branch-and-bound starting bound), which gives the LP-and-duality story in the report.
- C is a natural pass-2 comparison.

**Defaults proposed with it (Claude's calls, to confirm):**
- Minimize total landed cost subject to the deadline and the budget.
- When no plan fits, explain which limits clash.
- Sweep the deadline to draw the cost-versus-deadline curve.
- Order quantity is a setting (default: one pilot batch of 10 robots).
- Python + gurobipy, as in the course.

---

## R-013 to R-017 · 2026-12-02 · Network research: parts lists, suppliers, materials, lanes

**Why we looked:** you asked to start building the network for the 3 robots across the 5 tiers (D-017).

**How:**
- Five research subagents ran in parallel, one per track.
- Each wrote a full notes file with tables, dated source links, confidence notes and a "Couldn't access" list.
- The session's shared limit of 200 web searches ran out partway through. Later work opened known pages only, and every file marks its gaps.
- The pages that wouldn't open are queued for a pass in your Chrome; see [[use-chrome-for-blocked-pages]] in memory.

### R-013 · Parts lists for each robot → [research/network/bom.md](research/network/bom.md)

- **Humanoid** (Optimus-class; confidence medium):
  - 14 rotary + 14 linear actuators, 28 frameless motors, about 14 harmonic reducers and 14 planetary roller screws.
  - 2 hands with 12–50 micro motors, 2–4 six-axis force/torque sensors, about 6 cameras.
  - A 2.3 kWh battery and 1 compute unit.
  - Materials: 2–4.5 kg NdFeB magnets (use 3.5), 17–25 kg aluminum, 4–8 kg copper.
- **Humanoid cost:**
  - BOM $46k China-sourced vs $131k non-China (Morgan Stanley 2025, the only paired estimate).
  - A 2026 China low case is $20k–35k. Chinese part prices fell 30–75% over 2023–26.
  - By module (Morgan Stanley): legs $21.3k, hands $9.5k, arms $8.0k, waist and pelvis $7.8k, head $2.1k, battery $0.3k.
- **Cobot** (UR5e / FANUC CRX class; counts high, costs low):
  - 6 joint modules, each with a frameless motor, harmonic reducer, brake and driver; about 12 encoders; 1 flange force/torque sensor; control box; pendant.
  - Cost: no source. Estimated $5k–13k China-sourced, $10k–30k non-China.
- **AMR** (OTTO / MiR class):
  - 2 drive units, 2 safety lidars, 2–4 3D cameras, 1 IMU.
  - LFP battery of 0.9–4.1 kWh, from datasheets.
  - Cost: estimated $5k–7k or more.
- **Shared across the three:** permanent-magnet motors (so NdFeB in all three), encoders, drivers, compute, aluminum structure. Harmonic reducers and joint modules are shared by the humanoid and cobot; cells, cameras and lidar by the humanoid and AMR.

### R-014 · Motion-part suppliers → [research/network/suppliers-motion.md](research/network/suppliers-motion.md)

- **Well sourced:** reducers, screws, motors, bearings.
- **Thin:** encoders, sensors, drives, hands, AMR drive units and wheels.
- **Harmonic reducers:** Japan (HDS) leads by value and China by volume; HDS charges about 2–3× Chinese makers. Harmonic Drive LLC (Massachusetts) is US-made.
- **Planetary roller screws:**
  - Western $1,350–2,700 vs Chinese $75–300. Swiss GSA/Rollvis held about 52% of the Chinese market in 2023.
  - New US source: Saginaw Precision, Michigan, September 2026. Its release was blocked, so whether it makes roller screws is unconfirmed.
- **Actuator prices:** rotary about $720 now, with a China target of about $186. Hands about $7,530 each, target about $2,220.
- **RV reducers:** probably little used in our three robots.
- **Regions:** Taiwan is a strong case (Hiwin, PMI, Apex), South Korea moderate. Is Switzerland, which isn't in the EU, part of "EU"?

### R-015 · Electronics, power and structure suppliers → [research/network/suppliers-electronics-power.md](research/network/suppliers-electronics-power.md)

- **Compute chips:** designed in the US or China, fabbed almost entirely in Taiwan or Korea. NVIDIA raised Jetson prices 33–101% in July 2026; Thor T5000 is $4,999.
- **Cameras and lidar:** Chinese-led, but moving to Thailand and Vietnam (Hesai Thailand; Orbbec Vietnam from 2027).
- **IMUs:** EU and Japan lead.
- **Board assembly:** available in every region. The real limit is memory lead times of 25–52 weeks.
- **Battery packs:** cells come from China and Korea. Packs are assembled in the US, Mexico, the EU and China.
- **Castings:** shifting to Mexico, largely Chinese-owned plants. US die-casting capacity is shrinking.
- **Not researched (search limit):** Japanese board assemblers, Chinese IMU makers, Japanese and SE Asian die-casters, EU compute integrators.

### R-016 · Materials (tiers 4–5) → [research/network/materials.md](research/network/materials.md)

- **NdFeB magnets:**
  - China makes about 94%; N38 blanks about $32–33/kg.
  - US: MP Fort Worth delivers from Q4 2026; USA Rare Earth reaches 600 t/yr by end-2026; Vulcan is not producing yet.
  - eVAC Sumter is 2 kt/yr but lost GM's contract. Neo Narva (Estonia) is 2 kt/yr.
- **Rare-earth oxides:**
  - Mining: China 69%. China does about 85% of separation and nearly all Dy/Tb.
  - NdPr about $107–109/kg everywhere; dysprosium outside China about 16× China's price.
- **Battery cells:** China makes 80%. LFP about $60/kWh, NCM about $93/kWh.
- **Chips:** TSMC holds 72.5% of foundry revenue. Advanced chips stay Taiwan-only until Arizona 3 nm in 2H 2027. MCU lead times are 26–52+ weeks.
- **Copper:** $12,290/t. **Aluminum:** LME $2,853/t, vs Alcoa's US realized $4,527/t (tariff premium). **Polysilicon:** China $5.2/kg vs $18.50 elsewhere.
- **Weak:** electrical steel, gear steel, magnet wire (few prices).
- **Outside the six regions:** Taiwan (chips), South Korea (cells, electrical steel), Australia (rare earths, lithium, bauxite, iron ore). Chile, Peru, the DRC, Guinea, Brazil and Canada are raw-material sources.

### R-017 · Shipping lanes → [research/network/lanes.md](research/network/lanes.md)

- **Shanghai → Oakland:**
  - Ocean: about 24 days port to port, 31–36 door to door (bad case 45–50).
  - Rates: Shanghai → LA $6,437/FEU (Drewry, 26 Nov); Asia → US West Coast about $7,100–7,500 (Freightos, 1 Dec).
  - Shipping into LA and trucking north is often faster.
- **Air:** China → SFO $10.75/kg on 1 Dec, the highest since 2022. Frankfurt $3.56/kg.
- **Japan → Oakland:** 18–21 days. **SE Asia → LA:** 22–32 days.
- **Mexico and US trucking:** days and costs are estimates. DAT van spot is $3.05/mile.
- **Missing:** ocean rates for Japan, SE Asia and EU into the US West Coast, for intra-Asia lanes and for China → Mexico; Mexico rail.
- **Reliability:** 46.6% of ships arrived on time globally in October 2026.
- **2026 disruptions:** a Hormuz fuel shock; Red Sea only partly reopened; Panama Canal fully restored 9 Nov; US port fees on Chinese ships suspended to 9 Jan 2027; the US–China truce ends 10 Jan.

**Confidence overall:**
- Medium for humanoid counts and costs, materials shares and China lanes.
- Low for cobot and AMR costs, minor parts, and non-China lane rates.
- Every number in the files carries its source and date, or an "(E)" / "est." estimate label.

**What it means for us:**
- The network has enough data to build now.
- Three gaps matter most for plan choices: non-China ocean rates, cobot and AMR costs, and the humanoid's cost split by component.
- **Region question:** Taiwan, South Korea and possibly Australia hold large shares of chips, cells and raw materials, and the six regions don't cover them (O-010).

### R-018 · Gap-filling pass in the user's Chrome → [research/network/chrome-pass.md](research/network/chrome-pass.md)

Why: the research tracks hit the 200-search limit and several blocked pages. The user said on 2 Dec to use their Chrome for pages agents can't reach. Read only; no sign-ins used; cookie banners closed without accepting.

- **Ocean rates (Freightos FBX, read 2 Dec 2026), US$ per 40-ft container:**
  - FBX01 China/East Asia → US West Coast 7,462; FBX03 → US East Coast 9,054.
  - FBX11 China/East Asia → North Europe 3,522; FBX22 North Europe → US East Coast 2,647.
  - Backhauls: FBX02 312, FBX12 593, FBX21 1,002. Composite 3,395.
  - "China/East Asia" includes Kobe, Busan, Singapore, Kaohsiung and Vung Tau, so FBX01 covers our Japan, Korea, Taiwan and SE Asia lanes into Oakland. This closes the biggest lane gap in R-017 (as a blended rate).
- **Cobot cost structure:**
  - Reducer 30–32%, servo 22%, controller 10–12% of an industrial robot's cost (Eastmoney 2024).
  - Gross margins: JAKA 48–56%, Dobot 43–44% (Supplyframe, citing prospectuses).
  - Prices $3k–30k+; Chinese cobots about $4k–10k (Hitbot).
  - Claude's estimate: cost of goods about $2k–6k for a China-sourced cobot, $12k–17k for a Western one.
- **AMR:** price down 42% from 2021 to 2025; lidar share of cost from 25% to 11% (IIM, low–medium confidence). Purchased parts are over 90% of cost.
- **Saginaw Precision** confirmed (Business Wire, 28 Sep 2026): ball and roller screws in Saginaw, Michigan; about 50,000 ball screws a year by 2027.
- **Section 232:** Proclamation 11001 (14 Jan 2026), no tariff "now" on processed critical minerals, is now verified. A separate solar/silicon measure sets minimum import prices from 4 Dec 2026.
- **Not reachable:** SCFI lane values (member login), the Morgan Stanley "Humanoid 100" PDF (no text in the viewer), SCMP (paywall).

**What it means for us:** every region now has an ocean rate into the US West Coast. Cobot and AMR costs have a sourced cost split, though the totals are still estimates.

### R-019 · Network data built from the research → [../data/network/](../data/network/)

Four extraction passes turned R-013 to R-018 into linked tables (each pass worked only from the notes files; no new web searches):

| Table | Rows | Note |
|---|---|---|
| Parts | 65 over tiers 0–5 | Humanoid needs 47, cobot 30, AMR 40 |
| Recipes | 190 lines | Per robot |
| Supplier sites | 378 | Motion 124, electronics and power 91, materials 147, build site 16 |
| Lanes | 157 | Ocean 71, air 71, truck 13, rail 2 |
| Sources | 398 | Every row's `source_ref` resolves |

**What it shows:**
- Every part each robot needs has at least one candidate site, and at least one outside China.
- Sites by region, for the humanoid: CN 88, US 65, EU 55, JP 33, SEA 30, ROW 19, MX 10, TW 10, KR 10.
- **Confidence of supplier rows:** high 13, medium 84, low 234, estimate 31, synthetic 16. "Low" is mostly a regional market price applied to a named company.
- **Lanes into the Bay Area:**
  - Sourced: China ocean and air, SE Asia and EU air, the US truck lane, and the JP/KR/TW/SEA ocean lanes (blended FBX01).
  - Estimated, method in each row: the rest, including all of Mexico, Europe's ocean lane and rest of world.

**Gaps that matter for the model:**
- **No price anywhere:** electrical steel, gear steel, power semiconductors, circuit boards, structure and frames, cables and harnesses. For the AMR also wheels, casters, wheel motors, drive units and planetary gearboxes.
- **Build site:** assembly cost and time are not estimated.
- **Locations:** 76 supplier rows had a country but no city. Claude placed them at the company's HQ or a main city of the country (labeled in notes).

**Where the research disagrees with the recipes:**
- **Hands:** CMBI counts 17 coreless motors and 17 micro screws per hand (Optimus V3-style hands); the recipe uses 6 (Inspire class).
- **Bearings:** over 120 per humanoid in the research, vs about 70 in the recipe.
- **Hands also hold gearheads, drivers and encoders;** the recipe doesn't list these.
- **Cobots:** UR, FANUC and AUBO build their own joints and controllers, so bought joint modules are a design choice, not today's practice.
- **Magnets:** at China's NdPr price, the recipe's 0.35 kg of rare-earth oxide per kg of magnet costs about $34, more than China's N38(Ce) magnet price (about $29/kg ex-VAT). 0.35 kg may be high for cerium grades.
- **BMS:** the pack maker builds the BMS board; the real sourcing choice is the front-end chip.
- **No source in the research:** brake and proximity-sensor makers (see D-019).

---

## R-020 · 2026-12-02 · Are the long lead-time quotes current, or stale?

**Why we looked:** the builder check found every robot's fastest plan stuck at about 14 months. The cause was circuit-board and compute quotes. Before deciding how quotes are used (D-021, D-022), I checked where those quotes come from.

**What was checked:** the `notes` and `source_ref` of every lead-time quote for boards, compute modules, chips, power chips, cells, magnets and image sensors, in `data/network/suppliers.csv` and `sources.csv`. No new searches.

**Findings**
- **The quotes are current, from shortage reporting in Oct–Nov 2026:**
  - MCU chips: TI 40+ weeks (Fusion, Oct 2026); ST 52–60+ weeks (Fusion, Nov 2026).
  - Power chips: 50–85 weeks.
  - Image sensors: Avnet's Q3 2026 figure for "sensors and actuators", 26+ weeks.
- **Circuit boards: 32.5 weeks, the same figure for all 9 board makers.** It is a market-wide number from articles on the memory and board shortage, not a quote per maker. Sources: Avnet, Luminovo and Accuris (2026), and The Register (20 Nov 2026), "AI boom threatens circuit board crunch".
- **Compute modules:**
  - NVIDIA: 24 weeks.
  - Other makers: 38.5 weeks, applied as a regional figure.

**Confidence:** Medium. These are recent secondary industry sources, and several figures are market-wide rather than per maker.

**What it means for us:**
- The long turnkey quotes are caused by chip and memory shortages.
- A model that lets us get chips from stock while turnkey makers can't is not realistic. That led to D-022.
- The 32.5-week board figure should be replaced by per-maker quotes when data is collected.

---

## R-021 to R-025 · 2026-12-02 · Pass-1 data research: tariffs, prices, lead times, assembly

**Why we looked:** to fill the data checklist in pass1-formulation.md §7 (D-025: formulation first, then data).

**How:**
- Five research subagents ran in parallel, each with at most 25 standard web searches and no browser.
- Each wrote notes, sources and staged values. The notes are in `research/pass1-data/`.
- `network/merge_research.py` merged the values. Every value keeps its confidence and source in `data/network/field_sources.csv`.
- **Totals:**
  - 184 new sources (TA, PM, PE, PP and TM refs)
  - 169 field values on existing sites
  - 14 new sites
  - 63 market-level part values
  - 61 tariff rows
  - 16 own-plant rows

### R-021 · Tariffs (notes: research/pass1-data/tariffs.md)
- **Sources:** primary throughout. HTS 2026 Rev 23, the Federal Register (read via govinfo.gov and the FR API) and USTR.
- **China, Section 301:**
  - 25% on assembled parts (Lists 1–3).
  - 50% on chips, power chips and image sensors. A further increase is due 23 Jun 2027, amount not announced.
  - 25% on cells, packs, magnets, steels and aluminium.
- **Forced-labor duty** (91 FR 47318, from 24 Jul 2026):
  - +12.5% for China, Thailand, Vietnam, Singapore, Israel and Brazil.
  - +10% for Mexico, Canada, India, Malaysia and the UK.
  - All-in 12.5% for Japan, Korea and Switzerland; all-in 10% for the EU and Taiwan. "All-in" means it replaces the general rate.
  - Exempt: chips, compute, magnets, Section 232 metal goods and USMCA goods.
- **Section 232 metals,** on full customs value (Proclamation 11021):
  - 50% on steels, aluminium alloy, frames and structure.
  - 25% on harnesses, cables and wheels.
  - Annex III lines pay 15% all-in until 2028.
- **Brazil, Section 301:** +25%.
- **Not yet in force:** Section 232 robotics still has no rate. Section 122 was 10%, not 15% as R-006 said, and expired on 23 Jul 2026.
- **Corrections to earlier assumptions:**
  - The design's placeholder "15% on metal parts" was wrong.
  - Copper wire (8544.11) is not a Section 232 good.
  - The forced-labor duty is 12.5% for Southeast Asia, Israel and Brazil, not the 10% the design assumed.
- **Gaps:**
  - The HTS classification of assembled parts (actuators, lidar, boards, hands) is the track's own judgment; no customs rulings were checked.
  - Metal-weight shares decide whether Section 232 or the forced-labor duty applies to harnesses, wheels and hands.
  - Rates differ by country inside a region (O-010).
- **Confidence:** high for rates read from the schedule, medium for classifications.

### R-022 · Prices of motion and mechanical parts (notes: research/pass1-data/prices-motion.md)
- **Every part that had no price now has one.**
  - 52 values on 22 sites, plus 7 new sites: a CubeMars actuator; Linkerbot, BrainCo, AgiBot, Unitree and PaXini hands; an Oriental Motor driver.
  - 18 market values: drive units, planetary and harmonic reducers, wheels, and frames and structure by region.
- **Most are low-confidence 1-unit retail prices.** Frame and structure prices per kg are derived from shop-rate ratios (`estimate`).
- **Flags:**
  - Pricing the AMR's 150 kg frame as machined aluminium gives $33k–105k per robot, which is implausible.
  - Research hands with 13–22 joints cost $17k–80k, against a median of $8k.
  - Single-unit IKO bearing and NSK ball screw prices are 11–12× the China benchmarks.
  - Harmonic reducers sell for $800–1,500 on the market, against the $288 on file.
  - Robotiq's F/T sensor at $10,643 conflicts with the earlier $1,950.
- **Gaps:**
  - No contract actuator-assembly price or make time.
  - Only Sanhua is confirmed to offer assembly-only work.

### R-023 · Prices of electronics (notes: research/pass1-data/prices-electronics.md)
- **What was found:**
  - 102 values on 31 sites. 75 are high confidence, mostly DigiKey price breaks and ST's own store.
  - 5 new sites: JLCPCB, PCBWay, PCBCart Thailand, Daly (BMS) and Seeed (compute).
- **Boards** (estimates built from published rate cards, 25 boards):

  | | CN | SEA | US |
  |---|---|---|---|
  | Turnkey | $73 | $74 | $107 |
  | Assembly-only | $12 | $14 | $42 |

  Consigned builds take 1–2 weeks.
- **Power chips:** 100 V MOSFETs cost $1.11–3.01 at 500 units.
- **Flags.** One part holds several product classes:
  - IMU: $4.50–505
  - SoC: $90–4,999
  - Compute: $1,630–12,193
  - Lidar: $419–6,809
- **Gaps:**
  - No real board quote; Mexico has bounds only.
  - The big EMS firms have no per-maker price.

### R-024 · Prices of batteries and materials (notes: research/pass1-data/prices-materials.md)
- **What was found:**
  - The four parts with no price now have one: electrical steel, gear steel, harness and cable.
  - 13 values on 4 sites, 22 market values, and 2 new Cloom harness sites.
- **Flags:**
  - Distributor cell prices in the US and EU ($397–802/kWh) are 3–7× China's bulk benchmarks.
  - The harness price per kg rests on the unsourced 3 kg harness mass.
  - Non-China magnet prices rest on one undated premium.
- **Gaps:**
  - Non-China magnet and high-grade electrical-steel prices.
  - Factory-direct non-China cell prices.
  - Pack-assembly cost at 10-pack volume.

### R-025 · Lead times, assembly-only make times and own-plant assembly (notes: research/pass1-data/time-assembly.md)
- **Makers almost never publish lead times.** Actuator, hand, board, lidar and force/torque sensor pages say "request a quote".
- **What was found:**
  - Consigned board assembly takes 1–2 weeks. The gap to the 32.5-week turnkey quote is real: chip buying sets the turnkey time.
  - Battery pack assembly takes 5 weeks.
  - Frameless motors: 6 weeks in the US. Planetary gearheads from Apex: 1 week (maker's claim) to 3.5 weeks (made-to-order). The tie was kept at 3.5.
- **Own-plant wages** (BLS May 2025, Bay Area): assemblers $28.36/h, technicians $53.87/h. Benefits burden is 0.496; factory overhead is not included.
- **Assembly hours:** only the humanoid has a figure, 48 h at pilot pace (an estimate).
- **Gaps:**
  - Per-maker quotes for boards, actuators and hands.
  - Consigned make times for motors, actuators and modules.
  - Module hours and the overhead rate.

**What R-021 to R-025 mean for us:** two reality-check problems came up across every price track (D-023). Both must be settled before prices can be compared:
- **O-012:** one part number holds products of very different classes.
- **O-013:** prices are quoted at different volumes, from 1-unit retail to bulk benchmarks.


## R-026 to R-035 · 2026-12-02 · Research round 2: fill every gap, label every value

**Why we looked:**
- You asked for all the data, with a best guess wherever data can't be found (D-032).
- Prices now depend on the quantity bought (D-029), so every price needs its quantity, its breaks, its minimum order and its setup charge.
- Every value must be labeled sourced, derived or simulated (D-031).

**How:**
- Eight research subagents ran in parallel on one brief (`data/network/staging/research3/BRIEF.md`). Each had about 60 searches and fetches.
- The shared web-search limit ran out partway, so several tracks filled more gaps with labeled guesses.
- Pages that blocked automated reads were then read in your Chrome (R-054).
- `network/merge_research.py` merged everything; `network/label_data.py` labeled every value; `network/check_prices.py` checked the prices (R-035).
- Notes are in `research/pass1-data2/`.

**Coverage per track** (rows written; sourced / derived / simulated):

| Ref | Track | Parts | Sourced / derived / simulated |
|---|---|---|---|
| R-026 | ec: electronics and compute | COMPUTE, SOC, PCBA, DRIVER, BMS, CHIP, POWER-SEMI | 322 / 78 / 263 |
| R-027 | se: sensing | SENSOR-HEAD, ENCODER, TORQUE-SENS, FT-SENS, CAMERA, LIDAR, IMU, TACTILE, IMG-SENSOR | 147 / 49 / 215 (site values) |
| R-028 | ac: actuators and motors | HAND, ACT-ROT, ACT-LIN, DRIVE-UNIT, MOTOR-FL, MOTOR-CL, MOTOR-DRV | 128 / 44 / 366 (site values) |
| R-029 | tr: transmission and wheels | RED-HARM, RED-PLAN, SCREW-PR, SCREW-BALL, BEARING, WHEEL, CASTER | 193 / 28 / 317 |
| R-030 | sp: structure and power | FRAME, STRUCT, HARNESS, CABLE, BATT-PACK, CELL-NMC, CELL-LFP | 86 / 78 / 545 |
| R-031 | mt: processed metals | MAGNET, ESTEEL, CU-WIRE, AL-ALLOY, GEAR-STEEL | 75 / 35 / 80 |
| R-032 | op: own plant and recipes | 16 own-plant rows, 193 recipe lines, tier 0–1 weights | recipes 55 / 17 / 121; own-plant hours all simulated |
| R-033 | ln: lanes, import fees, tariffs | 157 lanes, 13 import costs, tariff checks | lane costs 26 / 119 / 12; lane times 6 / 75 / 76 |

### R-026 · Electronics and compute (notes: research/pass1-data2/ec.md)
- **Found:**
  - break tables for MCUs, MOSFETs, Jetson modules and boards (LCSC, DigiKey, JLCPCB, PCBWay);
  - NVIDIA's 1KU prices;
  - foundry capacities.
- **Flags:**
  - JLCPCB's $1.40 assembly-only board leaves out what others include.
  - Nexperia China, NCE and GigaDevice are lower-spec parts.
  - NVIDIA's 1KU price is too low for orders under 1,000; distributors charge 1.10–1.13× it.
  - Foundry capacities depend on the dies per wafer assumed.
- **Gaps:** no real big-EMS board quote; no Jetson price beyond 1KU; capacity, offers and setup are mostly guesses.

### R-027 · Sensing (notes: research/pass1-data2/se.md)
- **Found:** lidar, camera, IMU and tactile break tables, and a product class for every site.
- **Flags:**
  - The 3D robot lidar ASPs ($200–350) are company averages over very large volumes; a 10–1,000 robot buyer pays $750–1,300.
  - Hokuyo's $1,200 is a non-safety scanner.
  - A PaXini "fingertip" snippet was a connector price, and was rejected.
- **Gaps:** no volume quote for any lidar, camera, F/T or tactile maker; the Robotiq F/T price conflict is unresolved.

### R-028 · Actuators and motors (notes: research/pass1-data2/ac.md)
- **Found:** China joint-module market prices and tiers, frameless and coreless motor tables, hand prices, and component-sum actuator weights (1.7 kg).
- **Flags:**
  - The Hitbot hand at $420 is the same class as Inspire's RH56 at 0.09× its price: a launch price, kept at low confidence.
  - The DRIVE-UNIT market value counted two wheels per unit; replaced by a per-wheel $960 (R-035).
  - CubeMars QDD modules are a lighter class than the harmonic ACT-ROT.
- **Gaps:** no linear-actuator break table; no quotes from Western module makers; every consigned value is simulated.

### R-029 · Transmission and wheels (notes: research/pass1-data2/tr.md)
- **Found:** China reducer, screw and bearing benchmarks at volume, and Carsun caster tiers. Sites with a recipe are set turnkey-only, since consigned buying fits one tier up.
- **Flags:** teaser bearing prices ($10–13) were not used; the 27× roller-screw spread is class and basis; the Laifual $86 is an all-size ASP.
- **Gaps:** few maker-specific break tables; no Western volume discounts; capacity mostly guessed.

### R-030 · Structure and power (notes: research/pass1-data2/sp.md)
- **Found:**
  - machined-aluminium and welded-steel curves;
  - die-cast setup ($500k) and minimum order;
  - pack, cell, harness and cable curves;
  - a new site, RJC Shenzhen.
- **Flags:**
  - The BATT-PACK site prices are EV-scale benchmarks, 4–6× below a pilot pack (fixed in R-035).
  - Casting is cheap only with its die set.
  - China chassis is 5× cheaper than US, mostly from labor.
  - The harness values rest on an unsourced 3 kg harness mass.
- **Gaps:** no instant quote for a real link or chassis; no custom-pack quote by quantity.

### R-031 · Processed metals (notes: research/pass1-data2/mt.md)
- **Found:** tier curves for magnets, electrical steel, magnet wire, aluminium and gear steel, from exchange lots down to kilograms.
- **Flags:**
  - JL MAG's $28.87 is a low-grade N38(Ce) blank, not a cheap maker.
  - LME aluminium is metal-only; a pilot buyer pays 3–12× for cut bar.
  - Several marketplace bar prices sit below metal value and were dropped.
- **Gaps:** non-China magnet prices by maker; kilogram-scale electrical steel; US 10 t bar prices.

### R-032 · Own plant and recipes (notes: research/pass1-data2/op.md)
- **Found:**
  - build hours anchored on Leju, Doosan, UR, Agility and 1X;
  - batch sizes and setups;
  - 3 new recipe lines;
  - a label on every recipe line.
- **Flags:** at 1.7–2 kg, the humanoid's 28 actuators weigh most of a 63 kg robot; op argues for 0.8–1.0 kg.
- **Gaps:** AMR build hours have no source; the module-hour split is Claude's.

### R-033 · Lanes, import fees and tariffs (notes: research/pass1-data2/ln.md)
- **Found:**
  - carrier-schedule medians for transpacific lanes;
  - KCCI intra-Asia rates;
  - DAT truck rates;
  - LCL rates (simulated);
  - per-shipment minimums;
  - fiscal-2027 import fees;
  - the USTR Section 301 proposals published 2 Dec 2026 (13 rows for our origins, pending).
- **Flags:**
  - TW→US at 32 days is a transshipment median; direct services take 20–24 days.
  - KR→CN and KR→JP are base freight only.
  - Under the China proposal, structural parts could reach 97.5% combined duty.
- **Gaps:** LCL tariffs, air minimums, JP/KR/TW air rates, EU→US schedules.

### R-054 · Chrome pass on blocked pages (notes: research/pass1-data2/chrome-pass.md)
- **Read** (read only, in your Chrome): 9 pages: Alibaba, Analog Devices, Arrow, LCSC, element14.
- **Corrected:** the LCSC STM32G474 and GD32F303 snapshots were stale and low; the SICK nanoScan3 tiers are now the real table.
- **Confirmed:** TQG reducer tiers, Nexperia MOSFET tiers, the Livox Mid-360 price.
- **Not readable:** Mouser, a captcha, logins and 403s. None was bypassed.

### R-035 · Merge, labels and reality checks (notes: research/pass1-data2/merge-and-checks.md)
- **Result:** 8,873 values:
  - 2,410 sourced, 1,023 derived, 2,446 simulated;
  - 2,496 blanks that don't apply;
  - 498 blanks a design rule fills when the model is built;
  - **0 gaps**.
- **Artifacts found and fixed:**
  - EV-scale pack prices were losing their scale past the curve's end;
  - one break table was on the wrong quantity basis;
  - break tables for other products sat under some sites;
  - the drive-unit double count.
- **Remaining flags (41 sites), all explained:**
  - product class (22);
  - China market prices (13);
  - tier-5 grades (5);
  - the Hitbot hand (1).
- **Incident:** a script crash emptied one round-1 file. It was rebuilt exactly from the agent's own writer script (`RECONCILE.md`).

**What R-026 to R-035 mean for us:**
- The data is complete enough to build the model.
- The biggest remaining risk is O-012: without a class rule, the model buys the cheapest class of each part.
- The weakest numbers are guesses for capacity, setup charges, consigned make times and own-plant hours. The report should show how much of the plan's cost rests on simulated values (design §6).

### R-036 · Required grade: coverage and fills (notes: research/pass1-data2/required-grade.md)
- **Asked:** with each robot limited to the product classes its reference design accepts (D-035), does every robot still have a maker for every graded part?
- **Found three gaps:**
  - no Orin-class SoC site, for the cobot and the AMR;
  - no welded-steel frame maker, for the AMR;
  - one safety-scanner maker (SICK), for the AMR.
- **Searched** (2 web searches; one fetch agent read 4 pages, 1 returned 403):
  - Welded-steel contract fabricators serving robot makers:
    - Prince Manufacturing (US and Mexico plants; frames and chassis for autonomous ag robots) was added at two sites;
    - Yijin Solution (Shenzhen; sponsored list, welding only in a summary) was added at low confidence.
  - The NVIDIA module origin table (EL-1, already on file) lists China, US or Vietnam by SKU for Jetson modules, Orin included.
- **Filled:**
  - 5 new sites, with 56 labeled values and 15 break rows;
  - the Orin and Hokuyo-UAM break rows moved to their own sites.
- **Result:** 28 robot–part pairs covered, 0 errors. Single sources: the AMR's DC drive, and the Orin SoC.
- **Found in passing:** every machined or cast frame maker's minimum order is ≥2,100 kg. Below 100 humanoids or 300 cobots the plan must buy spare frame. This predates D-035.
- **Price check within class:** flags fell from 41 to 23, none from mixing classes.

### R-037 · Frames for small orders (notes: research/pass1-data2/required-grade.md, "Frames built in the own plant")
- **Asked:** R-036's check showed every machined or cast frame maker's minimum order is ≥2,100 kg. How should a 10-robot humanoid or cobot order get its frame?
- **Read** (no new search; files on hand):
  - the sp track's notes: frames are mostly built in-house by the robot maker from STRUCT parts, and job shops take one piece per part number;
  - the recipe: FRAME is made from STRUCT, kg for kg;
  - the STRUCT job shops on file: RJC Shenzhen and Fictiv San Francisco, both with one-set minimums.
- **Found:**
  - At 10 humanoids, the cheapest frame was Jabil's 2,100 kg minimum: about $58,000 per robot.
  - The per-kg machined price tables are in 21 kg humanoid sets, so 10 cobots (70 kg) would sit at the one-set tier ($787/kg) instead of the ten-set tier ($208/kg).
  - The AMR's frame is 195.5 kg per robot in the recipe (op track), not the 158 kg the welded-steel prices were built on.
- **Done:**
  - the own plant can assemble frames: a new own-plant row and site;
  - job-shop minimums set to one cobot set;
  - a loader rule reads per-kg structure and frame tables per robot set;
  - the welded rows restated at 195.5 kg.
- **Result:** frame for 10 humanoids costs about $4,500 per robot from RJC parts before tariffs ($7,900 after them), or about $8,000 from Fictiv parts. The grade check shows no minimum-order warnings.

---

## R-038 · 2026-12-03 · Pass-1 code: first runs on the real data (notes: research/pass1-code/first-runs.md)

**Why we looked:** to check the new pass-1 code (`network/pass1/`, D-038) against the real data before the milestone-1 cases. These are checks, not results: the reality-check flags are unresolved (D-023).

**Done** (no web search; the code and the data on hand):
- Solved each robot at N = 1, 10, 500 and 10,000 with default settings: one supplier per input, spares allowed, one own-plant line, no deadline or budget.
- Ran the command line once per robot at N = 10 with the curve and other sizes (50, 500).

**Findings**
- **The model checks out on every run.**
  - The step-by-step recompute matches the model's cost and ready day on all 12 runs, and nothing is shipped to a maker that builds nothing (after the review fix, D-038).
  - The LP bound sits below the optimum.
  - Every graded part is bought in an accepted class.
  - Each robot is solved at the root node in under 0.25 s.
- **Cost per robot at N = 10:**

  | Robot | Cost per robot | Research range | Ready day |
  |---|---|---|---|
  | HUM | $64,073 | $15,000–150,000 | 200 |
  | COB | $16,892 | $5,000–30,000 | 132 |
  | AMR | $14,977 | $5,000–20,000 | 142 |

  All three are inside their research ranges. At N = 1 all three are above their ranges, driven by setup charges. The numbers are at gap 0 (D-039, A-006); at Gurobi's default gap HUM came out $39 dearer and ready on day 253.
- **Simulated values carry much of the cost:** 46% (HUM), 60% (COB) and 77% (AMR) at N = 10. *(Overstated by a reporting fault; corrected values 31%, 50% and 75%: A-009, D-045.)* The largest are setup charges: Orbbec SENSOR-HEAD $30,000, BAK BATT-PACK $12,000, and Shuanglin ACT-LIN, Keli FT-SENS and Kunwei FT-SENS at $10,000 each.
- **Flags:** 13 to 14 per robot at N = 10, mostly cheaper or faster Chinese makers against the best other region. Also:
  - the NVIDIA SOC's flat price, quoted at 1,000 units;
  - capacity warnings at N = 10,000.
- **Own-plant time at large orders:** day 997 for HUM at N = 500, and day 14,201 for HUM and COB at N = 10,000 on one line. Own-plant steps run one after another and batches in series (D-030). A modeling question for you.
- **Solver gap artifacts:** at N = 10,000 two plans kept a customs entry open with nothing shipped ($359.58, inside Gurobi's 1e-4 gap). The code now leaves such idle charges out of the plan's cost (D-038). You then chose to solve to the proven best plan (gap 0, D-039), which removes these artifacts at no cost in time (A-006).
- **Spares sent to makers that build nothing:** found by the final code review and fixed (C5b, C6b, D-038).
- **Swiss tariff gap:** `tariffs.csv` has no Swiss row for the forced-labor duty, so four Swiss sites take the EU's 10% instead of R-021's 12.5% all-in. A data question.

**Confidence:** high for what the code computes. The numbers rest on the data's labels, which are mostly simulated for setups and own-plant time.

**Implication:** the code is ready for the milestone-1 cases. Before any result is reported, each flag above must be resolved, and the setup charges, own-plant timing and Swiss tariff questions must go to you.

---

## A-006 · 2026-12-03 · Analysis: does the solver's default gap distort the pass-1 results?

**Why we looked:** the final code review (D-038) found results that exact solving can't produce:
- a curve point cheaper than the cheapest plan;
- a plan with the US-content floor cheaper than one without it;
- customs entries open with nothing shipped.

You asked why the gap should be tightened before the milestone-1 runs.

**Done** (no web search): re-solved each robot at N = 10 and 10,000 on the real data, at Gurobi's default gap (1e-4) and at gap 0. Then all 12 first runs again at gap 0.

**Findings**

| Run | Default gap | Gap 0 | Seconds (default / 0) |
|---|---|---|---|
| HUM N = 10 | $640,770.57, day 253.1 | $640,731.73, day 200.0 | 0.10 / 0.11 |
| HUM N = 10,000 | same cost after removing a $359.58 empty entry | same cost, no empty entry | 0.10 / 0.10 |
| COB N = 10 | $168,920.90 | the same | 0.04 / 0.05 |
| COB N = 10,000 | same cost after removing a $359.58 empty entry | same cost, no empty entry | 0.06 / 0.07 |
| AMR N = 10 | $149,766.94 | $149,766.86 | 0.09 / 0.09 |
| AMR N = 10,000 | $59,028,277.86 | the same | 0.07 / 0.08 |

- **The default gap is about $64 on the humanoid's N = 10 order and about $31,000 on its N = 10,000 order.** Inside it, the plan returned depends on where the search stops.
- **At gap 0 every run still finishes at the root node.** The curves fall steadily to the cheapest plan, and no empty entries remain.

**Confidence:** high for these instances. Much larger cases could take longer at gap 0, and `--mip-gap` can loosen it.

**Implication:** solve to gap 0 by default (D-039, your decision).

---

## R-039 · 2026-12-03 · Milestone-1 cases: every design §7 case for the three robots (report: Claude Doc "Pass 1, milestone 1: test cases and results")

**Why:** milestone 1 closes when the model gives the expected answer on every planned case and every reality-check flag is explained (D-023). You said to wrap up milestone 1 if everything works.

**Done** (no web search; runs on the real data):
- Wrote `network/pass1/cases.py` and ran it. It runs every case of design §7 for HUM, COB and AMR and checks each against its expected answer. Output: `results/pass1/milestone1-cases/cases.json` and `cases.txt`.
- Ran the command line at N = 10 for each robot (D = 270; B = $800k for HUM, $250k otherwise), and HUM with D = 30, to check the reports and the "no plan fits" page.
- Read every flag the runs raised and traced each one to its data rows on both sides.

**Findings**

| Robot | Cheapest (N = 10) | Fastest (N = 10) | Tight deadline | Per robot at N = 1 → 10,000 |
|---|---|---|---|---|
| HUM | $640,732, day 200 | $870,302, day 87.5 | D = 144: $778,482 | $158,556 → about $31,000 |
| COB | $168,921, day 131.5 | $177,740, day 52.5 | D = 92: $170,485 | $40,658 → about $8,200 |
| AMR | $149,767, day 141.5 | $171,720, day 57.5 | D = 100: $157,382 | $77,492 → $5,903 |

- **All 138 checks pass.** Every recompute ties, every gap is 0, and every LP bound is at or below the cost.
  - The "no plan fits" diagnosis names the right limit each time: deadline (short by 57.5, 22.5 and 27.5 days at D = 30), budget (short by $128,147, $33,784 and $29,954 at 80% of the cheapest), and the two together.
  - Four own-plant lines at N = 500 make the order earlier at the same cost: day 997 → 376 (HUM), 901 → 376 (COB), 763.6 → 256.5 (AMR).
- **What-ifs at N = 10:**
  - 65% US floor, modules level: no change for any robot (US share 98.7%, 100%, 100%).
  - 65% US floor, full trace: +27.0% (HUM), +20.1% (COB), +7.3% (AMR). Evidence for O-008.
  - China excluded: COB +117.5%, AMR +15.1%. HUM has no plan: its force-sensor grade (`cn-humanoid-ft`) is sold only by Chinese makers.
  - No spares: HUM +$23,825, COB +$10, AMR +$4,781.
  - More than one supplier per part: no change for any robot.
- **One code bug, fixed (D-040).** With spares off, a curve schedule priced the exact need at the break below it (Keli FT-SENS: $1,300 instead of $1,057.60). Default plans are unchanged.
- **Ties (P-014).** Equally cheap plans can have different ready days. COB at N = 10 and 100 is 28 days later than needed (Leaderdrive vs Leadshine, same $720 benchmark price, 16 vs 12 weeks).
- **The need over-count** (design §11) is quantified: $2,231 (0.35%) for HUM at N = 10.
- **Flags: 68 distinct, all marked; none is a model artifact.**
  - 17 are real gaps, researched on both sides (findings).
  - 21 rest on a simulated number (data questions).
  - 19 compare a turnkey path with a consigned path for the same part (explained: different scope).
  - 8 flat prices are quoted at a quantity below the one used (conservative: no discount taken).
  - 1 flat price is quoted above the quantity used: NVIDIA's module, quoted per 1,000, used at 10 (data question).
  - 1 range flag: COB with China excluded, $36,733 per robot (finding: the non-Chinese parts cost that much).
  - The simulated-share flag (over 50% of the cost) shows in 14 runs (data question). *(8 runs after the fix in D-045, A-009.)*
  - Capacity flags show only at N = 10,000 (warning; capacity is held back by D-013).
- **Data questions** (none blocks the model):
  - simulated setup charges decide the small orders (Orbbec $30k; BAK and EVE $12k; Shuanglin, Keli and Kunwei $10k; Cloom $5k);
  - the HUM force-sensor grade: accept industrial sensors (ATI, Bota, Schunk) so a plan without China exists?
  - simulated prices that carry weight: Fictiv structure, Yijin frame, Cloom harness;
  - Chinese chip lead times simulated at 8 weeks;
  - the Hitbot hand at its $420 launch price (Psyonic would add about $127k at N = 10);
  - NVIDIA quoted per 1,000, used at 10;
  - Switzerland has no forced-labor duty row;
  - the Samsung cell table mixes sellers;
  - cost ranges are on a BOM basis.

**Confidence:** high that the model does what the formulation says on these cases. Recompute, gap and bound checks hold on every run. The results inherit the data's weak points, which the flags list.

**Implication:** milestone 1 can close (D-040). Open: the tie-break (P-014), the US-content level (O-008) and the data questions above.

---

## A-007 · 2026-12-03 · Analysis: does the model use any number nobody researched or guessed?

**Why we looked:** you asked whether, besides the labelled best guesses, the model uses numbers that were left out or never researched or simulated (like the 3–4 week fallback assembly time).

**Done** (no web search):
- Listed every number the model reads: the 14 data tables, the loader's fill rules for blank fields, and the settings in the code.
- For each, checked whether it has a source or a labelled guess with a written reason.
- Checked which silent fills reach the three N = 10 plans and the milestone-1 cases.

**Findings**
- **The data tables have no gaps.**
  - Every lane has a cost and days; every part has a weight; every BOM row has a quantity; every own-plant row and import fee is filled.
  - Every row that holds a simulated value has a note. **Correction (same day):** a note on the row does not always explain each guessed field in it. A keyword check of the supplier notes finds no explanation for:
    - 162 of 164 guessed setup charges (mostly $0);
    - 143 of 171 guessed lead times;
    - 115 guessed minimum orders;
    - 246 of 278 guessed capacities.
  - Some of that reasoning sits in the research notes instead, for example Fictiv's $372.7/kg (`research/pass1-data2/sp.md`: the geometric mean of the Chinese and US prices). Some is not written anywhere found so far: the 8-week lead time of the Chinese chips (GigaDevice, NCE).
  - In the three N = 10 plans, 23 (HUM), 15 (COB) and 16 (AMR) guessed fields have no explanation in their row's note.
  - **Second correction (same day, A-008):** the keyword check read only each site's general note. The research tracks wrote a reason for each value they set, in the `note` column of their update files (kept in `field_sources.csv`). Read those, and nearly every guess has its reason: the Chinese chips' 8 weeks reads "26,287 in LCSC stock in one snapshot. Guess 8 weeks for volume." The counts above overstate the gap; A-008 has the corrected counts.
  - Every non-exempt part from a non-USMCA country carries a duty program.
- **Silent fills: the code supplies a number when the data has none.**
  - **Minimum order missing → "no minimum".** 70 offered choices across the three robots.
    - Four reach a plan: Orbbec head sensor (HUM, AMR), Keli force sensor (HUM), Kunwei force sensor (COB).
    - Labelled simulated, but with no reason behind it.
  - **Setup charge missing → $0.** 4 offered sites; none reaches a plan.
  - **Price with no quoted quantity → read as one unit.** 56 sites, all tier-5 raw materials; not reached by default (tier 4 is turnkey only).
- **Settings in the code with no research behind them:**
  - 7-day stock dispatch: labelled simulated; not reached.
  - 15% minimum value-added share (φ): not reached by any of the three plans. Labelled derived when it applies, though it is a guess.
  - 25% markup on own-plant reference values: enters no cost in the plans (own-plant output is not imported). Labelled derived, though it is a guess.
  - The 3–4 week fallback make times are in `make_times.csv`, labelled simulated with a reason; not reached.
- **A researched fact missing from the data:** R-021 found 12.5% all-in for Switzerland. `tariffs.csv` has no Swiss row, so the six Swiss sites take the EU's 10%. It reaches one case: COB with China excluded buys Bota force sensors.
- **Left out on purpose, not forgotten:** container fill, capacity and the other factors you held back (D-013).

**Confidence:** high. The checks read the loaded model, not the docs.

**Implication:** the gaps are small and listed above. The four minimum orders, the Swiss row and the labels on φ and the markup can be filled.

## R-040 · 2026-12-03 · Minimum orders of force sensors and sensor heads; the Swiss tariff row

**Why we looked:** you asked to tighten the loose ends of milestone 1. The code read a missing minimum order as "no minimum" for 70 offered choices, three of them in the plans (Orbbec head sensor, Keli and Kunwei force sensors). Switzerland had no tariff row.

**Done:** 3 web searches (standard), plus the break tables and tariff research already in the data.

**Findings**
- **Kunwei six-axis sensors are sold as single units.**
  - Resellers list them per unit: Rcdrone has the KWR75EC at $6,092 (FX-2); OpenELAB has the Dobot-Kunwei KWR75B at EUR 4,952 ex VAT (FX-3).
  - Kunwei's own Made-in-China store prices six-axis sensors FOB US$1,000–4,100 per piece (FX-1).
  - No minimum is stated anywhere.
- **Keli:** no minimum found. It shows six-axis sensors at trade fairs (FX-6). Its price row is a 100-unit market benchmark, not a minimum.
- **Orbbec:** no minimum published. Its OEM and ODM pages offer contract manufacturing and joint design to robot makers (FX-4, FX-5).
- **Break tables already in the data start at 1 unit** for ATI, Bota and Robotiq force sensors, XELA, GelSight and PaXini tactile sensors, the RLS encoder and RoboSense's sensor head. Uline's caster listing has a minimum of 2 (TR-39).
- **Switzerland:** R-021 found 12.5% all-in under the forced-labor duty (9903.05.74). The EU row for BMS and torque sensors carried 12.5% only because the sole EU-region makers of those parts are Swiss.

**Values set (track `fx`, D-044):**
- Kunwei: minimum 1 (sourced, low). Keli and the Orbbec sites: 1 (simulated, reason written).
- Part-level minimums for the sites with none:
  - 1 for FT-SENS, TACTILE and ENCODER (derived from the break tables);
  - 1 for SENSOR-HEAD, TORQUE-SENS, RED-HARM, SCREW-BALL, BEARING and SCREW-PR (simulated, anchored on the sourced numbers);
  - 2 for CASTER (derived from Uline).
- $0 setup for IMU and LIDAR (catalog sensors; simulated, as for the other catalog parts).
- A Swiss country row at 12.5% all-in. The EU row for BMS and torque sensors goes back to the EU's 10%; no current site changes.

**Confidence:** medium for Kunwei (single-unit sales seen, no stated minimum); low for the guesses, which are anchored on the closest sourced numbers. High for the Swiss rate (R-021).

**Sources:** [Kunwei on Made-in-China](https://kunwei-tech.en.made-in-china.com/), [Rcdrone Kunwei collection](https://rcdrone.top/collections/kunwei-sensing/), [OpenELAB Dobot-Kunwei KWR75B](https://openelab.io/products/dobot-kunwei-kwr75b-force-torque-transducer), [Orbbec OEM services](https://orbbec.com/oem-services), [Orbbec ODM services](https://www.orbbec.com/odm-services/), [Keli at ITES (ISUP)](https://isup.ru/upload/pdf-zhurnala/2025/3/016_019_Keli.pdf). Notes: `docs/research/pass1-data2/fx.md`.

## A-008 · 2026-12-03 · Analysis: does every guess the plans use have a written reason?

**Why we looked:** A-007's count of unexplained guesses came from a keyword check of each site's general note. That missed the reason the research tracks wrote on each value.

**Done** (no web search):
- `label_data.py` now writes each value's reason into `provenance.csv`: columns `note` and `note_scope`.
  - The scope is `value` when the note was written for that value: a research update's note, a part-level row's note, a lane note's "Time:" or "Cost:" part, or a site note that speaks to the field.
  - It is `row` when only the row's general note exists.
- Listed every simulated value the three N = 10 plans use, and looked each one up.

**Findings**
- **All data:** 2,520 simulated values. 2,445 have a reason written for the value; 75 have only their row's general note; none has no note.
  - The 75 are trivial or unused: own-plant sites are US-made; raw materials weigh 1 kg per kg; driver rows with no price.
- **The three plans:** every simulated value they use has a reason written for it: 58 values (HUM), 48 (COB), 53 (AMR).
- **Labels corrected in the loader:**
  - The own plant's "no minimum order" is a design rule, now derived.
  - The 15% value-added floor and the 25% roll-up markup are simulated best guesses, so the values they set are now labeled simulated. Neither sets a cost in the three plans.
- **No code default fills a minimum order or a setup** for any offered site any more (R-040).

**Confidence:** high. The lookups read the loaded model and `provenance.csv`.

**Implication:** the appendix can show every value's label and reason from one file. The guesses are written down, but they are still guesses: the most influential are the setup charges on small orders and the head and force-sensor prices (R-039).

## R-041 · 2026-12-03 · Milestone-1 cases re-run after D-041, D-043 and D-044

**Done:** `.venv/bin/python -m network.pass1.cases` on the rebuilt data. Tests: 129 passed.

**Findings**
- **150 checks, 0 failed.** New checks: the US-floor default per robot, and the floor-off what-if.
- **US-content default:** on at 65% for HUM (US share 98.7% at the modules level) and AMR (100%). It changes no plan; turning it off gives the same cost.
- **Tie-break:** COB at N = 10 is ready on day 103.5 instead of 131.5 at the same $168,920.90; N = 100 on day 257.5 instead of 285.5.
  - The COB tight-deadline case moves with it: D = 78, $172,725.52.
  - The cost-vs-deadline curve now runs from day 52.5 to 103.5.
  - A first build of the tie-break reported $0.00017 more: a bond on an unused customs entry floated under the time objective. The added final cost step removes it (D-043).
- **Swiss rate:** COB without China (Bota force sensors) costs $368,699.94, up $1,367.68.
- **Unchanged:** all other costs and ready days.
- **Flags:** 104 distinct, as before. Eight changed names only, because tied makers swapped: same price row and same days (e.g. NVIDIA's China or Vietnam site, Moons' or Changchun Yuheng encoders). The R-039 findings stand.

## A-009 · 2026-12-03 · Analysis: the cobot's simulated share differs between two equally good plans

**Question:** the COB headline run (deadline 270) reported 41% of cost on simulated values; the COB case run (no deadline) reported 60%. Both have the same cost, $168,920.90, and the same ready day, 103.5. Which is right?

**Done:** compared the two runs' `sourcing_plan.csv` and `landed_cost.csv`, then read `recompute.py`.

**Findings**
- **One tied choice differs:** force sensors from Keli (price sourced) or Kunwei (price simulated), both $1,196 with a $10,000 setup and the same days. That line is $11,960, 7% of the cost.
- **The gap is 19 points, not 7:** the duty lines S301-CN ($13,790) and S301-FL ($7,266) also changed label. Each sums the duty over every part the program taxes, and a summed line took the weakest label of its parts. One simulated customs value turned the whole program's duty simulated.
- **Verdict:** a reporting artifact, not a model fault. Plans and costs are unaffected; only the label shares and the "over half simulated" flag read it.
- **Fix:** D-045. Test first; suite 130 passed.
- **Cases re-run** (`network.pass1.cases`): 150 checks, 0 failed; no plan, cost or ready day changes.
  - Simulated share at N = 10: HUM 46.1% → 30.8%, COB 60.1% → 50.3%, AMR 76.7% → 75.0%. At N = 500: HUM 59.6% → 44.4%, COB 50.4% → 35.8%, AMR 57.5% → 54.1%.
  - The "over half simulated" flag: 8 runs, was 14. Gone: COB N = 500 (both line counts) and tight; HUM N = 100 and N = 500 (both line counts).
  - Distinct flags by kind, part and maker: 69 (68 at R-039; the extra one is the NVIDIA module's flat-price flag on its Vietnam site, named in a tie).
- **Headline runs redone:** HUM 31% simulated, COB 41% (Keli named), AMR 75%.

**Corrects:** the shares in R-038 (46%, 60%, 77%) and the flag count in R-039 (14 runs) and in `docs/research/pass1-code/first-runs.md` were overstated by this fault.

**Confidence:** high. The toy test reproduces the fault exactly, and the re-run changes only the shares.

## A-010 · 2026-12-03 · Analysis: does the pass-1 plan hold up when tariffs or lead times change?

**Question:** before choosing a pass-2 algorithm: is there anything to win by planning across tariff and lead-time scenarios, or is the pass-1 plan already the best plan in every scenario?

**Done:** a test script (`docs/research/pass2-algorithm/scenario_test.py`; not project code) ran the unchanged pass-1 model.
- Five simulated scenarios: a 10% or 25% robotics Section 232 duty on all imports; ocean transit 1.5 times as long; China quotes 30 days later; the 25% duty plus slow ocean.
- Requests: HUM, COB and AMR at N = 10 (deadline 270, tight deadlines) and at N = 100.
- Each scenario's best plan was compared with the pass-1 plan held fixed.
- Full write-up: `docs/research/pass2-algorithm/scenario-test.md`.

**Findings**
- **HUM is exposed to the duty.** At N = 100 a 25% duty costs the pass-1 plan $386,759 (7.9%) more than the best plan for that world; at N = 10, $10,090 (1.6%).
  - The plan that hedges the duty saves $144,325 on average over six equally weighted worlds, but is late (25.5 days) in three of them.
  - The plan that is never late costs $12,497 more.
- **COB is exposed to lead times.** At a tight deadline (N = 10, D 110) or at N = 100, the pass-1 plan is late in some worlds (up to 23.5 days). An on-time plan costs only $2,702 to $3,295 more on average.
- **AMR barely moves:** at most $3.
- **What changes are commit-now choices:** suppliers and paths (HUM compute consigned to turnkey; battery maker).
- **Size per scenario:** 3,100 to 5,300 variables (1,400 to 2,400 binary). Solves in 0.05 to 1.6 s.
- **The average world is enough for cost alone.** Pass 1 solved once with a 10% duty and ocean days 7/6 as long gave the lowest mean cost of every plan tried (HUM N = 10: $677,691; N = 100: $5,240,880). Cost is linear in the rate and the days, so averaging works for price.
  - That same plan is late in 3 of 6 worlds (HUM N = 100, COB N = 100).
  - What a stochastic model adds is the deadline, the budget in every world, and protection against bad worlds. It does not add the tariff average.

**Checks (D-023):** the $1.22M jump under the 25% duty is 25% of the plan's $4.84M imported customs value, plus bond. The US-content floor holds by the D-041 component rule (modules assembled in the Bay Area). Nothing found looks like a model artifact.

**Confidence:** medium. The model and the checks are solid. The scenarios and their weights are simulated best guesses for this test. The duty is applied to every import whatever its date. A fixed plan has no recourse.

**What it means for us:** pass 2 has something to win for HUM and COB, and it lies in the timeline.
- The model needs a binary first stage (suppliers, paths, tiers).
- It must weigh cost against lateness across scenarios.
- Lead-time risk shows up only if the held-back lead-time factor (D-013) comes in, which needs your OK.
- This is the evidence for the pass-2 algorithm report (P-015).

**Later (R-049, 2026-12-03):** the China test ("every China turnkey quote 30 days later from day 38") pointed the wrong way. A lapse of China's controls would hit makers outside China that use Chinese magnets most, while Chinese makers see mostly paperwork. The near-certain new duty is the Section 301 excess-capacity duty, not the robotics 232 (R-047). The conclusion that the stochastic part is the timeline still stands.

## R-042 · 2026-12-03 · Pass 2: stochastic MILP methods (extensive form, SAA, Benders, progressive hedging)

**Why we looked:** to choose the pass-2 algorithm (P-015). This entry covers the methods that plan across scenarios and say how close to the best plan they are.

**Search:** about 100 searches and page reads. Sources: Luedtke (ICSP 2025 tutorial), Santoso et al. 2003 (supply-chain design under uncertainty, preprint), Watson–Woodruff 2011, Torres et al. 2022, the mpi-sppy docs, the Romeijnders–Zhang–Sen survey (Nov 2025), Chen–Luedtke, Deng–Xie 2024, Hewitt–Rei 2024, SDDmiP.jl (Aug 2026), and Gurobi forum posts. ScienceDirect, INFORMS and SIAM pages showed bot checks, which were not bypassed; Crossref records and open preprints were used instead. Notes: `docs/research/research_notes/Pass 2 algorithm choice/stochastic_milp_methods.md`.

**Findings**
- **Extensive form** (all scenarios in one MILP): "increasingly often" the fastest exact route until memory or time runs out (Luedtke 2025). The only supply-chain scaling evidence is old (Santoso 2003, CPLEX 7): Benders beat the single MILP beyond about 15 scenarios. No 2020–2026 Gurobi curve was found, so we must measure our own.
- **SAA:** the lower bound, upper bound and gap estimators with confidence intervals (Mak–Morton–Wood) are standard. Santoso used 20–60 scenarios, 20 replications and 1,000 evaluation scenarios, with gaps of about 0.1–0.2%. mpi-sppy has these built in.
- **Benders (L-shaped):**
  - Exact when the second stage is continuous.
  - With integer second stage: still exact for a pure-binary first stage (integer L-shaped cuts, which are weak); with a mixed first stage it gives only a bound.
  - Cuts through big-M rows are valid but weak (Codato–Fischetti).
  - Gurobi has no automatic Benders; it is built with lazy constraints (`cbLazy`).
- **Progressive hedging:** a heuristic for MILPs that is sensitive to its penalty ρ: about 1% gaps on SSLP, about 10% with a mixed first stage. It gives a certified gap only with separate bounding processes (mpi-sppy, often on hundreds of cores).
- **What came after:** Benders and progressive hedging have not been replaced, only strengthened. On SSLP at 200 scenarios (Luedtke 2025), Lagrangian cuts solved 12 of 12 instances where plain branch-and-Benders-cut solved 0 of 12.
- **VSS and EVPI in the literature:** mostly 1–6% of cost (Santoso 4.9%; port 1.7%; maritime 1.35–1.6%).
- **Recent tariff papers:** Fatemi-Anaraki et al. (Sep 2026; two-stage stochastic with decomposition) and Chandra (Oct 2026; robust). Neither uses progressive hedging.

**Confidence:** medium-high. Several key papers were read only as abstracts or records (Laporte–Louveaux, Carøe–Schultz, Mak–Morton–Wood, Kleywegt et al., Magnanti–Wong). The Santoso figures are from the preprint.

**What it means for us:** SAA wrapped around a multi-cut branch-and-Benders-cut, checked against the extensive form at small S, is the best-supported exploratory method. Lateness as a penalty keeps every scenario feasible. Measure the extensive form's own scaling before claiming Benders is needed.

## R-043 · 2026-12-03 · Pass 2: robust, adaptive robust, chance-constrained and distributionally robust

**Why we looked:** the deadline is a hard requirement in milestone 1. These methods protect against bad worlds instead of averaging over them.

**Search:** 62 searches and page reads, including Bertsimas–Sim 2004, Pass-Lanneau/Bendotti/Brunod-Indrigo (arXiv 2011.02020), Zeng–Zhao (C&CG, 2011 preprint), the Küçükyavuz–Jiang 2022 survey, Calafiore–Campi, Mohajerin Esfahani–Kuhn, Bansal–Huang–Mehrotra 2018, Gorissen et al., and Chandra (arXiv 2610.36977, 27 Oct 2026). Notes: `docs/research/research_notes/Pass 2 algorithm choice/robust_and_chance_constrained.md`.

**Findings**
- **Budgeted robustness row by row is a trap here.** In static robust project scheduling, any budget Γ ≥ 1 gives the same result as protecting every arc at its worst (Pass-Lanneau et al., Prop. 1). Pass 1's ready-day rows each hold one uncertain duration, so applied row by row the method would assume every chosen lane is at its worst.
  - **Fixes:** adjustable ready days (the worst-case ready day is a longest path in a graph with Γ + 1 layers), or one budget constraint per leaf-to-root path. In an assembly tree each such path is unique. Both stay compact MILPs.
- **Γ is a guarantee, not a probability:** "on time if at most Γ lanes run late". Bertsimas–Sim's probability bound needs Γ ≈ 7–14 for 5–20 legs per path (the researcher's arithmetic).
- **C&CG** (Zeng–Zhao): converges in fewer iterations than Benders for two-stage robust problems. It only adds value if the second stage can react (expedite, re-source). Chandra (Oct 2026) applies it to tariff shocks and finds protection comes mainly from the transport network, not from extra suppliers.
- **Chance constraints:** "on time with probability ≥ 1 − ε" is a joint constraint (the ready day is a maximum over paths). The sampled version needs one binary and big-M rows per scenario and has a weak relaxation. The scenario approach assumes convexity and would need about 344,000 samples for 2,300 decisions. Either way, a lead-time distribution must be assumed.
- **DRO:** Wasserstein sets are centred on observed samples, which we do not have; moment sets reduce to roughly budgeted robustness. Two-stage DRO with integers decomposes only for a binary first stage.

**Confidence:** medium. The core papers were opened; some (Minoux 2007, Bertsimas–Sim 2003, Bertsimas–Brown–Caramanis 2011) were not. No 2023–2026 paper on lead-time uncertainty in multi-tier assembly with a deadline was found.

**What it means for us:** if you want the deadline as a guarantee, the right form is budgeted robustness on whole paths (not row by row), shown as a cost-versus-Γ curve. Chance constraints and DRO need lead-time data we do not have.

## R-044 · 2026-12-03 · Pass 2: learning-based methods, LLM-driven methods and metaheuristics

**Why we looked:** to check whether newer methods (learned surrogates, ML inside the solver, LLM-evolved heuristics) beat the exact route on a problem like ours.

**Search:** 96 searches and page reads, including Neur2SP (NeurIPS 2022, PDF tables), Neur2RO (ICLR 2024), Fusco–Lodi–Marla (Sep 2026), DCEmbed (Sep 2026), neural diving, predict-and-search, OptiRepair (Feb 2026), HeuriGym (ICLR 2026), AlphaEvolve, FunSearch/EoH, hybrid GA and LNS for supply-chain design, arXiv 2608.10245, SPORD (arXiv 2607.21354) and Galande et al. (Dec 2025). Springer, MDPI and Oxford pages were read in Chrome, read only. Notes: `docs/research/research_notes/Pass 2 algorithm choice/learning_and_heuristics.md`.

**Findings**
- **On our deterministic MILP** (0.3 s, proven optimum), none of these can win; they can only tie, more slowly.
- **Neur2SP** surrogates solve in 0.11–1.66 s. They "win" only when the extensive form hits a 3-hour limit at hundreds to thousands of scenarios. On small cases they lose: with 4 scenarios the extensive form was optimal in 0.02 s, and Neur2SP was 9.5–13.8% worse. No guarantee; 0.5–3 hours of offline training. Tested first stages are 10–50 facilities (ours is about 2,300 binaries).
- **Newer surrogates:** Fusco–Lodi–Marla (Sep 2026) add a Benders-style certification loop (up to 214× speedup). Input-convex networks make the surrogate an LP.
- **ML inside the solver:** gains are measured against SCIP or on families of similar instances. No commercial solver ships learned branching (2025 survey).
- **LLM methods:** the best accuracy on the cleaned IndustryOR benchmark is 42.9%. OptiRepair: 42.2% of infeasible supply-chain models repaired. LLM-evolved heuristics are compared with hand-made heuristics, never with MILP optima (HeuriGym: about 0.6 of expert quality).
- **Metaheuristics:** a hybrid GA matched CPLEX on small and medium two-stage network design and beat its 1-hour incumbent on large ones. An LNS that repairs with Gurobi came within 0–0.33% of the bounds. Plain GA and SA were 5–17% off.
- **The four earlier leads:**
  - arXiv 2608.10245 models min-max regret, not scenarios, and compares only with SA and GA.
  - SPORD has no learning; its speed-up is vectorized simulation.
  - The Springer meta-RL paper covers operational policies, not network design, and does no comparison with an exact solver.
  - Galande et al. is a real 199-paper review.

**Confidence:** medium-high. Key tables were read in the PDFs. Some claims seen only in search results are listed as gaps in the notes.

**What it means for us:** these methods earn a place only where the exact route stops solving within the time budget. At our size the exact route is expected to solve, so they are not the main algorithm. Neur2SP could be a comparison point if the extensive form stalls at large S.

## R-045 · 2026-12-03 · Pass 2: synthesis of the algorithm research

**Why we looked:** to turn R-042 to R-044 and A-010 into one recommendation for pass 2 (P-015).

**Done:** a report-writer pass over the three note files and the project's own test. Report: `docs/research/reports/Pass 2 algorithm choice.md`, "Decompose the timeline, not the tariff".

**Findings**
- **Recommendation:** SAA around multi-cut branch-and-Benders-cut, built in gurobipy with lazy cuts in one tree (Gurobi has no automatic Benders).
  - Comparison 1: the extensive form (course algorithm).
  - Comparison 2: an adjustable-robust deadline model.
- **Changes to the first model sketch:**
  - Drop integer L-shaped cuts as the planned fix for weak cuts. They are needed only with integer recourse.
  - Add the average-world timeline to the master as a valid lower bound (Jensen; the report's own derivation, untested).
  - Make "clear customs before day 144" a first-stage choice, so duty timing does not put binaries into the recourse.
- **The weak cuts have a precise source:** C10's M_a = H + τ_a + m_j puts u_a·M_a on a critical lane's binary.
- **Caveats:**
  - the choice hinges on bringing in lead-time variability;
  - the extensive form may be faster;
  - no source measures cut weakness on a longest-path timeline;
  - the guarantees rest on assumed lead-time shapes and tariff odds;
  - two stages simplify news that arrives on day 38 and day 144.

**Confidence:** medium. The recommendation rests on sourced method properties and our own test. The cut remedies and the race between Benders and the extensive form are untested on this model.

**What it means for us:** the pass-2 report (Claude Doc) is filled from this, and the model sketch is updated. The approach waits for your OK (P-015).


## R-046 · 2026-12-03 · Pass-2 formulation: two source checks

**Why we looked:** two claims the pass-2 formulation leans on.
- The report called the average-world lower bound in the master "our own derivation".
- The formulation calls the second stage a time–cost trade-off LP whose dual is a flow.

**Done:** two web searches (abstracts and bibliographic records; no full texts read, nothing downloaded).

**Findings**
- **Partial Benders decomposition** (Crainic, Hewitt, Maggioni and Rei, "Partial Benders Decomposition: General Methodology and Application to Stochastic Network Design", *Transportation Science* 55(2):414–435, 2021; working paper CIRRELT-2014-13).
  - The method puts information from the scenario subproblems into the master: kept scenarios, and artificial scenarios made as convex combinations of real ones, to raise the master's lower bound.
  - A 2023 paper (arXiv 2306.02849) uses such an artificial scenario and cites Crainic et al.
  - Our average world is the equal-weight combination, so the idea is theirs, not ours.
  - Its validity in our model is our own step: the worlds differ only in the second stage's right-hand side, so each world's cost is convex in its data (Jensen). The search did not confirm that the paper states this argument.
- **The second stage is the classic CPM time–cost trade-off LP.**
  - Fulkerson, "A Network Flow Computation for Project Cost Curves", *Management Science* 7(2):167–178, 1961.
  - Kelley, "Critical-path planning and scheduling: mathematical basis", *Operations Research* 9(3), 1961.
  - Both showed that the dual of this LP is a minimum-cost flow, as Hochbaum's survey (arXiv 1610.04012) states.

**Sources:** https://pubsonline.informs.org/doi/fpi/10.1287/trsc.2020.1022 · https://www.cirrelt.ca/DocumentsTravail/CIRRELT-2014-13.pdf · https://arxiv.org/pdf/2306.02849 · https://ideas.repec.org/a/inm/ormnsc/v7y1961i2p167-178.html · https://arxiv.org/pdf/1610.04012

**Confidence:** high on what the papers propose (from abstracts and citing papers); medium on the details of how they build the artificial scenarios.

**What it means for us:** the report's "our own derivation" is corrected to "partial Benders' scenario creation; its validity here follows from Jensen". The formulation (§6) cites Fulkerson and Kelley for the second stage.

## A-011 · 2026-12-03 · Analysis: do the pass-2 formulation's cuts and bounds hold on a toy network?

**Why we looked:** the formulation's cut (§6.2) has many signs and big-M terms, and the two strengthening claims (§6.3) were untested. A mistake there would make Benders return a wrong plan without any warning.

**Done:** a scratch script (`scratchpad/p2check/toy_cuts.py`, not project code). The toy has three turnkey parts, one consigned maker and the robot. There are 6 options, 8 plans, promise on or off, two budget levels and 40 random worlds. The world LP is rows S1 to S6 as written, solved in Gurobi.
- **Cut validity:** each world's cut (§6.2), built from the LP duals at one first stage, was evaluated at every other first stage and compared with that stage's true world cost.
- **Average world:** for each plan, the mean cost over the 40 worlds was compared with the cost of their average world (§6.3, 1).
- **Path cuts:** §6.3, 2, on every path.

**Findings**
- **Cuts:** 10,240 checks, 0 violations. Each cut equals the world's cost at the stage it was built at (640 of 640), so the dual signs and the constant are right.
- **Average world:** 0 violations. The bound is tight for the plan with only fast modes, and looser for plans with slow lanes: 152.05 against 165.25. That gap is the lateness that averaging hides.
- **Path cuts:** 0 violations.

**Confidence:** high for the algebra; a toy cannot show how strong the cuts are on the real network.

**What it means for us:** the formulation's cut, bound and path cut can be coded as written. How strong they are on HUM is a pilot question (§6.1).

## R-047 · 2026-12-03 · Pass-2 worlds: tariff states (track wt)

**Why we looked:** the formulation's tariff states $\Xi$, $P_\xi$, $\theta^{\mathrm{new}}_{k\xi}$ and $T^{\mathrm{eff}}_\xi$ (§10). A-010 had used test guesses: a robotics duty of 0, 10% or 25% from day 144, at equal odds.

**Done:** one research track, about 30 searches and page reads; no downloads, no browser. Notes: `docs/research/pass2-data/wt.md`. Sources WT-1 to WT-18 in `sources.csv`; 3 blocked pages in `staging/pass2_worlds/blocked_wt.csv`.

**Findings** (day 0 = 3 Dec 2026)
- **The robotics Section 232 still has no rate, scope or date.** Proclamation 11077 (28 Oct 2026) ordered negotiations, with a report due about day 144. For 5 similar "negotiate first" 232s, no tariff was found within about 8 months of the report.
- **The base case is a different duty: the Section 301 "excess capacity" proposal** (published 3 Dec 2026). It covers 14 economies, confirming the 13 pending rows in `inputs/tariffs.csv`. USTR must decide by day 98 and usually acts within 30 days, so the duties start about day 112.
- **The US–China truce ends 10 Jan 2027 (day 38).** No US duty on our parts snaps back on its own, because the IEEPA tariffs were struck down on 20 Feb 2026. The China 301 proposal is 20% (sized to fit the truce), or up to 40% if the truce fails.
- **A China chip increase is due 23 Jun 2027 (day 202).** The amount is not yet announced.
- **Entry date is the right test for the 301 duties** (forced-labor precedent: relief only for goods already loaded). No in-transit relief was found for 232s.

**Values** (`inputs/worlds/tariff_states.csv`, `tariff_events.csv`):

| State | Story | P |
|---|---|---|
| W0 | quiet | 0.08 |
| W1 | China deal | 0.16 |
| W2 | base: 301 excess capacity at the proposed rates | 0.46 |
| W3 | W2 plus the robotics 232 | 0.15 |
| W4 | truce fails | 0.08 |
| W5 | W4 plus the robotics 232 and the chip 232 | 0.07 |

- Rates and dates of the proposed duties are sourced; the probabilities and the robotics 232's rate (25%, capped at 15% all-in for allies), scope (16 core parts) and day (210) are simulated, with reasons.

**Confidence:** high on what is in force and proposed, and on the dates. Medium on the 301 timing. Low on all probabilities and on the robotics 232.

**What it means for us:**
- A state holds two or three duties with different start days. The formulation's single start day per state does not fit (P-017, item 1).
- A-010's test focused on the wrong duty: the near-certain change is the 301 excess-capacity duty, not the robotics 232.

## R-048 · 2026-12-03 · Pass-2 worlds: lane days (track wl)

**Why we looked:** the spread of lane days $\tau_{a\omega}$: what `days_typ` and `days_bad` mean, the shape of the spread, how lanes move together, and the dated events of the next year.

**Done:** one research track, about 30 searches and page reads; no downloads, no browser. A component Monte Carlo (4,000 worlds × 100 shipments per lane group; the track's own script, not project code) combined the sourced pieces. Notes: `docs/research/pass2-data/wl.md`. Sources WL-1 to WL-45.

**Findings**
- **Ocean reliability is poor and worsening.** Global on-time arrivals fell to 46.6% in Oct 2026 (lowest since Sep 2022); late vessels run about 6 to 7 days late. Asia was at 32.3% in Aug.
- **`lanes.csv` ocean days are planned schedules** (SchedulesMCP, "schedule data as of 3 Dec 2026"). Portcast measured actual minus planned at +3 to +5 days on most lanes.
- **So ocean `days_typ` sits at about P15 to P21**, and the median shipment takes 3 to 5.5 days longer. `days_bad` is about P90 in a normal world, and P76 to P86 with the year's events.
- Air and truck `days_typ` sit near the median; their `days_bad` are at P99 or beyond.
- **Status checks:**
  - West Coast labour is settled to 2028.
  - Lunar New Year falls on day 65.
  - Panama is worse than `lanes.md` says (driest November on record; draft cut from day 24).
  - Suez is returning (it shortens Asia–Europe trips by about 8 days).
  - Hormuz is closed; none of our lanes crosses it.
  - The US port fees on Chinese ships are suspended to day 37.

**Values** (`inputs/worlds/lane_spread.csv`, `lane_events.csv`):
- P10, P50, P90 and P99 per lane, with a lognormal fit;
- the share common to a lane group: ocean 0.20, Mexico rail 0.40;
- correlations between groups for a Gaussian copula;
- 22 events with departure-day windows.
- All are simulated best guesses anchored on sourced 2026 figures, each with its reason.

**Confidence:** medium on the ocean median and P90. Low on the P99 tails, all probabilities, the common shares, and the air, truck and rail spreads.

**What it means for us:**
- **A pass-1 question:** pass 1 plans on planned ocean schedules, so its ocean timelines are optimistic by 3 to 5.5 days at the median (O-014).
- For pass 2: what can be bought back depends on whether a delay is known before sailing (P-017, item 2). Event windows depend on departure days, which depend on the plan (P-017, item 5).

## R-049 · 2026-12-03 · Pass-2 worlds: quote delays (track wq)

**Why we looked:** how late makers deliver against their quotes ($Q_{i\omega}$), the bad case $Q^{\mathrm{bad}}_i$, and the supply events of the next year. A-010 had assumed "every China turnkey quote 30 days later from day 38".

**Done:** one research track, about 31 searches and page reads; no downloads, no browser. Notes: `docs/research/pass2-data/wq.md`. Sources WQ-1 to WQ-34.

**Findings**
- **China's controls** (checked 3 Dec 2026):
  - The October-2025 rare-earth, battery and graphite package is suspended to day 38 (MOFCOM No. 58, 9 Nov 2026). This confirms R-008; confidence rises from low to high.
  - The April-2025 licences on seven rare earths and their magnets are **in force now**. Licences take about 45 working days, often 60 to 120.
  - The US-only gallium, germanium and antimony ban is suspended to day 55.
  - A news item dated 3 Dec 2026 describing an outright ban is a re-dated 2024 story.
- **The lapse would hit makers outside China most:** motors, actuators, hands, encoders, lidar and cameras made with Chinese magnets. Chinese makers of the same parts see mostly paperwork. A-010's "China quotes +30 days" pointed the wrong way.
- **On-time delivery:**
  - SourceDay Q3 2026: 66.5% of PO lines on time (the only measured 2026 figure).
  - APQC median: 90% (snippet only).
  - ISM, Nov 2026: deliveries slower for 12 months; electronic components short for 21 months.
- **Other events:**
  - memory squeeze (DRAM 26 to 52 weeks);
  - Nexperia stoppage;
  - reducer and screw backlogs;
  - Lunar New Year on day 65;
  - Taiwan quarantine (tail risk).

**Values** (`inputs/worlds/quote_delay.csv`, `quote_events.csv`):
- late share by family from 0.20 (battery, metals) to 0.40 (electronics), adjusted by region;
- late days as a share of the quote;
- 20 events.
- Averaged over the turnkey sites, 0.69 on time, close to the measured 0.665: nothing looks too good (D-023).
- All values are simulated best guesses anchored on sourced figures.

**Confidence:** high on the dates and status of the controls and on ISM. Medium on the lead-time ranges. Synthetic on everything by region, all late days, all probabilities and correlations.

**What it means for us:**
- the China lapse must be tied to the tariff states (R1, D-049);
- $Q^{\mathrm{bad}}_i$ = quote + late-days P90 + the mode of the largest likely event.

## R-050 · 2026-12-03 · Pass-2 worlds: expediting and the cost of a day late (track wx)

**Why we looked:** the expediting bound and price ($\bar e_{a\omega}$, $\chi_a$; the formulation's straight-line rule), and anchors for ψ.

**Done:** one research track, about 31 searches and page reads; no downloads, no browser. Notes: `docs/research/pass2-data/wx.md`. Sources WX-1 to WX-44.

**Findings**
- **Premium services** (prices often unpublished):
  - **Premium ocean:**
    - Matson, Shanghai to Long Beach in 10 to 11 days, 93% on time, full through Q4;
    - ZIM's express services, 3 to 7 days faster;
    - surcharges of about \$1,000 to 3,000 per container.
  - **Air:**
    - express 20 to 40% above standard air;
    - next-flight-out 200 to 400% above;
    - widebody charter \$220k to 700k a flight.
  - **Team trucking:** +\$0.50 a mile plus \$500.
- **A container at sea cannot be switched to air.** Only delay known before the box gates in can be bought back by a switch. Once at sea, destination levers save 1 to 3 days.
- **The straight-line price is wrong in shape.** Where premium ocean exists, the real cost is a staircase whose convex hull is much cheaper for the first days.
  - On China to the US, the line over-prices a 13-day buy-back about 12-fold and under-prices a 20-day one.
- **ψ anchors**, US\$ per robot per day:
  - low: a contract delay charge of 0.5% a week;
  - middle: rental value (e.g. Agility Digit RaaS at \$8,500 a month);
  - high: labour replaced (BLS wage \$30.43 an hour, Oct 2026).

**Values** (`inputs/worlds/expedite.csv`, `lateness.csv`):
- 76 straight-line switch rows (derived from `lanes.csv`) and 31 premium rows;
- ψ anchors (low / middle / high):

  | Robot | Low | Middle | High |
  |---|---|---|---|
  | HUM | \$46 | \$279 | \$730 |
  | COB | \$12 | \$97 | \$493 |
  | AMR | \$11 | \$66 | \$365 |

- **A rough check against A-010:** for the humanoid order of 100, a never-late plan beats the pass-1 plan once ψ passes about \$29 per robot per day, so the sweep needs fine steps at the low end.

**Confidence:** the switch rows are as good as `lanes.csv`. Premium prices are low confidence. The humanoid's middle ψ is medium; the other anchors are low to medium. The two formulation findings (no switch at sea; a convex staircase) are high confidence in direction.

**What it means for us:**
- P-017, items 2 to 4: buy back only delay known before shipping; two price segments; the ψ grid.
- Expediting prices that rise in bad worlds are left out, to keep the average-world bound (D-048), so expected expediting costs are biased low.

## A-012 · 2026-12-04 · Analysis: where does pass 2 still use an average instead of a distribution?

**Question:** you asked that average-based estimates use the right distribution instead. Where does the pass-2 formulation still put a single number where something is uncertain, and does it matter?

**Done:** went through the formulation (§1, §2, §4, §6, §7) and the world data. Compared the lane-day fit's tails with the researched P99, for all 157 lanes. Read the expediting research's note on prices in bad worlds (wx.md, "Expediting prices rise in the same worlds as delays").

**Findings**
- **Already drawn from distributions:**
  - lane days;
  - quote lateness and its days;
  - event occurrence, start and delay;
  - tariff states.
  - The out-of-sample estimate integrates over 5,000 fresh worlds.
- **Expediting prices were one number, biased low.**
  - The research found that air rates jump when ocean is disrupted (shippers switch modes), peak season adds 20–40%, and Matson sells out in peak.
  - It suggested ×1.2 to ×1.5 in worlds where an origin's ocean lanes run past their bad case.
  - P-017 had left this out to keep the average-world bound. Pricing the block at the lowest price keeps the bound valid, so it can come in.
- **The lane-day fit misses the tails a little.**
  - A shifted lognormal fitted to P10/P50/P90 gives P99 from 0.7 days below the researched value (local truck lanes, 1–5 days long) to 2.1 days above it (transpacific ocean, around 56 days).
  - A curve through all four quantiles fixes both. It needs P10 above the fit's shift; the smallest margin is 1.45 days, so it always holds.
- **Exact as averages:** carrying cost (linear in days), new duties (linear in the rate, given the state), freight-rate and price swings (linear). The expected cost is the same with the full distribution.
- **Averages on purpose:** the average-world plan (a baseline for VSS) and the average-world blocks (a lower bound).
- **Make times are fixed (D-047):** no researched spread exists.
- **Statistics:** the normal interval on the out-of-sample mean can be too narrow when a rising late penalty (D-054) gives costs a long tail. A bootstrap interval is a cheap check.

**Confidence:** high on the tail comparison (computed from the tables). Medium on the surge itself: a simulated best guess, with its reason written down.

**What it means for us:** D-055: surge multipliers on expediting prices, lane days through all four quantiles, and a bootstrap interval. Make times stay fixed unless you want a research track for them.

## A-013 · 2026-12-04 · Analysis: a plan chosen on 30 worlds, priced on 2,000 fresh ones (toy)

**Question:** while building the out-of-sample pricing (plan Task 10), a toy plan cost \$1,028 on its own 30 worlds and \$224,367 ± \$286,585 (95% half-width) on 2,000 fresh worlds. Is that a bug, or is the model telling us something?

**Done:** on the chain toy (one part B bought in China, 10 robots, deadline day 60, ψ = \$20 for the first late day, growth 1.65), solved by Benders on 30 drawn worlds (seed 3), then priced on 2,000 fresh worlds (seed 99). Sorted the fresh worlds by cost and read the eight worst. Compared the toy's quote-delay tail with its table.

**Findings**
- **99.5% of the out-of-sample mean comes from the worst 1% of worlds.** In each, the supplier's 14-day quote ran 37–65 days late (quotes of 51–79 days). The robots are then 30–50 days late even with all the expediting the ocean plan allows (26.5 days).
- **One such world costs \$100–260 million.** Day k costs ψ·1.65^(k−1): day 10 about \$1,800, day 20 about \$270,000, day 28 reaches the \$10 million cap (D-054), and every later day costs the cap.
- **The quote tail is what the table says.** The toy's quote is late with chance 0.2, with late days lognormal (median 7, P90 21). Its 99.95th percentile is about 64 days late. The 2,000 worlds' P99 quote is 41 days, P99.9 65, maximum 79.
- **The 30-world sample held none of them** (its largest quote: 28.8 days), so the plan it chose (ocean, with both promises) looks cheap in sample and is very costly out of sample. Only 2% of the fresh worlds are late at all (mean 0.19 days).
- **The code is behaving as designed:** in the four hand-set worlds, the out-of-sample price equals the model's objective (no broken promise). This is the gap that SAA replications and out-of-sample pricing exist to measure (F§6.1).

**Confidence:** high (computed). The toy's numbers are synthetic; the real tails come from the world data.

**What it means for us:**
- With the rising penalty, the expected cost is a tail quantity. The pilot (plan Task 12) must choose S large enough that the very late worlds appear in the sample, and the report must show the out-of-sample interval, not only the in-sample optimum.
- The normal 95% interval is wide here (sd about \$6.5 million on 2,000 worlds); A-012's bootstrap check matters.
- **The SAA statistics show it too** (toy, ψ = \$200 per day for the order, M = 5, S′ = 3,000): at S = 12, 50 and 200 every replication chooses the ocean plan. The lower bound swings with whether a sample holds a very late world (\$1,039 ± \$23 at S = 12; \$1.97 million ± \$5.0 million at S = 50; \$0.91 million ± \$2.4 million at S = 200), and the out-of-sample cost is \$544,000 ± \$571,000. The 1% gap target is not met at any S.
- **For your decision later, not now:** D-054 caps each late day at \$10 million but not the total. A world 50 days late costs over \$200 million, far above any robot order's value. A cap on the total (for example the order's value, or a contract's damages limit) would keep one rare world from deciding the plan. The real runs (plan Task 15) will show whether this bites on the real data before anything changes.

## A-014 · 2026-12-04 · Analysis: how late are the robots on the real data, and what does the rising penalty make of it?

**Question:** a small AMR run (N = 10, D = 144) cost \$163,128 in sample and \$353 million out of sample (plan Task 13). On the real data, how often and how late are the robots, what drives it, and what does the rising penalty (D-054) do with it?

**Done:** for each robot at milestone 1's `tight` request (N = 10; HUM D = 144, B = \$800,000; COB D = 78, B = \$250,000; AMR D = 100, B = \$250,000), held pass 1's plan fixed and walked it through 5,000 fresh worlds (seed 99) with no expediting. Read the largest quote slip among the plan's turnkey suppliers in each world. Priced the late days with ψ at the robot's mid anchor, by the rising rule (growth 1.65, \$10 million day cap) and by the linear rule (growth 1). Traced the AMR run's worst world.

**Findings**

| robot (deadline) | pass-1 ready day | turnkey suppliers | largest slip P50 / P90 / P99 (days) | worlds late | late days P50 / P90 / P99 | expected late cost, rising | expected late cost, linear | plan cost |
|---|---|---|---|---|---|---|---|---|
| HUM (144) | 142.5 | 9 | 43 / 102 / 203 | 91.5% | 29 / 90 / 186 | \$354 million | \$105,002 | \$778,482 |
| COB (78) | 61.5 | 6 | 27 / 98 / 268 | 53.4% | 32 / 115 / 309 | \$253 million | \$26,036 | \$172,726 |
| AMR (100) | 93.6 | 9 | 30 / 100 / 247 | 66.1% | 28 / 104 / 314 | \$304 million | \$20,074 | \$157,382 |

- **Supplier quote slips drive the lateness, not lanes.** In `quote_delay.csv`, China electronics is late with chance 0.4, by a median of 35 days and a P90 of 120 days; China silicon 0.4, 21 and 84 days. These are simulated best guesses, with their reason written down (WQ-12 to WQ-17: 25% and 90% of a 24-week quote, clamped to 5–35 and 14–120 days). With 6 to 9 turnkey suppliers, the largest slip in a world has a median of 27 to 43 days. Expediting cannot recover it: it buys back transit days, and a late quote happens before the goods ship.
- **The slip's tail has no bound.** F§1 step 4 draws it as a lognormal through P50 and P90. Past P90 nothing in the data constrains it, and single draws reach 760 to 1,203 days (867 days on AMR's POWER-SEMI supplier).
- **Under the rising penalty, the typical late world costs about \$100 million.** HUM's day 18 reaches the \$10 million cap, so a world 30 days late costs about \$145 million. The worst 1% of worlds carry 10–18% of the mean; the rest is the bulk of late worlds, not a rare tail. Under the linear rule the same lateness costs \$20,000 to \$105,000 per order, the same order of size as the plan.
- **Consequence for pass 2:** with growth 1.65, every plan's expected cost is hundreds of times its purchase cost. The plan choice then turns only on lateness the plan can influence (which suppliers, which regions), and the SAA statistics are dominated by how many very late worlds a sample holds (A-013).

**Confidence:** high on the numbers (computed from the tables and the approved rules). The size of supplier slips is the weakest input: simulated, with its reason written down, not measured.

**What it means for us (for your decisions, not yet made):**
1. **The total late cost needs a ceiling, or a slower rise.** D-054 caps a day at \$10 million but not the total. `lateness.csv` holds sourced contract terms: liquidated damages of 0.5% of the order value per week, capped at 5–15% of it (WX-24). A ceiling such as the order's value, or the rising rule with a lower day cap, would keep the rise you asked for over the first weeks without letting one world cost a thousand times the plan.
2. **The quote slip needs a bound or a recourse.** In practice a buyer whose supplier is months late re-sources (another supplier, a broker, a redesign). Options: cap a slip at a researched maximum, or add re-sourcing at a price as a second-stage choice (new research and a formulation change).
3. **The supplier lateness itself** (40% of China electronics quotes late by a month or more) decides how often the robots are late under every rule. It is a simulated best guess and may deserve its own research track.

## A-015 · 2026-12-04 · Analysis: the pilot, and why Benders gives way to the extensive form

**Question:** how long does each method take at S = 25, 50, 100 and 200 on the real data (formulation §6.1 step 1, plan Task 15), and which S fits the SAA replications?

**Done:** `--pilot` for each robot at N = 10 with milestone 1's `tight` deadline and budget (HUM D 144, B \$800,000; COB D 78, B \$250,000; AMR D 100, B \$250,000), ψ at the robot's middle anchor, growth 1.65, seed 20261203, 300 s per solve, gap 0. Both methods solve the same sample at each S. Results: `results/pass2/pilot/pilot.json`.

**Finding 1: Benders closed above the true optimum.** On HUM at S = 25 the Benders run reported \$300,262,898 as optimal; the extensive form's optimum on the same sample is \$210,462,090.
- Every cut held at the extensive form's optimum: 252 optimality, 6 feasibility and 258 path cuts at S = 25; at S = 100, 7,967 cuts, none violated. The same cuts written as ordinary rows gave a valid bound (\$185.1M).
- Leaving out the path cuts, or the average-world blocks, gave the right answer at S = 25. Solver settings changed the outcome, but not reliably:
  - turning presolve off fixed S = 25 and S = 100;
  - NumericFocus 3 fixed both;
  - both together got S = 100 wrong (\$285.1M).
- With the linear penalty (growth 1) the two methods agreed at S = 25, 50 and 100.
- **Cause: the size of the numbers.** A cut's largest coefficient is the dearest late day times the big-M of a critical option: \$13.9 million × 1,084 to 1,414 days, about 2 × 10¹⁰. The big-M is that large because H, the slowest a plan can be in any sampled world, is set by the quote-slip tail (A-014). Gurobi warns from 10⁹. In the lazy-cut master such rows let the search discard the region holding the optimum.
- **Fix:** a run asked to use Benders solves the extensive form instead when its sample's cut scale passes 10⁹, and says so in `summary.md` (`network/pass2/saa.py`, `benders.py`; tests in `test_saa_sweep.py` and `test_real2.py`). Formulation §6.2 records the limit. The final review lowered it to 4 × 10⁸, the largest scale at which Benders was checked against the extensive form (A-016, D-057).

**Finding 2: the timings.** Seconds per solve (S = 25 / 50 / 100 / 200); "matched" means within 10⁻⁶ of the extensive form.

| robot | extensive form | Benders | Benders matched |
|---|---|---|---|
| HUM | 4.6 / 8.0 / 17.1 / 69.1 | 3.7 / 4.8 / 7.1 / 21.3 | no / yes / no / yes |
| COB | 5.5 / 22.1 / 68.5 / 193.0 | 27.5 / 124.4 / 300 (limit) / 300 (limit) | yes / no / no / no |
| AMR | 3.8 / 6.3 / 29.1 / 124 (stopped short) | 10.2 / 29.5 / 68.7 / 11.8 (stopped short) | yes / yes / yes / no |

- Every pilot sample had a cut scale of 1.5 × 10¹⁰ to 7.4 × 10¹⁰, so every real run at growth 1.65 uses the extensive form.
- AMR's extensive form at S = 200 stopped after 124 s of a 300 s limit and was reported as hitting the limit; the code then labeled every stop short of optimal that way. Two reruns of the same sample ran the full 300 s, with gaps of 17% and 53%, so the early stop is not explained. The code now names the solver's real stop reason.
- **Model size at S = 200 (HUM):** extensive form 396,162 variables and 775,716 rows, 2,634 binaries; Benders master 18,644 variables and 33,784 rows.

**Finding 3: in sample versus out of sample at S = 25.** The plan chosen on 25 worlds, priced on 500 fresh ones:

| robot | in sample | out of sample (±95%) |
|---|---|---|
| HUM | \$210.5M | \$199.7M ± \$37.3M |
| COB | \$50.0M | \$169.5M ± \$40.8M |
| AMR | \$50.4M | \$341.8M ± \$74.5M |

A small sample misses the long tail of late worlds (A-013, A-014).

**Choice of S (D-056):** S = 100 with the extensive form. It is the largest pilot S whose solve finished optimal under 300 s for every robot (HUM 17 s, COB 69 s, AMR 29 s); AMR fails at S = 200.

**Confidence:** high on the numerics finding (reproduced, isolated, and gone with the linear penalty); the early AMR stop is unexplained.

## A-016 · 2026-12-04 · Analysis: the six evidence runs on the final code, and what their flags mean

**Question:** after the final review's fixes (D-057), what do the three tight requests say at both penalties, and are the flags real or artifacts (D-023)?

**Done:** reran milestone 1's tight requests on the final code: HUM D 144, B \$800,000; COB D 78, B \$250,000; AMR D 100, B \$250,000. All at N = 10, ψ at the middle anchor, S = 100, M = 10, S′ = 5,000, seed 20261203, `--saa --baselines`, at growth 1.65 and 1. All six exited 0 in 51 minutes; every main solve finished optimal as the extensive form. Results: `results/pass2/runs/`. The runs written before the fixes are in `runs/superseded/`, with a note.

**Results** (per order of 10 robots; out of sample = the run's plan on the 5,000 fresh worlds under the real duty step; bounds under the model's duty rule):

| request | out of sample (±95%) | late in | mean days late | SAA lower bound (±) | upper bound (±) | gap's 95% end, % of upper | pass 1's plan out of sample |
|---|---|---|---|---|---|---|---|
| HUM, 1.65 | \$191.1M ± \$10.8M | 100% | 27.8 | \$275.5M ± \$163.6M | \$186.7M ± \$10.9M | 45.9% | \$351.8M |
| COB, 1.65 | \$165.4M ± \$14.4M | 39.7% | 18.2 | \$153.6M ± \$30.6M | \$163.0M ± \$14.4M | 33.4% | \$244.1M |
| AMR, 1.65 | \$210.1M ± \$22.3M | 31.7% | 19.1 | \$95.5M ± \$24.0M | \$131.9M ± \$13.2M | 55.8% | \$278.4M |
| HUM, linear | \$786,207 ± \$2,287 | 100% | 27.5 | \$808,346 ± \$25,782 | \$790,043 ± \$2,397 | 1.25% | \$904,794 |
| COB, linear | \$191,600 ± \$1,199 | 41.2% | 18.7 | \$192,629 ± \$2,861 | \$191,829 ± \$1,194 | 1.70% | \$197,445 |
| AMR, linear | \$169,392 ± \$944 | 28.1% | 14.9 | \$169,240 ± \$1,477 | \$169,407 ± \$686 | 1.38% | \$175,805 |

"Mean days late" is averaged over all 5,000 worlds, with on-time worlds counting 0 (COB at 1.65: late worlds average about 46 days).

**Finding 1: no run meets the 1% gap target at S = 100.** With the linear penalty the 95% end of the gap is 1.25% to 1.70%, close to the target. With the rising penalty it is 33% to 56%, because the per-world cost has a long tail. Two linear runs had read "met" before the fixes (HUM 0.8%, AMR 0.9%): their upper bound was priced under the cheaper real step.

**Finding 2: the critical pricing bug moved the real runs by about \$1.** Kept promises were charged the new duty when goods arrived on the start day itself (D-057). On the real data that almost never happened: HUM linear's out-of-sample cost went from \$786,208 to \$786,207, and COB's and AMR's moved by \$1 too.

**Finding 3: the two duty rules differ little here.** Priced under the model's cautious rule, the best plan costs 0.07% to 0.12% more than under the real step at the linear penalty (HUM \$728, COB \$238, AMR \$118). Choosing the best replication's plan by the model's rule picked a different plan for HUM and AMR than the real step had.

**Finding 4: HUM's lower bound sits above its upper bound, and that is structural, not noise.** One replication (5, seed 20261208) is an outlier at both penalties: \$904,371 at linear against \$782,499 to \$821,463 for the rest.
- In that sample, the plan most replications choose cannot keep 6 of its 8 promises. HUM's promise price is ψᵖ = \$5.9 × 10¹⁰ a promise-day, so promise rows are hard and must hold in every sampled world.
- The solve therefore falls back to a plan with 4 promises: a cheaper first stage (\$675,825 against \$715,304), but \$904,371 in that sample and \$934,300 on replication 0's sample.
- Out of sample, the 8-promise plan simply breaks those promises in 2.5% of worlds and pays their duty.
- So the lower bound estimates a model where every promise holds in every world, while the upper bound prices a plan whose promises may break. Without replication 5, the linear lower bound is \$797,676 ± \$10,337, within noise of the upper bound \$790,043.
- The `ub_below_lb` flag did not fire because the outlier also widens the lower bound's interval. COB's −\$800 at linear is noise (± \$2,861).
- **What it means:** for a request whose promise rows are hard (HUM, where the budget needs promises), the SAA gap is not an optimality gap. This is open for you (D-057 open items, below).

**Finding 5: the `vss_large` flags at growth 1.65 are real, given the data.** On the same 5,000 fresh worlds, under one duty rule:
- **AMR:** the average-world plan costs \$319.1M against \$210.1M for the stochastic plan, 51.9% more.
- **HUM:** \$210.2M against \$191.1M, 10.0% more.
- **Why:** the rising penalty reaches its \$10M-a-day cap after about 20 late days, so expected cost is driven by the chance of a long delay. The stochastic plan buys that chance down; the average-world plan does not see it.
- **With the linear penalty** the same comparison is 2.1% (HUM), 5.0% (AMR) and −\$1 (COB), all within A-010's 7.9%.
- The size of these gaps depends on A-014's open calls: the quote-slip tail and a lower day cap.

**Finding 6: HUM's tight request cannot be on time within budget across tariff states.**
- **The robust model** (no promises) has no plan at Γ = 0, and the run now says why: the budget. Plans on time at typical days exist, but the cheapest costs \$805,677 in W2, \$843,837 in W3, \$837,916 in W4 and \$914,236 in W5, against \$800,000.
- **Pass 2's plan** fits the budget in every state by promising to clear customs before each new duty. It is late in 100% of fresh worlds, 27.5 days on average at linear.
- **COB and AMR** have robust plans at Γ = 0 and none at Γ = 1, because of the deadline: no plan reaches the robot in time when one lane or quote goes to its bad case.

**Finding 7: pass 2's plan beats pass 1's in every run, out of sample.**
- **Linear penalty:** 13.1% cheaper for HUM, 3.0% for COB, 3.6% for AMR.
- **Rising penalty:** 45.7%, 32.3% and 24.5%.
- HUM's pass-1 plan costs more than the budget in W2–W5 (pass 1 checks the budget at today's duty only), and is priced there with no expediting money (Task 15 ruling).
- **Checked against D-023:** pass 1 plans at typical days and today's duty, so a gap of this size is what pass 2 exists to find. At the linear penalty it is a few percent, except where pass 1's plan breaks the budget.

**Other flags:** promises broken out of sample (HUM 126, AMR 69 and 79, COB 16 world-promise drops among 5,000 worlds) are counted and priced at the real duty. No run flagged a budget met only on paper; COB's and AMR's budgets do not bind.

**Confidence:** high on the numbers (final code, full suite 310/310, recomputes clean) and on finding 4 (reproduced by re-solving replication 5's sample). The finding-5 magnitudes rest on the simulated slip tail (A-014).

**What it means for the project:** the linear runs are close to the gap target and their numbers are usable. The rising-penalty numbers wait on your A-014 calls. HUM's tight request needs either a bigger budget or acceptance of lateness, and its SAA gap needs your call on hard promise rows.

## R-051 · 2026-12-04 · Pass-2 reality check: how late can a supplier really be? (track wr)

**Why we looked:** A-014's open call. The simulator gave single supplier delays of 760 to 2,551 days, and you asked whether such delays exist, and for a cap (your instruction of 2026-12-04).

**Done:** one research track, about 50 searches and page reads; no downloads, no browser. Notes: `docs/research/pass2-reality/wr-supplier-delay.md`. Sources WR-1 to WR-41.

**Findings**
- **Why the tail ran so long:** every `quote_delay.csv` row fits a lognormal through P50 and P90 (σ 0.83 to 1.09). For the 35/120-day rows P99.9 is 683 days and P99.99 1,250; a run of thousands of late draws lands there.
- **No public source gives a measured days-late distribution** for purchased parts; SourceDay, APQC and ISM publish on-time shares and lead times only.
- **The real tail is bounded:** contracts let a buyer cancel after about 30 days of delay (UCC 2-616); a standard part is re-bought within about one quote length; only a common shock makes buyers wait months, and the simulator models those as events.
- **Worst real slips of accepted orders:** chips 2021–22 about 9 to 12 months past the promise (NXP, Pololu); Microchip's past-due backlog implies about 65 days for each late shipment, the level the electronics rows already hold; motion parts 2021–22 about 3 to 4 months; magnets 2025, licences of 60 to 120+ days plus sea time.
- **Re-sourcing premiums:** chips +5–20% in a moderate squeeze, 2–20× (rarely 500×) in a 2021-type crunch; motion and sensing +10–30%; structure +25–100% (reasoned).
- **Recommendation:** clip the slip at a per-family cap that also scales with the quote: min(max, max(floor, 1.5 Q)) ordinary, min(max_all, max(floor_all, 2 Q)) with events (table in the notes); lower the crisis-level P90s to about 90 (low confidence).

**Confidence:** caps medium for chips and motion (sourced events), low to medium elsewhere (reasoned); premiums low to medium.

**What it means for us:** D-059's supplier caps (R16, R17).

## R-052 · 2026-12-04 · Pass-2 reality check: what a late day should really cost (track wp)

**Why we looked:** you asked whether the exponential late cost fits the real world, and for a ceiling (your instruction of 2026-12-04).

**Done:** one research track, about 30 searches and 20 page reads; no sign-ins, no browser. Notes: `docs/research/pass2-reality/wp-late-penalty.md`. Sources WP-1 to WP-37. One page served a PDF, which the fetch tool saved to the session's temporary folder; the track deleted it unread, and nothing was saved to the project. Several pages failed to load (listed in the notes).

**Findings**
- **13 of 14 contract clauses charge a flat rate** per day or week (usually 0.5–1% of the late goods' price per week), capped at 5–15% of price. The one rising clause steps up about 15% per 30-day band (Gesner v Bombardier). None compounds.
- **The law strikes penalties far above the loss** (UCC 2-718, Restatement 356, Cavendish v Makdessi; BGB 343, Code civil 1231-5, PRC Civil Code 585). D-054's 1.65 growth reaches a multiplier of 2 million by day 30.
- **The buyer's loss is about linear per day** (the rent of a substitute robot, ψ's middle anchor); it can jump once at a hard date (line launch, peak season). At the cap contracts let the buyer terminate and buy elsewhere; Orgalime S2012 caps total compensation, termination included, at 15%.
- **Sale prices** (reasoned inside public ranges): HUM about \$100,000, COB \$40,000, AMR \$35,000.
- **Recommendation:** linear ψ per robot per day; a hard ceiling of 15% of order value (5%, 10% and 20% as sensitivities); drop the \$10M-a-day cap.

**Confidence:** high that real clauses are flat; medium on the 15% ceiling; low on the sale prices.

**What it means for us:** D-058.

## R-053 · 2026-12-04 · Pass-2 reality check: event worst cases (track we)

**Why we looked:** whether the event highs in `quote_events.csv` and `lane_events.csv`, and each lane's worst transit, have really happened, and where a total delay should stop.

**Done:** one research track, about 40 searches and page reads; no downloads, no browser. CSIS, Bloomberg and two other pages were blocked (403); their figures come from search snippets or secondary reports and are marked. Notes: `docs/research/pass2-reality/we-event-worst-cases.md`. Sources WE-1 to WE-53.

**Findings**
- **Most event highs match history:** a one-site quake or fire (Renesas Naka 2021, about 100–110 days), the Nexperia stoppage (about 5 weeks), the 2025 magnet squeeze (about 3 months), the 2026 DRAM allocation.
- **Not supported as written:** the Taiwan quarantine or blockade at 60/180/365 days. A quarantine lasts weeks and chips still fly (CSIS, Alperovitch); a blockade loses Taiwan's supply for about a year (Bloomberg), and buyers re-source or redesign rather than wait. The reducer crunch's high of 120 days has no measured slip behind it.
- **Lane worst cases:** ocean +60 days door to door (the 2021–22 transpacific record); air +10–14 (a gateway shutdown); Mexico truck +2–7; Mexico rail +10–15 (the December 2023 crossing closure). Some stacked event highs exceed these records.
- **Recommendation:** a supplier cap of 180 days in total; split the Taiwan event into quarantine and blockade branches; per-mode lane caps; re-set five lane events and the reducer crunch to the worst real cases.

**Confidence:** high on the quake and fire history, Nexperia, the ocean record and the port closures; medium on the magnet timing, memory, air and rail; low on reducers and re-source times.

**What it means for us:** D-059's Taiwan split, event re-sets and lane caps (R18 to R20). Its 180-day supplier cap conflicted with R-051's 365 for chips; D-059 chose 270.

## A-017 · 2026-12-05 · Analysis: the final pass-2 runs, with every delay capped and a linear late cost up to a ceiling

**Question:** with every delay stopped at its worst real case (D-059) and a late day costing ψ up to a ceiling (D-058), what do the three tight requests and HUM's order of 100 say? Is anything in them too good, or too bad, to be true (D-023)?

**Done:**
- Checked the delay tail after the caps: 5,000 worlds for each robot, every candidate maker (`qdiag.py` in the session scratchpad; the numbers are below).
- Reran milestone 1's three tight requests on the final code (suite 404/404; 406 after D-065, which leaves runs at MIP gap 0 unchanged by construction). The requests: HUM D 144, B \$800,000; COB D 78, B \$250,000; AMR D 100, B \$250,000. Settings: N = 10, ψ at the middle anchor, S = 100, M = 10, S′ = 5,000, seed 20261203, `--saa --baselines --time-limit 1200`. Results: `results/pass2/runs/`.
- Ran the ψ sweep for each request (`results/pass2/sweeps/`).
- Ran the sensitivities, one solve each (`results/pass2/sensitivity/`): the ceiling at 5%, 10% and 20% of the order's value, no ceiling, and the rising penalty at g = 1.65 (capped at 15%).
- Ran HUM's order of 100 (D 270) by D-063's settings.
- Checked why some worlds stay late at any ψ (finding 7): each of the 100 sampled worlds solved alone with a hard deadline, and AMR and COB solved with no ceiling at \$100,000 per robot-day (`onworld.py`, `nocaphigh.py` in the session scratchpad).
- Five faults turned up along the way and were fixed test-first (D-061, D-062, D-064, D-065). Every run written before a fix is kept in a `superseded/` folder with a note.

**Finding 1: the off-grade tail is gone.** On 5,000 worlds, across every candidate maker:

| | before D-059 | after |
|---|---|---|
| longest supplier delay | 2,551 days | 270 days |
| worlds with some delay over a year | 12% | 0 |
| supplier delay, P99.9 | about 683 days (35/120-day rows) | 180 days |
| worlds with some candidate's delay over 180 days | n/a | 7–12% |
| longest lane delay over typical | uncapped | 63.5–65.5 days (P99.9 about 33) |

- **Late draws on a cap:** 2.3% (HUM), 3.5% (COB) and 5.4% (AMR) sit on the ordinary cap; 0.27%, 0.44% and 0.55% on the total cap.
- **The shortest electronics quotes:** PCBA's 14–21-day quotes, capped at 45 days, sit on the cap in 14–19% of worlds. That is below the row's researched P90 and is the cap's intent: a short quote is re-sourced before it slips as far as a long-lead chip.
- Per family, the late draws' P99 is now 41–160 days and the longest is 84–270.

**Finding 2: the final results** (per order of 10 robots). "Out of sample" is the run's plan on 5,000 fresh worlds under the real duty step. "Mean days late" counts on-time worlds as 0. The bounds price the new duty by the model's duty rule.

| request | out of sample (±95%) | late in | mean days late | at the ceiling | SAA lower bound (±) | upper bound (±) | gap's 95% end, % of upper | pass 1's plan out of sample | A-016, linear |
|---|---|---|---|---|---|---|---|---|---|
| HUM | \$772,404 ± \$1,148 | 100% | 25.0 | 9.4% | \$776,314 ± \$4,431 | \$772,003 ± \$1,187 | 0.17% | \$877,268 | \$786,207 |
| COB | \$179,818 ± \$323 | 50.5% | 7.3 | 1.3% | \$180,416 ± \$583 | \$179,941 ± \$327 | 0.24% | \$181,125 | \$191,600 |
| AMR | \$160,847 ± \$152 | 14.1% | 2.3 | 0.0% | \$161,751 ± \$835 | \$160,783 ± \$153 | 0.01% | \$169,308 | \$169,392 |

- **The plans:**
  - HUM: \$715,288 first stage; 21 lanes, 15 makers, 8 promises.
  - COB: \$172,857; 18 lanes, 14 makers, 5 promises.
  - AMR: \$159,961; 17 lanes, 14 makers, 6 promises.
  - HUM and AMR solved by Benders, COB by the extensive form (D-056). Every main solve finished optimal (gap 0), and no replication stopped at the time limit.
- **Against A-016's linear runs** the expected cost fell 1.8% (HUM), 6.1% (COB) and 5.0% (AMR). Two things moved it: the off-grade delays are gone, and a world can cost no more than the ceiling. COB fell most: its late worlds averaged about 45 days in A-016 and about 14.5 now.
- **Lateness:** the robots are late in 100% of HUM's worlds by about 25 days, in half of COB's by about 7, and in 14% of AMR's by about 2. HUM's deadline is too tight for any plan (finding 6).

**Finding 3: the 1% gap target is met everywhere, and the crossed bounds are explained.**
- The 95% end of the gap is 0.17% (HUM), 0.24% (COB) and 0.01% (AMR), against 1.25–1.70% in A-016. The lower bound's own interval (± 0.3–0.6%) now limits the gap.
- The lower bound sits above the upper in all three; in none is it beyond both intervals, so `ub_below_lb` did not fire.
  - For HUM and AMR the promise rows are hard. On the upper bound's worlds the best plan broke 104 and 89 promises, which the lower bound's model forbids. `summary.md` says to read their gap as a comparison (D-060).
  - COB broke none; its −\$475 is noise inside both intervals.
- The ten replications' plans cost within 0.2% (COB), 1.3% (HUM) and 1.5% (AMR) of one another out of sample. S = 100 is enough (D-060).

**Finding 4: the SAA upper bound was flattered by its own choice, and the fix changed little (D-061).**
- The best of ten plans was chosen on the same fresh worlds that priced it: the winner's curse, a bias toward a low upper bound.
- It is now priced on a second, independent set of 5,000 worlds. HUM's upper bound moved from \$772,388 to \$772,003, AMR's from \$160,880 to \$160,783, and COB's from \$179,714 to \$179,941. All moves are inside the intervals.
- **Time limits:** under a loaded machine (eight runs at once), COB's first run stopped 5 of 10 replications at 300 s with plans that were in fact optimal. Their proven bounds loosened its lower bound to \$179,519. The report now names such replications. COB was rerun with `--time-limit 1200`: all proven, lower bound \$180,416.
- AMR's replication 5 differed by \$27.6 in value between two runs. The earlier run was most likely stopped by the old 300 s limit under load; that run kept no record of it. The proven rerun is the one quoted.

**Finding 5: pass 2's plan beats pass 1's, out of sample, in every request.**
- Pass 2's plan is cheaper by 12.0% for HUM, 0.7% for COB and 5.0% for AMR.
- HUM's pass-1 plan is over the budget in W2 (\$5,677), W3 (\$43,837), W4 (\$37,916) and W5 (\$114,236), because pass 1 checks the budget at today's duty only.
- AMR's robust plan at Γ = 0 prices at exactly pass 1's \$169,308. Both plan at typical days with the budget at one duty, and they chose the same plan.
- **Checked against D-023:** pass 1 plans at typical days, so its plan is late more often and pays for it. A gap of a few percent is what pass 2 exists to find; HUM's 12% comes mostly from the budget pass 1 breaks.

**Finding 6: the value of planning for the worlds.**

| request | average-world plan, out of sample | VSS | perfect foresight (WS) | EVPI | robust Γ = 0 | robust Γ = 1 |
|---|---|---|---|---|---|---|
| HUM | \$804,598 | 4.2% | \$759,269 | \$22,455 (2.9%) | none fits: budget | — |
| COB | \$181,125 | 0.7% | \$174,819 | \$4,958 (2.8%) | \$181,151 out of sample | none fits: deadline |
| AMR | \$188,401 | 17.1% | \$159,010 | \$2,870 (1.8%) | \$169,308 out of sample | none fits: deadline |

- **HUM is never on time within budget.** The cheapest plan that is on time at typical days costs \$817,469 at the mean duty: \$778,482 in W0 up to \$914,236 in W5.
- **AMR's 17.1% (`vss_large`) is real, not an artifact** (D-023).
  - The average-world plan consigns its PCBA and buys two chip families itself: GigaDevice (Beijing) and NCE power semis (Wuxi). Its first stage is \$6.4k cheaper.
  - In the average world every part arrives on its mean, so two more parts in the robot's path cost nothing in time.
  - On fresh worlds the robot waits for the latest of several slips. That plan is late in 100% of worlds by 57.5 days, reaches the ceiling in 13.1%, and breaks 1,116 promises.
  - The stochastic plan buys turnkey and is late in 14.1% of worlds by 2.3 days.
  - The mechanism is the max of several random delays exceeding the max of their means (Jensen's inequality). That is exactly the effect a two-stage model exists to price.

**Finding 7: the ψ sweep.** In sample, S = 100:
- **HUM:**
  - ψ from 0 to \$75 per robot-day: the cheapest plan (\$664,415 first stage), about 88 days late.
  - From \$100 to \$279 (the middle anchor): the \$715,288 plan, about 26 days late.
  - At the high anchor (\$730) and every doubling above it: back to the cheapest plan, every world at the ceiling, about 99 days late.
  - No ψ puts every world on time.
- **AMR:**
  - Late in every world up to \$10 per robot-day; in 59% at \$10.70; in 20% at \$15; in 14–18% from there to \$374k.
  - About 14% of sampled worlds stay late however high ψ goes. The ceiling is not why (checked, D-023): with no ceiling and a late day at \$100,000 per robot (\$1M for the order), 15 of the 100 sampled worlds stay late, 1.6 days on average, with \$90k of the budget unspent.
  - Only 5 of the 100 hold a delay no plan within the budget can avoid; each world was tested alone with a hard deadline. Each other late world could be on time, but under another plan. The plan picks its makers and lanes before the world is known, and the robot waits for every one it uses, so a second source adds a path to wait for, not a backup. A choice on time in one world is late in another.
- **COB:**
  - ψ of \$0 and \$5 per robot-day: the cheapest plan (\$169,999), late in every sampled world, 47 and 42 days on average.
  - \$10 to \$20: the \$172,764 plan, late in 39%, 7.7 days.
  - \$25 to \$100, the middle anchor (\$96.95) included: the \$172,857 plan, late in 44%, 7.3 days. It trades a few more late worlds for fewer days, which the linear cost prices.
  - \$150 and every doubling to \$505k: the \$173,379 plan, late in 35%. Two rows (\$493 and \$986) stopped at the 1,200 s time limit with the same first stage as the proven rows on either side.
  - Past about \$7,900 a late world reaches the \$60,000 ceiling within a day, and the objective stops rising (\$194,380). Expediting falls from \$19 to \$0.9 and the mean days late rise from 7.0 to 8.4: past the ceiling, partial expediting buys nothing; only a world brought fully on time saves anything (finding 8's mechanism).
  - As with AMR, the ceiling is not why a third of the worlds stay late: with no ceiling at \$100,000 per robot-day, 34 of 100 stay late, 6.3 days on average, and the budget leaves \$70k unspent. Only 10 of the 100 hold a delay no plan within the budget can avoid.

**Finding 8: the ceiling decides HUM's plan, and the sensitivities show where.** One solve each, out of sample on 5,000 worlds:

| request | ceiling | out of sample | late in | mean days late | at the ceiling | first stage |
|---|---|---|---|---|---|---|
| HUM | 5% (\$50,000) | \$706,876 | 100% | 98.8 | 100% | \$664,415 |
| HUM | 10% (\$100,000) | \$756,876 | 100% | 98.8 | 100% | \$664,415 |
| HUM | 15% (base) | \$772,404 | 100% | 25.0 | 9.4% | \$715,288 |
| HUM | 20% (\$200,000) | \$775,785 | 100% | 24.9 | 4.8% | \$715,288 |
| HUM | none | \$778,498 | 100% | 24.8 | — | \$715,288 |
| HUM | 15%, g = 1.65 | \$806,876 | 100% | 98.8 | 100% | \$664,415 |
| COB | 5% (\$20,000) | \$178,251 | 50.5% | 7.9 | 12.6% | \$172,857 |
| COB | 10% (\$40,000) | \$179,388 | 50.5% | 7.4 | 3.1% | \$172,857 |
| COB | 15% (base) | \$179,818 | 50.5% | 7.3 | 1.3% | \$172,857 |
| COB | 20% (\$80,000) | \$179,918 | 50.5% | 7.3 | 0.0% | \$172,857 |
| COB | none | \$179,918 | 50.5% | 7.3 | — | \$172,857 |
| COB | 15%, g = 1.65 | \$193,364 | 39.5% | 8.0 | 30.6% | \$173,379 |
| AMR | 5% (\$17,500) | \$160,538 | 14.1% | 2.5 | 3.7% | \$159,961 |
| AMR | 10% (\$35,000) | \$160,846 | 14.1% | 2.3 | 0.0% | \$159,961 |
| AMR | 15% (base) | \$160,847 | 14.1% | 2.3 | 0.0% | \$159,961 |
| AMR | 20% (\$70,000) | \$160,847 | 14.1% | 2.3 | 0.0% | \$159,961 |
| AMR | none | \$160,847 | 14.1% | 2.3 | — | \$159,961 |
| AMR | 15%, g = 1.65 | \$164,072 | 13.7% | 2.6 | 7.9% | \$160,240 |

- **What happens:** the linear cost reaches HUM's ceiling after 53.7 days at the middle anchor, after 20.5 days at the high anchor, and after about 7 days under g = 1.65.
  - Once both plans would pass the ceiling, being 99 days late costs the same as being 25 days late.
  - The cheaper plan then wins by its \$50,873 lower first stage.
  - At a 5% or 10% ceiling the same happens at the middle anchor.
- **The real-world reading:**
  - This is how a capped delay clause works: past the cap the seller's marginal cost of a late day is zero. It is the known weakness of capped liquidated damages.
  - The model is right under D-058's assumption that the ceiling is the seller's whole exposure: the buyer terminates and the robots are sold elsewhere (Orgalime S2012).
  - A seller who would also lose reputation or future orders has a larger exposure. For that seller, read the 20% or no-ceiling row: the \$715k plan, about 25 days late.
  - The ceiling never changes COB's or AMR's plan, from 5% to none: those plans are on time in most worlds, so few worlds reach any ceiling.
  - **The rising penalty (g = 1.65, capped at 15%)** costs COB 7.5% more than the linear penalty and AMR 2.0% more, each with a slightly different plan. HUM jumps to the cheapest plan, as above.
- **Logged as a limitation of D-058,** not changed: which ceiling applies is the seller's contract, and the run states it.

**Finding 9: the solver's integrality tolerance leaked into two places (D-062, D-064).**
- **Flows.** HUM's first order-of-100 run priced its own plan at \$7.07M on the very worlds where the model valued it at \$6.05M.
  - Its incumbent bought 0.0002–0.005 units at four makers whose open binary was 0 (FRAME at Jabil; STRUCT at Fictiv, Minth and Nemak), quantities left in big-M rows within the tolerance.
  - The model charged no setup for them; pass 1's recompute, which the pricing uses, charged each one's whole setup (\$972k in all).
  - The plan builder now drops such flows and records them (D-062). Only HUM N100's plans had any.
- **Timelines.** Two COB sensitivities ended with recompute problems: in 13 of 100 worlds the extensive form had the robot ready 0.0009 days before the plan's own timeline (about \$0.9 a world).
  - A used option's binary sat at 1 − 9.6 × 10⁻⁷ and loosened its big-M timeline row (M of 920–1,037 days) by that much.
  - The extensive form now prices each world as its own LP at the rounded plan, as Benders always did (D-064).
  - The same check found the recompute counting a promise missed by 9.9 × 10⁻¹⁴ days; misses below 10⁻⁹ days are now noise, as in the out-of-sample pricing.
- **Reach:** every quoted run was rerun on the final code (suite 404/404). The three main runs and all 15 sensitivities came out with the same plans and the same out-of-sample costs to the dollar; the in-sample values, the SAA lower bound and WS moved by under a cent.
  - The two sweeps differ only where the old sweeps, made before D-062, carried leaked flows. At HUM's high anchor a leaked ocean lane had added 3.5 days to the timeline (102.7 against 99.2), at the same cost.

**Finding 10: the re-sourcing premium the model leaves out (D-059) is small.**
- When a quote sits on its cap, the part is re-bought elsewhere at a premium the model does not charge.
- On the final plans its expected cost is \$2,122 (HUM), \$1,235 (COB) and \$344 (AMR). That is 0.44%, 1.03% and 0.51% of the turnkey makers' spend, and 0.27%, 0.69% and 0.21% of expected cost.
- It is below the SAA's resolution and stays out of the model.

**Finding 11: HUM's order of 100 (D-063, D-065).** Deadline day 270, no budget; the extensive form at S = 50, each solve stopped at a 1% MIP gap; the late cost \$27,945 a day for the order, up to \$1.5M (15% of \$10M), reached after 53.7 days.

| plan | out of sample (5,000 worlds) |
|---|---|
| stochastic plan | \$5,210,167 ± \$11,043; late in 28.0%, 6.95 days on average; at the ceiling in 2.0% |
| pass 1's plan | \$5,436,986 (4.2% more) |
| robust, Γ = 0 | \$5,391,251 (Γ = 1: no plan reaches day 270) |
| average-world plan (EEV) | \$5,805,861 (11.4% more: VSS \$595,693) |
| perfect foresight (WS, in sample) | \$4,997,844 (EVPI \$174,254, 3.4%) |

- **The VSS is real (D-023).** The average-world plan spends about \$585k less up front (\$4.48M). On fresh worlds it is late in every one, 79 days on average, at the ceiling in 57%, and it breaks 780 duty promises (\$112,525 of new duty against \$37,256). This is finding 6's mechanism: on the mean world every quote lands on its mean, so a plan with no slack looks on time; in real worlds the robot waits for the latest of many slips.
- **A fault found here (D-065).** All ten replications stopped at the 1% gap, which Gurobi reports as optimal, so the lower bound averaged values that can sit up to 1% above their samples' optima. It now averages their proven bounds.
  - The rerun has the same plans and costs to the dollar. The lower bound fell from \$5,207,803 to \$5,162,464 ± \$40,081.
  - **Gap:** \$95,516 (1.8% of the upper bound \$5,257,980; at most \$146,628, 2.8%). The 1% target is not met.
  - About \$45k of the gap is the solvers' stop; the rest is sampling at S = 50 and, with 87 promises broken out of sample, the hard promise rows (D-060), so it is read as a comparison.
- **Recomputes clean, no leaks.** The solver's own value of the main plan (\$5,126,934 bound at a 0.873% gap) equals the world-by-world cost to the dollar. An exploratory run at S = 100, before D-064, had recompute problems of up to 67 days; on the final code no run has any.
- **ψ sweep (S = 25; each solve to 1%, so rows closer than about 1% are within the solvers' tolerance):**
  - \$0 to \$75 per robot-day: the cheapest plans (\$4.54–4.57M first stage), late in every sampled world, 60–78 days from \$5 up. At \$0 lateness is free and its 263 days mean nothing.
  - \$100 to \$279 (the middle anchor): the \$5.06M plan, late in 25%, 5.4–5.5 days. It is the main run's plan in all but name: \$5,209,364 out of sample against \$5,210,167.
  - \$730 (the high anchor): \$5.13M, late in 16%, 3.9 days.
  - \$2,921 and every doubling to \$748k: \$5.17M, late in 12% (3 of 25 worlds), 3.8 days. The objective stops rising there: each late world is at the ceiling.
  - Unlike the order of 10, the high anchor does not send the order of 100 back to its cheapest plan: there is no budget, and the cheapest plan, about 60 days late in every world, would pay the \$1.5M ceiling in most of them, far more than the \$0.5–0.6M it saves.

**Confidence:**
- High on the N = 10 numbers: final code, suite 406/406, every solve proven optimal, upper bounds priced on independent worlds, and recomputes clean.
- Medium on the order of 100: recomputes clean, but each solve stops at a 1% gap, so its plan is certified within about 2–3% of the model's optimum (finding 11), and its sweep, at S = 25, shows the shape, not differences under 1%.
- High on the mechanisms behind findings 3, 6 and 8: each was traced plan by plan.
- Medium on the absolute costs: ψ, the sale prices behind the ceiling, the expediting prices and the duty states are simulated best guesses with written reasons. The sweeps and sensitivities show which of them move the plan.

**What it means for the project:**
- Pass 2 is finished on the real-world data. The tails are bounded, the late cost is the shape real contracts use, every gap for the orders of 10 meets the 1% target (the order of 100's is 1.8%, finding 11), and pass 2's plan beats pass 1's in every request.
- Three findings belong in the report:
  - HUM's tight request cannot be on time within budget.
  - AMR's average-world plan is 17% worse because of how slips combine.
  - A capped delay clause can make a seller give up on time.
- One limitation belongs there too: the model has no backup sourcing, meaning a second order used only if the first slips. The robot waits for every maker and lane the plan uses, so part of the worlds stays late at any price (AMR 15%, COB 34% with no ceiling at \$1M a day; finding 7), though most of them could each be on time under some plan. A real buyer would hedge with safety stock or a cancellable second order; modeling that is a third-pass question.

---

## A-018 · 2026-12-05 · Analysis: what each model's plan is, maker by maker, and how Model 1's plans fare on the 5,000 scenarios

From this entry on, the report's names are used: **Model 1** is pass 1, **Model 2** is pass 2, and a **scenario** is what earlier entries call a world (D-068). Code, folders and earlier entries keep the working names.

**Question:** the report's results had to show the optimal plan of each model and its cost before any side finding (your review of 2026-12-05). What exactly differs between the two models' plans for the three orders of ten, and how late is Model 1's plan on the scenarios Model 2 is priced on?

**Done:**
- Re-solved Model 1's three tight requests on the final code so that each plan exists as files (`results/pass1/HUM-N10-D144-B800000-20261205-142939`, `COB-N10-D78-B250000-20261205-142940`, `AMR-N10-D100-B250000-20261205-142940`). Costs and ready days equal milestone 1's to the dollar: \$778,482 on day 142.5, \$172,726 on day 61.5, \$157,382 on day 93.6.
- Priced each Model 1 plan on Model 2's 5,000 fresh scenarios with `report/latex/price_model1_plans.py` (same seed and settings as the A-017 runs, same pricing code). The saved runs kept only the expected cost; this also keeps how often the plan is late and by how much. Output: `results/pass2/model1-plans-priced.json`.
- Compared the plans maker by maker and shipment by shipment (Model 1's `route_map.csv` and `shipments.csv` against Model 2's `plan.json`).
- Read Model 1's humanoid plan cost in each tariff state from the A-017 run's `comparisons.json`.
- Downloaded the land outline for the route map, with your permission: Natural Earth 1:110m land, public domain, 138 KB, `data/maps/ne_110m_land.geojson` (naturalearthdata.com, through its GitHub mirror).

**Findings:**

1. **The pricing reproduces the saved runs.** Each expected cost equals the A-017 run's to the dollar.

| order of 10 | Model 1 plan, expected (±95%) | late in | mean days late | Model 2 plan, expected | late in | mean days late |
|---|---|---|---|---|---|---|
| Humanoid, D 144 | \$877,268 ± \$1,648 | 85.9% | 34.0 | \$772,404 | 100% | 25.0 |
| Cobot, D 78 | \$181,125 ± \$343 | 47.4% | 8.8 | \$179,818 | 50.5% | 7.3 |
| AMR, D 100 | \$169,308 ± \$449 | 55.7% | 18.1 | \$160,847 | 14.1% | 2.3 |

Mean days late is averaged over all scenarios, on-time ones included.

2. **Humanoid: Model 2 replaces four of nine outside makers, each with a maker in China, and flies every import.**
   - Linear actuators: Schaeffler (Germany) to Shuanglin (Ningbo). Rotary actuators: Leadshine (Shenzhen, by sea, 33.5 days) to CubeMars (Nanchang). Battery: EVE (Huizhou) to BAK (Shenzhen). Head camera: Orbbec (Bac Ninh, Vietnam) to RoboSense (Shenzhen).
   - Outside makers: 9 in both plans; in China 4 against 6. Makers shipping by air / sea / truck: 6 / 1 / 2 against 7 / 0 / 2 (cobot 5 / 0 / 2 against 6 / 0 / 2; AMR 7 / 2 / 3 against 6 / 2 / 1). Counted as shipments to each of the plant's module lines it is 8 / 3 / 2 against 11 / 0 / 2: the one sea maker ships rotary actuators to three lines. The paper counts makers.
   - Model 1's plan depends on the tariff state: \$778,482 (quiet), \$793,587, \$805,677, \$843,837, \$837,916 and \$914,236 (escalation). It is over the \$800,000 budget in four of the six states. Model 2's plan costs \$697,618 (quiet and China deal), \$705,927, \$733,624, \$728,084 and \$783,478 (escalation): cheaper in every state, and within the budget in each, as its budget row requires.
   - Model 2's plan is late in every scenario, 25 days on average: within the budget, a plan that is on time costs more than the lateness it avoids (A-017 findings 7 and 8).

3. **Cobot: the plans are nearly the same, not the same.** Model 2 buys the ten circuit boards of the consigned compute module from JLCPCB (Zhuhai) instead of PCBCart (Thailand), which still supplies other boards. Outside makers 7 against 8. Earlier notes called the two plans identical; that was wrong and is corrected in the report.

4. **AMR: Model 2 stops waiting on several suppliers.** Model 1 uses two consigned circuit-board makers, each waiting for chips and power semiconductors from two Chinese makers. Model 2 buys all circuit boards turnkey from PCBCart and changes the battery maker. Outside makers 12 against 9; in China 8 against 5; truck shipments 5 against 1. Lateness falls from 55.7% of scenarios to 14.1%.

5. **A split into "paid on day 0" and "paid later" is not clean, so the report does not show one.** A scenario's cost is the plan cost plus carrying cost (which can be negative), the bond, new duties, expediting and the late cost. For the cobot, Model 1's first-stage cost (\$181,842) is above its expected total (\$181,125).

6. **Checks from the fresh-reader review of the paper (D-068).**
   - "0.2–0.7% of expected cost" is the uncharged premium for buying a part elsewhere when its delay reaches the cap (A-017 finding 10), not the value of backup sourcing. The paper had run the two together.
   - Lateness "at any price" was tested with no ceiling at \$100,000 per robot-day (15 of 100 AMR scenarios, 34 of 100 cobot) and across the sweep (about 14 and 35), not at millions per robot-day.
   - The order of 100 does not rank the three plans as the order of 10 does: Model 1's plan is +4.3% and the average-scenario plan +11.4%, against +13.6% and +4.2%.
   - EVPI in the run summaries is the in-sample objective minus the foresight cost (humanoid: \$781,724 − \$759,269 = \$22,455), so it cannot be derived from the out-of-sample costs.
   - Table E.1's eleven kinds hold 3,272 of the 6,023 values; the other 2,751 (1,301 sourced, 384 derived, 1,066 simulated) are descriptive fields such as locations, weights, grades and quote terms.

**Confidence:** High. The plans are read from the run files by script, and the map's key is checked against the runs by an assertion in `fig_map`.

**What it means for the project:** the report's results now open with a table of both models' plans and their cost (Table 2) and a route map of the two humanoid plans (Figure 2). The earlier findings follow as side notes (D-068).

## A-019 · 2026-12-05 · Analysis: figures read from the run files for the presentation

**Question:** the presentation (D-069) shows a few things the paper does not. Are they what the run files and data say?

**Done:** `report/talk/build_talk.py` reads each from its file and stops if a figure quoted on the page does not match.

**Findings:**
1. **Model 1's humanoid schedule** (`results/pass1/HUM-N10-D144-B800000-20261205-142939/timeline.csv`, `shipments.csv`). The chain that sets the ready day runs through the head camera: 126 days at the maker, 5.5 days by air, 4 days to build the head, 7 days of final assembly, ready on day 142.5. The rotary actuators are ready on day 84 and arrive by sea on day 117.5; the arms, legs and torso start that day and are ready by day 124.5, 11 days before final assembly starts on day 135.5. So under nominal conditions the sea leg is not on the critical chain: it could run 11 days over its plan before it moved the ready day. The page therefore uses the sea crossing to show that nominal conditions are optimistic, and does not say that the sea leg causes the plan's lateness.
2. **100 sea crossings.** Model 2's own rule for China to US ocean days (D-055: shifted lognormal through P10 32, P50 37, P90 46, P99 56.5) evaluated at 100 evenly spaced probabilities: 21 are within Model 1's 33.5 days and 10 take 46 days or longer, from 29.4 to 59.8 days. This agrees with the table's `days_typ_pct` of 21.3.
3. **Tariff states.** Model 1's humanoid plan is over the \$800,000 budget in W2, W3, W4 and W5, whose probabilities sum to 0.46 + 0.15 + 0.08 + 0.07 = 0.76. Its cost by state is \$778,482, \$793,587, \$805,677, \$843,837, \$837,916, \$914,236; Model 2's is \$697,618, \$697,618, \$705,927, \$733,624, \$728,084, \$783,478 (`comparisons.json`, `plan.json` of run `HUM-N10-D144-B800000-psi279.45-20261205-025529`).
4. **Quotes met on time.** `inputs/worlds/quote_delay.csv`: `p_on_time` runs from 0.52 to 1.0 over the 62 region and part-family rows, median 0.70. These rows are simulated best guesses.
5. **The network's size.** `suppliers.csv` without the 17 own-plant rows: 392 offers (one supplier site making one part) from 299 companies in 38 countries, at 251 distinct places; 157 lanes; 65 rows in `parts.csv`, three of them the finished robots.

**Confidence:** High for 1, 3 and 5 (read from files, asserted in the build). High for 2 as a description of the sampling rule; the rule itself is a simulated best guess. Item 4 describes simulated data.

**What it means for the project:** nothing changes in the models or the paper. Finding 1 is worth remembering when explaining the humanoid result: the plan has 1.5 days of slack on its head-camera chain and 11 days on its sea leg. Which delays produce the 86% of late scenarios was not broken down; that would need the scenario-by-scenario recompute of Model 1's plan.

## R-054 · 2026-12-05 · Research: how a report is published as a website, and how robotics sites look
**Question:** the presentation page read like slides (D-069). What do good web-native reports and robotics sites do that the page should borrow?

**Looked at** (read only, in the browser):
1. **Distill, "Communicating with Interactive Articles"** (distill.pub/2020/communicating-with-interactive-articles). One reading column with plain section names (Introduction, Challenges, Looking Forward), a contents list, numbered figures with captions, figures wider than the text.
2. **AI 2027** (ai-2027.com). A long report as one page: narrative on the left, a panel on the right that stays in view and changes as the reader scrolls. Plain dated headings.
3. **Figure** (figure.ai) and **1X** (1x.tech). Robotics makers' sites: neutral greys, one wide sans-serif, large quiet images of the machine, almost no ornament.
4. **Hello Robo** (hellorobo.co, and its rebrand write-up on Codrops, July 2025). A design studio for robotics and aviation clients: dark surface, thin grid lines, sharp corners, one accent colour; its stated aim was a "more engineered" look.
5. Two search rounds on web-native research reports and supply-chain visual essays found vendor showcases (Shorthand, Ceros, Maglr) and MIT's Supply Chain Design Lab, but no report on a sourcing model published as a web page.

**Taken from them (D-070):** one continuous page in the paper's order with plain section names and numbered, captioned figures (1); prose that stays in view beside its figure (2); restraint, with the machine itself as the main image (3); a dark surface with thin drawing-sheet marks and a grid (4).

**Confidence:** High that these are fair examples; they are examples chosen by Claude, not a survey.


## A-020 · 2026-12-05 · Analysis: per-future numbers for the web page's spreads (D-081)
**Question:** the saved runs keep only averages; the talk now shows spreads. What do the 5,000 fresh futures of the humanoid run look like, input by input?

**Method:** `report/talk/draw_talk_data.py` rebuilds the humanoid scenario (run `HUM-N10-D144-B800000-psi279.45-20261205-025529`, same seed and settings), re-solves Model 2 and asserts the saved objective, draws the same 5,000 futures, and prices both plans with `price_plan` (asserts $877,268 and $772,404). Output: `results/pass2/talk-draws.json`. The page shows 100 weighted quantile points of each spread.

**Findings:**
1. **Sea crossing, Shenzhen to the plant** (Model 1 quotes 33.5 days): with disruption events, 9 of 100 points are at or under 33.5. The D-080 page drew the base curve without events and showed 21.
2. **Camera flight from Vietnam** (quoted 5.5 days): 44 of 100 at or under.
3. **Camera supplier's lead time** (quoted 126 days): on time in 59.8% of futures; the rest are late on a skewed, capped curve.
4. **Model 1's ready day with no rushing** (quoted 142.5): 8 of 100 by day 144; 10th to 90th percentile 144.6 to 224.1.
5. **Model 2's ready day** is 159.5 even on quoted times (10th to 90th percentile 158.8 to 197.9): it buys slower suppliers and pays for late days.
6. **Candidate suppliers per part** for the humanoid: 2 to 9.

**Confidence:** High: read from the same code and seeds as the paper's runs, with both expected costs asserted.

**What it means for the project:** nothing changes in the models or the paper. The talk's 4.2 sentence changes from 21 to 9 of 100.

## R-055 · 2026-12-05 · Reader test: the paper read piece by piece by a reader with no context
**Question:** where does a reader who knows nothing of the project lose the thread of the paper (`report/latex/report.tex`, 10 pages)?

**Done:** the paper was cut into 79 pieces (a paragraph, table or figure each) in the order they appear in the PDF, with floats at their place on the page. A reader got the next piece only after handing in notes on the current one (what it understood, terms used before they were explained, steps it had to fill in, mismatches, what it expected next), and could flip to a figure, table or glossary entry only when the text pointed there. After the main body it answered ten comprehension questions from memory. Reader A, a student of the course who has not studied stochastic programming, read all 79 pieces; its notes are in [reader-test-2026-12-05.md](reader-test-2026-12-05.md). Reader B, the grading professor, was stopped by the model's safeguards after piece 23 of 79; its notes to that point agree with A's on the items marked (both).

**Findings** (each checked against the paper by Claude):
1. **Order.** Table 2, the results, sits at the top of page 3 inside the Model 2 method, six paragraphs before the text first refers to it (both). The deadlines and budgets first appear in it and are explained only in 6.1 (both). "The six tariff states" are used two paragraphs before they are introduced (both). The speed finding (6.3, item 1) comes after the paragraph that relies on it. The Limitations use three ideas that exist only in the appendix: delay caps, "comparisons rather than proofs", and the supplementary cobot runs.
2. **The paragraph "Cost on the same scenarios"** carries the whole argument, and its reason is its last sentence. Its example, the sea leg planned at 33.5 days against a median of 37, accounts for 3.5 days, not for 34 days late on average; A-019 found 11 days of slack on that leg and 1.5 days on the head-camera chain. "A late cost capped at C" reads as if Model 2 pays the cap; 25 days at $2,794 a day is about $70,000.
3. **Promised, not delivered.** Table 1 lists "LP duality: value of one more robot"; no such result is in the paper. Section 3 cites Figure C.1 for "the recipe is a tree"; the figure is a chain of five boxes (both). The abstract says Model 2 is solved with Benders decomposition; Table G.1 shows the cobot and the humanoid order of 100 solved by the extensive form. Finding 2 says "the cheapest plan returns" where Figure G.1 shows about 99 days late against 88, and its shaded band ends near $450 where the text says $730.
4. **Terms.** Supplier, maker, outside maker, production site, supplier site and choice name one thing, and "robot maker" is the buyer (both). "The buyer" is the robot maker everywhere except "let the buyer cancel", where it is the customer (both). "Lead time" is used nine times, never defined, and is not in the glossary. "Tier" means a level of the parts tree and a price tier (both). Lane in the body is option in Appendix C, where rail appears as a fourth mode. Constraint tags (C1) and equation numbers (C.1) look alike. The humanoid's sale price is never stated.
5. **Sentences that stopped the reader.** The customs-entry promise (both); "Both models include..., Model 1 adds..., Model 2 further adds..." (both); "a second link stops duty-free spares to unused makers" (both); the solution method, three unfamiliar methods in three sentences; "Perfect foresight gives the EVPI".
6. **What the 13.6% measures** (both). It mixes uncertainty with a hard against a priced deadline, and with Model 1's fast-end transit days. The paper says so in one sentence after the table, not where the number is first given. Table G.2 shows the humanoid plan moving from 98.8 to 25.0 days late when the ceiling goes from 10% to 15%; the body does not say this.
7. **Appendix.** Table G.1's EVPI row is not the difference of the rows above it, and its robust rows are not described before the table; the note under it holds twelve SAA numbers in one paragraph. "(C11)" names a row that does not exist. The cap switch, indexed by scenario, is listed under "decided on day 0" without a word of why.
8. **Understood on first reading:** the introduction, the assembly-tree paragraph and equation (1), the late-cost formula with its contract evidence, the three data labels, Figures 1, 2, E.2 and F.1, and Table 2's layout. The reader answered all ten comprehension questions correctly.
9. **Not real:** the percent column of Figure E.1 looked clipped in the test image only; the PDF is correct. The Ningbo dot in Figure 2 is correctly "both" (the force-sensor maker there is in both plans).

**Confidence:** High that these are places where a new reader stops; one full reader and one partial, of the same model family. Medium on ranking.

**What it means for the project:** nothing in the models or results changes. The findings are proposed edits to the paper; none has been made.

**Follow-up, same day:** the edits were made (D-082), and a second reader read the revised paper (R-056).

## R-056 · 2026-12-05 · Second reader test, on the revised paper
**Question:** after the edits of D-082, where does a new reader with no context still lose the thread?

**Done:** the revised paper (11 pages) was cut into 83 pieces in page order. A fresh reader (a master's student of the course: no stochastic programming, no Benders, no supply-chain practice) got each piece only after handing in notes on the one before, answered a comprehension check from memory after the main body, and wrote an overall report. Its notes are in `docs/reader-test-2026-12-05-second.md`.

**Findings** (each checked against the paper, the code and the result files by Claude):
1. **Read well:** the title through Section 3, Section 5, Sections 6.1 and 6.4, the Limitations and the Conclusion. The reader answered the comprehension check correctly, and every number it recomputed agrees (the cost gaps, the deadlines as midpoints, 21.5%, the supplier counts, "four of six states", 79%, the sums of Table E.1, EVPI, the Phase I shortfalls).
2. **Model 2's humanoid plan is late in 100% of scenarios**, and the reader met this cold in Table 2. The Key Results box gave Model 1's 86% without it, which misleads.
3. **"Late in 86%, by 34 days on average"** reads as 34 days when late; it is the mean over all scenarios (the note under Table 2 says so).
4. **"Two stages" paragraph:** "averaged exactly" and the customs sentence were the hardest lines of the body; the appendix's word "promise" is clearer.
5. **Solution method:** nothing said what Benders keeps or why the bound is a lower bound. "Ten further samples" was wrong: `network/pass2/saa.py` uses ten samples of which the main sample is one, certifies the best of the ten plans, and the paper reports the main sample's plan (within 0.1% of the certified cost for the orders of 10, 0.9% for the order of 100).
6. **Pricing a plan** was never defined. `network/pass2/evaluate.py` fixes the day-0 choices and solves each scenario's LP; the budget covers the up-front cost and expediting, not the late cost.
7. **Figure 1** used "recourse", psi, C and "Scenario 100" before the text explains them.
8. **Two measures of the SAA gap:** 0.24% is a 95% upper end, 1.8% a point gap (its upper end is 2.8%).
9. **Small disagreements:** $2,794 a day against $279 x 10; "eight shipments" against seven importing suppliers (they are eight promises); "no plan can avoid China" against the introduction's cost without Chinese parts (true in this network); the cobot's Thai supplier is still in Model 2's plan; "one after another" for own-plant steps; rail missing in Figure C.1; W0 and W1 look the same in Table E.2 (W1 adds duties on goods from other countries); "published code" against "will be published"; 14 and 35 late scenarios against "only 5 and 10".
10. **No value was run between $279 and $730** in the late-cost sweep, so "at $730 and above" overstated what is known.

**Confidence:** High on items 2 to 10: each is a fact of the text or the code. One reader; the same model family as the first.

**What it means for the project:** wording and labels only; no model, data or result changed. The fixes are recorded under D-082 ("Second reader"), with what was left as is.

## A-021 · 2026-12-06 · Analysis: the three robots' trees and one part's landed cost for the talk page (D-083)
**Question:** what does Model 1's plan look like as an assembly tree for the cobot and the mobile robot, and what does one imported part cost once it reaches the plant?

**Method:** `report/talk/draw_talk_trees.py` solves Model 1 for the three orders of ten (the paper's deadlines and budgets) and walks each plan through the 5,000 fresh futures of the saved Model 2 runs (same seed). For each part that arrives at the plant it records the supplier, mode, quoted days and their percentiles. The landed cost combines the pass-1 run's `landed_cost.csv` with the model's duty rates for that route.

**Findings:**
1. **Humanoid:** identical to A-020: nine parts, every spread matching `talk-draws.json`.
2. **Cobot (day 78):** six parts at the plant, all by air or truck, and ready on day 61.5. With no rushing, the 10th-90th percentile is day 61.9 to 106.4. Its compute is built by AAEON (Taipei) from NVIDIA modules and PCBCart boards that the plan buys.
3. **Mobile robot (day 100):** eight parts, ready on day 93.6 (10th-90th percentile 93.9 to 171.6). The drive units and the welded frame (Yijin, Shenzhen) come by sea. The circuit boards are built in Thailand from GigaDevice and NCE Power chips.
4. **Rotary actuators, humanoid, per robot:** 14 units at $720, $10,080. Section 301 duties add 37.5% ($3,780): 25% on goods from China plus the forced-labor duty of 12.5%. Customs fees add $279: processing $34.92, harbor $12.60, broker $27.50, bond $103.95 and the container to the plant $100. Freight, insurance and capital in transit add $207. Landed at the plant: $14,346.
5. **Candidate supplier sites per part:** 2 to 12 across the three robots (12 for circuit boards).

**Confidence:** High: read from the same code, data and seeds as the paper's runs, with the ready days and the humanoid's spreads asserted.

**What it means for the project:** nothing changes in the models or the paper; the talk page gains the cobot and AMR trees and screen 2.1.

## A-022 · 2026-12-06 · Analysis: both plans for the cobot and the mobile robot, for the talk page's results screens (D-084)
**Question:** what do Model 1's and Model 2's plans look like for the collaborative arm and the mobile robot, at the paper's orders of ten?

**Method:** `report/talk/draw_talk_data.py --robot COB|AMR` re-solves each saved Model 2 run, asserts its objective, prices both plans in the same 5,000 fresh futures (the saved seed) and in each tariff outlook, and reads each plan's parts and quoted ready day. Model 1's schedule comes from the pass-1 runs' `timeline.csv` and `shipments.csv`.

**Findings:**
1. **Cobot (day 78, $250,000):** both models choose the same six suppliers for the parts that reach the plant, with the same routes, all by air or truck, ready on day 61.5. *(Corrected in A-024: one level down they differ. AAEON in Taipei builds the compute in both, but Model 2 has its ten circuit boards made by JLCPCB in Zhuhai, China, instead of PCBCart in Thailand. The first reading compared only the parts that reach the plant.)* At today's tariffs Model 1's plan costs $172,726 and Model 2's $172,857. Model 2 promises customs clearance before new duties on five imports, so its cost is $172,857 in every tariff outlook. Model 1's runs from $172,726 (no change) to $216,456 (escalation), under budget in all six. Over the 5,000 futures: Model 1 $181,125, Model 2 $179,818 (0.7% more for Model 1); late in 47.4% and 50.5% of futures.
2. **Mobile robot (day 100, $250,000):** Model 2 changes two of eight parts *(corrected in A-024: three; the compute's boards also move, from PCBWay in Shenzhen to PCBCart in Thailand)*. The battery moves from EVE (Huizhou) to BAK (Shenzhen). The circuit boards are bought finished from PCBCart (Thailand) instead of built there from chips the plan buys, which takes the compute's build from 78.1 days to 44. Model 2's quoted ready day is 69.9 against Model 1's 93.6. At today's tariffs: Model 1 $157,382, Model 2 $159,217. Across the six outlooks, Model 1 $157,382 to $173,194, Model 2 $159,217 to $161,570, both under budget. Over the futures: Model 1 $169,308, Model 2 $160,847 (5.3% more for Model 1); late in 55.7% and 14.1% of futures.
3. **Model 1's mobile-robot schedule:** the chips (GigaDevice, Beijing) set the ready day; they reach the Shenzhen board maker in 2 days by truck and the Thailand one in 3, so a schedule must use each route's own transit time to land on day 93.6.
4. **Humanoid:** unchanged; the redrawn per-future file matches the earlier one.

**Confidence:** High: same code, data and seeds as the paper's runs, with objectives, expected costs and ready days asserted.

**What it means for the project:** nothing changes in the models or the paper. The cobot shows that when the plans agree, Model 2's gain is in customs timing, not suppliers; the mobile robot shows the paper's 5.3% gap coming from speed bought cheaply.

## A-023 · 2026-12-06 · Analysis: what can go wrong, the cost of speed and the cost of a late day for the cobot and the mobile robot (D-085)
**Question:** how do the talk page's last humanoid-only screens (4.2, 7.1, 7.2) read for the other two robots?

**Method:** the redrawn per-future files (`draw_talk_data.py --robot COB|AMR`, same seeds as the paper), the cost-of-speed curves in `results/pass1/milestone1-cases/cases.json`, and the saved Model 2 late-cost sweeps in `results/pass2/sweeps/` (in sample, 100 futures).

**Findings:**
1. **Inputs on the slowest chains (5,000 futures, 100 shown):** the compute's flight from Taipei is as fast as Model 1's 5.5 days in 28 of 100. NVIDIA (SoC modules, cobot) is on time in 57% of futures and GigaDevice (chips, mobile robot) in 59%; when late, up to 118 and 140 days against quotes of 28 and 56. The mobile robot's drive units cross by sea in 33.5 days or less in 13 of 100.
2. **Ready day of Model 1's plan, nothing rushed:** cobot ready by day 78 in about half the futures (median day 79.5); mobile robot ready by day 100 in 33 of 100 (median day 109.9).
3. **Cost of speed (Model 1):** the cobot's fastest plan costs 5% more than its cheapest, the mobile robot's 15%. Meeting the deadline adds 2.3% (cobot, day 78) and 5.1% (mobile robot, day 100).
4. **Cost of a late day (Model 2):** the cobot's plan runs 42 days late on average at $5 per robot-day and about 7 to 8 days from $10 up. The mobile robot's runs 54 days late up to $10, then about 3 days. Neither returns to the cheapest plan as the price rises, unlike the humanoid's. Speed costs $2,900 and $5,600 per order at the base case, far below the late-cost caps of $60,000 and $52,500, so paying the cap never beats buying speed. The humanoid's speed costs $51,000 against a $150,000 cap that 9.4% of futures reach.

**Confidence:** High: read from the saved runs and the same code and seeds as the paper; the cobot's sweep has two points at $493 and $986 per robot-day that stopped at the time limit, and they do not change the reading.

**What it means for the project:** the cap's flip in 7.2 is a humanoid result, not a general one; the page now says so for the other two robots.

## A-024 · 2026-12-06 · Analysis: the three robots' results for the paper's appendix (D-086)
**Question:** which numbers does a per-robot appendix need, and do the cobot and mobile-robot plans differ where the talk page said they did?

**Method:** the saved Model 2 runs' `plan.json` (its `lanes` list every shipment, including those between suppliers), the pass-1 runs' `shipments.csv`, the per-future files from `draw_talk_data.py` (same seeds as the paper) and the saved late-cost sweeps. Each number in the new appendix was read from these files, not retyped from the page.

**Findings:**
1. **Where the plans differ, all shipments compared:** humanoid four of nine purchased parts (head camera, rotary actuators, linear actuators, battery). Cobot one of six: the compute's ten circuit boards, made by PCBCart in Thailand in Model 1 and by JLCPCB in Zhuhai in Model 2; AAEON in Taipei builds the compute in both. Mobile robot three of eight: the battery (EVE, Huizhou → BAK, Shenzhen), the circuit boards (PCBCart builds them from chips the plan buys → bought finished from PCBCart) and the compute's boards (PCBWay, Shenzhen → PCBCart, Thailand). Model 2's mobile-robot plan therefore drops PCBWay and both chip suppliers (GigaDevice and NCE Power).
2. **Correction to A-022 and D-084:** the talk page and A-022 said the cobot's two plans were the same and that the mobile robot's differed in two parts. Both compared only the parts that reach the plant. The page's 6.1 and 6.2 now name the board suppliers inside the compute.
3. **Cost by tariff state, before expediting and lateness:** Model 1 rises with the state for every robot and crosses its budget only for the humanoid. Model 2's cobot plan is $172,857 in all six states: each import from China and Thailand is promised to clear customs before that import's duty rises. Model 2's mobile-robot plan varies by 1.5% ($159,217 to $161,570).
4. **What sets Model 1's ready day (nominal):** humanoid day 142.5 (1.5 days of slack; Orbbec head camera, 126 days), cobot day 61.5 (16.5; NVIDIA SoC modules, 28 days, then the compute in Taipei), mobile robot day 93.6 (6.4; GigaDevice chips, 56 days, then boards in Shenzhen and the compute in Taipei). Those suppliers are on time in 59.8%, 56.5% and 59.4% of the 5,000 fresh futures. With nothing rushed, Model 1's robots are ready by the deadline in 8.4%, 47.6% and 33.2% of futures; Model 2's mobile-robot plan (quoted day 69.9) in 72.2%.
5. **Cost of a late day:** the cheapest plan at $5 per robot-day (cobot, 42 days late) and up to $10 (mobile robot, 54 days late); from $10 and $10.70 Model 2 buys speed and keeps it at every higher value tested; at the base values, $97 and $66, it is 7 and 3 days late. The speed costs $2,900 and $5,600 against ceilings of $60,000 and $52,500 (humanoid $51,000 against $150,000).
6. **Dropped from the paper:** "the cobot and AMR plans change their up-front cost by at most 1.2%" in Appendix G came from three anchor points of the sweep, not the whole sweep; it is replaced by a pointer to the new appendix.

**Confidence:** High: read from saved runs with the paper's seeds; objectives and expected costs were asserted when the per-future files were drawn.

**What it means for the project:** no model or result changes. The paper gains a per-robot appendix, and two talk-page statements about the cobot and the mobile robot are corrected.
