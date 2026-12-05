# Pass 1, research round 2: own plant, recipes and robot weights (track `op`)

**Date:** 2026-12-02 · **Track:** `op` · **Refs:** OP-1 … OP-20 in `data/network/staging/research3/sources_op.csv`. Existing refs cited: BO-S*, MO-2 (CMBI), MO-44 (SKF) from `data/network/sources.csv`; TM-* from `staging/research2/sources_time-assembly.csv` (round 1).

**Output files** (all in `data/network/staging/research3/`):

| File | Rows | What |
|---|---|---|
| `own_plant_op.csv` | 96 | 16 parts × 6 fields |
| `bom_op.csv` | 193 | all 190 recipe lines + 3 proposed new lines |
| `parts_op.csv` | 16 | `kg_per_unit` for tiers 0–1 |
| `sources_op.csv` | 20 | OP-1 … OP-20 |
| `blocked_op.csv` | 9 | pages for the Chrome pass |

## Scope

1. **Own plant** (`inputs/own_plant.csv`, 16 rows): labor-hours per unit, batch days and batch units, setup per batch, for all 3 robots and 13 tier-1 modules. Wages and benefit load were done in round 1 (BLS); they are restated with labels.
2. **Recipes** (`bom.csv`, 190 lines): a label on every line; counts improved from BOM studies and teardowns.
3. **Weights** of tier-0 and tier-1 parts.

**Budget.** About 43 searches and fetches. The shared web-search limit ran out after about 25 searches; the rest were direct fetches. Every remaining gap is filled with a labeled best guess.

## Conventions

- **Currency:** CNY at 7.1 per US$ where quoted (as in bom.md); no new conversions were needed.
- **Labor cost** = hours × wage × (1 + 0.496). Wages: assemblers (51-2028) $28.36/h for modules and ROBOT-HUM; technicians (17-3024) $53.87/h for ROBOT-COB and ROBOT-AMR (TM-1). The 0.496 covers benefits only (TM-2).
- **Quantity basis of the hours:** pilot scale, the first batch of about 10 robots on a new line. `batch_units` is the batch the `batch_days` apply to: 10 robots, so 20 for arms, legs and hands. Days are calendar days: 5 working days = 7 calendar days.
- **Model link (D-030):** make time = `batch_days` × max(1, units / (`batch_units` × lines)).
- **Weights** are per unit as in `parts.csv` (kg per robot or module).
- **"Proposed new line"** in `bom_op.csv` means a recipe line that doesn't exist yet. `old_qty` is blank on those rows.

## Findings by part

### 1. Own plant: how the rows relate (no double counting)

Each own-plant row now holds only the work of making that part from its recipe inputs. The **robot row is final integration and test only**. A robot's total hours are its own row plus its module rows (× the recipe count).

| Robot | Robot row (h) | Module rows (h per unit × count) | Total per robot, pilot | Labor cost per robot |
|---|---|---|---|---|
| Humanoid | 16 | head 1.5, torso 4.5, arm 7 × 2, leg 6 × 2 | **48 h** (+12 h if both hands are built in-house, at 6 h each) | $2,036 (+$509 for hands) |
| Cobot | 6 (technician) | arm 5, wrist 1, control box 3, pendant 1 | **16 h** | $908 |
| AMR | 8 (technician) | base 6, sensors 2, power 1.5, controller 2 | **19.5 h** | $1,132 |

**Humanoid.** The 48 h is round 1's figure: 24 assembly stages (TM-4) at the pilot line's takt.
- The takt is now confirmed first-hand. Leju's Longhua pilot line runs at **CT ≤ 120 min**, planned for 500–1,000 robots a year. Its volume line in Guangdong runs at 30 min per robot, above 10,000 a year, with 77 inspections and 41 automated tests per robot (OP-1, Eastmoney, 11 Apr 2026).
- That line goes "from parts to finished robot": it builds the limbs from bought joint modules, and it buys the hands. So the 48 h covers ROBOT-HUM plus the head, torso, arm and leg modules.
- **The split is Claude's (simulated).** One-third goes to final integration and test (16 h). The rest is shared by items mounted per module (actuators, F/T, battery, compute):
  - each arm, 7 actuators + F/T: 7 h;
  - each leg, 6 actuators + F/T: 6 h;
  - torso, 2 actuators + battery + compute + harness: 4.5 h;
  - head: 1.5 h.
- **Days split the same way.** Round 1's 14 days per 10 robots is now:
  - modules: 7 days per batch (20 arms, 20 legs, 10 torsos, run in parallel; head 4 days);
  - final integration: 7 days per 10 robots.
  
  Along the critical path that is still 14 days per 10 robots.
- **Cross-checks** use gross plant hours per robot at full rate, which include in-house actuators and indirect staff:

  | Factory | Staff and capacity | Hours per robot |
  |---|---|---|
  | Agility RoboFab | >500 people for 10,000 a year (OP-6, Sep 2026) | ~100 h |
  | 1X Hayward (Bay Area) | >200 workers, 10,000 a year, motors, batteries, electronics and sensors made in-house (OP-7, May 2026) | ~40 h |
  | Figure BotQ | 1 robot per hour on >150 workstations (TM-8) | up to ~150 h, including sub-assemblies |

  Against these, 48 h for assembly from bought modules is plausible.
- **Hands.** HAND is not inside the 48 h. If built in-house, a hand takes 6 h. The anchor is Doosan's 1 h to build a cobot joint module by hand (37 min with automation cells; OP-2, Dec 2023).

**Cobot.**
- **Arm:** 5 h to mount 6 bought, pre-tested joints, links and harness. UR fits a joint's 28 screws in about 4 min with cobot-driven screwdrivers. UR also tests each joint 19 h before arm assembly; that is supplier time, not ours (TM-9).
- **Robot row:** 6 technician hours, built around UR's >3 h end-of-line test of each arm (TM-9).
- **Cross-check:** Doosan's Suwon plant had about 10 people on the module line and fewer than two dozen in all (OP-3, Jan 2022). It sold >1,000 cobots in 2021 (OP-5). That is about **46 gross plant hours per cobot**, including building its own joints. So 16 h of direct assembly from bought joints is in range.

**AMR.**
- No maker publishes build hours. MiR, OTTO, Locus, Geek+ and Chinese AGV makers were all searched.
- The hours are guesses anchored on the cobot: 8 technician hours for integration, safety-scanner field set-up, calibration and attended burn-in, plus 11.5 h of module work (heavy chassis, sensors, power, controller).
- Lead: one Chinese heavy-AGV case runs a 24 h continuous aging test (search excerpt only).

**Setup per batch (`setup_usd`).**
- Covers changeover, kitting, fixture and test-station set-up, and first-article check.
- Technician time: 16 h for the humanoid robot row, 8 h for the cobot and AMR robot rows, 4 h for each module.
- Cost: $1,289, $645 and $322 respectively.
- On a dedicated line running a whole order, charge it once per order.
- **Not included:** one-time fixtures and test rigs. These are capital, Claude's range:
  - humanoid line, $50k–150k;
  - cobot test station, $30k–50k;
  - AMR test kit, $20k–40k.

### 2. Learning: how hours fall from pilot to volume (note only; the model doesn't use it)

**Published learning rates (improvement per doubling of cumulative output; Strategos, Feb 2014, OP-8):**

| Kind of work | Improvement per doubling |
|---|---|
| Manual assembly + 25% machining | 20% |
| Manual assembly + 50% machining | 15% |
| Electrical wiring | 15–25% |
| Repetitive electronics | 5–10% |
| Aerospace | 15% |

The same slopes appear in the ILC design report's table, which cites Stewart & Wyskida, 1987 (OP-9; read through a search summary).

**Robot evidence:**
- **Leju:** takt fell from 120 min on the pilot line to 30 min on the volume line, ×0.25. This is a new, more automated line as well as learning (OP-1).
- **Doosan:** time per joint module went from 60 to 37 min with nine automation cells, −38% (OP-2, OP-4).
- **Figure:** 24× throughput in under 120 days (TM-8). That is a rate, not hours per unit.

**Recommendation.** Use hours(Q) = hours(10) × (Q/10)^log2(r), with r = 0.80–0.85 for robot and module assembly. Starting from the humanoid's 48 h:

| Cumulative units | r = 0.80 | r = 0.85 | r = 0.90 |
|---|---|---|---|
| 10 | 48 h | 48 h | 48 h |
| 100 | 22.9 h | 28.0 h | 33.8 h |
| 1,000 | 10.9 h | 16.3 h | 23.8 h |
| 10,000 | 5.2 h | 9.5 h | 16.8 h |

An 80–85% curve reaches Leju's 12 h volume figure between about 1,000 and 3,000 units, so the two pieces of evidence agree. Batch days fall in proportion when the crew stays the same.

### 3. Recipes (`bom_op.csv`)

**Main new source: CMBI's itemized Optimus-class BOM** (MO-2, 14 Aug 2026, p.2, Fig. 1). The PDF was saved by the fetch tool and read locally. It gives a count for every joint component:

| Component | Count per robot |
|---|---|
| Rotary joints | 14, each with 1 frameless motor, 1 harmonic reducer, 1 torque sensor, 1 crossed-roller + 2 angular-contact bearings, 1 driver, 2 encoders |
| Linear joints | 14, each with 1 frameless motor, 1 inverted planetary roller screw, 1 force sensor, 1 deep-groove + 1 four-point-contact bearing, 1 driver, 1 encoder |
| Hands | 2, with 34 coreless motors, 34 micro ball screws, 34 planetary gearheads, 10 tactile sensors, 44 tendons, 34 drivers, 34 encoders |
| Perception and power | 5 cameras, 1 lidar, 1 IMU, 4 six-axis F/T sensors, 1 battery, 1 domain controller |

**Changes (9 existing lines, 3 proposed new lines):**

| Line | Old → new | Why |
|---|---|---|
| HUM HUM-ARM → ACT-ROT | 4 → 3 | Analyst reconstruction of the Optimus leg is "three rotary hip units, one linear knee, two linear ankle actuators" (OP-17). Keeping CMBI's 14 + 14 totals and 2 waist joints leaves 3 rotary + 4 linear per arm, which matches 7 DoF per arm (OP-18) |
| HUM HUM-ARM → ACT-LIN | 3 → 4 | Same |
| HUM HUM-LEG → ACT-ROT | 2 → 3 | Same |
| HUM HUM-LEG → ACT-LIN | 4 → 3 | Same |
| HUM SENSOR-HEAD → CAMERA | 6 → 5 | CMBI: 5 cameras |
| COB ACT-ROT → BEARING | 1 → 3 | A cobot joint has the same build as CMBI's rotary joint. Not verified on a UR teardown |
| COB COB-WRIST → STRUCT | 0.4 → 0.1 | UR5e flange link weighs 0.365 kg in all (OP-12) |
| COB COB-PENDANT → COMPUTE | 1 → 0 | The pendant is a terminal; the old line made each cobot buy a second Jetson-class SoC |
| AMR AMR-BASE → FRAME | 150 → 187.5 kg | Mass balance to the 250 kg OTTO 600 |
| *New* HUM HAND → DRIVER | 6 | CMBI: 1 driver per hand motor |
| *New* HUM HAND → ENCODER | 6 | CMBI: 1 encoder per hand motor |
| *New* COB COB-PENDANT → PCBA | 1 | Replaces the pendant's COMPUTE line |

**Known conflicts, now explained:**
- **Hand motors (6 vs 17 vs ~20).** HAND is defined as the Inspire RH56 class: 6 actuated DoF, 1 coreless motor each. CMBI's 17 per hand, and "~20 per hand" (BO-S26), describe the Optimus V3-class 22-DoF hand. "~20 per robot" (BO-S12) fits 6–10 per hand. **Kept at 6**, consistent with the RH56-class hand prices. Switch to 17 (and 17 drivers, encoders and screws) if the hand class changes; this is a class choice (O-012).
- **Bearings (~70 vs >120).** CMBI gives 3 per rotary and 2 per linear joint, so 70 in the body joints: the recipe was right.
  - SKF's ">120" (MO-44) also counts the flexible wave-generator bearing inside each harmonic reducer. That one is bought with RED-HARM.
  - It also counts about 20% miniature hand bearings, which are not modeled: the BEARING part is the crossed-roller class.

**Labels.** Most recipe-line counts are now sourced from CMBI and datasheets. The remaining simulated lines are mostly:
- material contents (kg of steel, copper, lithium and so on per unit);
- structure and harness kg;
- modeling identities such as FRAME→STRUCT 1 and HARNESS→CABLE 1. These are labeled simulated and say "Modeling identity".

**Not added (no matching part ID; suggest new parts):**
- hand micro gearheads (34 per CMBI robot; RED-PLAN is the 2 kg AMR class);
- tendons (44);
- miniature hand bearings (~24);
- CMBI's 1 lidar (Optimus and Figure are vision-only);
- MiR250's 8 proximity sensors;
- the cobot control box's ~6 kg power supply and relays;
- the pendant display;
- brakes (still counted as bought with the motor).

### 4. Weights (`parts_op.csv`)

**Robots:**

| Robot | Old → new | Basis | Label |
|---|---|---|---|
| ROBOT-HUM | 60 → **63 kg** | Optimus Gen 1 was 73 kg (AI Day 2022, OP-14) and Gen 2 is claimed 10 kg lighter (OP-15). The common "57 kg" is the 2021 design target | derived |
| ROBOT-COB | 35 → **34.2 kg** | UR5e arm 20.6 + control box 12 + pendant 1.6 (OP-13) | derived |
| ROBOT-AMR | **250 kg**, unchanged | OTTO 600 (BO-S34). MiR250 is 94 kg (re-read) | sourced |

**Humanoid modules.** The split is anchored on the **Unitree G1 29-DoF URDF link masses** (OP-11; they sum to 35.1 kg, matching the spec). The G1 is used because its 7-DoF arms resemble Optimus's; the H1's 4-DoF arms make it a poorer match (OP-10).
- The Optimus battery (13.8 kg at the model's 6 kg/kWh) is added to the torso, because G1's battery is far smaller.
- Result:

  | Module | kg |
  |---|---|
  | HUM-LEG, each | 9.92 |
  | HUM-TORSO | 31.29 |
  | HUM-HEAD | 1.43 |
  | HUM-ARM, each | 4.62 |
  | HAND, each | 0.6 (Zhaowei B20 hand, 600 g; CMBI p.39, peer class) |
  | **Sum** | **63.0** |

**Cobot modules:**

| Module | kg | Basis |
|---|---|---|
| COB-WRIST | 0.37 | UR5e wrist-3 link (OP-12) |
| COB-ARM | 20.2 | 20.6 − 0.37 |
| COB-CTRL | 12 | Datasheet |
| COB-PENDANT | 1.6 | Datasheet |

**AMR modules:**

| Module | kg | Basis |
|---|---|---|
| AMR-POWER | 10.5 | Pack at OTTO 100's LFP module density, 6.85 kg/kWh (BO-S33), × 1.08 kWh, + tray |
| AMR-MAST | 7 | Simulated |
| AMR-CTRL | 3 | Simulated |
| AMR-BASE | 229.5 | Remainder of 250 kg |

## Reality checks

1. **Tier-2 weights don't fit the robot (suspicious, another track's scope).**
   - At the model's ACT-ROT 2 kg and ACT-LIN 1.5 kg, the humanoid's 28 actuators weigh 49 kg: 78% of a 63 kg robot. The recipe children sum to about 94 kg.
   - Each arm's children (3 rotary + 4 linear + F/T + frame) weigh about 14 kg against a 4.6 kg arm.
   - Optimus uses 3 sizes per type (20–180 N·m rotary; 500–8,000 N linear). Arm and wrist units are well under 1 kg.
   - **Suggest:** split ACT-ROT and ACT-LIN weights by size class, or lower the averages to about 0.8–1.0 kg. SENSOR-HEAD 2 kg and MOTOR-CL 0.05 kg also look high.
2. **Own-plant hours against outside evidence.**
   - Humanoid 48 h pilot vs Leju's 12 h volume line: 4×, explained by the takt (120 vs 30 min) and the learning curve.
   - Humanoid vs gross plant hours at Agility (~100 h) and 1X (~40 h): those include in-house actuators and indirect staff, so 48 h is not too fast.
   - Cobot 16 h vs Doosan's ~46 gross h, which include building the joints: ratio 0.35, explained.
   - No AMR figure to check against: flagged as the weakest number.
3. **Labor against materials.** Pilot labor plus benefits, compared with the BOMs in bom.md:

   | Robot | Labor per robot | BOM in bom.md | Labor as share of BOM |
   |---|---|---|---|
   | Humanoid | ~$2.0k | $46k China BOM | ~4% |
   | Cobot | ~$0.9k | $5–13k China BOM | 7–18% |
   | AMR | ~$1.1k | $5–7k estimate | 16–23% |

   The AMR BOM estimate is probably low, so its share is probably overstated. Unitree reports materials at ~82% of cost (TM-33). Factory overhead at 1–3× direct labor (TM-3) is not included.
   - **Humanoid:** own-plant cost will rarely decide a plan; time (batch days) will.
   - **Cobot and AMR:** labor is a real cost line, worth checking against outside assemblers.
4. **Cobot critical path is 14 days per 10**, against the design placeholder's 21 (7 robot + 14 module). It is shorter because cobot modules are small; the binding step is the end-of-line test (30 station-hours per 10 arms, TM-9).
5. **HUM-ARM/LEG rotary-linear swap.** Totals don't change (14 + 14), so actuator spend per robot is the same. It moves one rotary from each arm to each leg, which matters only if arms and legs come from different makers.

## Couldn't access

See `blocked_op.csv` (9 rows). The most useful for a Chrome pass:
- **JAKA prospectus** (PDF over 10 MB): production staff and output give labor-hours per cobot.
- **Geek+ HKEX prospectus:** the same for AMRs.
- **UR service manual:** bearings, brake and encoders per joint.
- **Inspire RH56DFX listing:** HTTP 429 twice; the maker's page returned 404. Wanted: hand weight.
- **1X press release:** HTTP 403; the eWeek copy was used instead.
- **OTTO 600 manual page:** too long for the reader; the specs were not in the part it read.

## Open gaps

1. **AMR build hours.** No source at all; all 5 AMR rows are guesses. Geek+, Hikrobot or Quicktron prospectuses are the best leads.
2. **Cobot and humanoid module hours.** Only anchors: Doosan's 1 h per joint module, UR's test times, Leju's takt. The 48 h split is Claude's.
3. **One-time fixture and test-rig capital.** Not a model field; given as a range only.
4. **Optimus joint map.** The leg allocation is an analyst reconstruction (OP-17); Tesla has published none.
5. **Hand class (O-012).** The recipe holds the RH56 class. A V3-class hand would need 17 motors, screws, drivers, encoders and gearheads per hand, plus tendons.
6. **Material intensities of cells** (Li, graphite, Ni-Co per kWh). Claude's figures, unsourced: the search budget ran out.
7. **Missing part IDs:** micro gearhead, tendon, miniature bearing, proximity sensor, brake, power supply, display.

## Coverage

Counts of values by `data_kind`. The 3 proposed new recipe lines are counted separately.

| File / field | Values | Sourced | Derived | Simulated |
|---|---|---|---|---|
| own_plant `labor_hours_per_unit` | 16 | 0 | 0 | 16 |
| own_plant `batch_days` | 16 | 0 | 0 | 16 |
| own_plant `batch_units` | 16 | 0 | 0 | 16 |
| own_plant `setup_usd` | 16 | 0 | 0 | 16 |
| own_plant `labor_rate_usd_per_hour` | 16 | 16 | 0 | 0 |
| own_plant `overhead_share` | 16 | 0 | 16 | 0 |
| bom `qty`, existing lines | 190 | 55 (22 high, 30 medium, 3 low) | 15 | 120 |
| bom `qty`, proposed new lines | 3 | 0 | 2 | 1 |
| parts `kg_per_unit` (tiers 0–1) | 16 | 4 | 4 | 8 |

**Simulated recipe lines by robot:** HUM 44, COB 32, AMR 44. They are mostly material and structure kg and modeling identities.

**Own-plant hours** are simulated but anchored: the humanoid split sums to a derived 48 h. The single derived total per robot is stated in each note.
