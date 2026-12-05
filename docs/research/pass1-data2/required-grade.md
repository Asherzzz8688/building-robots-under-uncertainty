# Required product grade per robot (D-035)

**Date:** 2 Dec 2026. **Decision:** D-035. You chose to tag the required grade, not to split parts into separate part numbers. This resolves O-012.

## The problem

Makers of 15 parts sell products of very different classes under one part number. Examples:
- a Rockchip SoC at $59 or a Jetson Thor at $4,999;
- a $5 consumer IMU chip or a $400 industrial module;
- a 3D lidar or a certified safety scanner.

Without a rule, the model buys the cheapest class every time.

Round 2 tagged each of those makers with its class (`spec_class` in `suppliers.csv`). This step adds which classes each robot accepts.

## The rule

`data/network/inputs/required_class.csv` has one row per robot, graded part and accepted class:
- `role` = `reference`: the class the robot's reference design uses. There is exactly one per robot and part.
- `role` = `alternative`: another class the research tracks name for the same robot. Examples: e-skin as well as multi-axis fingertip sensors for the humanoid's hand; die-cast aluminium or magnesium frames at volume.

A robot may buy a graded part only from sites whose class it accepts. Other sites of that part are left out of that robot's model, with no variables. Own-plant sites carry the class their recipe builds and follow the same rule (D-036, below). The formulation states this as a narrower site set; it adds no constraint (formulation §1; design §5.2).

**What I left out, and why:**
- **The cobot's ARM SoC.** The ec track names it for the cobot's control box. But the cobot's COMPUTE is an Orin system, and the SoC list must match it.
- **Atlas's 46-series cells.** They belong to a different pack design.
- **GaN power chips.** They would work electrically but are not the reference design.
- **Thin-section bearings.** The recipe's BEARING lines are the joint output bearings.
- **Larger hands and research-grade tactile sensors.** Each is a different design.

**One list per robot and part.** Where a part sits under several parents in one recipe, every parent accepts the same classes. Example: the humanoid's drivers sit in the joints and in the hand. This keeps each part one flow.

**Labels (D-031), 39 rows:**

| Label | Rows | What it rests on |
|---|---|---|
| sourced | 3 | A source names the class for this kind of robot: MiR250 uses SICK nanoScan3 safety scanners; UR-type cobots use cast links; Optimus, XPeng and AgiBot use magnesium |
| derived | 28 | The recipe line's own source and the research track's reading of it |
| simulated | 8 | My or the track's judgement, where the recipe line has no source: power chips, the AMR's DC drive, the cobot's bearings, the humanoid's IMU upgrade, the cobot's Chinese F/T sensor |

## Gaps the rule opened, and how they were filled

`network/check_grades.py` first found three robot–part pairs with one site or none. Each was filled from data already on file or from a new search.

| Gap | Fill | Labels |
|---|---|---|
| **Cobot and AMR: no Orin-class SoC site.** The NVIDIA site's notes and break tables held Orin prices, but its price is Jetson Thor (one site, one product: D-033) | New site `SOC.NVIDIA-ORIN.SANTA-CLARA`: Orin NX 16GB at $999 per 1,000 (PE-40); the Orin break rows moved to it. DigiKey quotes a 4-week lead time (EC-7). NVIDIA's origin table lists China, US or Vietnam by SKU (EL-1); a US-origin Orin SKU was not confirmed, so the US flag follows the Thor site | Price sourced (high); lead time sourced (medium); capacity simulated |
| **AMR: one safety-scanner maker (SICK).** Hokuyo's UAM safety scanner price sat under its non-safety site | New site `LIDAR.HOKUYO-UAM.OSAKA`: UAM-05LP-T301 at $2,750, one unit at a US distributor (PE-52); its break row moved to it. Hokuyo's lead time for items not in stock is 10–12 months, taken as 47 weeks as for the Hokuyo site | Price sourced (low); lead time derived |
| **AMR: no welded-steel frame maker** | Three new sites, from a web search for welded-steel contract fabricators that serve robot makers (below). Prices are the sp track's welded-steel build-up, with its lot-size table as each site's break table | Price simulated; location sourced (low) |

**Welded-steel frame makers found:**
- **Prince Manufacturing.** Its own robotics page lists structural welding (MIG, TIG, spot) and "structural frames and chassis assemblies" for autonomous agricultural robots (MN-1). It has plants in Mills River (NC), Garrett (IN), Ciudad Juárez and Apodaca (MX). Two sites were added: Mills River (US, $22/kg at 10 chassis) and Apodaca (MX, $8/kg).
- **Yijin Solution, Shenzhen.** It makes robotic frames, enclosures and structural assemblies (MN-2). That page is a list the company sponsors, and welding appears only in its summary, so the welded class is assumed (simulated). Site added at the China guess, $4.5/kg. It stands in for the many Chinese welding shops in the sp track's marketplace figures (SP-21).
- **Not added:**
  - PEKO Precision (Rochester, NY) cites mobile-robot chassis, but only on the sponsored list.
  - Cadrex Monterrey's article returned 403.
  - X-KPR's chassis page is a maintenance placeholder.
- **Terms on all three welded sites:**
  - Turnkey only: the recipe's consigned path builds FRAME from STRUCT (aluminium parts, kg for kg), which does not describe a welded chassis.
  - Minimum order: one chassis (195.5 kg, the recipe's frame mass per AMR; the sp track built its per-kg prices on 158 kg, and the per-kg prices are kept).
  - Setup: $1,500–3,500 for fixtures and programming.
- **Tariffs.** The tariff rows treat FRAME as aluminium articles (HTS 7616.99.51; the 50% Section 232 rate applies to the full value). A steel chassis would enter under 7326.90.86. That the same 232 rate applies is assumed; it was not checked.

## Coverage after the fill

From `data/network/grade_check.csv`. Every robot keeps at least one site for every graded part: 28 robot–part pairs, 0 errors.

**Single-source pairs (warnings):**
- AMR DC servo drive: Oriental Motor, Japan;
- cobot and AMR Orin SoC: the NVIDIA Orin site. Both robots can also buy the whole compute system turnkey from two Orin-system makers.

**Minimum orders above small orders: found, then fixed (D-036).** Every machined or cast frame maker's minimum order is 2,100 kg or more. Below 100 humanoids (21 kg of frame each) or 300 cobots (7 kg each), the plan would have had to buy spare frame (formulation C3): at 10 humanoids, about $58,000 of frame per robot (Jabil: 2,100 kg at $251.9/kg plus a $50,000 setup, over 10 robots). This predated the grade rule. The fix is in the next section.

## Frames built in the own plant (D-036)

The research notes say frames are mostly built in-house by the robot maker, from bought STRUCT parts (sp track). The recipe already says so: FRAME is made from STRUCT, kg for kg. Two job shops on file sell STRUCT from one piece per part number: RJC (Shenzhen, $208.3/kg at 10 humanoid sets) and Fictiv (San Francisco, $372.7/kg).

**Changes:**
- **Own-plant frame row** (`inputs/own_plant.csv`), per kg of frame:
  - labour: 0.19 h at $28.36/h plus 49.6% benefits, so $8.06/kg; the hours are the sp track's guess of 4 h per 21 kg set;
  - 5 days per 210 kg batch;
  - $322 setup per batch, as the other own-plant rows.
  - Labels: wage sourced, benefits derived, hours, batch and setup simulated.
- **Own-plant frame site** `FRAME.OWN.BAY-AREA`.
- **Own-plant sites now carry a class**, instead of being exempt:
  - the frame: machined aluminium. The AMR, which needs a welded-steel chassis, cannot use it.
  - the hand: 6-DoF linkage, the RH56-class recipe.
- **The STRUCT job shops' minimum order** falls from 21 kg (one humanoid set) to 7 kg (one cobot set): one piece per part number.
- **Per-kg structure and frame prices are read per robot set.**
  - The machined and cast tables are in kg of 21 kg humanoid sets. A cobot reads them at the same number of its own 7 kg sets.
  - Without this, 10 cobots' 70 kg of frame would price at the one-set tier ($787/kg). With it, they price at the ten-set tier ($208/kg).
  - This is a loader rule (design §5.6); the price check does not apply it.
- **The welded-steel rows** are restated at the recipe's 195.5 kg per AMR (the op track's mass balance), keeping the per-kg prices.

**Result** (`grade_check.csv`): the humanoid and the cobot can now buy frame for any order size, with no spares. The two frame warnings are gone, leaving 3 warnings, all single sources.

**Rough frame cost at 10 humanoids, before freight:**
- **Through the own plant with RJC parts** (21 kg at $208.3/kg, plus $170 assembly): about $4,500 per robot before tariffs. With China's 25% Section 301, the 50% Section 232 and 2.5% MFN on the parts, it is about $7,900.
- **With Fictiv parts:** about $8,000, with no tariff.
- **Before the fix:** about $58,000.

## What the rule changes

Cheapest site at 100 units, against the cheapest site the robot accepts (`price_check.csv`):

| Robot | Part | Cheapest of any class | Cheapest accepted | × |
|---|---|---|---|---|
| HUM | SoC | Rockchip $59 (arm-npu-soc) | Jetson Thor $4,999 | 85 |
| COB, AMR | SoC | Rockchip $59 | Jetson Orin NX $999 | 17 |
| AMR | Driver | Inovance joint board $45 | Oriental Motor DC drive $499 | 11 |
| AMR | Lidar | Unitree 3D $419 | Hokuyo UAM safety $2,750 | 6.6 |
| HUM | Compute | Seeed Orin system $1,115 | NVIDIA Thor system $3,761 | 3.4 |
| AMR | IMU | TDK consumer chip $4.53 | ST industrial chip $7.67 | 1.7 |
| HUM | Hand motor | Maxon bare motor $125 | Zhaowei motor with drive $210 | 1.7 |

Of the other 20 pairs, 18 keep their cheapest site; the humanoid and cobot frames can't be compared at 100 or 1,000 kg, because of minimum orders. Without the rule, the humanoid's compute would cost at most the $1,115 Orin system (or a $59 SoC on the consigned path) instead of at least $3,761.

## Price check within each class

`check_prices.py` now compares each site with the median of its own part and class, and lists the robots it is open to (`open_to`). Flagged sites fell from 41 to 23. None comes from mixing the classes of a graded part:
- **China market prices, 12:** bearings, casters, the hub drive unit, encoders, torque sensors, MOSFETs, roller screws, the Linkerbot hand, and the ODrive board against China's joint boards. These are kept, as in R-035.
- **Tier-5 raw materials, 5:** outside the default model.
- **Hitbot hand, 1:** kept at low confidence (D-034).
- **Wide spread inside a class, 4. None changes a plan:**
  - XELA's $800 fingertip against $12–30;
  - Murata's $42 industrial IMU chip against ST's $7.67;
  - Elmo's $1,628 servo module against $350–500;
  - ST's STM32 against Chinese MCUs (CHIP has no class).
- **AgiBot's hand, 1:** a class no robot accepts, so it is never bought.

**Cheap end to read with care.** The humanoid's cheapest fingertip sensor is Melexis at $12 (per 1,000). It is a tactile sensor chip; a fingertip also needs an elastomer cap. That is about $120 per robot either way.

## Files

- `data/network/inputs/required_class.csv`: the rule (new).
- `network/check_grades.py` → `data/network/grade_check.csv`: coverage, single sources, minimum orders (new).
- `network/check_prices.py`: medians within class; `open_to` column.
- `network/label_data.py`: labels the new table.
- Track-file edits: `data/network/staging/research3/RECONCILE.md`, section "Required grade".
- Sources MN-1 and MN-2: `sources_main.csv`.
