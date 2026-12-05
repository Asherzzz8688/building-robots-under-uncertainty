# Research round 2, pass 1: actuators, hands and motors (track `ac`, refs AC-n)

**Date:** 2026-12-02. **Brief:** `data/network/staging/research3/BRIEF.md`.
**Builds on:** `docs/research/pass1-data/prices-motion.md` (PM-n) and `time-assembly.md` (TM-n), plus `docs/research/network/suppliers-motion.md` and `bom.md`. It doesn't repeat them.

## Scope

**Parts:** HAND, ACT-ROT, ACT-LIN, DRIVE-UNIT, MOTOR-FL, MOTOR-CL, MOTOR-DRV. That covers 56 sites from `gaps_ac.csv` and 2 new sites.

**Output files** (all in `data/network/staging/research3/`):

| File | Rows | Contents |
|---|---|---|
| `updates_ac.csv` | 538 | Every gap field for the 56 sites, plus the 2 new sites |
| `suppliers_ac.csv` | 2 | New sites MOTOR-FL.CUBEMARS.NANCHANG and HAND.HITBOT.SHENZHEN |
| `price_breaks_ac.csv` | 60 | Tier tables and anchors for all 7 parts |
| `volume_curves_ac.csv` | 10 | ACT-LIN and HAND, the two parts with no usable break table |
| `part_values_ac.csv` | 62 | Lead times, consigned make_weeks and make_price, and 2 DRIVE-UNIT prices |
| `parts_ac.csv` | 6 | kg_per_unit |
| `sources_ac.csv` | 35 | AC-1 to AC-35 |
| `blocked_ac.csv` | 18 | Pages for the browser pass |

**Search budget:** about 44 calls (22 searches and 22 fetches). The web-search quota, which all agents share, ran out on the 23rd search. Everything left over was filled with labeled best guesses.

## Conventions

- **Currency:**
  - CNY at 6.65 per US$, to match the earlier files. The live rate on 2 Dec 2026 was 6.661 (PM-32).
  - EUR at 1.08237 US$ (PM-32).
- **Quantity basis:**
  - `price_qty` is the order quantity, in units of the part, that a price was quoted at.
  - Retail and store prices are qty 1.
  - The CMBI China benchmark gets qty 150. CMBI's RMB 4,800 ($722) for an Optimus-class rotary joint is 0.82× the median first-tier price of 8 Chinese harmonic joint modules ($882). The sourced tier tables reach that ratio between 100 units (0.86) and 200 units (0.80).
  - That check works only for ACT-ROT. ACT-LIN, MOTOR-FL and MOTOR-CL CMBI prices use the same 150 by analogy, labeled `simulated`.
- **Learning rate:** "unit cost falls about 15% each time cumulative output doubles" (TMTPost, 25 Jun 2026, MO-3). The article says this holds clearly only for consumer-grade light humanoids.
  - I use it, labeled `derived`, to extend sourced tier tables beyond their last break: ratio(q) = r_last × 0.85^log2(q/q_last).
  - This applies a production learning curve to order size. That is a modeling choice, and it is stated in every row that uses it.
- **Labels:** as in the brief. Background knowledge (BG) that was not re-checked this session is marked "per background knowledge" in notes.
- **Terms:**
  - `unknown` wherever the source is silent.
  - `delivered` for the CubeMars store (free international express on orders of $200+, AC-1).
  - `exw` for the maxon shop (excludes VAT and shipping).
  - `fob` where a listing says FOB.
  - `duty-paid` only where the listing says it includes tariffs (RobotShop, AC-21).

## Findings by part

### Summary: how price falls with quantity

Ratios are to the 1-unit price (first tier).

| Part | 10 | 100 | 1,000 | 10,000 | Basis |
|---|---|---|---|---|---|
| ACT-ROT | 1.00 | 0.86 | 0.55 | 0.32 | **Sourced** tiers from 6 Alibaba tables: median 0.91 at 50, 0.86 at 100, 0.80 at 200. Beyond 200, **derived** at 15%/doubling. Cross-checks: CMBI now → target is 0.26 (MO-2); mass-production harmonic joints cost RMB 1,500–2,500 ($226–376), or 0.26–0.43 of $882 (AC-33) |
| ACT-LIN | 1.00 | 0.86 | 0.55 | 0.32 | **Derived** (no table found): borrowed from ACT-ROT, since the makers and channel are the same. CMBI now → target is 0.21 |
| HAND | 1.00 | 0.62 | 0.38 | 0.23 | **Derived.** Anchor: US retail RH56 $4,500 (1 unit) against the China 6-DoF market price of RMB 6,000–8,000 ($1,053) at Inspire's >10k/yr (AC-14). Power law from 10 to 10,000 (−13.6% per doubling). CMBI now → target for an Optimus-class hand is 0.29 |
| MOTOR-FL | 1.00 | 1.00 | ~0.38 | ~0.22 | **Sourced** Alibaba frameless tiers: 2–299 → ≥300 gives 0.59 (OD68) and 0.42 (OD25). Beyond 300, **derived** at 15%/doubling. CMBI now → target is 0.23 |
| MOTOR-CL | 0.87 | ~0.51 | ~0.30 | ~0.17 | **Sourced** maxon shop tiers: 1–4 / 5–19 / 20–49 gives 1 / 0.873 / 0.744. Beyond 20, **derived** at 15%/doubling. CMBI now → target is 0.18 |
| DRIVE-UNIT | 0.98 | ~0.95 | ~0.93 | — | **Sourced:** 8-inch 40 N·m hub servo at $245 / 240 / 235 / 230 for 2 / 10 / 50 / 500 units (AC-26). A flat curve, typical of mature AGV hardware. TMTPost: a wheeled chassis falls from RMB 50k to a RMB 30k target (0.6, MO-3) |
| MOTOR-DRV | 0.97 | ~0.89 | — | — | **Sourced:** 8-inch 350 W geared hub at $158 / 153 / 140 for 1 / 10 / 50 units (AC-27). Oriental Motor shows no quantity tiers (PM-9) |

**Takeaways:**
- Marketplace tier tables are shallow. They give 10–25% off by 100–300 units.
- The big falls (to 0.2–0.3×) only appear in industry "now vs mass-production" comparisons.
- So for a 10-robot pilot, use about 1.0× the listed price. For thousands of robots, the evidence supports 0.2–0.35× for actuators, hands and joint motors, and about 0.9× for AMR drive hardware.

### ACT-ROT

**Tier tables** (`price_breaks`). Six Chinese harmonic modules on Alibaba, all search snippets, low confidence:
- $470 → 420 (AC-3)
- $450 / 430 / 340 (AC-8; the listing URL is not certain)
- $608 / 560 / 520 (AC-4)
- $900 / 800 / 720 (AC-5)
- $864 / 748 / 691 (AC-6)
- $999 / 880 / 800 (AC-7)

**Single-price anchors:**
- Waybot $950 FOB Shanghai (AC-10)
- Sichuan 70 mm module $1,111 at a 30-piece minimum order (AC-9)
- Honpine $1,620 in stock at RobotShop (AC-22)
- RobStride 03, a 60 N·m QDD, at $224–269 retail; bulk only by quote (AC-11)
- CubeMars AK10-9 $698.90 at the maker's store, with **no** bulk tiers (AC-1)

**Industry cost-down:**
- CMBI RMB 4,800 → RMB 1,240.
- Quanzhibo (NBD, 3 Apr 2026, AC-12):
  - micro joints with a driver fell from about RMB 1,000 to RMB 300–400;
  - basic joints now cost "hundreds of RMB";
  - its automated line runs at 90 s per joint (it was 20 min), with yield above 96%.
- Joint makers' 2026 capacity runs from 100k to 2M per year (AC-13). Examples:
  - Quanzhibo above 60k a month;
  - Yiyou 100k, rising to 300k;
  - Fulin 2M planned.
- China shipped more than 280k third-party joint modules in 2025 (MIR, AC-35).

**Mass-production anchor.** CMBI's target ($186) sits at about 58,000 units on the derived curve. Bilibili's mass-production harmonic-joint cost of RMB 1,500–2,500 (AC-33) sits at about 10k units on the same curve, so the two agree.

**Site fields** (all labeled):
- **price_qty:** 150 for the CMBI-based sites (derived); 1 for CubeMars; 1,000 for Tuopu (simulated).
- **Lead times** (simulated): 1 week for CubeMars; 12–26 weeks for build-to-print Tier-1s and backlogged makers.
- **Offers:** Tuopu and Sanhua `both` (PM-11, low); Mirle and Hyundai Mobis `both` (simulated); the rest `turnkey`.
- **MOQ:** 1,000 for build-to-print Tier-1s (simulated). These makers likely can't serve a 10-robot pilot.

### ACT-LIN

**No linear-actuator break table or retail price** was found for a humanoid unit. What I have:
- **Volume curve:** borrowed from ACT-ROT (`volume_curves_ac.csv`).
- **Anchors:**
  - CMBI RMB 5,150 → RMB 1,090.
  - The reported Sanhua–Tesla order: $685M at $950–1,200 each ≈ 640k units. So Sanhua's price is a 640k-unit contract price, not one a pilot buyer can get.
  - Caitong (27 Aug 2026, AC-31): body roller screws cost RMB 7,000–28,000 per robot (14 screws, i.e. RMB 500–2,000 each) at a 1M-robot scale.
  - Linear cost shares: roller screw about 64%, force sensor 16%, frameless motor 7% (AC-32, snippet).
- **Exlar and Tolomatic prices:** guesses of $3,500 and $3,000 (simulated, industrial class, US-made).

### HAND

**Retail vs volume:**
- **Retail:** Inspire RH56H1 $4,500 at a US dealer; RH56DFX listed at $6,500 (AC-17).
- **China market** (Xiaguang report, about Sep 2026, AC-14):
  - Inspire shipped about 2,000 hands in 2024 at about RMB 50,000 each;
  - in 2025 it shipped more than 10,000 at under RMB 10,000;
  - 6-DoF models now sell for RMB 6,000–8,000.
- **Inspire's 2026 target:** 30–50k hands (AC-15).
- **Linkerbot:** ships more than 4,000 a month.
- **Industry volume:** 19,200 hands in 2025, about 70,200 expected in 2026.

**Other 1-unit prices** (AC-18):
- DH-5-6 $4,000;
- VEICHI YZ-T6 (tendon) $2,500;
- Hitbot eHand-6 $420 (AC-16; added as a new site and flagged).

**spec_class vocabulary:** `<DoF band>-<drive>`.
- **DoF band:** `6dof` (6 or fewer active DoF), `mid` (7–16), `high` (17 or more).
- **Drive:** `linkage` (linkage or micro screw), `tendon`, `direct` (motor or gear in the joint), `other` (not confirmed).

| Class | Sites |
|---|---|
| `6dof-linkage` | Inspire, Hitbot, Linkerbot (O6), BrainCo (Revo 2), PSYONIC |
| `6dof-tendon` | Topband |
| `mid-linkage` | AgiBot OmniHand, Schunk SVH |
| `mid-direct` | Unitree Dex3-1 |
| `mid-tendon` | Shadow DEX-EE |
| `mid-other` | PaXini DexH13 |
| `high-direct` | Tesollo DG-5F, Zhaowei B20 |
| `high-other` | Sharpa Wave |

- **Reference robots:** HUM (bom.csv) uses the RH56 class, i.e. `6dof-linkage`. Optimus V3's 22-DoF hand would be `high-tendon`.
- **Caveat:** the drive type is background knowledge for most sites.

**Other HAND fields:**
- **Capacity:** Inspire 40,000 (derived from its target); Linkerbot 48,000 (derived); others simulated.
- **Offers:** all `turnkey` except Zhaowei, which is an ODM (`both`, simulated). No hand maker offers assembly-only work.

### DRIVE-UNIT

**Tables and prices:**
- 8-inch hub servo tiers (AC-26).
- ZLTECH 6.5-inch hub $110 FOB from 1 set; sample in 7 days, mass orders 15–30 days (AC-28). This gives **lead time 3.2 weeks** (sourced, low).
- Oz Robotics differential unit, 400 W ×2, $1,368, **13.6 kg** (AC-29).
- Tzbot $1,000–2,100 (AC-30).
- Oriental Motor JP drive unit **derived at $862**: the 400 W package ($742.50) plus a wheel ($119.86).
- EU and other JP makers: guesses (simulated).

**New part × region prices:**
- `*` $960 per wheel (derived);
- CN $684 per wheel (derived; median of five Chinese per-wheel prices).

### MOTOR-FL

- **CubeMars RI series** at the maker's store, 1 unit (AC-2): RI70 $123.9–138.9; RI80 $132.9–147.9 (0.411 kg); RI100 $148.9–163.9. Added as the new site MOTOR-FL.CUBEMARS.NANCHANG at $140.40.
- **RobotShop** sells the RI60 at $132.41 including US tariffs, against $106.40 at the maker: 1.24× (AC-21).
- **Alibaba frameless tiers:** AC-19, AC-20.
- **Kollmorgen, Aerotech and TQ:** still no price. Kollmorgen sells by quote (search snippet).
- **Lead times:**
  - TQ: 21 → 10 weeks;
  - Leadshine: 8 → 16 weeks, because of its backlog of more than 1M units;
  - Kollmorgen and Aerotech: 6 weeks, from the US value.
- **Capacity:** Kinco 230k/yr, derived from H1 2026 output.

### MOTOR-CL

- **maxon DCX 16 L** (re-read, PM-28): €155.68 / 135.89 / 115.89 at 1–4 / 5–19 / 20–49 units; 42 g. The site price is the 20-unit tier.
- **Faulhaber 2232 BX4** at RS: €268.77 for 1 unit (AC-23).
- **Chinese coreless BLDC:**
  - TT Motor 1625: $20 sample; custom orders have an MOQ of 1,000 (AC-24);
  - Reachertech RT2835: $33 at 1,000 units or more (AC-25).

**spec_class vocabulary:**

| Class | Meaning | Sites |
|---|---|---|
| `bare-motor-premium` | Premium bare coreless motor | maxon Sachseln, Nidec, Allient |
| `drive-premium` | Premium motor with gearhead and encoder | maxon KR, Faulhaber |
| `drive-cn` | Chinese hand drive | Moons', Zhaowei, Leili |
| `commodity` | Brushed, no gearhead | Aoyi |

- **Reference robot:** the HUM hand recipe (MOTOR-CL plus a separate SCREW-BALL) implies `drive-cn` or `drive-premium`.

### MOTOR-DRV

- **Oriental BLMR5100K:** $337, re-read: no tiers, single units (PM-9).
- **Geared hub tiers:** AC-27.
- **Kinco, Nidec, SEW and ebm-papst:** guesses (simulated).
- **ZLTECH lead time:** 8 → 3.2 weeks (AC-28).

### Consigned path (assembly-only)

No source quotes an assembly-only price or time for actuators, hands or motors. Every value in `part_values` is **simulated**, with the method stated:

- **Modules** (ACT-ROT, ACT-LIN, HAND, DRIVE-UNIT):
  - Formula: price = labor hours × burdened wage × 2.
  - Hours: 1 h per joint or drive unit; 3 h per hand.
  - Wages: SF $42.4/h (TM-1, TM-2); China about $11/h (PM-23).
  - Results: ACT-ROT about **$20 (CN), $85 (US), $90 (EU)**; HAND **$65 (CN), $255 (US)**.
  - Cross-check: assembly and test at about 5% of the RMB 4,800 module = $36.
- **Motors** (MOTOR-FL, MOTOR-CL, MOTOR-DRV): about 0.6× turnkey. The consigned inputs (magnet, copper, steel) are a small share of a finished motor's price.
- **make_weeks:** 1.5 for modules, 2 for hands, 3 for motors. Anchors: consigned PCBA takes 1–2 weeks (TM-10, TM-11); a winding change adds 3–4 weeks (TM-18).

### Weights (`parts_ac.csv`)

| Part | Old (kg) | New (kg) | Basis |
|---|---|---|---|
| HAND | 1.2 | **0.54** | RH56DFX, sourced |
| ACT-ROT | 2 | **1.7** | Derived component sum; CubeMars QDD is 0.94 |
| ACT-LIN | 1.5 | **1.7** | Derived |
| DRIVE-UNIT | 15 | **6.8** | Half of a 13.6 kg two-wheel unit |
| MOTOR-FL | 0.6 | **0.41** | CubeMars RI80 |
| MOTOR-CL | 0.05 | **0.042** | maxon DCX16 L, bare |

MOTOR-DRV is unchanged at 4 kg: no datasheet weight was found.

## Reality checks

1. **Hitbot eHand-6 at $420 (too good to trust as is).**
   - How it compares:
     - 0.09× Inspire's US retail;
     - 0.21× Linkerbot O6;
     - 0.40× the China 6-DoF market price ($1,053).
   - It is the same class (6-DoF linkage, 0.51 kg), so a spec gap does not explain it.
   - It is a May 2025 **launch** price for the base version without tactile sensors, and the page also offers "Inquire about price".
   - **Recommendation:** keep it at low confidence, or cap it at the China 6-DoF market price, until it is confirmed. Otherwise the model will source every hand there.
2. **The DRIVE-UNIT market value is probably double-counted.**
   - The round-1 `*` value of $1,920 is the median of differential AGV units.
   - The Oz Robotics page shows one such unit holds **two** 400 W motors and two wheels (AC-29).
   - bom.csv counts 2 DRIVE-UNIT per AMR, so the drive train is overstated by about 2×.
   - I give a per-wheel `*` value of $960 and a CN value of $684 (both derived). The merge should decide.
3. **QDD vs harmonic class in ACT-ROT.**
   - RobStride 03 ($245) and CubeMars AK ($399–990) are quasi-direct-drive modules with no torque sensor.
   - RobStride is 0.34× the CMBI harmonic-joint price.
   - This is a spec gap, not a price anomaly. Consider a spec_class for ACT-ROT too.
4. **Steep frameless discount.** The OD25 frameless motor falls to 0.42× at 300 units. That is a tiny motor whose 2–299 price includes a sample premium. The OD68 (0.59×) is closer to joint size. I use their median, 0.50.
5. **CubeMars RI80 ($140 at 1 unit) is below CMBI's China benchmark ($195).**
   - The RI80 has 4.1 N·m peak torque, smaller than an Optimus leg motor.
   - Within 2×, so not flagged, but use it for arm joints.
6. **Aoyi at $15** is 0.07× the CMBI hand motor. Its spec_class is `commodity`, which explains the gap.
7. **The hand volume ratio of 0.23 at 10k is large.**
   - It mixes channel (US dealer retail, likely including duty) and a real 2024–25 price collapse (RMB 50k → under RMB 10k in a year).
   - Treat it as an upper bound on the discount.
8. **Consigned module make prices** ($20–90) are 3–12% of turnkey. This is not a free lunch: the consigned path must still buy every motor, reducer and sensor at tiers 3–4.
9. **Lead-time placeholders replaced** with better-reasoned guesses:
   - maxon and Faulhaber: 21 → 6 weeks;
   - Nidec CL: 21 → 8 weeks;
   - TQ: 21 → 10 weeks.
   - The 21-week placeholder was for tight-market harmonic reducers, not catalog motors.
   - Leadshine FL goes up, 8 → 16 weeks, because of its backlog.

## Couldn't access

See `blocked_ac.csv`, which has 18 rows:
- **6 failed fetches:**
  - Foxtech humanoid motor on Alibaba (empty page);
  - Global Sources joint module (HTTP 429);
  - eRob80 listing (404);
  - Reachertech RT2835 (empty page);
  - Bilibili import guide (empty page);
  - Honpine HTS on DirectIndustry (403).
- **12 pages seen only as snippets.** Alibaba fetches return empty pages, so these need the browser pass. The most important:
  - the AC-8 listing, whose tier table may belong to another URL;
  - the ZLTECH official store tiers;
  - the OD130 frameless motor (humanoid leg size) with no price seen.
- **Also unreadable:** the humanoid.guide Actuation Report preview PDF. It downloaded but holds no figures.

## Open gaps

1. **Linear-actuator price tiers:** none found. The ACT-LIN curve is borrowed.
2. **Western makers with no quote:**
   - frameless: Kollmorgen, Aerotech, TQ (all derived);
   - modules: Schaeffler, Hiwin, Exlar, Tolomatic;
   - drives: SEW, Bonfiglioli, ebm-papst, Nidec drive units. These are all guesses.
3. **Consigned path:** every make_price and make_weeks value is simulated. An RFQ to a contract actuator assembler, or to a motor winder for customer-supplied materials, would settle it.
4. **Lead times:** for hands and most actuators they are guesses. The only sourced lead times are the ZLTECH and ZONL drive figures and a Chinese catalog-joint snippet (5–7 days).
5. **Capacity:** mostly simulated. Sourced or derived only for Inspire, Linkerbot, Kinco, and the Leaderdrive, Shuanglin and Leadshine plans already in the files.
6. **MOTOR-DRV weight:** no datasheet found.
7. **Quantity basis of the CMBI "now" prices:** checked only for ACT-ROT.

## Coverage: count of values by data_kind

| File / field | sourced | derived | simulated |
|---|---|---|---|
| updates: unit_price_usd | 2 | 1 | 13 |
| updates: price_low / price_high | 1 / 1 | 1 / 1 | 13 / 13 |
| updates: price_year | 2 | 1 | 13 |
| updates: price_qty | 17 | 5 | 36 |
| updates: price_basis | 40 | 5 | 13 |
| updates: price_terms | 41 | 4 | 13 |
| updates: lead_time_weeks | 2 | 2 | 45 |
| updates: capacity | 0 | 3 | 52 |
| updates: moq | 18 | 0 | 40 |
| updates: setup_usd | 0 | 0 | 58 |
| updates: offers | 4 | 0 | 53 |
| updates: spec_class | 0 | 21 | 2 |
| updates: us_made | 0 | 0 | 2 |
| **updates total (538)** | **128** | **44** | **366** |
| part_values: lead_time_weeks | 3 | 1 | 21 |
| part_values: make_price_usd | 0 | 0 | 28 |
| part_values: make_weeks | 0 | 0 | 7 |
| part_values: price_usd | 0 | 2 | 0 |
| price_breaks (60) | 53 | 7 | 0 |
| volume_curves (10) | 0 | 10 | 0 |
| parts kg_per_unit (6) | 3 | 3 | 0 |

**What the categories mean:**
- **spec_class** is `derived`: a classification by the stated vocabulary from sourced specs, with the drive type often from background knowledge.
- **Sourced price values** are the two new sites' 1-unit prices. The other priced sites already had sourced or derived prices, which I left alone; I added their quantity basis.
