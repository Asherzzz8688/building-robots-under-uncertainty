# Pass 1 data, round 2: electronics and compute (track `ec`)

*Research date: 2 December 2026. Refs `EC-1` to `EC-51` are in `data/network/staging/research3/sources_ec.csv`. This builds on round 1, [prices-electronics.md](../pass1-data/prices-electronics.md) (PE) and [time-assembly.md](../pass1-data/time-assembly.md) (TM), and does not repeat them.*

## Scope

**Parts:** COMPUTE, SOC, PCBA, DRIVER, BMS, CHIP and POWER-SEMI. The gap list `gaps_ec.csv` has 59 sites.

**Output files** (in `data/network/staging/research3/`):

| File | Rows | What it holds |
|---|---|---|
| `updates_ec.csv` | 478 | Values for the 59 gap sites and 3 new sites |
| `suppliers_ec.csv` | 3 | New sites: NCE Power (POWER-SEMI, CN), GigaDevice (CHIP, CN), ODrive Robotics (DRIVER, US) |
| `price_breaks_ec.csv` | 140 | 41 break tables over all 7 parts |
| `volume_curves_ec.csv` | 5 | COMPUTE only (it has no usable break table) |
| `part_values_ec.csv` | 35 | Part × region values |
| `parts_ec.csv` | 5 | Weights |
| `sources_ec.csv` | 51 | Sources |
| `blocked_ec.csv` | 23 | Pages for the browser pass |

**Every field in `to_collect` for all 59 sites now has a value**, either on the site or as a part × region value. A script check confirmed this.

**Budget:** 52 calls: 39 searches, 12 page fetches and one API call. No browser was used: blocked pages are listed in `blocked_ec.csv`.

## Conventions

- **Currency:** no new conversions were needed. Round-1 rates still apply (PE-58, 3 Dec 2026): 1 USD = 6.6613 CNY, 1 EUR = 1.0822 USD, 1 USD = 93.0775 INR. D-Robotics now uses the maker's own USD price.
- **DigiKey:** prices were read on DigiKey's Mexico site, which lists in US$ (as in round 1). `price_terms` is `unknown` for all distributor prices, because DigiKey's tariff handling is not stated on the page.
- **LCSC and JLCPCB:** their pages are drawn by script, so their break tables came from search snippets. These are undated snapshots, labeled `low`, with year 2026 meaning "read Dec 2026".
- **Quantity basis:**
  - Every existing price now has `price_qty`, `price_basis` and `price_terms`.
  - Round-1 pilot bases are kept: 500 units for CHIP and POWER-SEMI, 10 for BMS, and qty 1 or 1KU for COMPUTE and SOC.
  - The price curves are in `price_breaks_ec.csv`.
- **Analyst placeholders:** Morgan Stanley's per-humanoid "chips and software" figure and CMBI's joint-drive figure are per-robot costs at production volume. They get `price_qty` = 1000 as a labeled assumption (simulated), and `price_basis` = `estimate` or `market`.
- **Reference boards:**
  - PCBA: round 1's 124-placement controller board (Altium example).
  - DRIVER and BMS boards: about 150 placements (assumption).
  - SoC modules: 800 placements × 1.5 for HDI, BGA and X-ray (assumption).

### `spec_class` vocabulary

**SOC**

| Class | Meaning |
|---|---|
| `thor-class` | Jetson T5000 and T4000 |
| `orin-class` | Orin NX and AGX Orin |
| `cn-robot-soc` | D-Robotics S100: 80–128 TOPS |
| `arm-npu-soc` | RK3588: 6 TOPS NPU |

**COMPUTE**

| Class | Meaning |
|---|---|
| `thor-system` | Thor dev kit or industrial Thor box |
| `orin-system` | Orin NX or AGX Orin box |
| `cn-domain-controller` | Chinese ODM robot controller on S100 or RK3588 |

**DRIVER**

| Class | Meaning |
|---|---|
| `joint-board` | Embedded 24–60 V FOC board, under 50 g (moteus, ODrive, Chinese joint drives) |
| `micro-servo-module` | PCB-mount or integrated industrial micro drive (Elmo Twitter, Copley Accelnet module, AMC, Synapticon) |
| `dc-servo-drive` | Low-voltage boxed wheel drive (Oriental BLVD) |
| `ac-servo-drive` | 200 V industrial servopack (Yaskawa, Delta; catalogs of Inovance and Leadshine) |

**POWER-SEMI**

| Class | Meaning |
|---|---|
| `si-mosfet-lv` | Silicon MOSFET, 150 V or less |
| `gan-lv` | GaN, 100–200 V |
| `sic-hv` | SiC, 650–1,200 V |
| `igbt` | Silicon IGBT |

**Which class each reference robot uses:**

| Robot | SOC | COMPUTE | DRIVER | POWER-SEMI |
|---|---|---|---|---|
| HUM | `thor-class` | `thor-system` | `joint-board` | `si-mosfet-lv` |
| COB | `orin-class` (or `arm-npu-soc` in the control box) | `orin-system` | `joint-board` or `micro-servo-module` (integrated in the joint) | `si-mosfet-lv` |
| AMR | `orin-class` | `orin-system` | `dc-servo-drive` | `si-mosfet-lv` |

- The ST Catania, onsemi Rožnov and Infineon Kulim sites also make SiC. They are tagged `si-mosfet-lv` because their prices are for 100 V silicon parts.
- Inovance and Leadshine are tagged `joint-board` because their row price is CMBI's humanoid joint drive. Their catalog products are `ac-servo-drive`: Leadshine EL7 at $199 list, Inovance SV660 at $370–390. This is flagged below.

## Findings by part

### SOC

**Distributor qty-1 vs NVIDIA 1KU.** All Seeed prices are excl. VAT, updated 11 Nov 2026 (search snippet).

| Module | Seeed qty 1 | NVIDIA 1KU | 1KU ÷ qty 1 | Ref |
|---|---|---|---|---|
| T5000 | $5,599 | $4,999 | 0.893 | EC-4 |
| T4000 | $3,399 | $2,999 | 0.882 | EC-5 |
| Orin NX 16GB | $1,099 | $999 | 0.909 | EC-6 |

- **DigiKey 500-unit prices** (EC-7, read directly):
  - Orin NX 16GB: $999.46, the same as NVIDIA's 1KU. Not stocked; 4-week lead time.
  - Orin Nano 8GB: $506.66, which is **27% above** NVIDIA's $399 1KU.
- **Small buyers pay about 10–13% over 1KU**, and sometimes more.
- **Older distributor quotes** (EC-3): T5000 $3,800 (-000) and $5,300 (-001); T4000 $3,250 (-001).
- **Arrow** shows the T4000 at $2,199 for one unit (EC-9). That is probably from before the July 2026 price rise.
- **No price beyond 1KU (for example 10KU) was found.**
- **Rockchip** chips at LCSC (EC-2, snippet):
  - RK3588S: $61.95 at 1, $58.78 at 30.
  - RK3568: $16.54 at 1, $13.55 at 100 (ratio 0.82).
  - The $90 module row (2024) is kept.
- **D-Robotics:** the maker's retail price for the RDK S100 kit is $499 excl. tax (EC-49). This replaces the $559.50 reseller midpoint. No module or volume price is public.
- **NVIDIA rows:**
  - `price_qty` = 1000, `basis` = list.
  - Offers turnkey only.
  - MOQ 1 through distributors.
  - Capacity 500k per site (simulated).

### COMPUTE

**No break table exists.** The volume curve (`volume_curves_ec.csv`) is derived:
- The **module** share (0.55) follows the Seeed-vs-1KU ratios.
- The **carrier and integration** share (0.45) follows the China turnkey reference-board curve.
- The 0.55 share is the mean of two products at qty 1: Seeed J4012 (module is 0.67 of the price) and Advantech T5000 (0.46).

| Qty | 1 | 10 | 100 | 1,000 | 10,000 |
|---|---|---|---|---|---|
| Ratio to qty 1 | 1.00 | 0.80 | 0.68 | 0.64 | 0.61 (simulated) |

**AAEON:**
- `unit_price` changes from $7,000 (Morgan Stanley "chips and software" per humanoid, not a product price) to **$2,733**, AAEON's own eShop "as low as" price for the BOXER-8641AI-PLUS AGX Orin box (EC-48, snippet; page 403).
- That is a class change to `orin-system`. $7,000 is kept as `price_high`.
- The listing is undated and may predate the July 2026 module price rise.

**The five Chinese controller makers** keep $3,000:
- Added `price_low` of $700 (simulated: S100 kit $499 plus enclosure and I/O).
- MOQ 1,000 and setup $50k (simulated).

**Seeed carriers** (EC-47): A203 V2 at $179 and A206 at $199. These are Orin-class carriers.

### PCBA

**Assembly-only breaks:**

| Source | Board | Price per board by quantity | Ref | Label |
|---|---|---|---|---|
| JLCPCB rate card | Reference board (~500 joints, 40 part types) | $11.78 at 10, $2.35 at 100, $1.40 at 1,000, $1.31 at 10,000 | PE-1 | derived |
| PCBSync worked example | 120 SMD, 15 THT, 2 BGA, double-sided | $46.74 at 5, $13.70 at 25, $6.95 at 100, $4.60 at 1,000, $4.44 at 5,000 | EC-27 | sourced, illustrative |
| PCBCart bands (midpoints) | Not specified | $125 (1–10), $60 (10–100), $30 (100–1k), $17.5 (1k–10k), $11 (10k+) | EC-28 | sourced |
| Altium-based, China | Reference board | $31.33 at 10, $5.95 at 1,000 (0.19) | PE-7 | derived |
| Altium-based, US | Reference board | $82.12 at 10, $22.94 at 1,000 (0.28) | PE-7 | derived |

**Turnkey breaks** (reference board):

| Region | At 10 | At 1,000 | 1,000 ÷ 10 | At 10,000 (simulated) |
|---|---|---|---|---|
| CN | $95.96 | $52.93 | 0.55 | $46.98 |
| US | $150.82 | $77.34 | 0.51 | $66.42 |

**Mexico** is filled (simulated) as the geometric mean of China and the US:

| Value | At 25 boards | At 1,000 boards |
|---|---|---|
| Assembly only | $22.64 | $11.68 |
| Turnkey | $88.14 | $63.98 |

- MX make_weeks = 1.5; MX setup = $250.
- Altium 1,000-unit turnkey subtotals are added as part × region values: CN $52.93 and US $77.34 (sourced).
- **Setup per region:**

  | Region | Setup | Basis |
  |---|---|---|
  | CN | $130 | derived |
  | SEA | $130 | derived |
  | US | $350 | sourced midpoint |
  | MX | $250 | simulated |

**Site-level values:**

| Site | Turnkey lead time | Make time | Make price | MOQ | Setup | Offers |
|---|---|---|---|---|---|---|
| JLCPCB | 2 wk with in-stock library parts (derived) | 1.0 wk | $5.49 at 25 | 2 (EC-30) | $104.83 | both (FAQ) |
| PCBWay | 3 wk (simulated) | 0.8 wk | $3.45 at 20 (promotional) | 5 | $40 | both |
| PCBCart (Thailand) | 3 wk (simulated) | 1.5 wk (7–14 days, EC-28) | from SEA part × region | 5 | $160 (sum of fee midpoints) | both (assumed) |

**Big EMS** (Foxconn, Jabil, Luxshare, Benchmark, Kimball ×5):

| Field | Foxconn, Jabil, Luxshare | Benchmark, Kimball |
|---|---|---|
| `offers` | both | both |
| `make_weeks` | 3 | 3 |
| MOQ | 500 | 100 |
| Setup | $10,000 | $5,000 |

- All of these values are simulated.
- `offers` = both is an assumption: evidence leans turnkey-first (TM-12, TM-13, PE-59).
- The high MOQ keeps consigned builds to large programs. **A scenario with consigned off is suggested.**

### CHIP

**Break tables:**

| Part | Seller | Prices | Ratio | Ref |
|---|---|---|---|---|
| STM32G474RET6 | DigiKey | $10.70 at 1 → $6.55 at 500 | 0.61 | PE-22 |
| STM32G474RET6 | LCSC | $6.31 at 1 → $4.65 at 100; 147 in stock | 0.74 | EC-1 |
| MSPM0G3507 | DigiKey | $3.05 at 1 → $1.66 at 1,000 | 0.54 | PE-23 |
| GD32F303RCT6 | LCSC | $1.17 at 1 → $0.61 at 960 | 0.52 | EC-12 |

- **New site CHIP.GIGADEVICE.BEIJING** ($0.644 at 480), plus a CHIP CN part value.
- **Foundry rows** have no per-chip price; they rely on the part × region values. They now have:
  - **Lead times:**

    | Foundries | Weeks | Basis |
    |---|---|---|
    | TSMC Hsinchu | 27 | Silicon Analysts N5, 22–32 |
    | TSMC Phoenix | 30 | |
    | Samsung Taylor and Hwaseong | 24 | |
    | JASM, GlobalFoundries | 18 | ECIA: fab up to 12 + assembly/test 4–8 |
    | SMIC | 20 | |

  - **Capacities** (wafers × assumed good dies per wafer):

    | Foundry | Wafer capacity | Source |
    |---|---|---|
    | TSMC | >17M 12-inch equivalent per year | EC-33 |
    | SMIC | 1.097M 8-inch equivalent per month | EC-32 |
    | GlobalFoundries Singapore | 1.5M per year | EC-38 |
    | Samsung Taylor | about 14k per month | EC-39 |
    | TI SM1 | "tens of millions of chips daily" | EC-37 |

  - **MOQ** of one 25-wafer lot.
  - **Setup** of $15M for an advanced-node mask set, or $1–2M for a mature node (simulated).

### POWER-SEMI

**Round-1 DigiKey and ST breaks** are now in `price_breaks`. Ratios to the single-unit price:

| Quantity | Ratio |
|---|---|
| 10 | 0.50–0.67 |
| 500 | 0.36–0.45 |
| 2,000–4,500 reel | 0.29–0.37 |

**New tables:**

| Part | Prices | Ratio | Lead time | Ref |
|---|---|---|---|---|
| Rohm SCT3080KL, 1200 V SiC | $28.77 at 1 → $16.45 at 120 | 0.57 | 27 wk | EC-14 |
| NCE NCEP0178AK, 100 V | $0.61 at 1 → $0.28 at 1,000 | 0.46 | | EC-11 |
| Nexperia PSMN6R9-100YSFX at LCSC | $2.30 at 1 → $1.48 at 1,500 | | | EC-13 |
| Nexperia PSMN6R9-100YSFQ at LCSC | $0.66 at 1 → $0.354 at 1,500 | | | EC-13 |

- **Nexperia China:** $0.376 at 500, interpolated from the -YSFQ listing. Derived, low; the part's origin is not confirmed.
- **Rohm:** priced as `sic-hv`.
- **Wolfspeed** lead time is 16 weeks (simulated). The anchor is Microchip's published SiC lead times: 12 weeks or less below 5k pieces, 20 or less above (EC-40).
- **ST Catania** lead time is 26 weeks: the median of its peers.
- **New site:** POWER-SEMI.NCE-POWER.WUXI.

### DRIVER

**Break tables:**

| Product | Prices | Ratio | Ref |
|---|---|---|---|
| ODrive S1 | $149 at 1, $143 at 100, $139 at 1,000 (unofficial) | 0.93 | EC-15, EC-16 |
| ODrive Pro | $229 at 1 → $199 at 1,000 | 0.87 | EC-15, EC-16 |
| moteus r4.11 | $79 at 1, $71 at 100 (2024) | 0.90 | PE-54 |
| Kinco | $202 at 1, $198.15 at 10 | 0.98 | EC-21 |

**Catalog joint boards barely discount.** The real step is between classes and markets: CMBI's Chinese joint drive costs RMB 300 ($45).

**New prices:**

| Maker | Price | Basis | Label |
|---|---|---|---|
| Copley | $430.38 | 800-2005 Accelnet module at a non-authorised reseller (EC-17) | sourced, low |
| Yaskawa | $495.21 | SGD7S-2R8A; range $300–674 (EC-20) | sourced, low |
| AMC | $350 | No price published | simulated |
| Synapticon | $500 | Quote-only, EUR 0.00 RFQ (EC-50) | simulated |
| Delta | $330 | No price read | simulated |

- **Lead times are all simulated**, 2–12 weeks:
  - anchors: Kollmorgen express 6 weeks; Panasonic 8 weeks at Mouser (EC-51);
  - market reports say 26–52 weeks for servo drives generally, but those are not catalog-specific.
- **New site:** DRIVER.ODRIVE.SAN-FRANCISCO. Its HQ city and manufacturing location are not confirmed.

### BMS

- **BQ76952 full table** (EC-8, read directly): $5.92 at 1, $4.54 at 10, $3.81 at 100, $3.43 at 1,000, $3.31 at 3,000.
  - 1,000 ÷ 1 = 0.58.
- **Complete boards on Alibaba:**

  | Listing | Prices | Ratio | Ref |
  |---|---|---|---|
  | "Smart Daly" listing | $120 (1–99), $110 (100+), $51 (10,000+) | 0.43 at 10,000 | EC-22 |
  | Docan 16S 150 A | $148.99 at 1 → $130 at 500 | 0.87 | EC-23 |

- **BMS at 1,000 units** (part value, derived): **$25.20** = AFE $3.43 + $30 board × 0.726.
- **Daly** capacity: over 20M units/yr (self-reported, EC-26); an older profile says 6M.
- **Chip-maker rows:**
  - offer turnkey only (simulated);
  - setup $1,500 for a custom board (simulated).

### Weights (`parts_ec.csv`)

| Part | Old kg | New kg | Basis | Label |
|---|---|---|---|---|
| COMPUTE | 1.5 | 1.86 | AGX Thor dev kit (EC-43) | sourced, low |
| SOC | 0.15 | 0.28 | T5000 module (EC-42) | sourced, low |
| DRIVER | 0.1 | 0.018 | Median of moteus 14.2 g, Elmo Gold Twitter 18 g, ODrive S1 35 g | derived |
| CHIP | 0.005 | 0.0005 | Package weights | simulated |
| POWER-SEMI | 0.005 | 0.0003 | Package weights | simulated |

PCBA (0.1) and BMS (0.3) are unchanged: no better data was found.

## Reality checks (D-023)

| Value | Comparison | Verdict |
|---|---|---|
| **JLCPCB assembly-only $1.40 per board at 1,000** | 0.24× Altium China ($5.95); 0.30× PCBSync ($4.60) | **Mostly an artifact of what is included.** JLCPCB charges $0.0016 per joint, about 7× below Altium's per-placement cost, which includes QC and NRE. JLCPCB's rate covers only its library parts and AOI. The prototype-line economies are real, but don't read this as a general China rate. |
| **JLCPCB turnkey 2 weeks** | vs 32.5 weeks for big EMS (16×) | **Real only while BOM parts are in JLCPCB/LCSC stock.** LCSC held 147 STM32G474. Above about 100 boards, the 25-week chip lead time governs. |
| **LCSC STM32G474RET6 $4.65 at 100, in stock** | vs DigiKey $7.05 at 100 (0.66×), with 0 stock and 52 weeks | **Flagged.** Undated snapshot; it could predate the shortage. A browser check is listed in `blocked_ec.csv`. |
| **Nexperia China $0.376** | 0.32× Nexperia Hamburg ($1.17) | **Not like-for-like:** different variant (-YSFQ vs -YSFX), different Rds(on) (6.9 vs 3.9 mΩ), different channel, origin unconfirmed. Its own -YSFX sibling costs $1.48 at LCSC, so the -YSFQ price is odd. NCE's $0.30 supports a China-class price level. |
| **NCE $0.30 and GigaDevice $0.64** | 0.25× the 100 V MOSFET median; 0.10× STM32G474 | **Lower-spec parts.** NCE is a 12 mΩ part in TO-252; GD32F303 has no motor-control timers or analog. Real Chinese price levels, but not drop-in equivalents. |
| **NVIDIA 1KU vs distributors** | Orin Nano at DigiKey 500 is 1.27× NVIDIA 1KU | **The 1KU price is too good for buyers under 1,000.** Use 1.10–1.13× for qty-1 distributor buys. |
| **AAEON $2,733** | 0.22× Advantech $12,193 | **Different class** (Orin box vs Thor box), and possibly a pre-July price. |
| **DRIVER spread: $45 CMBI, $143 ODrive, $350–500 micro modules, $1,628 Elmo** | | **Class and market, not supplier efficiency.** Inovance and Leadshine carry the $45 joint-board price but sell $199–390 AC drives. |
| **Foundry capacities** (TSMC 9.4B, SMIC 29B, GlobalFoundries 7.5B chips/yr) | | **The size depends on the assumed dies per wafer** (550 for advanced nodes, 2,200–5,000 for mature). Don't compare capacities across nodes. They are never binding for a robot order. |
| **Daly "smart" listing $120** | 4× Daly $29.81 | **Different product;** the listing's current rating is unknown. Used only for its ratios. |
| **Rohm SiC $16.45** | vs Wolfspeed SiC $11.25 | Within 2× (1,200 V vs 900 V). No flag. |

## Couldn't access

`blocked_ec.csv` lists 23 URLs; nine are priority 1:
- Arrow Jetson T5000 and T4000, and Mouser Jetson T5000;
- the AAEON eShop (403);
- the MacroFab pricing page (403);
- LCSC STM32G474RET6 and Nexperia -YSFQ (the LCSC pages are drawn by script);
- the PCBWay and JLCPCB instant-quote calculators (they need a browser).

Also failed:
- the Seeed T5000 PDF (no extractable text);
- the LCSC search API (Akamai "Access Denied");
- the JLCPCB part page (no prices without JavaScript).

## Open gaps

1. **No real quote for any big-EMS board.** Mexico PCBA is still simulated. The JLCPCB and PCBWay calculators would replace most of the derived PCBA values.
2. **No Jetson price beyond 1KU.** The 10,000-unit COMPUTE ratio is simulated.
3. **Five Chinese controller makers** still carry the Morgan Stanley placeholder. AMC, Synapticon and Delta prices are simulated.
4. **Capacity** (54 of 62 simulated), **offers** (41 of 43 simulated) and **setup** (59 of 62 simulated) are mostly guesses.
5. **The BMS board cost ($30)** is still an unsourced estimate. So are the PCBA and BMS weights.
6. **LCSC and JLCPCB break tables are undated snippets.**
7. **Class mixing** remains inside SOC, COMPUTE, DRIVER and POWER-SEMI. `spec_class` now tags it.

## Coverage

Count of values by `data_kind`. "Updates" counts rows in `updates_ec.csv`, including the 3 new sites.

| Field | Sourced | Derived | Simulated |
|---|---|---|---|
| unit_price_usd (updates) | 8 | 1 | 3 |
| price_low / high / year (updates) | 23 | 0 | 8 |
| price_qty | 26 | 7 | 10 |
| price_basis | 34 | 6 | 3 |
| price_terms | 34 | 6 | 3 |
| moq | 33 | 1 | 28 |
| setup_usd (updates + part_values) | 2 | 4 | 60 |
| lead_time_weeks (updates + part_values) | 1 | 6 | 21 |
| capacity | 1 | 7 | 54 |
| offers | 2 | 0 | 41 |
| make_weeks (updates + part_values) | 3 | 0 | 14 |
| make_price_usd (updates + part_values) | 0 | 13 | 6 |
| price_usd (part_values) | 4 | 2 | 2 |
| spec_class | 29 | 0 | 4 |
| us_made | 2 | 0 | 1 |
| kg_per_unit | 2 | 1 | 2 |
| price_breaks rows | 118 | 20 | 2 |
| volume_curves rows | 0 | 4 | 1 |
| **All** | **322** | **78** | **263** |
