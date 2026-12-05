# Prices: motion and mechanical parts (track prices-motion, refs PM-n)

Research date: 2026-12-02. Builds on `docs/research/network/suppliers-motion.md`, `bom.md` and `chrome-pass.md`; it does not repeat them.

## Scope

**Parts:** ACT-ROT, ACT-LIN, MOTOR-FL, MOTOR-CL, MOTOR-DRV, RED-HARM, RED-PLAN, SCREW-PR, SCREW-BALL, BEARING, ENCODER, TORQUE-SENS, FT-SENS, TACTILE, DRIVER, DRIVE-UNIT, WHEEL, CASTER, HAND, FRAME, STRUCT.

**Priority, as briefed:**
1. Parts with no price anywhere: DRIVE-UNIT, MOTOR-DRV, RED-PLAN, WHEEL, CASTER, FRAME, STRUCT.
2. Actuators and hands.
3. Reducers, motors, screws, sensors and drivers.

**Output files:**

| File | Rows |
|---|---|
| `data/network/staging/research2/updates_prices-motion.csv` | 52 updates to 22 existing sites |
| `data/network/staging/research2/suppliers_prices-motion.csv` | 7 new sites |
| `data/network/staging/research2/part_values_prices-motion.csv` | 18 market-level values |
| `data/network/staging/research2/sources_prices-motion.csv` | PM-1 to PM-34 |

I also cite three existing refs: BO-S5 (humanoid.guide joint-cost article, which I re-read), BO-S2 and BO-S14.

**Conventions:**
- **Currency.** Rates are from Alpha Vantage, 3 Dec 2026 04:03 UTC (PM-32): EUR 1.08237, GBP 1.29724, NZD 0.540777 and IDR 0.000054 US$ per unit. CNY uses 6.65 per US$ to match the earlier files (the live rate was 6.661).
- **Volume.** Unless stated, a price is a 1-unit retail, distributor or list price, which is the small-buyer price. The pilot needs tens to a few hundred of each part: 20 hands, 20 drive units, 40 casters, about 120 hand motors and 140 linear actuators for 10 humanoids.
- **Ranges.** Where a range is given, the unit price is its midpoint, as in the existing rows.
- **Search budget.** All 25 searches were used.

## Findings

### Priority 1: parts that had no price

**DRIVE-UNIT (AMR wheel drive)**

| Site or market | Value (US$) | Volume, year | Source | Conf. |
|---|---|---|---|---|
| DRIVE-UNIT.ZLTECH.SHENZHEN | 260 (range 260–722) | 1 unit, undated | PM-7, PM-8 (snippets) | low |
| Market (*), OTTO 600-class units | 1,920 (1,368–3,400) | 1 unit, undated | PM-6, PM-5 | low |

- **ZLTECH.** The figure is the ZLLG80-ASM800 8-inch 800 W hub servo: motor, tyre and encoder in one, with no gearbox. It is rated 300 kg per pair of wheels, which is light for an OTTO 600.
  - $260 at a US reseller (backordered).
  - Rp13.38M ≈ $722 in Indonesia, with a 22-day preorder.
  - I used the lower figure because it is closer to a factory price.
- **Market value.** Three units fit the OTTO 600 class (400–750 W, 800–1,500 kg rated):
  - AGV Motor 400 W / 800 kg: $1,368. AGV Motor 750 W / 1,500 kg: $1,920 (Oz Robotics).
  - ZONL ZLCS-160 400 W / 1,101 kg differential assembly: $3,400, special order (RobotShop).
  - Value = their median. The makers' cities aren't given, so I added no supplier rows.

**MOTOR-DRV (AMR wheel motor)**
- **MOTOR-DRV.ORIENTAL-MOTOR.JP: $337** (high, PM-9). BLMR5100K-A-F, a 100 W BLV R Type motor from the maker's AGV/AMR line. Oriental Motor USA web price, page © 2026.
  - The matching driver, BLVD-KRD, is $499 (new row DRIVER.ORIENTAL-MOTOR.JP).
  - The 400 W R Type package (motor, gearhead and driver) is $737–748 (PM-10, snippet). An OTTO 600 likely needs the 400 W size.
- **MOTOR-DRV.ZLTECH.SHENZHEN: $260** (260–722, low). The same hub motor as above, which is also a complete wheel.

**RED-PLAN (planetary gearbox)**

| Site or market | Value (US$) | Notes | Source | Conf. |
|---|---|---|---|---|
| RED-PLAN.APEX-DYNAMICS.TAICHUNG | 574.99 | AB090-S2-P2, 90 mm precision, new open-box at a reseller, undated. Lead time 3.5 weeks (an Apex ADR090 is made to order in 3–4 weeks at a UK distributor) | PM-14, PM-33 (snippets) | low |
| RED-PLAN.NEUGART.KIPPENHEIM | 224.50 | PLE 80 economy planetary, new at a reseller, undated | PM-15 (snippet) | low |
| Market (*) | 230 (160–300) | humanoid.guide: a planetary costs about 1/5 of a $800–1,500 high-end harmonic. $800/5 = 160; $1,500/5 = 300 | BO-S5 | estimate |

**WHEEL (AMR drive wheel)**
- **Market (*): $119.86 ($74.74–164.98)** (low, PM-19). Richmond (NZ) 200 mm polyurethane drive wheels, 85A tread, cast-iron hub, rated 700 kg.
  - NZ$138.20 and NZ$305.08 ex GST, × 0.540777 = $74.74 and $164.98.
  - These are the only drive-wheel prices found. No price for Colson, Hamilton, Blickle, Tente or Elesa drive wheels.

**CASTER**

| Site | Value (US$) | Notes | Source | Conf. |
|---|---|---|---|---|
| CASTER.HAMILTON-CASTER.HAMILTON | 91.95 (78.32–117.70) | 6-inch swivel S-626-MB, sale price; 6-inch rigid with polyurethane-on-aluminium wheel $78.32; MSRP up to $117.70. Access Casters, read 2 Dec 2026 | PM-16 | low |
| CASTER.COLSON.JONESBORO | 220.99 (31.59–220.99) | 4-inch 600 lb swivel plate caster, the size an OTTO 600 needs (about 850 kg gross on 2 drive wheels and 4 casters ≈ 140 kg per wheel). The 275 lb light model is $31.59. Zoro | PM-18, PM-17 (snippets) | low |

**STRUCT and FRAME (US$ per kg)**

No source quotes machined aluminium by the kg, so every value here is my derivation (confidence `estimate`) from sourced per-part prices and shop rates.

How the values are derived:
- **China, base part.** RJC (a Shenzhen shop, Jul 2025, PM-20) gives small-part prices of 1 pc $50–120, 10 pcs $15–30 and 100 pcs $5–10. Its worked example is a 6061 part of 100×40×10 mm, 100 pcs, anodized, $680–1,020 in total.
- **Mass.** Envelope 40 cm³ × 2.70 g/cm³ = **0.108 kg**.
- **China, 10 pcs.** $15/0.108 = **$138.9/kg**; $30/0.108 = **$277.8/kg**; midpoint **$208.3/kg**.
  - This assumes the 10-pc band fits the example's size. Its 100-pc band ($5–10) matches the example's $6.80–10.20.
- **China, 100 pcs.** $6.80/0.108 = **$63.0/kg**; $10.20/0.108 = **$94.4/kg**; midpoint **$78.7/kg**.
- **US and EU.** Scaled by the shop-rate ratio.
  - RJC: China $20–30/h; USA and Germany $60–100+/h. The ratio runs 60/30 = 2.0 to 100/20 = 5.0, midpoint 80/25 = 3.2.
  - Jiga 2026 (PM-21) gives US 3-axis milling at $35–80/h.
  - 10 pcs: 208.3 × 3.2 = **$666.7/kg** (138.9 × 2.0 = 277.8 to 277.8 × 5.0 = 1,388.9).
  - 100 pcs: 78.7 × 3.2 = **$251.9/kg** (126–472).
- **Mexico.** No Mexican shop rate was found, so I set it equal to China.
  - Mexican operators cost $2.50–4.70/h against China's $6.50–8.00/h (PM-23).
  - A Mexican CNC operator earns $8,787/yr against $54,320 in the US, 6.2× less (PM-22).
  - China's precision base is stronger for tight tolerances (PM-25).
- **Cross-checks:**
  - X.PIN: structural parts are 10% of a China humanoid's BOM. 10% × $46k / 17–25 kg of aluminium = **$184–271/kg** (BO-S5, BO-S2, BO-S14). With the 2026 low-case BOM ($20–35k) it is $80–206/kg. This matches the China 10-pc range.
  - CICC's future mass-production figure: RMB 6,000 per robot / 21 kg / 6.65 = **$43/kg** (2025, PM-24).
  - Jiga's US aluminium bracket costs $55 at 10 pcs and $38 at 100 pcs (size not given).
- **Steel option** (welded frames such as an AMR chassis). Steel costs $2–5/kg (PM-21), and raw material is 30–40% of a steel frame's cost (PM-31).
  - $2/0.40 = **$5.0/kg**; $5/0.30 = **$16.7/kg**; mid $3.5/0.35 = **$10.0/kg**.
  - Building steelwork is simpler than a machine chassis, so treat this as a floor.
- **Lead time** (CN and MX): CNC prototypes take 7–15 days to machine, i.e. **1.0–2.1 weeks, mid 1.6** (PM-25, low). Shipping is extra: China 4–8 weeks in total to the US, Mexico 2–3 weeks.

| part, region | 10 pcs per part (US$/kg) | 100 pcs per part (US$/kg) |
|---|---|---|
| STRUCT CN | 208.3 (138.9–277.8) | 78.7 (63.0–94.4) |
| STRUCT US | 666.7 (277.8–1,388.9) | 251.9 (125.9–472.2) |
| STRUCT MX | 208.3 (138.9–277.8) | — |
| STRUCT EU | 666.7 (277.8–1,388.9) | — |
| STRUCT * steel | 10.0 (5.0–16.7) | — |
| FRAME CN / US / MX / EU / * steel | same as STRUCT (FRAME = STRUCT kg for kg in bom.csv; no assembly premium found) | — |

### Priority 2: actuators and hands

**ACT-ROT**
- **New site ACT-ROT.CUBEMARS.NANCHANG: $748.90 ($398.90–989.90)** (medium, PM-12). From the maker's own store, 1 unit.
  - AK10-9 V3.0 (18 Nm rated, 53 Nm peak): $698.9–798.9.
  - Range runs from the AK70-10 ($398.9) to the AK80-64 (120 Nm peak, $989.9).
  - These are quasi-direct-drive planetary modules with a built-in driver and encoder, and no torque sensor. The city comes from background knowledge.
- **No price found:**
  - MyActuator (Suzhou Micro Actuator, Kunshan; PM-13). It lists RH harmonic modules RH-14 to RH-32 but no prices.
  - Honpine harmonic joint modules: about $1,400–2,000 retail. EYOU modules: from about $495 to $1,341 (PM-34, snippets). Both makers are unlocated, so these are notes only.
- **Offers.** Schaeffler and Tuopu sell their own finished modules; Harmonic Drive sells integrated actuators (PM-11). That is not evidence against assembly-only work, so I left `offers` blank for them.

**ACT-LIN**
- **ACT-LIN.SANHUA.CN: `offers` = both** (low, PM-11). humanoid.guide (Sep 2026) reports Sanhua as the "sole assembler of Optimus linear actuators", while Tesla "designs every actuator itself and contracts out the manufacturing". So Sanhua builds to a customer's design. Whether Tesla supplies the inputs is not stated.
- **Not found:** prices for Exlar, Tolomatic, Schaeffler or Hiwin.
- **Not found:** any contract actuator-assembly price (make_price_usd) or make time. Contract manufacturing found so far is at robot level: Bosch for Humanoid, Jabil for Apptronik.

**HAND** (1 unit, retail, US storefronts unless stated)

| Site | Value (US$) | Spec | Source | Conf. |
|---|---|---|---|---|
| HAND.INSPIRE.BEIJING (range only) | low 4,500, high 10,500 | RH56 6-DoF; RH56H1 $4,500 (Aug 2026); RH56DFX $5,600–8,199 at two dealers (Aug 2026), $10,500 (Nov 2026). unit_price left at $4,500 | PM-2, PM-1 | medium |
| HAND.PSYONIC.SAN-DIEGO | 8,000 | Ability Hand ("UDS 8,000", aggregator, undated) | PM-3 | low |
| HAND.SCHUNK.LAUFFEN | 37,500 (25,000–50,000) | SVH | PM-3 | low |
| HAND.TESOLLO.KR | 21,000 | DG-5F-S | PM-3 | low |
| HAND.SHADOW.LONDON | 80,000 (60,000–100,000) | DEX-EE (aggregator). Shadow Hand Plus €110k incl. installation (Shadow, 2022) | PM-3, PM-4 | low |
| HAND.SHARPA.SINGAPORE | 55,000 (2026) | Wave, 22 active DoF | PM-1 | low |
| new HAND.LINKERBOT.BEIJING | 2,000 | O6, 6 active DoF; L20 $9,999 | PM-1 | low |
| new HAND.BRAINCO.HANGZHOU | 7,150 (5,400–8,900) | Revo 2 | PM-2, PM-1 | low |
| new HAND.AGIBOT.SHANGHAI | 6,249 (4,999–7,499) | OmniHand 2025, 10 active DoF | PM-1, PM-2 | low |
| new HAND.UNITREE.HANGZHOU | 8,359.50 (5,199–11,520) | Dex3-1, 3 fingers, 7 DoF | PM-2, PM-1 | low |
| new HAND.PAXINI.SHENZHEN | 17,088.50 (14,377–19,800) | DexH13, 13 active DoF | PM-1, PM-2 | low |

- The new makers' cities are from background knowledge, except PaXini's, which matches its tactile row.
- No hand maker was found to offer assembly-only work.

### Priority 3: other components

| Site | Value (US$) | Notes | Source | Conf. |
|---|---|---|---|---|
| MOTOR-CL.MAXON.SACHSELN | 125.44 (125.44–168.50), was 600 | Maker's shop, DCX 16 L motor only: €115.89 at 20–49 pcs, €135.89 at 5–19, €155.68 at 1–4; 50+ on request | PM-28 | high |
| FT-SENS.ATI.APEX | 6,500, was the 2,600 estimate | Gamma SI-32-2.5 | PM-26 | low |
| FT-SENS.BOTA.ZURICH | 5,430 | SensONE | PM-26 | low |
| FT-SENS.ROBOTIQ.LEVIS | 10,643 | FT 300-S | PM-26 | low |
| TACTILE.XELA.TOKYO | 800 | uSkin fingertip. Same page: GelSight Mini $500, not applied to the GelSight row, which prices the Digit 360 | PM-26 | low |
| DRIVER.ELMO.IL | 1,627.68 (2025) | Gold Solo Twitter 25A/100V on eBay, May 2025 | PM-27 | low |
| new DRIVER.ORIENTAL-MOTOR.JP | 499 | BLVD-KRD AMR wheel-motor driver | PM-9 | high |
| BEARING.IKO.JP | 366.36 | CRBS 808T1 slim crossed-roller, 0.122 kg, made in Japan. UK distributor, 1 unit | PM-29 | low |
| SCREW-BALL.NSK.JP | 685.03 (644.80–725.26) | Miniature rolling ball screw: 6 mm/1 mm lead €595.73 ex VAT; 4 mm/1 mm lead £559.08 ex VAT (RS) | PM-30 | low |
| RED-HARM, market (JP, applies to Western incumbents) | 1,150 (800–1,500) | High-end humanoid-grade harmonic. Chinese units are 30–50% cheaper | BO-S5 | low |

- **Two confidence changes can't go in the updates file,** because `confidence` is not an allowed field. They are left for the merge step:
  - FT-SENS.ATI.APEX's row confidence should change from `estimate` to `low`.
  - MOTOR-CL.MAXON.SACHSELN's should change from `low` to `high` if the new price is taken.
- **No new price found for:** MOTOR-FL (Kollmorgen, Aerotech, TQ), RED-HARM per maker (only used CSF-17s at $257–329 on eBay, not used), SCREW-PR, ENCODER (RLS prices only through its configurator), TORQUE-SENS (FUTEK's store shows no prices; it states the sensors are made in the US) and other drivers (Copley, AMC, Synapticon).

## Reality checks

Each check compares a value with the median of its peers: the same part's prices in suppliers.csv plus this file.

1. **HAND spread.** The median of 13 priced hands is $8,000.
   - **Above 2× the median:** PaXini $17.1k, Tesollo $21k, Schunk $37.5k, Sharpa $55k, Shadow $80k. These are 13–22-DoF research hands, not the 6-DoF RH56 class in parts.csv.
   - **Below half the median:** Linkerbot $2k, Zhaowei and Topband $3k. These are 6-DoF China hands, the closest match to the spec.
   - **Recommendation:** tag the high-DoF hands as a different spec, or drop them, so they don't inflate the region or global median fills.
2. **MOTOR-CL maxon $125, down from $600.** The new price is 0.21× the old value and 0.53× the median of the other coreless rows ($236).
   - The shop price is for the motor alone. CMBI's "RMB 4,000+" tier, and probably Moons' RMB 1,200–2,300, include a gearhead and encoder.
   - The MOTOR-CL rows mix these two scopes; the maxon KR and Faulhaber $600 floors are suspect for the same reason.
3. **DRIVER.** The median of {45, 45, 499, 1,628} is $272. Elmo is 6× that and the China joint boards are 0.17×.
   - This is a spec mix: humanoid joint driver boards, an AMR 100 W driver and a housed 25 A industrial drive sold by a reseller.
   - One DRIVER part ID serves all three robots.
4. **FT-SENS.** The median of five is $5,430. The China units are 0.18×, explained by the 2026 China price war (bom.md).
   - Robotiq at $10,643 is just under 2×, but the same page had shown $1,950 in an earlier search summary, so **flag**.
   - ATI's new $6,500 is 2.5× the old derived estimate. The "China ÷ 0.3–0.5" rule understates Western prices.
5. **TACTILE XELA $800** is 30× the China $27, which is a company claim at mass production. It is a retail research sensor.
6. **BEARING IKO $366** is 12× the China $30 benchmark. It is a 1-unit distributor list price for an 80 mm slim bearing. **Flag**: a real 100-plus-unit quote would likely be far lower.
7. **SCREW-BALL NSK $685** is 11× the China $60. It is a distributor single-unit price. **Flag**, same reason.
8. **RED-PLAN Apex $575** is 2.5× the peer median ($230). It is a precision low-backlash series sold by a reseller, against Neugart's economy PLE. **Flag.**
9. **RED-HARM.** The market range $800–1,500 is about 4× the HDS $288, which is a 2025 China average over all sizes. Small Western buyers likely pay the higher figure.
10. **DRIVE-UNIT.** The market $1,920 is 7.4× the ZLTECH hub ($260), a light-duty unit.
    - Two drive units at $1,920 = $3,840, which is 55–77% of the $5–7k China AMR BOM. Youibot's drivetrain share was 33.7%.
    - So retail marketplace prices likely overstate an OEM's cost. **Flag.**
11. **STRUCT and FRAME, the most important check.**
    - **Humanoid:** 21 kg × $208/kg = $4.4k per robot (China), which agrees with X.PIN's 10% of $46k. In the US it is 21 kg × $667/kg ≈ $14k.
    - **AMR:** the recipe has 158 kg of frame per robot. At machined-aluminium prices that is $33k (China) to $105k (US) per AMR, against a $5–7k AMR BOM.
    - **Recommendation:** use the steel row ($10/kg) for the AMR frame, or split STRUCT into machined aluminium and fabricated steel.
    - Machined prices also fall per kg as parts get bigger, and the derivation uses a 0.108 kg part. Treat the aluminium values as high for large links.
12. **CASTER.** Colson ($221) is 2.4× Hamilton ($92). Neither is more than 2× their median ($156), so this is not a flag under the rule. The gap reflects different load class and retailer.

## Couldn't access

| URL | Problem | Likely holds |
|---|---|---|
| https://aifitlab.com/products/zhongling-zllg80-asm250-v3-0-motor | HTTP 429 (×2) | ZLTECH hub-motor prices by size |
| https://www.tokopedia.com/dipama/zltech-robotics-8inch-single-shaft-48v-800w-300kg-200rpm-brushless-dc-wheel-hub-servo-motor-with-built-in-4096-wire-encoder | Timeout | ZLTECH 800 W hub price, preorder time |
| https://www.orientalmotor.com/brushless-dc-motors-gear-motors/technology/agv-amr-motors.html | HTTP 403 | Oriental Motor AGV/AMR motor line and prices |
| https://catalog.orientalmotor.com/compare/s-shop-online-packages-brushless-dc-motor-packages/blv-series-brushless-dc-motors-3 (and the 400 W legacy compare page) | HTTP 400 | 400 W BLV R package prices (used as a snippet) |
| https://motioncontrolproducts.com/ (Apex AB pages) | HTTP 404 / 410 | Apex Dynamics list prices (GBP) and delivery |
| https://www.nextdayautomation.com/products/new-apex-dynamics-at090fl-003-s2-planetary-gearbox-3-1-ratio-o3-4in-bore-o18mm-shaft | HTTP 429 | New Apex gearbox price |
| https://zoro.com/ (Colson caster pages) | HTTP 403 | Colson caster prices (used as snippets) |
| https://www.govets.com/hamilton-510-g3603930.html | 404 | Hamilton heavy caster price |
| https://www.tractorsupply.com/tsc/product/titan-casters-4-in-swivel-with-brake-polyurethane-caster-250-lb-capacity-1025574 | Timeout | Light caster price (not a Colson) |
| https://www.lsrpf.com/blog/cnc-machining-services-china-vs-usa-vs-uk-expert-cost-and-lead-time-analysis-2026 | HTTP 403 | 2026 CNC cost by country (China, US, UK) |
| https://dewin-us.pages.dev/blog/aluminum-cnc-machining-cost-guide | DNS failure | Per-part CNC prices with a 40 kg / 500-part example |
| https://www.made-in-china.com/products-search/hot-china-products/Machining_Casting_Aluminum_Price.html | HTTP 403 | China per-kg prices for machined castings |
| https://fabcon.com/articles/?p=794 | 404 | Sheet-metal fabrication cost breakdown 2026 |
| https://www.eng-tips.com/threads/fabricated-structural-steel-cost-per-ton.518334 | HTTP 403 | Fabricated steel $/ton (snippet: $5,000–6,000/ton, undated) |
| https://rcdrone.top/collections/harmonic-robot-joint-actuator | HTTP 403 | EYOU harmonic actuator prices |
| https://www.myactuator.com/rmd-x-series | 404 | MyActuator RMD-X specs and prices |
| https://www.cubemars.com/about.html, /contact.html | 404 | CubeMars legal address (to confirm Nanchang) |
| https://www.maxongroup.com/maxon/view/product/motor/dcmotor/DCX/DCX16/DCX16S01EBKL465 | 404 | DCX 16 S price (DCX 16 L page used instead) |
| https://www.rls.si/eng/aksim-2-off-axis-rotary-absolute-encoder | Price only via the configurator | AksIM-2 encoder price |
| https://www.futek.com/store/torque-sensors | No prices shown | FUTEK torque-sensor prices |
| https://ie.rs-online.com/web/p/ball-screw-assemblies/0620927 | HTTP 403 | NSK miniature ball-screw price (used as a snippet) |
| https://qviro.com/product/bota-systems/the-sensone/price | 404 | Bota SensONE price |
| https://www.knoxlabs.com/products/inspire-robots-rh56dfx-dexterous-hand | HTTP 429 (×2) | Inspire RH56DFX dealer price |
| https://www.robotshop.com/products/honpine-integrated-dc-servo-motor-gearbox-wheels-agvs-and-mobile-robots | 404 | Honpine AGV drive-wheel price |

## Open gaps

1. **Contract actuator assembly.** There is no make_price_usd or make_weeks for any actuator or hand, and only one `offers` value (Sanhua). No assembly-only service using buyer-supplied parts was found.
2. **AMR drive train per maker.** No prices were found for SEW, Bonfiglioli, ebm-papst (ArgoDrive), Nidec or Kinco drive units and motors. Drive wheels from Colson, Hamilton, Blickle, Tente and Elesa are also unpriced. The DRIVE-UNIT and WHEEL values are market-level, from unlocated or New Zealand sellers.
3. **STRUCT and FRAME are derived, not quoted.** Still missing:
   - a Mexican shop rate;
   - per-kg prices for large machined links;
   - a machine-chassis steel price per kg (the $10/kg figure is a building-steelwork floor).
   - Real quotes (Fictiv, Xometry, a Mexican or Chinese shop) for one representative link and one chassis weldment would settle these.
4. **Western components still unpriced:**
   - frameless motors (Kollmorgen, Aerotech, TQ);
   - harmonic reducers (HD LLC, HD SE; only the market range);
   - roller screws (Ewellix, Saginaw);
   - encoders (RLS, Heidenhain, Celera, Netzer, Tamagawa);
   - torque sensors (FUTEK, Bota);
   - drivers (Copley, AMC, Synapticon, Yaskawa, Delta);
   - linear actuators (Exlar, Tolomatic, Schaeffler, Hiwin).
5. **Quantity breaks.** Only maxon publishes them (1–4, 5–19, 20–49). Everything else is a 1-unit price, so pilot-volume (50–150) prices are likely 10–40% lower. That figure is my judgement and is not used in any value.
6. **Lead times.** New ones are only Apex (3.5 weeks) and STRUCT in China and Mexico (1.6 weeks of machining). The rest remain the earlier placeholders.
