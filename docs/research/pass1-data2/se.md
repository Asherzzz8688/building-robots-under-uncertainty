# Pass 1 data, round 2: sensing parts (track `se`)

*Research date: 2 December 2026. Track `se`, refs `SE-n`. Builds on [prices-electronics.md](../pass1-data/prices-electronics.md) (PE) and [prices-motion.md](../pass1-data/prices-motion.md) (PM). Their DigiKey break tables, retail prices and refs are reused, not re-researched.*

## Scope

**Parts:** SENSOR-HEAD, ENCODER, TORQUE-SENS, FT-SENS, CAMERA, LIDAR, IMU, TACTILE, IMG-SENSOR. All 56 sites in `gaps_se.csv`.

**Output files** (in `data/network/staging/research3/`):

| File | Rows | What it holds |
|---|---|---|
| `updates_se.csv` | 411 | Values for all 56 existing sites |
| `suppliers_se.csv` | 0 | No new sites (header only) |
| `price_breaks_se.csv` | 90 | 49 tables over 9 parts |
| `volume_curves_se.csv` | 20 | FT-SENS, TORQUE-SENS, TACTILE, SENSOR-HEAD (no usable break table) |
| `part_values_se.csv` | 79 | Consigned make price and make weeks by part × region; setup charges; MOQs |
| `parts_se.csv` | 9 | `kg_per_unit` for every part (3 changed, 6 kept) |
| `sources_se.csv` | 27 | SE-1 to SE-27 |
| `blocked_se.csv` | 23 | Pages for the main session to read in the browser |

**Budget.** About 50 searches and fetches were used. The shared web-search budget then ran out, so the remaining gaps are filled with labelled guesses.

## Conventions

**Currency** (one rate per currency):
- CNY: 6.65 per US$. This matches the motion-side rows and the CMBI conversions already in `suppliers.csv`. The live rate was 6.661 (PM-32).
- EUR: 1.0822 US$ (PE-58).
- GBP: 1.29724 US$ (PM-32).
- NZD: 0.540777 US$ (PM-32).

**Quantity basis** (`price_qty`): the order size the price was quoted at.
- Retail and store prices are 1.
- DigiKey prices keep the break the earlier track used: 10 for the IMUs, 25 for the D435i.
- Company average selling prices (ASPs) are put in `price_breaks` with `qty` = the units sold in that period. That is a market-scale price, not one order. Each such row says so in its note.

**`price_basis` and `price_terms`:**
- Maker store → `list`. DigiKey, Arrow, LCSC, element14 and Acroname → `distributor`. Resellers and eBay → `marketplace`. CMBI and TMTPost China benchmarks → `market`.
- US distributor stock of an import is `duty-paid`. This is an inference from the type of seller, so it is labelled `derived`.
- LCSC → `exw`: it ships from its China warehouse, and freight and duty are extra.

**CMBI "now → target"** pairs (MO-2) are cost-downs over time at mass production, not quantity breaks. Where they appear in `price_breaks`, the qty mapping (100 now, 100,000 target) is my own, labelled `derived`.

**`spec_class`** tags the product that the row's price refers to. Vocabularies:

| Part | Classes (typical single-unit price) |
|---|---|
| IMU | `consumer-mems` 6-axis chip ($3–8); `industrial-mems` chip/component ($6–50); `industrial-module` calibrated packaged IMU ($400–1,500); `tactical` ($8–15k, e.g. Honeywell HG4930); `navigation` (>$50k, FOG/RLG; none in the network) |
| LIDAR | `safety-2d` certified safety laser scanner ($2.7–4.3k); `2d-scan` non-safety 2D scanner ($0.1–1.2k); `3d-robot` compact 3D/hemispherical robot lidar ($0.4–1.3k retail); `3d-long-range` 32–128-channel spinning lidar ($2–7k+) |
| FT-SENS | `industrial-ft` Western strain-gauge 6-axis ($5–11k); `cn-humanoid-ft` Chinese compact 6-axis for wrists and ankles ($750–1,200 in 2026); `capacitive-ft` low-cost capacitive 6-axis ($1.5–4k) |
| TACTILE | `e-skin` flexible piezoresistive/capacitive arrays (~$30 claimed at volume); `multi-axis-tactile` fingertip module measuring normal + shear force per taxel ($30–800); `visuotactile` camera-in-gel ($500–2,500) |

**Which class each reference robot uses.** This is based on `bom.csv`/bom.md and the earlier notes. I don't decide how the model uses it.
- **IMU.** HUM: `consumer-mems` chip on the head board (an `industrial-mems` chip is the upgrade). AMR (OTTO 600: "6-axis IMU"): `industrial-mems` chip. Neither needs a module or tactical IMU.
- **LIDAR.** AMR: `safety-2d` (two per robot; MiR250 uses the SICK nanoScan3; OTTO lists ISO 3691-4 compliance). HUM: none in `bom.csv`. Unitree G1/H1 carry one `3d-robot` Mid-360.
- **FT-SENS.**
  - HUM: `cn-humanoid-ft` class, 2 per robot in `bom.csv` (wrist and ankle).
  - COB: a UR e-Series-style flange F/T. That is a cobot-grade sensor UR builds in; the closest bought class is `industrial-ft` at its low end, or `cn-humanoid-ft` (my judgement).
- **TACTILE.** HUM fingertips: `multi-axis-tactile` or `e-skin`. `visuotactile` is research-grade.

## Findings by part

### LIDAR (priority: high cost)

**The single-unit to volume gap is large, and it is real.**

**RoboSense** (SE-1, 2025 annual results filing; high confidence):
- Robotics-and-other lidar ASP was **RMB 8,100 (2024) → RMB 2,300 (2025) → about RMB 1,567 (Q4 2025)**, which is $1,218 → $346 → $236.
- Units went from 24,400 to 303,000 a year.
- The 2024 figure was mostly mechanical Helios/Bpearl units. The 2025 figure is mostly E1R/Airy sold to lawn-mower makers. So part of the fall is product mix.
- Robotics gross margin was 39.7%, so cost per unit is about $210 at 2025 ASP.
- Annual capacity is 4M units (confirms the existing row).
- **Against Airy retail ($1,010–1,299): 0.30× at about 300k units a year, 0.20× at the Q4 run-rate.**

**Hesai:**
- Q3 2026 lidar revenue was RMB 977.8M on 729,673 units, so about **$201.51 average** (EL-33, derived). That is 0.16× of JT128 retail ($1,260).
- But 87% of those units are ADAS lidar. Management says robotics lidar carries higher ASPs than ADAS, and lawn-mower lidar lower ones (SE-2). Management declined to give ASP numbers.
- Hesai holds a 10M-unit exclusive lawn-mower order (SE-27).

**Livox Mid-360:**
- $749 "trial sample" at launch, with "competitive quotations" for bulk (EL-44, 2023).
- $710–770 sample price on Alibaba, minimum order 1 piece (SE-3).
- $979 US retail including tariff; RMB 3,840 ($577) China retail.

**Unitree L2:** $419 at the maker store (delivered, duty not included); $477.80 at RobotShop including tariff; $395 at a distributor (SE-26).

**Ouster:** Q3 2026 revenue of about $59M over more than 27,000 sensors is **at most $2,185 per sensor** (derived). That is 0.32× of the €6,292 OS1-32 reseller price.

**SICK nanoScan3** (`safety-2d`, the AMR's class):
- NZD 7,422.51 ex GST = **$4,014** at qty 1.
- element14 tiers are about −2/−4/−6/−8% at 5/10/25/50 units (SE-15). This was reported by the search tool; the table itself timed out. **0.92× at 50.**
- Lead time: 11 weeks (element14 SG snippet).
- No OEM-volume price was found. Safety scanners show a much flatter curve than 3D robot lidars.

**Hokuyo:** UST-10LX $1,200 (`2d-scan`); the UAM-05LP safety scanner is $2,750 at qty 1. The row is tagged `2d-scan` because its unit price is the UST. See the reality checks.

### CAMERA

**RealSense D435i:** $422.42 at 1, $385.34 at 10, $371.64 at 25 (DigiKey), and **$363.69 at 1,000+ (Arrow, snippet, 34-week lead time)**. Against single unit:

| Quantity | Ratio |
|---|---|
| 10 | 0.91× |
| 25 | 0.88× |
| 1,000 | 0.86× |

The curve is very flat. The bare D430 depth module (no case, no RGB) is $138.66 at 100+ (Avnet, snippet).

**Orbbec Gemini 335:**
- $264 at the store; DigiKey's bulk pack is **$210.43 (0.80×)** (SE-7, snippet).
- The 335LE bulk shows a 16-week manufacturer lead time.
- The annual report (SE-8) says 3D sensors are built in-house (`offers` = turnkey). It does not give unit volumes in the summary.

**Stereolabs:**
- ZED X Nano EUR 399 = $431.80. The row was $460 at an unstated rate.
- ZED X $599; ZED X OEM EUR 599–659. These are different products, not quantity breaks.

**Leopard:** $399 at qty 1; volume price by quote only.

### IMU

The class spread is **111×**: ADI $505 against TDK $4.53 at 10 units.

**LCSC break tables:**
- BMI088: $6.25 / 5.55 / 5.09 / 4.28 at 1 / 10 / 30 / 100, with 13,749 in stock (SE-10).
- ICM-42688-P: $26.99 at 1 and $25.65 at 30, plus a $21.46 flash offer at a 1,000 minimum (SE-11). This is shortage pricing; see the reality checks.

**DigiKey tables from round 1** (re-entered as break rows), 1,000-unit price against single unit:

| Part | Class | 1,000 ÷ 1 |
|---|---|---|
| BMI088 | consumer-mems | 0.69× |
| ICM-45686 | consumer-mems | 0.68× |
| ISM330DHCX | industrial-mems | 0.69× |
| SCH16T | industrial-mems | 0.73× |
| ADIS16470 | industrial-module | 0.92× at 10 (no larger break) |

**Tactical-class reference:** HG4930 at $12,546 (Arrow, 40-week lead time) and GBP 6,521 (DigiKey UK, about $8,460).

**Epson** is still quote-only. The row's $400 is the regional bound, now labelled `estimate` at qty 1.

### ENCODER

- **MT6835 21-bit magnetic encoder IC** (LCSC): $4.91 / 4.32 / 3.93 / 3.56 at 1 / 10 / 30 / 100. **0.73× at 100.**
- **RLS AksIM-2:** EUR 221.27 = **$239.46** at qty 1 (MAB Robotics, snippet). This is now RLS's site price.
- **CMBI China joint encoder:** RMB 400 now → RMB 100 target (0.25×).
- **Heidenhain, Celera, Netzer, Tamagawa:** simulated at $150–450, set against RLS and the China benchmark by brand tier and class.

### IMG-SENSOR

- **Sony IMX290** (LCSC, read today): $10.88 at 1 and $10.54 at 10, with 0 stock. The older 90+ snippet was $7.69.
- **onsemi AR0234:** 0.84× at 50 (round 1).
- **Samsung, OmniVision, GalaxyCore, ST:** keep the $5–20 estimate, now labelled 1,000 units / `estimate`. The LCSC pages for GalaxyCore and OmniVision parts are in `blocked_se.csv`.

### FT-SENS

**Western single-unit prices:** ATI $6,500, Bota $5,430, Robotiq $10,643 (PM-26).

**Chinese brands at US retail:** Chengzhou KWR82 $2,944 and KWR96A $3,999 (SE-25).

**China market, falling with volume:**

| Period | Units | Average price |
|---|---|---|
| 2025 (CCID) | ~13,200 | RMB 25,000 ($3,759) |
| 2026 leaders (TMTPost) | — | RMB 5,000–8,000 |
| CMBI target | — | RMB 1,000 |
| 2030 forecast (CCID) | 1.2M | RMB 5,000 ($752) |

Foreign high-end brands sell in China at RMB 70,000–80,000. Link-touch holds over 80% of China's humanoid six-axis market, Kunwei 9.2% (SE-20).

There is no per-buyer break table, so `volume_curves_se.csv` gives a simulated curve: 1.0 / 0.92 / 0.75 / 0.45 / 0.30 at 1 / 10 / 100 / 1,000 / 10,000.

Schunk ($7,000) and Robotous ($2,500, `capacitive-ft`) are simulated.

### TORQUE-SENS

- The 2024 humanoid torque-sensor market average was **$291.91** over 287,300 units (Bosson, snippet).
- CMBI: RMB 1,000 now → RMB 200 target (0.20×).
- Lanedge shipped about 70,000 sets in H1 2025 (SE-23).
- Bota ($1,500) and FUTEK ($1,200) are simulated single-unit Western prices.
- Simulated curve: 1.0 / 0.92 / 0.75 / 0.50 / 0.35.

### TACTILE

- **PaXini:** RMB 199 = **$29.92**. The rows were $27 at about 7.37 CNY/US$, so PaXini, Hanwei and Huaweike are updated.
  - A reseller lists a PaXini GEN3 sensor at **$70.25** (snippet). That makes the claim 0.43× of single-unit retail.
  - The PaXini fingertip weighs 0.03 kg (store page).
- XELA $800 and GelSight Mini $500 at qty 1.
- Melexis is simulated at $12 for 1,000 units: it sells the sensing element, not a finished fingertip.
- Simulated curve: 1.0 / 0.90 / 0.75 / 0.55 / 0.43.

### SENSOR-HEAD

There are no maker prices except RoboSense AC1 ($1,999). The four other heads are **derived from each maker's own part prices** using the `bom.csv` recipe, plus 15% for assembly, calibration and margin. Low = parts only; high = highest prices + 30%.

| Maker | Head type | Price |
|---|---|---|
| Leopard | 6 cameras + 8-ch GMSL2 board + IMU | $3,402 |
| Orbbec | 6 × Gemini 335 + IMU + China PCBA | $1,911 |
| Stereolabs | 6 × ZED X Nano + IMU + PCBA | $3,111 |
| Ouster | AMR-type: 2 × Ouster lidar at average revenue per sensor + 2 × ZED X + IMU + PCBA | $6,498 |

- Orbbec gets `offers` = **both**, because it contract-manufactures heads and robots (existing notes).
- Simulated curve: 1.0 / 0.93 / 0.85 / 0.72 / 0.60.

### Consigned path, lead times, capacity

- **Make price and make weeks.**
  - Neither was found for any sensing maker, so `part_values_se.csv` gives simulated assembly-only values.
  - CN base per unit at 100 units: camera $10, lidar $30, IMU $3, encoder $5, torque sensor $20, F/T $80, head $50.
  - Regions are scaled by the consigned-PCBA factors from PE: SEA 1.10×, US 3.37×. EU is set equal to US, JP 3.0×, KR 2.2×. `*` uses the SEA level.
  - Make weeks are 1.5–3 in CN/SEA and +1 week elsewhere.
- **Offers.** Every maker sells finished products (turnkey). Orbbec SENSOR-HEAD is the only `both`.
- **Lead times.** 36 new values: 2 sourced (Orbbec 16 weeks, SICK 11 weeks), 4 derived, 30 simulated.
- **Capacity.** 53 values, all simulated. Each note says whether the figure is for the site or the company. Hesai Bangkok's 1M is part of the Shanghai row's company-wide 4M; do not add the two.
- **Setup charges** (`setup_usd`, region `*`) apply only to custom variants: head $30k, camera $20k, F/T $10k, torque sensor $8k, encoder $5k, tactile $5k. Catalog parts have no setup charge.

## Reality checks

1. **3D robot lidar at $200–350 is real, but not for our orders.**
   - RoboSense's $236–346 ASP and Hesai's $202 blended ASP are company averages over 0.2–0.7M units a quarter or year, sold to lawn-mower and car makers.
   - Hesai's figure is mostly ADAS lidar, a different class.
   - A 10- to 1,000-robot buyer pays near retail ($750–1,300).
   - These rows are kept as market-scale points with qty = annual or quarterly units, not as order breaks.
2. **The PaXini "$55.96 fingertip sensor" in a search snippet was a connector price** (store page, SE-18). It was rejected. The $70.25 reseller figure is also a snippet and is listed as blocked for checking.
3. **ICM-42688-P at $26.99 (LCSC)** is about 6× the newer ICM-45686 at DigiKey ($5.26 at 1) and 0 stock elsewhere. This is shortage or broker pricing. It is kept as a break row with a flag and **not** used for the TDK site.
4. **Hokuyo's row price ($1,200) is a non-safety UST-10LX.**
   - The AMR needs `safety-2d`, and Hokuyo's safety UAM is $2,750 (price_high).
   - The row is tagged `2d-scan` so that it is not read as a safety scanner priced at 0.3× SICK.
   - Same class, same basis: UAM $2,750 against SICK $3,650–4,014, about 0.7×.
5. **Unitree L2 ($419)** is the cheapest lidar row, but it is a consumer 3D lidar, not safety-rated. It is tagged `3d-robot`.
6. **Ouster at ≤$2,185 average per sensor** is a quarterly company figure that includes software revenue and all OS models. The reseller price of an older Gen 2 unit is 3× that.
7. **SENSOR-HEAD prices differ by head type.** The Ouster head is an AMR-type head with two long-range lidars, so it is 2–3× the camera-only heads; not comparable.
8. **Robotiq $10,643** (2× the other Western F/T sensors) is still unresolved. An earlier snippet showed $1,950. It is listed as blocked, priority 1.
9. **The DigiKey D430 module shows a 112-week factory lead time.** This looks like a stale field and is not used.
10. **Stereolabs $460 → $431.80** is a currency-rate correction only. **PaXini/Hanwei/Huaweike $27 → $29.92** is the same kind of correction.

## Couldn't access

All of these are listed in `blocked_se.csv` with the product and what is wanted.
- Arrow D435i; DigiKey and Avnet camera pages; element14 NZ and SG (nanoScan3 tiers, timed out twice); the RoboSense store (429); OpenELAB E1R.
- Alibaba: Kunwei 6-axis (empty page), Livox Mid-360 tiers.
- Robotiq FT 300-S; analog.com ADIS16470 (timed out); Mouser Epson M-G370.
- LCSC GalaxyCore GC2053 and OmniVision OV9282 (the search budget ran out before their codes were found).
- MAB Robotics AksIM-2 (page truncated); the RLS and US Digital configurators.
- AIFit Lab PaXini; the Orbbec full annual report; Stereolabs ZED X OEM.

## Open gaps

1. **No real volume quote for any lidar, camera, F/T or tactile maker.** The volume ends of these curves come from company ASPs, distributor 1,000-unit breaks and CMBI targets.
2. **No safety-scanner volume price beyond 50 units.** No Hokuyo UAM distributor table.
3. **All capacities, most lead times and all consigned make values are simulated.** No sensing maker was found offering assembly-only work from consigned parts.
4. **Image-sensor prices for Samsung, OmniVision, GalaxyCore and ST** remain the $5–20 estimate.
5. **Weights of SENSOR-HEAD, CAMERA, LIDAR, IMU, TORQUE-SENS and IMG-SENSOR** are kept estimates. No datasheet was read this round.
6. **The Robotiq F/T price conflict and Epson's IMU price** are unresolved.

## Coverage

**`updates_se.csv`**, by field:

| Field | sourced | derived | simulated | total |
|---|---|---|---|---|
| unit_price_usd | 5 | 5 | 9 | 19 |
| price_low_usd | 1 | 5 | 9 | 15 |
| price_high_usd | 2 | 5 | 9 | 16 |
| price_year | 1 | 5 | 9 | 15 |
| price_qty | 28 | 5 | 23 | 56 |
| price_basis | 38 | 5 | 13 | 56 |
| price_terms | 24 | 15 | 17 | 56 |
| moq | 18 | 0 | 0 | 18 |
| lead_time_weeks | 2 | 4 | 30 | 36 |
| capacity | 0 | 0 | 53 | 53 |
| offers | 3 | 0 | 41 | 44 |
| spec_class | 25 | 0 | 2 | 27 |
| **Total** | **147** | **49** | **215** | **411** |

**Other files:**

| File | sourced | derived | simulated | total |
|---|---|---|---|---|
| `price_breaks_se.csv` | 78 | 12 | 0 | 90 |
| `part_values_se.csv` (make_price 35, make_weeks 35, setup 6, moq 3) | 3 | 0 | 76 | 79 |
| `volume_curves_se.csv` | 0 | 0 | 20 | 20 |
| `parts_se.csv` | 2 | 1 | 6 | 9 |

After these updates, every one of the 56 sites has the following:
- a price with `price_qty`, `price_basis` and `price_terms`;
- a lead time;
- a capacity;
- a `spec_class` (IMU, TACTILE, LIDAR and FT-SENS sites);
- an `offers` value (recipe parts).
