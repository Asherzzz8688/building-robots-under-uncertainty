# Pass-1 data, round 2: structure and power (track `sp`, refs SP-)

*Research date: 2 December 2026. Builds on round 1 (`docs/research/pass1-data/prices-materials.md`, refs PP-; `prices-motion.md`, refs PM-; `time-assembly.md`, refs TM-) and does not repeat it. All arithmetic is in a generator script, so every number below can be re-run.*

## Scope

- **Parts:** FRAME, STRUCT, HARNESS, CABLE, BATT-PACK, CELL-NMC, CELL-LFP.
- **Sites:** the 46 in `gaps_sp.csv`, plus 1 new site (STRUCT.RJC.SHENZHEN).
- **Priorities, in order:**
  1. FRAME and STRUCT price against quantity, in two classes: machined aluminium (humanoid, cobot) and welded steel (AMR chassis);
  2. BATT-PACK price against quantity, NRE, and the consigned (assembly-only) path;
  3. cell prices from single cells to bulk, plus the CELL-NMC class;
  4. HARNESS and CABLE price breaks and tooling;
  5. the quantity basis of every existing price;
  6. lead times, capacity and weights.
- **Budget:** 55 searches and fetches were used. The session's shared web-search limit was reached at that point, so every remaining gap was filled with a labelled guess.

### Files written (`data/network/staging/research3/`)

| File | Rows |
|---|---|
| `sources_sp.csv` | 39 (SP-1 … SP-39) |
| `updates_sp.csv` | 480 field updates covering all 46 gap sites plus the new site |
| `suppliers_sp.csv` | 1 new site (STRUCT.RJC.SHENZHEN) |
| `part_values_sp.csv` | 92 |
| `price_breaks_sp.csv` | 95 |
| `volume_curves_sp.csv` | 35 (7 parts × 5 quantities) |
| `parts_sp.csv` | 7 (`kg_per_unit`) |
| `blocked_sp.csv` | 10 |

I did not write to `docs/research-log.md` or `docs/decision-log.md`; my brief limits me to this track's files. The main session should add the R- entry.

## Conventions

- **Currency** (same as round 1, PP-1): USD/CNY 6.6511, EUR/USD 1.0821.
- **China VAT.** Chinese domestic prices carry 13% VAT. I divide by 1.13 where a source includes VAT; SMM states its 21700 price both with and without VAT.
- **Units.** Quantities and prices are in the model's units: kg for FRAME, STRUCT, HARNESS and CABLE; kWh for BATT-PACK and cells.
  - `price_qty`, `part_values.qty` and `moq` are in those same units.
  - **Machined and fabricated parts:** a lot of N robot sets is written as N × kg per set.
    - Humanoid structure is 21 kg/set (the midpoint of CRU's 17–25 kg, BO-S14).
    - The AMR welded chassis is 158 kg/set (bom.csv: base 150, mast 5, power 3).
    - So "10 sets" means 10 pieces of each part number: 210 kg (humanoid) or 1,580 kg (AMR).
  - **Harness:** 3 kg/set (the humanoid figure in bom.csv).
  - **Humanoid pack:** 2.3 kWh/pack.
  - **21700 cells:** 18 Wh each (5.0 Ah × 3.6 V), except the P45B at 16.2 Wh.
- **`price_breaks` units.** Each `product` starts with its unit:
  - `[per kg]` or `[per kWh]`: `qty` and `unit_price_usd` are in model units;
  - `[per piece]`: the seller gave no part mass, so the row is kept in pieces and serves only as evidence for the shape of the curve.
- **`volume_curves`.** `qty` is in model units (kg or kWh). Each `ref_qty` is the 10-robot pilot: 210 kg (FRAME, STRUCT), 30 kg (HARNESS), 23 kWh (BATT-PACK). For commodity items it is a natural lot instead: 18 kWh (1,000 cells), 10 kWh (LFP) and 10 kg (CABLE, about 100 m).
  - The curves for machined parts, harnesses and packs were built per robot set, then mapped to kg or kWh by interpolating on a log scale.
  - Each note gives the per-set ratios.
- **Market benchmarks.** BNEF and TrendForce averages get `price_qty` = 1,000,000 kWh (1 GWh). This stands for "EV/ESS contract scale"; neither source gives a lot size. These rows are labelled simulated.
- **Labels follow D-031.**
  - **Sourced:** a figure read from a page, or from a search snippet when the page blocked (confidence low).
  - **Derived:** arithmetic on sourced numbers.
  - **Simulated:** my guess, with its anchors given in `note`.

### Product classes (`spec_class`)

- **FRAME:**
  - `machined-al`: CNC-machined 6061/7075 links and plates. Used by humanoids and cobots at pilot volume.
  - `cast-al`: high-pressure die-cast aluminium plus CNC finishing. Volume humanoids and cobots; UR-type cobots use cast links (BO-S28).
  - `cast-mg`: thixomoulded or die-cast magnesium. Optimus Gen2, XPeng IRON, AgiBot and Estun are reported to use magnesium (SP-35).
  - `welded-steel`: cut, bent and welded steel, powder-coated. The AMR chassis.
- **CELL-NMC:**
  - `cyl-power`: high-rate 18650/21700, 30 A or more (Molicel P45B/P50B, Samsung 50S, Murata VTC).
  - `cyl-energy`: 21700/2170 energy cells (EVE 50E, Samsung 50E, Panasonic 2170).
  - `cyl-46`: 46-series large cylindrical.
  - `prismatic-ev`.
  - `pouch-ev`.
- **Reference robots:**
  - **HUM:** `cyl-power` 21700 (BAK RoPower and the Chinese humanoid makers). Boston Dynamics' Atlas reportedly uses LG 46-series (BO-S19).
  - **COB:** no battery.
  - **AMR:** LFP (CELL-LFP), on a `welded-steel` frame.

## Findings by part

### FRAME and STRUCT

#### Machined aluminium: how price falls with quantity

Four published tables agree on the shape of the curve. Price per piece by order quantity:

| Source | 1 | 10 | 100 | 1,000 | Note |
|---|---|---|---|---|---|
| RJC, Shenzhen (PM-20; 1,000 band via snippet) | $50–120 | $15–30 | $5–10 | $1–3 | small 6061 part (~0.108 kg) |
| RapidDirect (SP-1, Dec 2025, updated 30 Nov 2026) | $180 | $50–60 | $30 (50 pcs: $35) | — | aluminium part, mass not given; $300 setup example |
| RapidDirect, 2nd example (SP-1) | — | $350 | — | $9.05 | "simple aluminium part" |
| Fictiv model (SP-2, 20 Aug 2026) | $320 | $50 | $23 | — | illustrative: $300 setup + $20/part; CNC fixed cost $50–500 per job |
| Jiga, US bracket (PM-21) | — | $55 | $38 | — | — |

Ratios used, per robot set (= pieces per part number), relative to 10 sets:

- **1 set: 3.78.** Median of RJC 3.78, RapidDirect 3.27 and Fictiv 6.4.
- **100 sets: 0.503.** Median of RJC 0.333, RapidDirect 0.545, Fictiv 0.46 and Jiga 0.691.
- **1,000 sets: 0.25.** A guess.
  - The small-part tables give 0.03–0.09, because setup dominates the price of a 0.1 kg part.
  - That would put kg-scale links below material × buy-to-fly, so it was not used (see Reality checks).
- **10,000 sets: 0.21.** CICC's mature-volume structural value, RMB 6,000 / 21 kg = $43/kg (PM-24), divided by $208.3. At this volume the process switches to casting.

Resulting per-kg breaks, from round 1's 10- and 100-piece values:

| Region | 1 set | 10 sets | 100 sets | 1,000 sets | 10,000 sets |
|---|---|---|---|---|---|
| CN | $787 | $208.3 | $78.7 | $52 | $44 |
| US | $2,520 | $666.7 | $251.9 | $167 | — (switch to casting) |

#### Cast aluminium and magnesium (die-casters and thixomoulders)

- Die castings alone cost **$2.5–5/kg** (standard parts) or **$3–8/kg** (SP-25, snippet). Dies cost **$10k–80k** each; one snippet gives a small housing die at ~$18k and a large one at ~$75k.
- A Chinese caster quotes **5–6 weeks from drawing to first article** for permanent-mould gravity casting (SP-26).
- Magnesium alloy was **RMB 19,200/t = $2.89/kg** in Jan 2026; Mg ingot averaged RMB 15,835/t in Jul 2026 (SP-35). An institution estimates ~12 kg of Mg per humanoid.
- **Site guesses**, cast plus machined, $/kg at ~1,000 humanoid sets (21,000 kg):

  | Class / region | Price | Sites |
  |---|---|---|
  | cast-al, CN | $20 | Minth |
  | cast-mg, CN | $25 | Wuling-Zhuotong, Lizhong |
  | cast-al, MX | $22 | Xusheng, Jintuo, Nemak Monterrey |
  | cast-al, US | $30 | Nemak Augusta |
  | FRAME | STRUCT + ~$2/kg assembly; KR (Samkee) $28 | — |

- **Each cast site also carries:**
  - `setup_usd` $500k: about 20 humanoid dies at ~$25k each; a cobot arm needs about 8 dies, ~$200k.
  - MOQ 10,000 kg: about 500 sets.
  - Lead time 6 weeks with dies already made; the first order adds 10–14 weeks.

#### Welded steel (AMR chassis)

- **Sourced inputs:**
  - Chinese marketplace welding: **$1.57–2.99/kg at a 500 kg MOQ**; **$1.50/kg FOB at 5,000 kg** (SP-21).
  - US rates: welding $40–120/h, laser $150–200/h, press brake $50–150/h; China is 30–50% below Western shops (SP-22). Welders $60–120/h; A36 steel $0.99–1.20/lb (SP-24).
  - A 4-piece MIG-welded, powder-coated assembly costs $35–75 at 100 units, $20–45 at 1,000 and $12–28 at 10,000 in the US; Vietnam is about half (SP-23, snippet).
- **US build-up**, per chassis at 10 sets (my hours, sourced rates):

  | Item | Cost |
  |---|---|
  | Steel, 180 kg × $2.4/kg | $432 |
  | Laser and brake | $650 |
  | Welding, 12 h × $80/h | $960 |
  | Powder coat | $150 |
  | Machining of interfaces | $160 |
  | QA | $80 |
  | **Subtotal** | **$15.4/kg** |
  | With 20% margin | $18.5/kg |
  | Plus fixtures and programming ($3,500 over 10 sets) | **~$22/kg** |

- **Per-kg prices by lot size** (all simulated):

  | Region | 1 set | 10 sets | 100 sets | 1,000 sets | 10,000 sets |
  |---|---|---|---|---|---|
  | US | $43 | $22 | $17 | $10 | $6.2 |
  | CN | $9 | $4.5 | $3.6 | $3.0 | $2.6 |
  | MX | — | $8 | — | — | — |
  | EU | — | $20 | — | — | — |

  - The US 1,000- and 10,000-set values use SP-23's ratios (0.59 and 0.36 against 100 units).
- **Per AMR at 10 sets:** about $3,500 (US), $1,260 (MX) or $710 (CN), freight and tariffs extra.
- **Round 1's $10/kg steel row** was a building-steelwork floor. It is kept, not replaced.

#### New site and Fictiv

- **STRUCT.RJC.SHENZHEN** gives the 10-robot machined path a named China CNC shop: $208.3/kg at 10 sets, 1.6 weeks, derived from PM-20 and PM-25. It stands in for the many Shenzhen shops (RapidDirect, JLCCNC) that publish similar price bands.
- **Fictiv:** $372.7/kg at 10 sets. This is the geometric mean of China and US, because Fictiv routes jobs to both US and Asian shops. Simulated.

#### Consigned path, lead times and setup

- **STRUCT `make_price`** (machining customer-supplied bar) = turnkey price minus 1.25 kg of aluminium per kg of part. Metal is under 3% of a small machined part's price, so the result is CN $203.9, MX $201.7 and US $660.1 per kg (derived).
- **FRAME `make_price`** (assembling consigned STRUCT parts): ~4 labour-hours per 21 kg humanoid frame gives US $10.5/kg, CN $2.0 and MX $3.0 (simulated). `make_weeks` is 1.5.
- **Lead time:** FRAME CN/US/MX 3 weeks (machined or sheet metal plus assembly); STRUCT US/EU 2 weeks.
- **Setup:** CNC setup per order is $5k (CN) or $15k (US) for ~50 part numbers. It is already inside the per-kg prices; use it only if the model separates setup from run price.

### BATT-PACK

| Evidence | $/kWh | Lot | Ref |
|---|---|---|---|
| Unitree G1 battery (0.4212 kWh), maker storefront | 1,662 (retail up to 2,018) | 1 pack | SP-15, SP-16 |
| Alibaba LFP AGV pack, 24 V 100 Ah | 215 / 185 / 160 | 1–19 / 20–49 / ≥50 packs (ratio 0.75) | SP-17 |
| Global Sources LFP AGV pack, 48 V 200 Ah | 115 | MOQ 20 | SP-18 |
| Humanoid pack average (round 1) | 476.5 | ~14k packs/yr worldwide | PP-20 |
| TrendForce China EV pack, NCM / LFP (ex-VAT) | 103.8 / 69.2 | GWh | PP-18 |
| BNEF 2025, China / global | 84 / 108 | GWh | EL-130 |

- **Humanoid NMC pack, China, at 10 packs: ~$437/kWh** (~$1,000 per pack). This is my build-up:

  | Component | $/kWh |
  |---|---|
  | Cells, ~$2.8 each | 155 |
  | BMS | 45–85 |
  | Enclosure, busbars and wiring | 65–130 |
  | Assembly and test | 22–43 |
  | Margin | × 1.25 |

  - It lands within 10% of the sourced $476.5 average, which supports using $476.5 as the 10-pack level.
- **Curve relative to 10 packs:** 1 pack 1.5×, 100 packs 0.79×, 1,000 packs 0.56×, 10,000 packs 0.43×. The 10,000-pack value ($205/kWh) is still about 2× the EV pack price.
- **Regional 10-pack prices:** US $686, EU $743 (BNEF regional ratios × $476.5); MX $572, SEA $524, ROW $620 (guesses).
- **AMR LFP pack** (1.08 kWh), China, 10 packs: ~$260/kWh. Same BMS and enclosure over less energy than the Alibaba 2.4 kWh pack.
- **NRE and certification:**
  - Sourced costs:

    | Item | Cost | Time | Ref |
    |---|---|---|---|
    | UN38.3 (US labs) | $5–7k | 4–6 weeks | SP-3 |
    | UN38.3 (China lab, per model) | ~$1,700 | — | SP-6 |
    | IEC 62133 | $6–10k | 6–8 weeks | SP-3 |
    | UL | $15–20k | 10–12 weeks | SP-3 |
    | Ultrasonic weld fixtures | $4–12k | 6–10 weeks | SP-5 |

  - NRE takes 4–6 weeks; a moulded plastic case up to 14 weeks (SP-4).
  - **My totals (`setup_usd`):** US $24k, CN $12k, EU $26k, MX $20k, SEA $14k. UL is not included.
- **Consigned path** (we supply cells and BMS):
  - US small-shop rate: **$3–6 per cell** for labour plus materials, customer's cells (SP-19). At 55.6 cells/kWh that is **$167–333/kWh, mid $250** (derived).
  - EU welding-only service: €15 per parallel group (SP-20), i.e. ~$99/kWh for welding alone.
  - Build-ups (simulated): CN $112/kWh, MX $172, SEA $123, EU $270.
  - Round 1's EV-scale CN value ($21/kWh) is kept for GWh quantities.
- **Offers** (guesses):
  - Pack contract manufacturers (Inventus, BMZ): `both`.
  - Cell makers' pack units (EVE, BAK) and Green Cubes (standard packs): `turnkey`.
- **Lead times** (guesses): 6 weeks for Chinese cell makers; 8–12 weeks for Western pack makers that import cells. New designs add 4–6 weeks of NRE plus 4–6 weeks of UN38.3.
- **Weight:** EVE's humanoid pack is 210 Wh/kg (EL-128), so **4.76 kg/kWh** (~11 kg per humanoid pack). AMR LFP packs are ~9 kg/kWh (guess).

### CELL-NMC

| Seller (class) | 1 cell | Tier prices | Ref |
|---|---|---|---|
| Molicel P50B (cyl-power) | — | 10: $583/kWh; 50: $528; 200: $458; 400: $444; 1,000: $417 (ratio 1,000/10 = 0.71) | SP-12 |
| Molicel P45B (cyl-power) | $985/kWh | 120: $864; 600: $803 (ratio 0.82) | PP-12 |
| Molicel P45B, Battery Junction (cyl-power) | $540 (tier unclear) | — | SP-13 |
| Samsung 50S (cyl-power) | $458 | 50: $397 | PP-13 |
| EVE 50E (cyl-energy), US distributor | — | 1,000+: $264 | SP-11 |
| **SMM China 21700 NCM811 5 Ah (cyl-energy), factory spot** | — | **$1.90/pc ex-VAT = $105.6/kWh** (27 Feb 2026; range $1.84–1.96). Aug 2025: $1.45 (= $80.6/kWh) | SP-14 |
| TrendForce EV NCM prismatic (file) | — | $82.7/kWh | MA-42 |

- **New site prices** (simulated, factory lots of ~100k cells):
  - EVE Kulim: SMM × 1.10 = $116.1/kWh.
  - LGES Ochang: SMM × 1.2 = $126.7/kWh.
  - Murata Fukushima (cyl-power): about 2× the China energy cell = $210/kWh.
- **Curve relative to 1,000 cells** (18 kWh):
  - 1 kWh: 1.25 (derived from P50B);
  - 10 kWh: 1.04 (derived);
  - 100 kWh: 0.75 (guess);
  - 1,000 kWh: 0.45 (the energy-cell analogue, SMM / US distributor, is 0.40);
  - 10,000 kWh: 0.35.
- **Capacity:**
  - Molicel Tainan: 1.4 GWh (group plan of 3.2 GWh minus Kaohsiung's 1.8 GWh, SP-33). The Kaohsiung fire of Jul 2025 moved high-end output to Tainan (SP-32), which confirms Tainan as the site.
  - LGES Queen Creek: 20 GWh (LGES's North America cylindrical target, MA-46).
  - All other capacities are guesses.
- **Weight:** 4.32 kg/kWh (P45B, ~70 g per 16.2 Wh, from my recollection of the datasheet).

### CELL-LFP

| Seller | Lot | $/kWh | Ref |
|---|---|---|---|
| Alibaba (sample price) | 1 cell | 327 | SP-10 |
| Battery Junction (US) | 1 cell | 178 | PP-16 |
| 18650 Battery Store (sale) | 1 cell | 112 | PP-17 |
| **Made-in-China reseller, EVE LF105** | **MOQ 8 cells** | **77.3 (68.6–86.0)** | SP-9 |
| TrendForce EV LFP cell (file) | contract | 53.2 | MA-42 |

- Curve relative to 10 kWh: 1 kWh 1.11; 100 kWh 0.84 (guess); 1,000 kWh 0.75 (guess); 10,000 kWh 0.69 (TrendForce).
- Weight: 5.89 kg/kWh (LF105, ~1.98 kg, from my recollection of the datasheet).

### HARNESS

- **Price breaks:**
  - Robot relay-terminal harness (Xiamen, Alibaba): **sample $68 vs $13.66–21 at MOQ 100**, i.e. 1 → 100 = 0.26 (SP-29).
  - Robotic-arm harness: $13.50–15.57 at MOQ 100. Shielded robotics harness: $26.97–30.11 at MOQ 200 (SP-29).
  - Cable assembly: $1.10 at 100–999 vs $0.60 at 1,000+, ratio 0.55 (SP-30).
  - "1,000+ units cut cost ~40%"; a $1,200 setup adds $120 per harness at 10 pieces and $2.40 at 500 (SP-37).
- **Tooling** (SP-7): crimp applicators $800–2,500 each; test fixture $200–1,500; nail board $200–500; simple overmould $2.5–6k. **`setup_usd` = $5,000 (range $1,200–9,500).**
- **Lead time by quantity** (SP-8):
  - 1–10 units: 2–3 weeks;
  - 50–200: 3–5 weeks;
  - 250–1,000: 5–8 weeks;
  - 1,000+: 8–12+ weeks.
  - Raw materials are 50–70% of harness cost.
- **Curve relative to 10 sets:** 1 set 1.98×, 100 sets 0.51×, 1,000 sets 0.29×, 10,000 sets 0.23×.
- **Prices at 100 sets:** CN $133/kg, SEA $140, EU $160, US $240.
- **Site prices:**
  - Cloom: Shijiazhuang $133, Rosario $140, Medley $160 (Medley looks like a US address, not a plant).
  - Volume makers at 1,000 sets: Luxshare CN $76, Luxshare VN $72, Leoni RO $84.
- **Consigned assembly** = 40% of the turnkey price (materials 50–70%): **$66.7/kg** (global) or **$53.2/kg** (CN). `make_weeks` 3.

### CABLE

- **LAPP ÖLFLEX ROBOT 900 P 7×0.25:** **€804.60 per 100 m ex-VAT** (SP-27), at 48 kg/km (SP-28). That is **$181.4/kg** at a 4.8 kg lot.
  - This is the second data point after igus CFROBOT8.049: $635/kg at 1 m to $444/kg at 100 m (ratio 0.70, PP-8).
- **Blended cable-plus-connector value:** 0.6 × the harness value = **$100/kg** (derived). China volume: $60/kg (guess).
- **Site guesses at 1,000 kg:** Amphenol $150, Molex $140, Hirose $180, Luxshare CN $60, Luxshare VN $63, Leoni RO $110.
- **Curve relative to 10 kg:** 1 kg 1.32 (igus table); 100 kg 0.8, 1,000 kg 0.55, 10,000 kg 0.45 (guesses).
- **Consigned copper:** $92.6/kg (turnkey minus 0.6 kg copper at $12.30/kg).

### Per-site summary

Prices are per kg (FRAME, STRUCT, HARNESS, CABLE) or per kWh (packs and cells). "(file)" means the value already exists in `suppliers.csv`; "(sim)", "(der)" and "(sou)" mean simulated, derived and sourced. The lead-time, capacity, offers, MOQ and setup columns come from `updates_sp.csv`; most of those values are simulated.

| Site | Class | Price | Qty basis | Basis / terms | Lead (wk) | Capacity/yr | Offers | MOQ | Setup $ |
|---|---|---|---|---|---|---|---|---|---|
| STRUCT.WULING-ZHUOTONG.CHONGQING | (cast-mg) | 25 (sim) | 21,000 | estimate / exw | 6 | 2,000,000 kg | turnkey | 10,000 | 500,000 |
| STRUCT.LIZHONG.CN | (cast-mg) | 25 (sim) | 21,000 | estimate / exw | 6 | 5,000,000 | turnkey | 10,000 | 500,000 |
| STRUCT.MINTH.CN | (cast-al) | 20 (sim) | 21,000 | estimate / exw | 6 | 50,000,000 | turnkey | 10,000 | 500,000 |
| STRUCT.XUSHENG.SALTILLO | (cast-al) | 22 (sim) | 21,000 | estimate / exw | 6 | 10,000,000 | turnkey | 10,000 | 500,000 |
| STRUCT.JINTUO.SAN-LUIS-POTOSI | (cast-al) | 22 (sim) | 21,000 | estimate / exw | 6 | 5,000,000 | turnkey | 10,000 | 500,000 |
| STRUCT.NEMAK.MONTERREY | (cast-al) | 22 (sim) | 21,000 | estimate / exw | 6 | 150,000,000 | turnkey | 10,000 | 500,000 |
| STRUCT.NEMAK.AUGUSTA | (cast-al) | 30 (sim) | 21,000 | estimate / exw | 6 | 10,000,000 | turnkey | 10,000 | 500,000 |
| STRUCT.FICTIV.SAN-FRANCISCO | (machined) | 372.7 (sim) | 210 | estimate / delivered | 1.4 (file) | 2,000,000 | turnkey | 21 | 0 |
| STRUCT.RJC.SHENZHEN (new) | (machined) | 208.3 (der) | 210 | quote / exw | 1.6 (sou) | 100,000 | turnkey | 21 | 0 |
| FRAME.JABIL.ST-PETERSBURG | machined-al | 251.9 (sim) | 2,100 | estimate / exw | 10 | 210,000 | both | 2,100 | 50,000 |
| FRAME.WULING-ZHUOTONG.CHONGQING | cast-mg (sou) | 27 (sim) | 21,000 | estimate / exw | 6 | 1,000,000 | turnkey | 10,000 | 500,000 |
| FRAME.MINTH.CN | cast-al | 22 (sim) | 21,000 | estimate / exw | 6 | 2,100,000 | turnkey | 10,000 | 500,000 |
| FRAME.SAMKEE.KR | cast-al | 28 (sim) | 21,000 | estimate / exw | 7 | 500,000 | turnkey | 10,000 | 500,000 |
| HARNESS.CLOOM.SHIJIAZHUANG | | 133 (sim) | 300 | estimate / exw | 4.5 (file) | 300,000 | turnkey | 3 | 4,000 |
| HARNESS.CLOOM.ROSARIO | | 140 (sim) | 300 | estimate / exw | 4.5 (file) | 150,000 | turnkey | 3 | 4,000 |
| HARNESS.CLOOM.MEDLEY | | 160 (sim) | 300 | estimate / exw | 4.5 (file) | 450,000 (company) | turnkey | 3 | 5,000 |
| HARNESS.LUXSHARE.CN | | 76 (sim) | 3,000 | estimate / exw | 6 | 50,000,000 | turnkey | 3,000 | 20,000 |
| HARNESS.LUXSHARE.VN | | 72 (sim) | 3,000 | estimate / exw | 7 | 10,000,000 | turnkey | 3,000 | 20,000 |
| HARNESS.LEONI.RO | | 84 (sim) | 3,000 | estimate / exw | 7 | 20,000,000 | turnkey | 3,000 | 25,000 |
| CABLE.AMPHENOL.US | | 150 (sim) | 1,000 | estimate / exw | 10 | 115,000,000 (co.) | turnkey | 100 | — |
| CABLE.MOLEX.US | | 140 (sim) | 1,000 | estimate / exw | 10 | 48,700,000 (co.) | turnkey | 100 | — |
| CABLE.HIROSE.JP | | 180 (sim) | 1,000 | estimate / exw | 12 | 5,500,000 (co.) | turnkey | 100 | — |
| CABLE.LUXSHARE.CN | | 60 (sim) | 1,000 | estimate / exw | 6 | 100,000,000 (co.) | turnkey | 1,000 | — |
| CABLE.LUXSHARE.VN | | 63 (sim) | 1,000 | estimate / exw | 7 | 10,000,000 | turnkey | 1,000 | — |
| CABLE.LEONI.RO | | 110 (sim) | 1,000 | estimate / exw | 7 | 20,000,000 | turnkey | 1,000 | — |
| CABLE.IGUS.COLOGNE | | 507.6 (file) | 4.925 | distributor / exw | 1 | 5,000,000 | turnkey | 0.0985 | 0 |
| BATT-PACK.EVE.HUIZHOU | | 84 (file) | 1,000,000 | market / unknown | 6 | 5,000,000 kWh | turnkey | 23 | 12,000 |
| BATT-PACK.BAK.CN | | 84 (file) | 1,000,000 | market / unknown | 6 | 1,000,000 | turnkey | 23 | 12,000 |
| BATT-PACK.GREEN-CUBES.KOKOMO | | 121 (file) | 1,000,000 | estimate / unknown | 10 | 200,000 | turnkey | 10.8 | 24,000 |
| BATT-PACK.INVENTUS.WOODRIDGE | | 121 (file) | 1,000,000 | estimate / unknown | 10 | 100,000 | both | 23 | 24,000 |
| BATT-PACK.INVENTUS.TIJUANA | | 121 (file) | 1,000,000 | estimate / unknown | 10 | 300,000 | both | 23 | 20,000 |
| BATT-PACK.INVENTUS.MY | | 108 (file) | 1,000,000 | market / unknown | 8 | 150,000 | both | 23 | 14,000 |
| BATT-PACK.INVENTUS.MANAUS | | 108 (file) | 1,000,000 | market / unknown | 12 | 100,000 | both | 23 | 20,000 |
| BATT-PACK.BMZ.KARLSTEIN | | 131 (file) | 1,000,000 | estimate / unknown | 10 | 1,000,000 | both | 23 | 26,000 |
| CELL-NMC.CATL.NINGDE | prismatic-ev (sou) | 82.7 (file) | 1,000,000 | market / unknown | 8 | 100 GWh | — | 1,000 | 0 |
| CELL-NMC.LGES.QUEEN-CREEK | cyl-46 (sou) | 118.14 (file) | 1,000,000 | estimate / unknown | 20 | 20 GWh (der) | — | 1,000 | 0 |
| CELL-NMC.PANASONIC.SPARKS | cyl-energy (sou) | 118.14 (file) | 1,000,000 | estimate / unknown | 12 | 38 GWh | — | 1,000 | 0 |
| CELL-NMC.LGES.WROCLAW | pouch-ev | 127.23 (file) | 1,000,000 | estimate / unknown | 12 | 86 GWh | — | 1,000 | 0 |
| CELL-NMC.SAMSUNG-SDI.SEREMBAN | cyl-power (sou) | 397.2 (file) | 0.9 | distributor / duty-paid | 19.5 (file) | 8 GWh | — | 0.018 | 0 |
| CELL-NMC.EVE.KULIM | cyl-energy | 116.1 (sim) | 1,800 | estimate / exw | 19.5 (file) | 3 GWh | — | 180 | 0 |
| CELL-NMC.MURATA.FUKUSHIMA | cyl-power (sou) | 210 (sim) | 1,800 | estimate / exw | 19.5 (file) | 2 GWh | — | 180 | 0 |
| CELL-NMC.LGES.OCHANG | cyl-energy | 126.7 (sim) | 1,800 | estimate / exw | 12 | 30 GWh | — | 180 | 0 |
| CELL-NMC.MOLICEL.TAINAN | cyl-power (sou) | 802.5 (file) | 9.72 | distributor / duty-paid | 19.5 (file) | 1.4 GWh (der) | — | 0.0162 | 0 |
| CELL-LFP.CATL.NINGDE | | 53.23 (file) | 1,000,000 | market / unknown | 6 | 60 GWh | — | 1,000 | 0 |
| CELL-LFP.EVE.JINGMEN | | 53.23 (file) | 1,000,000 | market / unknown | 6 | 50 GWh | — | 34 | 0 |
| CELL-LFP.LGES.HOLLAND | | 76.04 (file) | 1,000,000 | estimate / unknown | 20 | 16.5 GWh | — | 1,000 | 0 |
| CELL-LFP.FORD-BLUEOVAL.MARSHALL | | 76.04 (file) | 1,000,000 | estimate / unknown | 16 | 20 GWh | — | 1,000 | 0 |

**Capacity basis:**
- **Cell sites:** capacity is in kWh/yr in the CSV. The table shows it in GWh.
- **Big companies** (Amphenol, Molex, Hirose, Luxshare CN, Nemak Monterrey): capacity is company-level, worked out from revenue ÷ an assumed $/kg. The CSV notes say which.

## Reality checks

| # | What looks too good | Finding |
|---|---|---|
| 1 | **BATT-PACK site prices ($84–131/kWh)** against a 10-pack humanoid pilot at ~$440–480/kWh | **4–6× too cheap at pilot scale.** The site prices are BNEF EV/ESS averages. They now carry `price_qty` = 1 GWh. The model should reach them only through the curve: 10,000 packs comes to ~$205/kWh, still 2× the EV price. Pack NRE ($12–26k) also dominates a 10-pack order. |
| 2 | **Cast frames at $20–30/kg** against machined at $208/kg (CN, 10 sets) | **Real, but only with setup.** Casting needs ~$500k of dies and ~500-set MOQs. At 10 robots the effective cost is ~$2,400/kg. If the model drops `setup_usd` or `moq`, casters will win at pilot scale: an artifact. |
| 3 | **China welded steel: marketplace $1.5–3/kg; AMR chassis guess $4.5/kg vs US $22/kg** | Labour accounts for most of the 5× gap (welders ~$6–8/h vs ~$80/h). The marketplace figure is for heavy, simple fabrication, so I did not use it for the chassis. A 158 kg chassis is a freight item, and US duties on Chinese steel derivatives were not checked here. Mexico at $8/kg is the middle option. |
| 4 | **RJC's 1,000-piece band → $18.5/kg** | Setup-dominated small part. For kg-scale links it falls below material × buy-to-fly (~$12–16 of bar per kg of part). **Not used.** The curve uses 0.25 at 1,000 sets instead. |
| 5 | **Alibaba Molicel P45B at $2.10–2.42/cell ($130–149/kWh)**, about 1/6 of US distributors; Made-in-China "machined aluminium" at $2–5/kg | **Not used.** Likely grey-market, rewrapped, or priced as raw material or castings. |
| 6 | **Battery Junction P45B $8.75** against Batteries in a Flash's $15.95 for a single cell | Unverified snippet. Kept as a break row, flagged, and listed in the blocked file. |
| 7 | **Harness curve at 10,000 sets: $61/kg** against CICC's China mature value of $250.6/kg | The two disagree. CICC gives a value per robot for a richer cable set, and the per-kg basis rests on the unsourced 3 kg harness mass. If mature harnesses weigh 5–10 kg, CICC works out to $60–180/kg. **The 3 kg BOM mass is the weak link.** |
| 8 | **Global Sources 9.6 kWh LFP AGV pack at $115/kWh (MOQ 20)** | Plausible for a large Chinese LFP pack (cells $53–77/kWh). Do not apply to the 1.08 kWh AMR pack, where BMS and enclosure weigh more per kWh (~$260/kWh). |
| 9 | **Fictiv at $373/kg**, between China and the US | A guess that assumes offshore routing. A real Fictiv or Xometry instant quote would settle it. |
| 10 | **SMM China 21700 at $105.6/kWh** against US distributors at $264–985/kWh | Explained: duty, distributor margin and class (power cells cost more). The Feb 2026 value is up 31% on Aug 2025. The Nov 2026 value is behind a login (blocked list, priority 1). |

## Couldn't access

See `blocked_sp.csv`; 10 URLs.

| URL | Problem | Wanted |
|---|---|---|
| metal.com/en/prices/202401100002 | Login | SMM 21700 NCM811 5 Ah, Nov 2026 USD/pc (priority 1) |
| openelab.io XBOT AGV pack | 429 | Price and weight of a 51.2 V 24 Ah LFP AGV pack, the closest match to the AMR (priority 1) |
| 18650batterystore EVE 50E | 429 | Full tier table |
| openelab.io Unitree G1 battery | 429 | Price, Wh and kg |
| shop.unitree.com accessories feed | 429 | G1 and H1 battery list prices |
| all3dp.com CNC services comparison | 403 | One part quoted at 9 CNC services |
| globalsources AGV robot wiring harness | 429 | Harness tiers |
| fabcon.com/articles/?p=794 | 404 (also in round 1) | Welded-assembly table by quantity |
| alibaba relay-terminal harness | Empty page | Tiers beyond MOQ 100 |
| batteryjunction Molicel P45B | Not fetched (429 in round 1) | Confirm the $8.75 price |

Two other pages loaded but held none of the figures needed:
- **No dollar figures:** Large Power's NRE checklist and Epec's NRE blog.
- **No prices:** Bohua's casting guide and FDB's die-casting article.
- The Hubs CNC-cost page now returns 404.

## Open gaps

1. **No real instant quote** for a representative humanoid link or an AMR chassis weldment. These need a CAD upload to Xometry, Fictiv, JLCCNC or SendCutSend. They would replace the machined 1,000-set ratio and the whole welded-steel build-up, both guesses.
2. **Die-cast and thixomoulded robot-part prices** are guesses anchored on generic $/kg and die costs. No caster quote was found. The die count per robot (20 for a humanoid, 8 for a cobot) is my assumption.
3. **No custom humanoid-pack quote by quantity.** The curve rests on one Alibaba LFP tier table, one maker retail price and a build-up. Whether pack makers accept consigned cells is still unconfirmed for any named maker (`offers` are guesses).
4. **Harness mass per robot** (3/2/4 kg) is unsourced, and every per-kg harness and cable value moves 1:1 with it.
5. **Capacities** are nearly all simulated (45 of 47), as are most lead times (38 of 39 new values).
6. **Cell weights** come from my recollection of the datasheets; they were not re-read.
7. **CELL-NMC power-class premium** in China (+30%) is a guess. SMM covers energy cells only.

## Coverage

Counts of rows by `data_kind`.

| File / field | Sourced | Derived | Simulated |
|---|---|---|---|
| **updates:** unit_price_usd (28 new prices) | 0 | 1 | 27 |
| price_low / price_high | 0 / 0 | 1 / 1 | 27 / 27 |
| price_year | 1 | 0 | 27 |
| price_qty | 0 | 4 | 43 |
| price_basis | 11 | 9 | 27 |
| price_terms | 2 | 0 | 45 |
| lead_time_weeks | 1 | 0 | 38 |
| capacity | 0 | 2 | 45 |
| offers | 0 | 0 | 34 |
| make_weeks / make_price_usd | 0 / 0 | 0 / 0 | 3 / 3 |
| moq | 0 | 3 | 44 |
| setup_usd | 0 | 0 | 41 |
| spec_class | 7 | 0 | 6 |
| **part_values:** price_usd | 3 | 6 | 22 |
| lead_time_weeks | 3 | 0 | 15 |
| make_price_usd | 0 | 6 | 8 |
| make_weeks | 3 | 0 | 3 |
| moq | 1 | 3 | 4 |
| setup_usd | 0 | 0 | 15 |
| **price_breaks** | 53 | 18 | 24 |
| **volume_curves** | 0 | 20 | 15 |
| **parts** (kg_per_unit) | 1 | 4 | 2 |
| **Total (709 value rows)** | **86** | **78** | **545** |

Most of the simulated rows are capacities, offers, MOQs, setups and price terms. The price-quantity evidence itself (`price_breaks`) is 56% sourced.
