# Bill of materials (BOM) for the 3 robot types

Research date: 2 December 2026. Scope: T1 modules → T2 sub-assemblies → T3 components, with quantities per robot, unit costs or cost shares, and material content (T4/T5) where sources give it. Supplier companies, material producers and shipping lanes are covered by other researchers and are not covered here.

## Read this first

- **Exchange rate.** Chinese prices (RMB) are converted at **7.1 CNY per US$**, the rate humanoid.guide uses. Converted values are mine and are marked "≈".
- **Source tags.** `[S#]` refers to the numbered list in [Sources](#sources). Each source carries its date.
- **Estimates.** Anything I worked out myself is marked **(estimate)** or "derived". Everything else is quoted from a source.
- **"Search excerpt".** A few figures appeared only in a search-engine summary. I could not open the page behind them. They are marked "(search excerpt)". Treat them as leads, not facts.
- **Search budget ran out.** The shared web-search budget for this session (200 calls, shared by all agents) ran out partway through the cobot section. After that I could only open pages I already knew the address of. So the **cobot and AMR cost lines are thin**. Counts and battery specs for those robots come from first-party datasheets and are solid.
- **Primary analyst reports were mostly not readable.** The Morgan Stanley, Goldman Sachs and McKinsey originals timed out, were blocked, or were PDFs I could not read. Their figures here come through secondary write-ups. The one primary analyst report I could read is the BofA Institute's *Physical AI, part 2* (March 2026). See [Couldn't access](#couldnt-access).

---

## 1. Humanoid

**Reference design.** A full-size bipedal humanoid of the Tesla Optimus Gen 2/V3 class: 28 body actuators (14 rotary + 14 linear), 2 dexterous hands and a 2.3 kWh battery. Optimus is the reference because it has the most published BOM work. A low-cost Chinese reference (Unitree G1) is given in the notes as the other end of the range.

### 1.1 Total BOM (US$)

| Estimate | China-sourced | Non-China-sourced | Year / basis | Source |
|---|---|---|---|---|
| Morgan Stanley, Optimus Gen 2 | ~$46,000 | ~$131,000 (about 2.8×) | 2025 (Robot Almanac Vol. 3) | [S2], [S3] |
| Of which actuators | ~$22,000 | ~$58,000 | 2025 | [S3] (search excerpt) |
| Of which chips and software | ~$3,000 | ~$7,000 | 2025 | [S3] (search excerpt) |
| Morgan Stanley, Optimus Gen 2-class (module table) | ~$55,000 (sourcing mix not stated) | — | 2026 | [S1] |
| BofA Institute, China-built humanoid | $35,000 | — | 2025; falls below $17,000 by 2030 | [S4] |
| BofA Institute, pilot-stage builds | $90,000–100,000 per unit | — | 2026 | [S4] |
| Goldman Sachs, manufacturing cost | $30,000–150,000 | — | Feb 2024 (old) | [S9] |
| McKinsey, typical humanoid BOM | $30,000–150,000 | — | 2025–26 (secondary) | search excerpt |
| China Robotics Insider, full-size humanoid | $15,000–40,000 | — | Sep 2026, low volume | [S7] |
| LeJu Kuavo (IPO prospectus): direct materials / total unit cost | $19,587 / $24,825 | — | FY2025, audited | [S8] |
| 36Kr / BT财经, Optimus | ~$43,000 small batch; target under $20,000 | — | Apr 2026 | [S12] |
| Counterpoint, Optimus V3 manufacturing cost | above $60,000 at under 10k units | — | H2 2026 | search excerpt (optimusoptimist.ai) |
| Unitree G1 Basic (Zhongyou Securities teardown) | RMB 41,574 ≈ $5,855 | — | Jul 2026 | [S15] |
| Unitree G1 EDU (SemiAnalysis) | $8,976 | — | Jun 2026 | [S17] |

**What I'd use.** Use the Morgan Stanley pair, **$46k China-sourced vs $131k non-China**, as the base case. It is the only source that gives both supply chains for the same robot, and its actuator line ($22k vs $58k) agrees with the unit prices in §1.3. For a 2026 low case on the China chain, use **$20k–35k** (LeJu FY2025 direct materials; BofA 2025). The G1 (~$6k–9k) is a smaller robot with 23 cheaper joints and no dexterous hands. Don't use it for a full-size humanoid.

**Anything newer?** No newer paired China / non-China figure turned up from Sep–Nov 2026. Recent sources report falling Chinese part prices instead. Frameless motors fell from RMB 2,000 to ~500 and same-spec reducers from RMB 1,280 to RMB 410 (Tonghuashun, Sep 2026) [S6]. Laifual's harmonic reducer ASP fell from RMB 802 (2023) to RMB 573 (2025) [S6]. One joint-module maker expects about 10% lower module costs in 2026 [S8]. These declines point toward the low case for China-sourced builds.

### 1.2 Cost shares by sub-system (for allocating the total)

| Sub-system | BofA 2030 projection [S4] | China Robotics Insider 2026 [S7] | Other |
|---|---|---|---|
| Linear actuators | 27% | 15–22% | Western Securities on Optimus: 28.9% [S25] |
| Rotary actuators | 24% | 20–28% | Western Securities: 19.9% [S25] |
| Dexterous hands | 19% | 10–18% | 20–25% (Tonghuashun) [S6]; ~17% (Morgan Stanley) [S1] |
| Control / compute | 10% | 5–9% | — |
| Vision and other sensors | 4% | 8–14% (includes F/T, tactile and IMU) | — |
| Energy (battery) | 4% | 3–6% | Morgan Stanley: $0.3k of ~$55k ≈ 0.5% [S1] |
| Structure, skin, bearings | in "Others" 12% | 8–12% | Structural parts 10% (X.PIN) [S5] |
| Cabling, fasteners, assembly | in "Others" | 5–8% | — |

Total actuator share: about 56% (Morgan Stanley) [S1]; 40–60% (McKinsey, secondary) [S9]; 48.8% (Western Securities) [S25]. A different cut by component (X.PIN, China, 2026): precision reducers 21%, motors 19%, lead/roller screws 19%, sensors 14%, controllers 12%, structural parts 10%, other 5% [S5].

### 1.3 Humanoid BOM table

| Tier | Part | Part ID | Qty per robot | Unit cost or cost share (US$, year) | Notes | Source |
|---|---|---|---|---|---|---|
| T1 | Head (vision housing) | HUM-HEAD | 1 | $2.1k; 3.8% of ~$55k (2026) | Morgan Stanley module table. | [S1] |
| T1 | Torso: waist + pelvis (holds battery and compute) | HUM-TORSO | 1 | $7.8k; 14.2% (2026). Battery pack $0.3k and "other" $0.5k listed separately | Figure 03's battery enclosure is a structural member of the torso. | [S1], [S20] |
| T1 | Arm (shoulder, upper arm, elbow, forearm) | HUM-ARM | 2 | $8.0k for both arms: shoulder 2.1 + upper arm 1.1 + elbow 2.6 + forearm 2.2 (2026) | The source gives whole-robot rows, not per side. In Optimus V3 the forearm also holds the hand actuators. | [S1] |
| T1 | Hand module | HUM-HAND | 2 | $9.5k for both; 17.2% (2026) | Largest single line in the Morgan Stanley table. | [S1], [S23] |
| T1 | Leg (thigh, calf, foot) | HUM-LEG | 2 | $21.3k for both: thigh 7.3 + calf 7.3 + feet 6.7; 38.6% (2026) | Module rows sum to $49.5k, not the $55k headline. The source does not explain the gap. | [S1] |
| T2 | Rotary joint actuator (frameless motor + harmonic reducer + torque sensor + encoders + bearing + driver) | ACT-ROT | 14 (Optimus). BofA reference design: 16. Unitree G1: 23 (all quasi-direct-drive planetary joints) | China module RMB 4,000–8,000 ≈ $563–1,127; imported RMB 8,000–18,000 ≈ $1,127–2,535 (2026). Tuopu Optimus rotary actuator above ¥10,000 ≈ $1,408. Internal split: harmonic reducer 36%, torque sensor 30%, frameless motor 13.5%, rest ~20% | Typical placement: shoulders, upper-arm rotation, wrists, waist, hip rotation. Optimus joint-by-joint mapping not found. | [S7], [S11], [S10], [S2] |
| T2 | Linear joint actuator (frameless motor + planetary roller screw + force sensor + bearings) | ACT-LIN | 14 (Optimus; 12–16 across sources) | China RMB 3,500–7,000 ≈ $493–986; imported RMB 7,000–15,000 ≈ $986–2,113 (2026). Tesla order estimate $950–1,200 each (Sanhua $685M order, Oct 2025). Internal split: roller screw 64%, force sensor 16%, frameless motor 7% | Typical placement: knees, elbows, ankles, sometimes hip flexion. | [S7], [S11], [S10] |
| T2 | Dexterous hand | HAND | 2 | Morgan Stanley $4.75k each (2026). Chinese pair $3,370 (LeJu FY2025). ¥15,000–20,000 ≈ $2,113–2,817 each (Jul 2026). Shelf prices $4,500 (Inspire RH56H1) to $27,000 (Unitree Dex5-1P) | Actuators per hand: 6 (Inspire RH56 class, 6 actuated DoF over 12 joints). Optimus V3 patents show 25 per forearm/hand (22 DoF), but one blog says Musk dropped that design (unconfirmed). Walker S2: 11 DoF. | [S1], [S8], [S24], [S23], [S11] |
| T2 | Battery pack | BATT-PACK | 1 | $0.3k (Morgan Stanley, 2026) → ≈ $130/kWh (derived). Share 3–6% [S7]; 4% [S4] | **2.3 kWh, 52 V** (Optimus, AI Day 2022). Figure 03: 2.3 kWh, ~5 h, 2 kW charging. Unitree H1: 0.864 kWh (15 Ah, 67.2 V max). Unitree G1: 9 Ah. Walker S2: 48 V LFP, swappable in ~3 min. | [S1], [S19], [S20], [S18], [S38] |
| T2 | Compute unit | COMPUTE | 1 | Chips + software $3k China / $7k non-China (Morgan Stanley 2025). NVIDIA Jetson T5000 $2,999 at 1,000 units (Aug 2025). Share 10% [S4]; 5–9% [S7] | Optimus uses Tesla's own chip. Atlas and Digit (next gen) adopt Jetson Thor. Unitree H1: Intel Core i5/i7, optional Orin NX. | [S3], [S21], [S18] |
| T2 | Vision / sensor head | SENSOR-HEAD | 1 | Part of the $2.1k head module (2026). Vision and sensors 4% (BofA 2030) | Cameras plus IMU; lidar on some designs. See T3 rows. | [S1], [S4] |
| T2 | Wiring harness | HARNESS | 1 | Not priced separately. Cabling, fasteners, assembly and test 5–8% | — | [S7] |
| T2 | Frame / structure / skin | FRAME | 1 | 8–12% incl. bearings [S7]; structural parts 10% [S5] | Aluminum frame; see T4 rows. | [S7], [S5] |
| T3 | Frameless torque motor | MOTOR-FL | 28 (1 per body actuator) | China ~RMB 500 ≈ $70 (2026), down from RMB 2,000 (2023). Imported price not found. ~16% of component value | Chinese localization rose from 23.1% to 69.5%. | [S6], [S25], [S5] |
| T3 | Coreless (hollow-cup) micro motor | MOTOR-CL | 12 (6 per hand, Inspire class); up to 50 (V3 patent design) | Aoyi ¥100 ≈ $14; Moons' ¥1,200–2,300 ≈ $169–324; Maxon/Faulhaber ¥4,000+ ≈ $563+ (2026). Nimotion: ~RMB 800 ≈ $113 each, ~RMB 9,600 per robot | Counts conflict: "~20 per robot" [S12] vs "~20 per hand" [S26]. | [S25], [S6], [S12], [S26] |
| T3 | Harmonic (strain-wave) reducer | RED-HARM | 14 (one per rotary joint; 12–17 across sources) | Laifual ASP RMB 573 ≈ $81 (2025). Green Harmonic ASP RMB 1,100 ≈ $155 (2024, Bernstein). Mid-torque units: Chinese $350–1,100 vs Japanese $800–2,500 (2025). High-end $800–1,500 | Chinese units cost 40–60% of Harmonic Drive equivalents. | [S6], [S5], [S27], [S12] |
| T3 | Planetary gearbox | RED-PLAN | 0–15 in Optimus-class (design dependent); 23 in Unitree G1 (two-stage planetary in every joint) | About 1/5 of a harmonic reducer's cost. Absolute price not found | Quasi-direct-drive planetary joints are up to 80% cheaper than harmonic joints [S17]. | [S25], [S15], [S17] |
| T3 | RV / cycloidal reducer | RED-RV | 0 (Optimus, Unitree); a few in Agility Digit (cycloidal actuators in hips and knees) | Chinese cycloidal $400–1,800 (2025) | Digit detail is from a search excerpt (The Robot Report). | [S27] |
| T3 | Planetary roller screw | SCREW-PR | 14 (Optimus; 12–16) | Western initial supply $1,350–2,700 each. Chinese ~RMB 2,000 ≈ $282 (Jan 2026). Wuzhou about half of Rollvis's price | Chinese localization of roller screws is under 10% [S24]. | [S10], [S26], [S24] |
| T3 | Ball / lead screw (micro, hands) | SCREW-BALL | Not found. **(estimate)** 0–12: one per linear finger actuator if the hand uses linear drives | Ball screw RMB 200–600 ≈ $28–85 (Jan 2026) | — | [S10] |
| T3 | Bearings (crossed-roller and others) | BEARING | ~72 | Not found | Crossed-roller bearings at joint outputs (Unitree H1). | [S7], [S18] |
| T3 | Encoder | ENCODER | **(estimate)** ~42: 2 per rotary joint (28) + 1 per linear joint (14) | Not found. Encoders + bearings + housing ≈ 20% of a premium rotary actuator | "Dual encoders per rotary joint" [S5]. | [S5], [S11] |
| T3 | Joint torque / force sensor | TORQUE-SENS | 14 torque sensors (rotary) + 14 force sensors (linear) | 30% of rotary actuator cost; 16% of linear actuator cost. **(estimate)** ≈ $170–340 per rotary torque sensor at Chinese module prices | Harmonic-reducer joints need extra torque sensing [S25]. | [S10], [S11] |
| T3 | 6-axis force/torque sensor | FT-SENS | 2–4 (wrists and ankles) | ¥5,000–30,000 ≈ $704–4,225 (2026). Chinese units at 30–50% of an ATI equivalent | Bosson market report: 2024 average $6,182 (search excerpt). | [S5], [S7] |
| T3 | Servo driver board | DRIVER | 1 per joint: 28 body + hand drivers | LeJu: ~$46 per module (2025). Drivers = 29.5% of joint-module spend | Module + driver per axis fell from $433 (2023) to $202 (2025) at LeJu. | [S8] |
| T3 | Camera (RGB / stereo / depth) | CAMERA | 2–8. Optimus ~8 (unverified). Figure 03: head cameras + 1 palm camera per hand. Digit: 4 depth cameras (secondary). G1: 1 RealSense D435i. **Use 6 (estimate)** | G1's D435i ≈ RMB 1,869 ≈ $263 (search excerpt) | Optimus and Figure are vision-only. | [S20], [S15] |
| T3 | Lidar | LIDAR | 0 (Optimus, Figure) or 1 (Unitree G1/H1: Livox MID-360) | MID-360 ≈ RMB 3,840 ≈ $541 (search excerpt) | — | [S15], [S18] |
| T3 | IMU | IMU | 1+ | ~$50 (2025, generic) | — | [S28] |
| T3 | Tactile sensor | TACTILE | ~10 (about one per finger) | Not found. Tactile options add ~10–29% to hand shelf prices | Walker S2 has force and tactile sensors in each hand. | [S2], [S23], [S38] |
| T3 | Compute SoC module | SOC | 1 | Jetson T5000 $2,999 (1k units, 2025). Unitree G1: Rockchip RK3588S | — | [S21], [S15] |
| T3 | Battery management system | BMS | 1 | Not found | — | — |
| T3 | Structural parts | STRUCT | 1 set | In FRAME share above | — | [S7] |
| T4 | NdFeB magnet | MAGNET | **2–4.5 kg per robot**. ~3.5 kg for Optimus. ~4 kg (Adamas) | — | Contains 0.57–1.3 kg NdPr and 35–79 g Dy. 40+ magnet motors per Optimus. **Use 3.5 kg.** | [S13], [S11], [S26] |
| T4 | Aluminum alloy | AL-ALLOY | 17–25 kg (structural frame) | — | Robots weigh 50–90 kg. Unitree H1 is ~47 kg. | [S14], [S18] |
| T4 | Copper (magnet wire + wiring) | CU-WIRE | 4–8 kg | — | — | [S14] |
| T4 | Li-ion cells | CELL | 2.3 kWh (Optimus, Figure 03) | — | Cell format and count unverified. One Chinese article cites 63 cells; this doesn't fit a 52 V series string cleanly (my check). Atlas reportedly uses 46-series cylindrical ternary cells (unconfirmed). | [S19] |
| T5 | Battery metals (Li, Ni, Co) | — | 4–8 kg combined | — | — | [S14] |
| T5 | Rare-earth elements | — | 1–2 kg (magnet rare-earth content) | — | Sintered NdFeB is ~30% rare earths, 69% iron, 1% boron [S13]. | [S14], [S13] |
| T4 | Gear/bearing steel, electrical steel, chips, power semis | GEAR-STEEL, ESTEEL, CHIP, POWER-SEMI | Not found | — | — | — |

### 1.4 Confidence: **medium**

- Counts for body actuators (28 = 14 + 14), roller screws (~14), harmonic reducers (~14) and battery (2.3 kWh) agree across many sources. Hand actuator count is **unsettled**: 6 to 25 per hand.
- Costs come mostly from secondary write-ups of analyst estimates. The primary Morgan Stanley reports could not be opened. Chinese part prices are falling fast (30–75% in 2–3 years), so 2025 numbers are already high for China-sourced builds.

---

## 2. Collaborative robot arm (cobot)

**Reference design.** A 6-axis cobot of the UR5e / UR10e / FANUC CRX-10iA class. The UR5e has a 5 kg payload, 850 mm reach and 6 rotating joints, and weighs 20.6 kg. The CRX-10iA has a 10 kg payload, 1,249 mm reach and 6 axes, and weighs 39–40 kg. Cobots run on mains power, so there is no battery.

### 2.1 Total BOM (US$)

**No cobot BOM total was found** in any source I could open. JAKA, AUBO, Elite and Dobot prospectus cost tables would be the right sources, but I could not find them before the search budget ran out.

**Estimate (mine, low confidence).** I build it up from the joint modules.
- 6 joint modules × $563–1,127 (Chinese) = **$3.4k–6.8k**. 6 × $1,127–2,535 (imported) = **$6.8k–15.2k**. Unit prices from [S7].
- Reducers are 15–25% of a robot's BOM [S27]. A harmonic reducer is roughly 36–50% of a joint module (36% in a torque-sensing joint [S10]; a cobot joint without a torque sensor puts more weight on the reducer). So joint modules are roughly 30–70% of the cobot BOM, and I use 50–65%.
- Result: about **$5k–13k China-sourced** and **$10k–30k non-China-sourced**. The ratio is about 2×, close to the humanoid's 2.8×.

### 2.2 Cost shares

| Split | Value | Year | Source |
|---|---|---|---|
| Reducers, share of robot BOM | 15–25% | 2026 | [S27] |
| Industrial robot arm (not cobot-specific): reducers / servo system / controller / body and assembly | 35% / 20% / 15% / 30% | Dec 2025 | [S28] |
| Upstream core parts (reducer, servo, controller), share of industrial robot value | ~70% | 2026 | search excerpt (ifeng) |
| Cobot joint module, Qianzhan (old): controller 57%, reducer 19%, driver 8%, motor 7%, sensors 7%, brake 2% | assumes RMB 15,000 per module | May 2020 | [S29]. **Low confidence:** a 57% controller share does not fit a joint module. This is probably a whole-robot split, mislabelled. |

### 2.3 Cobot BOM table

| Tier | Part | Part ID | Qty per robot | Unit cost or cost share (US$, year) | Notes | Source |
|---|---|---|---|---|---|---|
| T1 | Arm (6 joints + links + base) | COB-ARM | 1 | Not found | UR5e 20.6 kg incl. cable. UR10e 33.5 kg (search excerpt; column labels inferred). CRX-10iA 39–40 kg. CRX is IP67 and rated "8 years zero maintenance". | [S30], [S31] |
| T1 | Controller (control box) | COB-CTRL | 1 | Not found. Controller ~15% of an industrial arm's cost | UR control box: 12 kg, IP44, 1,500 W supply (search excerpt). FANUC R-30iB Mini Plus is under 20 kg (search excerpt). | [S28] |
| T1 | Teach pendant | COB-PENDANT | 1 | Not found | UR: 12-inch touchscreen with 3-position enabling device. | [S30] |
| T1 | Tool flange / wrist | COB-WRIST | 1 | Not found | UR e-Series has a built-in F/T sensor at the flange; tool I/O 12/24 V. | [S30] |
| T2 | Integrated joint module (frameless motor + harmonic reducer + encoders + brake + driver) | ACT-ROT | 6 | Chinese RMB 4,000–8,000 ≈ $563–1,127; imported RMB 8,000–18,000 ≈ $1,127–2,535 (2026). Zhongda Leader eRob $700–1,050. ZeroErr eRob 80T retail from $1,440. Qianzhan assumed RMB 15,000 ≈ $2,113 (2020) | Joints come in 2–3 sizes (large at base and shoulder, small at the wrist). Size split not sourced. The prices are humanoid/robot joint-module prices; the cobot joint is the same product class. | [S7], [S8], [S29] |
| T2 | Controller compute + safety electronics | COMPUTE | 1 | Not found | Sits in the control box. | — |
| T2 | 6-axis F/T sensor at tool flange | FT-SENS | 1 (UR e-Series); 0 on designs that sense force in the joints | Not found for the built-in unit. Comparable: ¥5,000–30,000 ≈ $704–4,225 | UR5e: ±50 N force, ±10 Nm torque range. | [S30], [S5] |
| T2 | Wiring harness (through-joint cabling) | HARNESS | 1 | Not found | — | — |
| T2 | Links, base, covers | FRAME | 1 set | Not found. Body and assembly ~30% of an industrial arm | Example 6-axis cobot: cast-aluminum links (1.4 kg per link) cut robot mass from 42 kg to 25 kg and saved $335 per robot. | [S28] |
| T3 | Frameless (hollow) torque motor | MOTOR-FL | 6 | China ~$70 for humanoid-size units (2026); cobot base joints use larger motors, so higher **(estimate)**. Imported frameless motors cost 2–3× a servo motor of the same power | Cobots use hollow torque motors, not standard AC servos. | [S6], [S29] |
| T3 | Harmonic reducer | RED-HARM | 6 (harmonic on all cobot axes) | Mid-torque (50–200 Nm): Chinese $350–1,100; Japanese $800–2,500 (2025) | Industrial arms of 10–30 kg use RV on J1–J2; cobots don't. | [S27] |
| T3 | RV reducer | RED-RV | 0 | — | — | [S27] |
| T3 | Joint brake (new ID) | BRAKE | 6 | ~2% of joint module cost (2020) | — | [S29] |
| T3 | Encoder | ENCODER | **(estimate)** 12: 2 per joint (motor side and output side) | Not found | Based on the dual-encoder practice in integrated rotary joints [S5]. Not confirmed for UR or FANUC. | [S5] |
| T3 | Joint torque sensor | TORQUE-SENS | 0 (UR: flange F/T + motor current). 6 in joint-torque designs (e.g. Doosan M-series; not verified this session). FANUC CRX: "built-in force sensing", per-joint sensors not confirmed | Sensors ~7% of joint module cost (2020) | Choose by reference model. **Use 0 for a UR-type cobot.** | [S31], [S29] |
| T3 | Servo driver board | DRIVER | 6 (in each joint) | ~8% of joint module cost (2020). LeJu humanoid driver ~$46 (2025) | — | [S29], [S8] |
| T3 | Bearings (crossed-roller at joint output + motor bearings) | BEARING | **(estimate)** ≥6 crossed-roller | Not found | — | — |
| T3 | Controller board + SoC | PCBA / SOC | 1+ | Not found | — | — |
| T3 | Structure (links, castings) | STRUCT | 1 set | ~$45 saving per topology-optimized link (example) | — | [S28] |
| T4 | Aluminum, plastic, steel | AL-ALLOY | Not found as kg. **(estimate)** aluminum is most of the 20.6–40 kg arm mass | — | UR lists materials as "aluminum, plastic, steel". | [S30] |
| T4 | NdFeB magnet | MAGNET | Not found. **(estimate)** 0.4–0.9 kg: 6 motors × 0.07–0.15 kg, scaled from the humanoid average of ~0.07–0.11 kg per motor | — | — | [S13] |
| T4 | Li-ion cells | CELL | 0 (mains powered) | — | — | — |

### 2.4 Confidence: **counts high, costs low**

- Joint count (6) comes from first-party datasheets. Harmonic reducers on all axes comes from a 2026 trade source.
- No cobot-specific BOM or cost split from 2025–26 was found. Joint-module prices are borrowed from humanoid/robot joint-module sources. The total is my estimate.

---

## 3. Autonomous mobile robot (AMR)

**Reference design.** A warehouse/factory AMR with differential drive, OTTO 600 / MiR250 class (250–600 kg payload). OTTO 600 is the baseline because its first-party spec page lists battery, sensors and compute. Locus Origin (36 kg payload picking AMR) and OTTO 1500 (heavy) bound the range.

### 3.1 Specs from first-party datasheets

| Model | Payload | Robot mass | Battery | Safety lidars | 3D cameras | Other sensors | Compute | Source |
|---|---|---|---|---|---|---|---|---|
| OTTO 100 V2.5 | 150 kg | 107 kg | LFP, 26.4 V, 35 Ah ≈ **0.92 kWh** (derived); 6.3 kg module | 1 | 1 front + rear ToF | Inductive cart sensor | Not stated | [S33] |
| OTTO 600 | 600 kg | 250 kg | LFP, 51.2 V, 21 Ah ≈ **1.08 kWh** (derived) | 2 | 2 front | 6-axis IMU | Fanless embedded computer | [S34] |
| OTTO 1500 V2 | 1,500 kg | 627 kg | LFP, 51.2 V, 80 Ah ≈ **4.1 kWh** (derived), 2S4P; drive 8,760 W continuous | 2 | 4 | 6-axis IMU | Military-spec computer with GPU | [S35] |
| MiR250 | 250 kg | 94 kg | Li-ion (kWh not listed); 35 A charging; ≥3,000 cycles; 13–17.5 h runtime | 2 SICK nanoScan3 | 2 | 8 proximity sensors | Not stated | [S32] |
| Locus Origin | 36 kg | Not stated | Not stated; 14 h runtime, ~50 min charge | Not stated | Camera-based navigation | — | iPad interface | [S36] |
| Locus Vector | 272 kg | Not stated | Not stated; 14 h, ~50 min charge | — | — | — | — | [S37] |

All OTTO models use **differential drive** (OTTO 600 and 1500 add passive rocker suspension). So there are **2 driven wheels per robot** (derived).

### 3.2 Total BOM (US$)

**No AMR BOM total or China vs non-China split was found.** Geek+ (HKEX) and Hai Robotics filings, or Interact Analysis, would be the next places to look.

**Estimate (mine, low confidence).**
- Priced perception and compute parts: 2 lidars × $500–541, 2–4 cameras × $150–263, IMU $50 and compute ~$500. Total ≈ **$1.9k–2.7k**.
- Navigation is ~40% of mobile robot cost [S28]. That gives a total of about **$5k–7k** with generic, China-type parts.
- Safety-rated scanners (e.g. SICK nanoScan3) cost more than generic lidar, but I found no price. So the real total for a Western AMR is likely higher.
- No non-China figure exists. If the model needs one, apply the humanoid ratio of ~2.8× **as a placeholder only**.

### 3.3 AMR BOM table (baseline OTTO 600 / MiR250 class)

| Tier | Part | Part ID | Qty per robot | Unit cost or cost share (US$, year) | Notes | Source |
|---|---|---|---|---|---|---|
| T1 | Base (chassis + drive + suspension) | AMR-BASE | 1 | Not found | Differential drive, passive rocker suspension (OTTO 600). | [S34] |
| T1 | Sensor mast / sensor suite | AMR-MAST | 1 | Navigation ~40% of mobile robot cost (2025) | Low-deck AMRs carry the sensors in the base. Picking AMRs (Locus) use a mast. | [S28], [S36] |
| T1 | Power module | AMR-POWER | 1 | Not found | Battery + charging contacts. Swappable on MiR250. | [S32] |
| T1 | Controller | AMR-CTRL | 1 | Not found | Embedded computer + safety controller. | [S34] |
| T1 | Top module (lift, conveyor, tote rack) | AMR-TOP | 1 | Not found | Varies by use. Locus Origin: tote rack + iPad. | [S36] |
| T2 | Drive unit (motor + gearbox + encoder + brake + wheel) | DRIVE-UNIT | 2 (derived from differential drive) | Not found. At Youibot (wheeled robots) the drivetrain was 33.7%, then 43.8%, then 50.2% of hardware cost over three years | The later Youibot years include humanoids, so use the 33.7% figure for wheeled robots. | [S33]–[S35], [S8] |
| T2 | Battery pack | BATT-PACK | 1 | Not found. **(estimate)** If priced like the humanoid pack (~$130/kWh), ~$140 for 1.08 kWh. Small LFP packs with BMS and enclosure likely cost more | 0.92–4.1 kWh, all LFP at OTTO. **Use 1.08 kWh (OTTO 600).** | [S34], [S1] |
| T2 | Compute unit | COMPUTE | 1 | NVIDIA Jetson Orin ~$500 (2024) | OTTO 1500 has a dedicated GPU. | [S28], [S35] |
| T2 | Sensor head / perception suite | SENSOR-HEAD | 1 | See T3 rows | — | — |
| T2 | Wiring harness | HARNESS | 1 | Not found | — | — |
| T2 | Frame / chassis | FRAME | 1 | Not found | — | — |
| T3 | Wheel drive motor (BLDC/PMSM; new ID) | MOTOR-DRV | 2 | Not found | One per drive unit (derived). | — |
| T3 | Planetary gearbox | RED-PLAN | **(estimate)** 2 | Not found | One per drive wheel; common design, not verified. | — |
| T3 | Encoder | ENCODER | **(estimate)** 2 | Not found | — | — |
| T3 | Brake | BRAKE | **(estimate)** 2 | Not found | — | — |
| T3 | Wheels (drive) + casters (new ID CASTER) | WHEEL / CASTER | 2 drive + **(estimate)** 4 casters | Not found | Caster count not listed in any datasheet. | — |
| T3 | Safety-rated 2D lidar scanner | LIDAR | 2 (OTTO 600, OTTO 1500, MiR250); 1 (OTTO 100) | Safety-scanner price not found. Generic lidar ~$500 (2025). Livox MID-360 ≈ $541 (search excerpt) | MiR250 uses SICK nanoScan3. OTTO lists ISO 3691-4 and RIA R15.08-1 compliance. | [S32]–[S35], [S28] |
| T3 | 3D / depth camera | CAMERA | 2 (OTTO 600, MiR250); 4 (OTTO 1500); 1 + rear ToF (OTTO 100) | HD camera ~$150 (2025); industrial cameras under $200. RealSense D435i ≈ $263 (search excerpt) | — | [S28], [S15] |
| T3 | IMU | IMU | 1 (6-axis) | ~$50 (2025) | — | [S34], [S28] |
| T3 | Proximity sensors (new ID) | PROX-SENS | 8 (MiR250) | Not found | Sensor technology not stated. | [S32] |
| T3 | Motor driver board | DRIVER | **(estimate)** 2 | Not found | — | — |
| T3 | Compute SoC | SOC | 1 | ~$500 (Orin-class, 2024) | — | [S28] |
| T3 | BMS | BMS | 1 | Not found | — | — |
| T4 | LFP cells | CELL | OTTO 600: 16 in series at 51.2 V (derived from 3.2 V LFP nominal). Parallel count not stated | Not found | OTTO 100: 8 in series (26.4 V; derived). OTTO 1500: 16 in series. | [S33]–[S35] |
| T4 | NdFeB, aluminum, steel, copper | MAGNET etc. | Not found | — | Chassis mass 94–250 kg for the baseline class. | [S32], [S34] |

### 3.4 Confidence: **counts and battery medium-high; costs low**

- Battery, sensor counts and drive layout are first-party (OTTO docs, MiR spec page).
- Drive-unit internals (gearbox, brake, casters) are my estimates.
- Almost no AMR part prices or totals were found. The sensor prices are generic 2025 figures, not safety-rated parts.

---

## 4. Shared parts across the three robots

**The same kind of part in all three:**
- **Permanent-magnet motors and NdFeB magnets.** Frameless torque motors in the humanoid (28) and cobot (6); wheel drive motors in the AMR (2). All draw on the same NdFeB → rare-earth chain.
- **Encoders and servo driver boards.** One or more per motor in every robot. Drivers share power semiconductors (MOSFET/IGBT/GaN class; not researched here).
- **Compute SoC and controller boards.** Jetson-class modules appear in humanoids (Atlas, next-gen Digit, Unitree H1 option) and AMRs (Orin). Cobots use a controller PC in the control box.
- **Harness, PCBAs, aluminum structure.** In all three.

**Shared by two of the three:**
- **Harmonic reducers:** humanoid (~14, smaller sizes) and cobot (6, mid-torque 50–200 Nm). Same suppliers (Harmonic Drive, Leaderdrive, Laifual, Green Harmonic), different sizes.
- **Integrated rotary joint modules:** humanoid and cobot. The same Chinese module makers (e.g. Zhongda Leader eRob) sell into both.
- **6-axis F/T sensors:** humanoid (2–4, wrists and ankles) and cobot (1 at the flange on UR e-Series).
- **Li-ion battery packs, BMS and cells:** humanoid (~2.3 kWh) and AMR (~1–4 kWh). Chemistry differs: the OTTO AMRs use **LFP**. Humanoids use high-energy cells; Atlas reportedly uses a ternary (NMC-type) cell, and Optimus's chemistry is unconfirmed.
- **Cameras, IMU, lidar:** humanoid and AMR. Depth cameras (RealSense class) and Livox-type lidar appear in both. AMRs need **safety-rated** 2D scanners, which humanoids don't use.
- **Brakes:** cobot (6) and AMR (2, estimate). Humanoids mostly do without (not confirmed).

**Distinct to one robot:**
- **Humanoid only:** planetary roller screws (~14), dexterous hands, coreless micro motors (12–50), tactile sensors (~10), linear actuators with force sensors.
- **Cobot only:** control box and teach pendant. No battery.
- **AMR only:** drive units, wheels and casters, safety lidar scanners, proximity sensors, top modules (lift or conveyor).

**For the network model:** the biggest shared supply risks are NdFeB magnets (all three robots), harmonic reducers (humanoid + cobot) and cells (humanoid + AMR). Roller screws are humanoid-only and have the lowest Chinese localization (under 10%) [S24].

---

## 5. Recommended model inputs (summary)

| Robot | Key counts | BOM China-sourced | BOM non-China | Material content |
|---|---|---|---|---|
| Humanoid | 14 ACT-ROT, 14 ACT-LIN, 2 HAND, 28 MOTOR-FL, 14 RED-HARM, 14 SCREW-PR, 12–50 MOTOR-CL, 2–4 FT-SENS, ~6 CAMERA, 1 BATT-PACK (2.3 kWh), 1 COMPUTE | $46k (low case $20–35k) | $131k | NdFeB 3.5 kg; Al 17–25 kg; Cu 4–8 kg |
| Cobot | 6 ACT-ROT, 6 MOTOR-FL, 6 RED-HARM, 6 BRAKE, ~12 ENCODER, 6 DRIVER, 1 FT-SENS, 1 COB-CTRL | **(estimate)** $5k–13k | **(estimate)** $10k–30k | Arm 20.6–40 kg, mostly Al; NdFeB ~0.4–0.9 kg (estimate) |
| AMR | 2 DRIVE-UNIT, 2 LIDAR, 2 CAMERA, 1 IMU, 1 COMPUTE, 1 BATT-PACK (1.08 kWh LFP) | **(estimate)** $5k–7k+ | Not found (placeholder 2.8×) | 94–250 kg mass; LFP 1.08 kWh |

---

## Sources

Dates are publication dates. "Accessed" means the page carries no date and I read it on 2 Dec 2026.

- **[S1]** GrabaRobot, [Humanoid Robot Bill of Materials: Where the ~$55K Actually Sits](https://www.grabarobot.com/blog/humanoid-robot-bill-of-materials-cost-2026/). 24 Jul 2026, updated 4 Nov 2026. Morgan Stanley module table (via Crypto Briefing, [6 Jun 2026](https://cryptobriefing.com/tesla-optimus-robot-build-cost-breakdown/)).
- **[S2]** Cervo-tech, [Robot Actuator Market Statistics (2026)](https://www.cervo-tech.com/blog/robot-actuator-market-statistics-2026.html). 17 Jul 2026. Morgan Stanley $46k/$131k (2025); BofA 16 rotary + 14 linear and ~10 tactile sensors (2025).
- **[S3]** South China Morning Post, [China packs a patent punch in the race to build humanoid robots](https://www.scmp.com/tech/article/3337151/china-packs-patent-punch-race-build-humanoid-robots). Date not seen (page blocked). Morgan Stanley *Robot Almanac Vol. 3*. Actuator and chip figures seen only in a search excerpt.
- **[S4]** Bank of America Institute, [Physical AI, part 2: Humanoid robots](https://institute.bankofamerica.com/content/dam/transformation/physical-ai-part-2.pdf). 12 Mar 2026. Primary. BOM shares for 2030, the $35k (2025) China-built figure, and $90–100k pilot builds.
- **[S5]** humanoid.guide, [What Does a Humanoid Robot Joint Cost? Inside the Actuator Bill of Materials](https://humanoid.guide/humanoid-joint-actuator-cost/). Aug 2026 edition.
- **[S6]** Nimotion, [Where the Money Goes in a Humanoid Robot: Frameless Torque Motors Down 75%…](https://www.nimotion.com/news/detail/humanoid-robot-bom-cost-breakdown-2026). 17 Sep 2026. Cites Tonghuashun (Sep 2026) and the Laifual prospectus.
- **[S7]** China Robotics Insider, [Humanoid Robot BOM Cost Breakdown 2026](https://www.robotichina.com/humanoid-robot-bom-cost-breakdown.html). 21 Sep 2026.
- **[S8]** Core Matter, [Humanoid Robot Actuator Cost & BOM Analysis](https://read.corematter.com/p/humanoid-robot-actuator-cost-bom-analysis). 11 Sep 2026. Partly paywalled. LeJu prospectus, Youibot HKEX filing, China Post Securities G1 teardown.
- **[S9]** Xenospectrum, [In the Humanoid Robot Race, Japan's Edge Lies in the Joints](https://xenospectrum.com/en/humanoid-robot-bom-actuator-cost/). 13 Sep 2026. Dates for BofA (29 Apr 2025) and Goldman (27 Feb 2024).
- **[S10]** humanoid.guide, [Linear vs rotary actuators: why Tesla bet on the roller screw](https://humanoid.guide/linear-vs-rotary-actuators-humanoid-joints/). Aug 2026 edition. Cost splits from HONPINE (Nov 2025); screw prices from 36Kr (Jan 2026).
- **[S11]** Machine Narratives, [Actuators Part 4: Tesla, Figure, and Unitree's Supplier Wars](https://www.machinenarratives.com/p/tesla-figure-and-unitrees-supplier). 2 Jun 2026. Partly paywalled.
- **[S12]** 36Kr / BT财经, [Elon Musk's Plan to Build One Million Robots: How Many Motors, Reducers, and Lead Screws Are Made in China?](https://eu.36kr.com/en/p/3780414717129481). 24 Apr 2026.
- **[S13]** humanoid.guide, [Rare-Earth Magnets in Humanoid Joints](https://humanoid.guide/?p=18793). Aug 2026 edition. Magnet figures from the Foundation for American Innovation (2026).
- **[S14]** CRU Group, [The next commodity battleground: humanoid robots](https://www.crugroup.com/en/communities/thought-leadership/2025/the-next-commodity-battleground-humanoid-robots/). 16 Oct 2025.
- **[S15]** Edaily (via Daum), [Unitree G1 teardown, Zhongyou Securities estimate](https://v.daum.net/v/20260729163938585). 29 Jul 2026. Joint counts and models. The D435i and MID-360 prices (RMB 1,869 and 3,840; China Post Securities) were seen only in a search excerpt.
- **[S17]** SemiAnalysis, [China's Unitree Will Dominate Global Robotics](https://newsletter.semianalysis.com/p/chinas-unitree-will-dominate-global). 8 Jun 2026. Visible text only; paywalled.
- **[S18]** Unitree, [H1 product page](https://www.unitree.com/h1). Accessed 2 Dec 2026. First-party.
- **[S19]** BatteryDesign.net, [Humanoid Robot Batteries: Requirements and Cell Choices](https://www.batterydesign.net/?p=23344). 16 Oct 2026.
- **[S20]** Figure AI, [F.03 Battery Development](https://www.figure.ai/news/f-03-battery-development). 17 Jul 2025. First-party. Also [Introducing Figure 03](https://www.figure.ai/news/introducing-figure-03) (Oct 2025; seen via search excerpt).
- **[S21]** NVIDIA, [Jetson Thor blog](https://blogs.nvidia.com/blog/jetson-thor-physical-ai-edge). 25 Aug 2025. First-party.
- **[S23]** GrabaRobot, [Robot hand cost 2026](https://www.grabarobot.com/blog/robot-hand-cost-2026/). 11 Aug 2026.
- **[S24]** ifeng Finance, [一台机器人70%成本都花在这儿了](https://finance.ifeng.com/c/8uXxX7LtdJL). 6 Jul 2026. Cites CITIC Securities.
- **[S25]** TechBuzz China, [Actuators & Motors: The Muscles of China's Robots](https://robotics.techbuzzchina.com/reports/actuators-motors.html). Dated 14 Mar 2026, but it cites a Western Securities report from May 2026, so the page was updated after its stated date.
- **[S26]** humanoid.guide, [Humanoid actuator supplier landscape](https://humanoid.guide/humanoid-actuator-supplier-landscape/). Sep 2026.
- **[S27]** EVS Tech, [Industrial Robot Reducer Comparison: Harmonic, RV and Cycloidal (2026)](https://www.evsint.com/industrial-robot-reducers-harmonic-cycloidal-rv-comparison-2026/). 6 May 2026.
- **[S28]** ZaneRobotics, [Beyond Competitive Benchmarking: A Systematic Approach to Cost Reduction in Robotics Manufacturing](https://zanerobotics.substack.com/p/beyond-competitive-benchmarking-a). 26 Dec 2025. Most figures uncited by the author.
- **[S29]** Qianzhan Industry Research, [cobot joint module cost structure](https://www.qianzhan.com/analyst/detail/220/200511-73f62f29.html). 12 May 2020. Old; low confidence.
- **[S30]** Wevolver, [Universal Robots UR5e specs](https://www.wevolver.com/specs/universal-robots-ur5e). Accessed 2 Dec 2026. Mirrors UR's datasheet. UR10e and control-box figures came from a search excerpt of UR's [collective datasheet](https://www.universal-robots.com/media/1829346/11_2023_collective_data-sheet.pdf) (Nov 2023).
- **[S31]** FANUC America, [CRX-10iA](https://crx.fanucamerica.com/crx-10ia). Accessed 2 Dec 2026. First-party.
- **[S32]** Mobile Industrial Robots, [MiR250 specifications](https://mobile-industrial-robots.com/products/robots/mir250/specifications). Accessed 2 Dec 2026. First-party.
- **[S33]** OTTO by Rockwell, [OTTO 100 V2.5 robot and manuals](https://docs.ottomotors.com/en/127045-85489-otto-100-v2-5-robot-and-manuals.html). Accessed 2 Dec 2026. First-party.
- **[S34]** OTTO by Rockwell, [OTTO 600 robot and manuals](https://docs.ottomotors.com/en/127045-87307-otto-600-robot-and-manuals.html). Accessed 2 Dec 2026. First-party.
- **[S35]** OTTO by Rockwell, [OTTO 1500 V2 robot and manuals](https://docs.ottomotors.com/en/127045-85485-otto-1500-v2-robot-and-manuals.html). Accessed 2 Dec 2026. First-party.
- **[S36]** Locus Robotics, [Locus Origin](https://locusrobotics.com/platform/locus-origin/). Accessed 2 Dec 2026. First-party.
- **[S37]** Locus Robotics, [Locus Vector](https://locusrobotics.com/platform/locus-vector/). Accessed 2 Dec 2026. First-party.
- **[S38]** RobotShop, [UBTECH Walker S2 listing](https://www.robotshop.com/products/ubtech-walker-s2-industrial-humanoid-robot). Accessed 2 Dec 2026. Lists $246,600, 52 DoF, 11-DoF hands, 48 V LFP swappable battery.

(S16 and S22 are unused.)

---

## Couldn't access

Pages I could not open or read. For each: the URL, the problem, and what I needed from it.

| # | URL | Problem | What I needed |
|---|---|---|---|
| 1 | https://advisor.morganstanley.com/john.howard/documents/field/j/jo/john-howard/The_Humanoid_100_-_Mapping_the_Humanoid_Robot_Value_Chain.pdf | Timed out (twice) | Primary Morgan Stanley *Humanoid 100* (2025): Optimus Gen 2 BOM by body part and component; China share by component. |
| 2 | https://www.scmp.com/tech/article/3337151/china-packs-patent-punch-race-build-humanoid-robots | 403 blocked | Morgan Stanley *Robot Almanac Vol. 3* China vs non-China split for hands, feet, vision and batteries (only actuators and chips were in the excerpt). |
| 3 | https://tech.yahoo.com/science/articles/china-packs-patent-punch-race-093000841.html | 403 blocked | Same as #2 (mirror). |
| 4 | https://www.mckinsey.com/industries/industrials-and-electronics/our-insights/turning-humanoid-supply-chain-constraints-into-billion-dollar-wins | Timed out | McKinsey's BOM range ($30k–150k) and component shares (actuators 40–60%, sensing 10–20%) first-hand; publication date. |
| 5 | https://institute.bankofamerica.com/content/dam/transformation/humanoid-robots.pdf | 404 | BofA *Humanoid robots 101* (Apr 2025): 2025 BOM shares; 16 rotary + 14 linear reference design. |
| 6 | https://institute.bankofamerica.com/transformation/humanoid-robots.html | 404 | Same as #5. |
| 7 | https://newsletter.semianalysis.com/p/chinas-unitree-will-dominate-global | Paywall; BOM tables are images | Itemized Unitree G1 BOM ($8,976). |
| 8 | https://eu.36kr.com/en/p/3933177930251398 | BOM table is an image | Same G1 BOM table (SemiAnalysis). |
| 9 | https://read.corematter.com/p/humanoid-robot-actuator-cost-bom-analysis | Paywall after Section 4 | Component split inside a joint module (motor, reducer, encoder, driver, bearing, torque sensor, housing); method. |
| 10 | https://www.machinenarratives.com/p/tesla-figure-and-unitrees-supplier | Partly paywalled | Figure and Unitree actuator counts and supplier shares. |
| 11 | https://humanoid.guide/wp-content/uploads/2026/10/Report-Humanoid-Robot-Hands-preview.pdf | PDF is images only | Hand BOM, motors per hand, tactile sensor counts (Oct 2026). |
| 12 | https://content.rolandberger.com/hubfs/07_presse/Roland_Berger_Humanoid_Robots_2026.pdf | PDF unreadable (no text extracted) | Any BOM or cost breakdown in Roland Berger's 2026 humanoid study. |
| 13 | https://www.universal-robots.com/manuals/latest/en/datasheets/ur5e/ | PDF is images only | First-party UR5e specs (used Wevolver's copy instead). |
| 14 | https://www.universal-robots.com/manuals/EN/DataSheets/comparison_e-series_pdf_online/comparison_e-Series_en.pdf | File over 10 MB | UR10e payload, weight and control-box specs. |
| 15 | https://www.wevolver.com/specs/universal-robots-ur10e | Page did not load (script) | UR10e specs. |
| 16 | https://fanucamerica.com/docs/default-source/robotics-files/2025-crx-brochure.pdf | Redirects to a different file (CRX-30iA datasheet on a CDN); not followed | Whether CRX has torque sensors in every joint; controller specs. |
| 17 | https://www.doosanrobotics.ai/en/product-solutions/product/ | Timed out | Confirm Doosan M-series has a torque sensor in each of 6 joints. |
| 18 | https://view-su2.highspot.com/viewer/a06fe2c0a1327d8e5703502ac11109b6 | Not attempted (document viewer behind Locus's "Download Datasheet" button) | Locus Origin battery kWh, sensors, weight. |
| 19 | https://cdn.sanity.io/files/armc7p5y/production/09a9a89cb03ecf15c4a6621d9a1b387b49a9ae4b.pdf | PDF unreadable | OTTO 100 datasheet (got the specs from OTTO docs instead). |
| 20 | https://www.wevolver.com/specs/mir250 | Page did not load (script) | MiR250 battery voltage, Ah and kWh. |
| 21 | https://news.futunn.com/en/post/66160315/humanoid-robotics-leader-surges-over-300-ytd-breakdown-of-a | Empty page | Cost shares by component from A-share broker research. |

**Not found because the search budget ran out (no URL to give):** JAKA / AUBO / Elite / Dobot prospectus cost tables (cobot BOM); Geek+ (HKEX) and Hai Robotics filings (AMR BOM); an Interact Analysis AMR cost breakdown; SICK nanoScan3 price; a Goldman Sachs 2025–26 humanoid BOM note; UR10e and Doosan first-party specs.
