# Pass 1 data: US import tariffs (track TA)

Researched 2 Dec 2026. Rates file: `data/network/staging/research2/tariffs.csv` (61 rows). Sources: `data/network/staging/research2/sources_tariffs.csv` (TA-1 to TA-24).

## Scope

- **What is covered:** duties collected when one of our tier 1–4 parts enters the US, by program × origin region × part group. Rates are ad valorem on the customs value. For our purposes that is the maker's FOB price. Assists are ignored.
- **Not covered:**
  - Tier-1 modules and robots. They are built in our own US plant, so they never cross the border.
  - Tier-5 raw materials. They are out of the default scope.
- **Main source:** the HTSUS 2026 Revision 23, read directly from hts.usitc.gov (TA-1, TA-2):
  - Column 1 rates for every chosen line.
  - Chapter 99 U.S. notes 16, 20, 31, 39, 50 and 52, and their 9903 headings.
  - Each program's legal text in the Federal Register, read through govinfo.gov and the FR API.
- **Search budget:** 5 of the 25 WebSearch calls were used.
- **How to apply the rates file:**
  - For each origin and part, add the rates of every active row. A row with a specific origin overrides the `*` row of the same program for that part.
  - Then drop any program named in the `excludes` column of an active row.
  - "All-in" rows replace the MFN rate:
    - JP, KR and CH forced-labor rows total 12.5%.
    - EU and TW forced-labor rows total 10%.
  - Example: a Japanese ACT-ROT pays 12.5% in total, not 4% + 12.5%.
- **Classification is my judgement.** Every `hts` code was chosen by me from the HTS text; no CBP ruling was checked. The `confidence` column rates the duty rate for the stated line. Where the line itself is uncertain, the notes say "class=TA judgement" and give the alternatives.

### Totals by origin for sample parts (estimate: sums of the rows, not a source figure)

| Part (MFN) | CN | JP | KR | EU | TW | TH/VN/SG | MY | MX USMCA / non-USMCA |
|---|---|---|---|---|---|---|---|---|
| ACT-ROT (4%) | 4+25+12.5 = 41.5% | 12.5% | 12.5% | 10% | 10% | 4+12.5 = 16.5% | 14% | 0% / 14% |
| BATT-PACK, cells (3.4%) | 3.4+25+12.5 = 40.9% | 12.5% | 12.5% | 10% | 10% | 15.9% | 13.4% | 0% / 13.4% |
| CHIP, POWER-SEMI, IMG-SENSOR (Free) | 50% | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SOC, COMPUTE (Free) | 25% | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAGNET (2.1%) | 2.1+25 = 27.1% | 0 (JP Free) | 0 | 2.1% | 2.1% | 2.1% | 2.1% | 0% |
| HARNESS, CABLE (2.6%) | 2.6+25+25 = 52.6% | 27.6% | 25% | 27.6% | 27.6% | 27.6% | 27.6% | 25% / 27.6% |
| STRUCT, FRAME (2.5%) | 2.5+25+50 = 77.5% | 52.5% | 50% | 52.5% | 52.5% | 52.5% | 52.5% | 50% / 52.5% |
| AL-ALLOY billet (Free) | 0+25+50 = 75% | 50% | 50% | 50% | 50% | 50% | 50% | 50% |

AD/CVD cash deposits come on top of these totals, for example on electrical steel and Chinese aluminium extrusions (see below).

## Findings by program

### MFN (Column 1 general), HTS Rev 23. TA-1, high

- Every chosen line was read from the HTS export. Dutiable lines:
  - 8501.31.40 actuators and frameless motors: 4%
  - 8501.32.20 drive motors: 2.9%
  - 8501.10.40 coreless motors: 4.4%
  - 8483.40.50 reducers: 2.5%
  - 8483.40.80 screws: 3.8%
  - 8482.50.00 bearings: 5.8%
  - 8716.90.50 wheels: 3.1%
  - 8302.20.00 casters: 5.7%
  - 8538.90.30 PCBAs: 3.5%
  - 8507.90.80 BMS: 3.4%
  - 8507.60.00 Li-ion cells and packs: 3.4%
  - 8505.11.00 magnets: 2.1%
  - 8544.11.00 magnet wire: 3.5%
  - 7616.99.51 aluminium structure: 2.5%
  - 8544.42.90 harness and cable: 2.6%
- Free lines:
  - Industrial-robot parts (8479.90.95).
  - All sensors (9031.80.80, 9031.49.90, 9014.80.50, 8525.89.50).
  - Driver boards (8504.40.40) and compute (8471.50.01).
  - Chips and semiconductors (8542, 8541).
  - Electrical and gear steel, and aluminium billet.
- Reference only: the finished robot (8479.50.00) is 2.5%.
- Classification alternatives that change the rate:
  - Motors: AC multi-phase 8501.52.40 is 3.7%.
  - Bearings: thin-section ball bearings 8482.10.50 are 9%.
  - PCBA:
    - 8473.30.11 is Free.
    - It is also on the forced-labor exemption list, so the choice of line flips both the MFN rate and the exemption.
  - Aluminium extrusions: 7604.29 is 2.6–5%.
  - STRUCT as steel 7326.90.86: 2.9%.
- Special columns (preferences):
  - KORUS ("KR") is Free on every chosen line.
  - The US–Japan agreement ("JP") is Free only on 8505.11 (magnets) and 8538.90.30 (PCBAs).
  - USMCA ("S") is Free on all lines.
  - SG and IL FTAs are Free, but our SG and IL parts are already Free.

### USMCA. TA-1, TA-2, TA-18 (medium)

- USMCA-originating goods of Mexico or Canada enter free. They are also exempt from the forced-labor duty when entered free:
  - Note 52(h), heading 9903.05.94 (Mexico).
  - Note 52(g), heading 9903.05.93 (Canada).
- Section 232 metals still applies to USMCA goods (note 16(b)). The only USMCA carve-outs there are quotas and the (xi) mobile-equipment rule.
- Status:
  - The US declined to extend the agreement at the 1 Jul 2026 joint review, which starts annual reviews.
  - The agreement stays in force to 2036 and preferences are unchanged. Source: GT Law, 13 Jul 2026, secondary, page read.
- Non-originating Mexican goods pay MFN + 10% forced-labor duty.
- Risk: BATT-PACK built in Mexico from Asian cells may fail the rules of origin.

### IEEPA and Section 122 (history only, no rows)

- **IEEPA:**
  - IEEPA tariffs were voided by the Supreme Court on 20 Feb 2026.
  - "Ending Certain Tariff Actions": 91 FR 9437 (TA-22, title only).
- **Section 122** (Proclamation 11012, 91 FR 9339; TA-10, high):
  - 10% surcharge on all imports from 24 Feb 2026 for 150 days.
  - The HTS heading 9903.03.01 shows +10%. The compiler's note says it expired at the end of 23 Jul 2026.
  - 15% is only the statutory ceiling.
- **What replaced it from 24 Jul 2026:**
  - Not Section 338, which has been used only on Canadian dairy, alcohol and motor vehicles. Those duties were temporarily suspended by 91 FR 54789 (TA-17, titles only).
  - The replacement is the Section 301 forced-labor duty (below) together with the restructured Section 232 metals regime.

### Section 301 China, tech-transfer action (note 20). TA-2, high

- Rates:
  - Lists 1, 2 and 3: +25% (9903.88.01, .02, .03).
  - List 4A: +7.5% (9903.88.15).
- Every assembled part we buy falls on List 1, 2 or 3.
  - List 1:
    - HAND, MOTOR-CL, the screws, BEARING.
    - The 9031.80 sensors, IMU, LIDAR, DRIVER, BMS, CU-WIRE.
  - List 2: actuators, frameless motors, drive units and drive motors (8501.31/.32).
  - List 3:
    - Reducers, WHEEL, CASTER, cameras and sensor heads.
    - SOC/COMPUTE, PCBA, STRUCT/FRAME, HARNESS/CABLE.
  - List 4A applies to none of our chosen lines.
- The 2018–19 start dates were not re-verified, so `effective_from` is blank.
- **Exclusions:**
  - 178 product exclusions are extended through 9 Jan 2027 (91 FR 72610; TA-11).
  - The only ones near our parts are List 2 DC-motor exclusions under 8501.31.4000. One of them is broad: "DC electric motors, with an output exceeding 74.6 W but not exceeding 735 W, containing lead wires and an electrical connector".
  - That could cover some Chinese frameless motors or actuators. It is not applied, because it needs a per-part ruling and expires in 5 weeks.
  - None of the exclusions covers 8479.90.95 robot parts.

### Section 301 China, four-year review (note 31). TA-2, high

- **9903.91.01, +25% from 27 Sep 2024:**
  - Covers electrical steel (7225.19, 7226.19), gear steel (7228.30/.50/.60) and aluminium (7601.20.90, 7604.29). Verified against the note 31(b) list.
  - These lines are not on Lists 1–3.
- **9903.91.05, +50% from 1 Jan 2025:**
  - Covers all of 8541.10–8541.90 and 8542.31–8542.90: CHIP, POWER-SEMI, IMG-SENSOR.
  - Note 31(f)(ii): the rate "shall be increased on June 23, 2027". USTR will publish the amount at least 30 days ahead, so that row's rate is blank.
- **9903.91.06, +25% from 1 Jan 2026:**
  - Covers 8507.60.00 (all Li-ion cells and packs, EV or not), 8505.11.00 (magnets) and natural graphite 2504 (tier 5).
- The four-year-review lines are not on Lists 1–4A, so the rates do not double up.
- 9903.91.12/.13 (intermodal chassis, from 10 Jan 2027) do not touch our wheels.

### Section 301 forced-labor duty (note 52). TA-3 + TA-2, high

- **Primary notice:** USTR, "Notice of Actions in Section 301 Investigations of Acts, Policies, and Practices of Various Economies Related to the Failure of Each Economy To Impose and Effectively Enforce a Prohibition on the Importation of Goods Produced With Forced Labor".
  - 91 FR 47318, FR Doc 2026-15181, published 28 Jul 2026.
  - 60 investigations, opened 12 Mar 2026.
- **Effective:** entries from 12:01 a.m. ET on 24 Jul 2026.
  - In-transit exception (9903.05.85): goods loaded before 24 Jul and entered before 28 Jul.
- **Rates (headings 9903.05.20–.84):**
  - **+12.5% on top of MFN:** China, Hong Kong, Vietnam, Thailand, Singapore, Philippines, Israel, Brazil, Australia, Chile, Norway, UAE, Peru, Colombia, Türkiye, and others.
  - **+10% on top of MFN:** Mexico, Canada, UK, India, Malaysia, Indonesia, Argentina, Bangladesh, Cambodia, Ecuador, El Salvador, Guatemala, Honduras, Jordan, Pakistan, Sri Lanka, Trinidad and Tobago.
  - **12.5% all-in:**
    - Japan, Korea and Switzerland. The Column 1 rate plus the additional duty totals 12.5%. There is no addition if Column 1 is ≥12.5%.
    - For Korea, a KORUS Free rate counts as the Column 1 rate, so the total is still 12.5%.
  - **10% all-in:** EU member states and Taiwan.
  - TA-3 calls these caps consistent with the Agreements on Reciprocal Trade. That is the form in which the JP, KR, EU and CH deals now show up in collected duty.
- **Stacking:**
  - Stacks with all other subchapter III duties, including China Section 301 (note 52(a)).
  - FTA preferences do not exempt, except USMCA goods entered free.
- **Exempt products** that matter for us:
  - Note 52(b) general list:
    - 8471.50.01 (SOC, COMPUTE).
    - 8541.10–8541.90 and 8542.31–8542.90 (CHIP, POWER-SEMI, IMG-SENSOR).
    - 8505.11.0070 (sintered NdFeB, our MAGNET).
    - 8473.30.11, 9031.41, 9031.49.70, 9031.80.40. None of these is our default line.
  - Note 52(f)(1): articles subject to the Section 232 metals headings 9903.82.02 and .04–.26:
    - AL-ALLOY, ESTEEL, GEAR-STEEL, STRUCT, FRAME.
    - HARNESS, CABLE and WHEEL, if over the 15% metal-weight test.
  - Note 52(f)(7): semiconductor articles of 9903.79.01.
  - Country lists in note 52(j) (UK, EU, CH, Malaysia, Taiwan and others) contain none of our lines.
- **Non-exempt parts (28):** HAND, actuators and motors, reducers, screws, BEARING, CASTER, all 9031/9014 sensors, LIDAR, cameras and sensor heads, DRIVER, PCBA, BMS, cells and packs, CU-WIRE.
  - Note: 8544.11 magnet wire is not a Section 232 copper line. The copper exemption covers only 7401–7405.
- **Region splits in the CSV.** Within a region, rates differ by country, so rows are split by which country actually makes the part:
  - **EU:**
    - 10% all-in.
    - BMS and TORQUE-SENS are 12.5% all-in, because the only EU-region makers are Swiss.
    - Swiss sites for FT-SENS, IMU, MOTOR-CL and SCREW-PR would also be 12.5%.
    - The GB HAND maker pays MFN Free + 10% = 10%, the same as the EU rate.
  - **SEA:**
    - +10% for BATT-PACK, BMS and CELL-NMC (Malaysia is the only SEA maker).
    - +12.5% for the rest (Thailand, Vietnam, Singapore).
  - **ROW:**
    - +12.5% for Israel (DRIVER, ENCODER) and Brazil (BATT-PACK).
    - +10% for India (PCBA) and Canada (CU-WIRE, FT-SENS; free if USMCA).

### Section 301 Brazil (note 50). TA-12 + TA-2, high

- +25% on all products of Brazil (9903.05.01), effective 22 Jul 2026 (91 FR 45516).
- 8507.60 is not in the general exemption list, so the Brazil BATT-PACK maker pays 3.4% + 25% + 12.5% = 40.9%.
- USTR proposed a modification on 30 Nov 2026 (91 FR 77282). Not reviewed.

### Section 232 metals (note 16). TA-4, TA-5, TA-6 + TA-2, high

- **Basis:** Proclamation 11021 (2 Apr 2026, effective 6 Apr 2026).
  - The duty base is now the full customs value, not the metal content.
  - Outside chapters 72, 73, 74 and 76, the duty applies only if the listed metal is ≥15% of the article's weight (note 16(c)).
- **Rates:**
  - **50% (9903.82.02), lists (i)–(v):**
    - Aluminium articles 7601 and 7604–7609.
    - 7616.99.51, all stat suffixes.
    - Steel 7206–7229, including 7225, 7226 and 7228.
    - Derivative steel 7326.90.86.
    - Copper 7406–7419.
    - For us: AL-ALLOY, ESTEEL, GEAR-STEEL, STRUCT, FRAME.
  - **25% (9903.82.09), lists (vi)–(viii) and (xi):**
    - 8544.42.90 (copper list; HARNESS, CABLE).
    - 8716.90.50 (aluminium and steel lists; WHEEL).
    - 8302.20.00 (aluminium list only; CASTER).
    - 8482.10.50 thin-section ball bearings.
    - 8483.40.5020 (wind-turbine gearboxes only, not our reducers).
  - **15% all-in (9903.82.10), Annex III lists (ix)–(x):**
    - Includes 8479.90.95 (HAND), 8479.89.55/.65 and 8479.89.9599.
    - Runs 6 Apr 2026 to 31 Dec 2027. From 1 Jan 2028 it becomes 25% additional (Proclamation 11021, clauses 5 and 7).
  - **10%:** where ≥85% of the metal is US-melted or US-smelted (note 16(e), Proclamation 11032 clause 4).
  - **UK-melted metal:** 25% or 15%.
- **Not on any list:**
  - 8479.50 (robots).
  - 8501 (motors and actuators).
  - 8483.40.50 except .5020, and 8483.40.80 (screws).
  - 8482.50.
  - 8544.11 (magnet wire).
  - All 85/90 sensors and electronics.
- **Proclamation 11032** (1 Jun 2026, effective 8 Jun 2026; TA-5, TA-6):
  - Added Annex I-C mobile industrial equipment (list (xi)) at 25%.
  - That list is 15% all-in for Japan, Korea, EU, Switzerland, Taiwan, UK and a few others (9903.82.22).
  - Through 31 Dec 2027.
- **Note 16(k):** gives 15% all-in to chapter 84/85/87 parts from lists (vi)–(viii) used only to make equipment on lists (ix)–(xi). Our robots (8479.50) are not on those lists, so 16(k) is not applied. If AMRs were classified 8427, 8428 or 8479.89, harness and wheels could drop to 15%.
- **Proclamation 11045** (20 Jul 2026; TA-21): an onshoring incentive for primary aluminium. No rate change for us.
- **Rows marked "estimate":**
  - HARNESS/CABLE and WHEEL: in the default. I assume they pass the 15% metal-weight test.
  - CASTER and HAND: alternative rows, not in the default.
  - STRUCT and FRAME: in the default (50% on full value). Saved as an alternative by mistake at first; fixed on 2 Dec 2026 (D-037).

### Section 232 semiconductors (note 39). TA-8 + TA-2. Held back, D-013

- Proclamation 11002 (14 Jan 2026): 25% from 15 Jan 2026 (9903.79.01).
- Scope is limited to advanced logic chips and modules inside narrow performance and DRAM-bandwidth bands that target data-centre accelerators. Everything else goes to 9903.79.02 with no duty.
- 9903.79.08 also exempts non-data-centre civil industrial use.
- Recorded as one row for COMPUTE/SOC, labelled "held back, D-013". It should not be active for our robot SoC modules.

### Section 232 robotics (Proclamation 11077). TA-7, high

- Signed 28 Oct 2026 (91 FR 69199, 2 Nov 2026). It finds a national-security threat but sets no rate, product list or date.
- It directs negotiations, with an update to the President within 180 days (about 26 Apr 2027).
- FR API searches through 27 Nov 2026 found no later robotics rate notice.
- No row. This is the scenario to sweep.

### Section 232 polysilicon (Proclamation 11052). TA-9, note only

- Minimum import prices plus 15% on downstream derivatives, from 4 Dec 2026. Stockpiling rule: 91 FR 60505.
- Covers polysilicon, wafers, and solar cells and modules. None are our parts. Li-ion cells are not polysilicon derivatives.

### Other actions, note only

- **Section 232 wind turbines** (Proclamation 11074, 91 FR 68001; TA-23): not our parts.
- **Section 338** (Canada only; TA-17): not our parts.

### AD/CVD orders (note only; company-specific rates not collected)

- **Non-oriented electrical steel (ESTEEL):**
  - AD/CVD orders on China, Germany, Japan, Korea, Sweden and Taiwan were continued after the second sunset review (91 FR 28573, 18 May 2026; TA-13).
  - They hit ESTEEL from CN, JP, KR, and DE in our EU region. Our AT maker is not named in the orders.
- **Aluminium extrusions from China:**
  - AD and CVD orders are in force (2024–25 reviews 91 FR 53224 and 51662; TA-14).
  - Relevant to AL-ALLOY extrusions and STRUCT from CN.
  - The 2024 cases on about 14 more countries had affirmative final Commerce determinations (89 FR 80452 and others; TA-24). The ITC outcome was not checked.
- **Aluminium wire and cable from China:** orders continued (90 FR 26007; TA-16). This only matters if a harness uses aluminium conductors.
- **Active anode material (graphite) from China:** final affirmative AD/CVD (91 FR 7247/7261; TA-15). Tier 5.
- No AD/CVD order was found on NdFeB magnets or copper magnet wire.

## Reality checks

1. **Section 122 rate, R-006 vs primary.**
   - R-006 says the surcharge was "raised to 15%".
   - Proclamation 11012 and HTS 9903.03.01 both say 10%; 15% is only the statutory ceiling.
   - It expired on 23 Jul 2026, so it has no effect on the pilot. Flag for R-006.
2. **Forced-labor duty, design default vs primary.**
   - The design default is "12.5% China, 10% elsewhere". China is confirmed.
   - "Elsewhere" is wrong in both directions:
     - Thailand, Vietnam, Singapore, Israel and Brazil pay +12.5%, not +10%.
     - Japan, Korea and Switzerland are 12.5% all-in, EU and Taiwan 10% all-in. These replace MFN rather than add to it.
   - Chips, SoCs, compute, magnets and Section 232 metal articles are exempt. So are USMCA goods.
3. **Section 232 metals, design "15% on metal parts" vs primary.**
   - Actual rates:
     - Aluminium and steel articles (STRUCT, FRAME, AL-ALLOY, ESTEEL, GEAR-STEEL): 50% of full value.
     - Harness, cable and wheels: 25%.
     - 15% only for Annex III machinery lines, until 2027.
   - The 15% in R-006 (Wipfli) is the Annex III rate.
   - CU-WIRE (8544.11 winding wire) is not a Section 232 line. The design lists copper wire as a 232 part; it should get MFN 3.5% + the forced-labor duty instead.
4. **China 301, design "25% on all Chinese parts" vs primary.**
   - 25% is right for every assembled part.
   - The other two groups follow different rules:
     - Chips, power semiconductors and image sensors: 50%, with a further rise due 23 Jun 2027.
     - Cells, packs, magnets, steel and aluminium inputs: 25% under the four-year review, not under the lists.
5. **"General rate 2.5%" placeholder for JP, EU, KR, TW, SEA and ROW.**
   - Actual MFN on our lines runs from Free to 5.8% (bearings). Korea is 0 under KORUS.
   - Since 24 Jul 2026 the forced-labor duty dominates for non-exempt parts.
6. **Mexico 0% placeholder.**
   - Right only for USMCA-originating, certified goods.
   - Non-originating goods pay MFN + 10%.
   - Mexican STRUCT and AL-ALLOY pay 50% Section 232 regardless.
7. **Values that look off but are correct:**
   - Japanese magnets at 0%: the JP special rate is Free and NdFeB is exempt from the forced-labor duty.
   - Chinese HARNESS at 52.6% and STRUCT at 77.5%: List 3 plus Section 232 stack; the forced-labor duty does not apply to 232 articles.
   - Chinese AL-ALLOY at 75%.
8. **Flagged: CASTER and HAND.**
   - Their Section 232 status depends on metal weight, so the totals can jump.
   - CASTER: from 5.7% + 12.5% to 5.7% + 25%.
   - HAND: from 12.5% to 15% (both Thai/Vietnamese/Singaporean-origin examples).

## Couldn't access

- **federalregister.gov document pages**, for example https://www.federalregister.gov/documents/2026/07/28/2026-15181/notice-of-actions-in-section-301-investigations-of-acts-policies-and-practices-of-various-economies.
  - They redirect to a bot check (unblock.federalregister.gov).
  - They hold the same notices. Worked around through govinfo.gov HTML and the FR API, so no content was lost.
- **Not opened** (no block; skipped for budget). Used only as search-result summaries and given low weight:
  - White & Case USMCA alert (TA-19).
  - CRS IF11120 on the Japan deal (TA-20). It says the deal was reaffirmed in March 2026.

## Open gaps

1. **Binding classification of assembled parts.**
   - Parts affected: actuators and frameless motors (DC vs AC, power band), drive units, LIDAR, sensor heads, PCBAs (8538.90.30 vs 8473.30.11) and the hand.
   - The choice moves MFN by 0–5 points and flips forced-labor exemptions.
   - Next step: CBP CROSS rulings (rulings.cbp.gov), not searched.
2. **Metal-weight shares** for HARNESS, CABLE, WHEEL, CASTER and HAND.
   - These decide between Section 232 (25%, or 15% all-in) and the forced-labor duty (10–12.5%).
   - The BOM track may have the masses.
3. **Country splits inside regions.**
   - EU: CH, GB and NO vs member states. SEA: MY vs TH, VN and SG. ROW: IL and BR vs IN and CA.
   - The CSV splits by which country makes each part today. A new maker in another country of the same region would get the wrong rate. Pending O-010.
4. Amount of the China semiconductor increase on 23 Jun 2027.
5. Outcome of the robotics Section 232 negotiations (update due about 26 Apr 2027).
6. Company-specific AD/CVD cash deposits for ESTEEL and Chinese aluminium extrusions; ITC outcome of the 2024 extrusion cases.
7. The List 2 DC-motor exclusion for Chinese motors, valid to 9 Jan 2027, and whether it covers our MOTOR-FL or ACT-ROT.
8. Tier-5 materials not rowed. Brazil's 30 Nov 2026 proposed modification not reviewed.
