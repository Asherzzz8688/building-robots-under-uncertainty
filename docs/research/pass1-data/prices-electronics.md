# Pass 1 data: prices of electronics parts (track PE)

*Research date: 2 December 2026. Track `prices-electronics`, refs `PE-n`. This builds on [suppliers-electronics-power.md](../network/suppliers-electronics-power.md), [bom.md](../network/bom.md) and [chrome-pass.md](../network/chrome-pass.md), and does not repeat them.*

## Scope

**Parts covered:** COMPUTE, SOC, PCBA, BMS, CAMERA, LIDAR, IMU, CHIP, IMG-SENSOR, POWER-SEMI and SENSOR-HEAD.

**Prices:**
- **Basis:** US$ per the unit in `parts.csv` ("each" for all eleven parts).
- **Volume:** each price is quoted at the volume the 10-robot pilot needs. Multiplied down `bom.csv` for 10 robots of one type, that comes to:

| Part | HUM | COB | AMR | Price break used |
|---|---|---|---|---|
| COMPUTE, SOC | 10 | 20 | 10 | qty 1 list (1KU where NVIDIA only publishes that) |
| PCBA | 40 | 50 | 40 | 25 boards per design, range 10–50 (each robot has 3–4 board designs) |
| BMS | 10 | – | 10 | 10 units |
| CAMERA | 60 | – | 20 | 25 units |
| LIDAR | – | – | 20 | single-unit reseller (no volume price found) |
| IMU | 10 | – | 10 | 10 units |
| CHIP | 1,230 | 360 | 250 | 500 units |
| IMG-SENSOR | 120 | – | 40 | 50 units |
| POWER-SEMI | 1,800 | 460 | 240 | 500 units |
| SENSOR-HEAD | 10 | – | 10 | – |

**Distributor prices:**
- DigiKey's US site returned 403, so prices were read on DigiKey's Mexico site, which lists in US$.
- All of them were read on 2 Dec 2026.
- "Lead time" is the manufacturer's standard lead time that DigiKey shows.

**Currency:** Alpha Vantage real-time rates at 2026-12-03 04:04 UTC (PE-58):
- 1 EUR = 1.0822 USD
- 1 USD = 93.0775 INR
- 1 USD = 6.6613 CNY

**Search budget:** 22 of 25 WebSearch calls were used. No browser tools were used.

**Output files** (in `data/network/staging/research2/`):

| File | Rows | What it holds |
|---|---|---|
| `updates_prices-electronics.csv` | 102 | Values for 31 existing sites |
| `suppliers_prices-electronics.csv` | 5 | New sites |
| `part_values_prices-electronics.csv` | 16 | Market-level values |
| `sources_prices-electronics.csv` | 59 | Sources |

## Findings

### PCBA (priority 1)

**No EMS publishes a per-board price for a custom board.** Three published rate cards and two published cost models were found, and the prices below are built from them. Every regional value is therefore `estimate`, with its arithmetic in the CSV note.

**Reference board:** a controller/I/O-class board.
- It is Altium's worked example: 4 layers, 124 placements, about $44–48 of parts per board at 1,000 units (PE-7).
- It matches the robot boards in `bom.csv`: MCU, power stage, I/O. Examples are the carrier, tool-I/O, safety-I/O, charger and camera-interface boards.

**Inputs (all read directly):**

| Input | Value | Source |
|---|---|---|
| Assembly per placement, 1,000-unit run, incl. QC and NRE | US $0.185; China $0.048 (3.85×); Chinese-owned plant in the US $0.152 | PE-7, Altium, 13 Apr 2026 |
| Turnkey subtotal per board at 1,000 units (before duty and freight) | US $77.34; China $52.93 | PE-7 |
| Assembly lead time | 15 days in all locations studied | PE-7 |
| JLCPCB Standard PCBA rate card | Setup $25.56/side; stencil $8.21; $0.0016 per SMT joint; $1.53 feeder load per part type; $0.0164 per manual joint; $0.50 packing per board | PE-1, 22 Oct 2026 |
| Small-batch premium over a 500+ run | 30–40% (5–20 units); 15–25% (21–100); 5–15% (101–499) | PE-9, PCBCart, Jul 2026 |
| One-time fees in Asia | Stencil $30–80; NRE $0–150; programming $10–50 per unique part | PE-9 |
| Western pricing model | Setup $200–500 + $5–15 per board; consigned handling adds $0.50–2 per board | PE-8, Atlas PCB, Jun 2026 |
| SE Asia vs China production cost | +15–20% | PE-12, SMT007 Jan 2025, **search snippet only** |
| Mexico vs China labour | $3.95 vs $4.50 per hour (2019); "about 20% lower" (2023) | PE-11, PE-10 |
| Components at small quantity vs a 500–1,000 run | ×1.324 at 10 units; ×1.157 at 50 units. Median over 11 and 9 board parts on DigiKey | PE-15–PE-32 |

**Consigned (assembly-only) price per board** (`make_price_usd`, part_values). Value is at 25 boards per design; low is at 50 boards and high at 10.

| Region | Value | Low | High | How |
|---|---|---|---|---|
| CN | 12.34 | 3.40 | 31.33 | $0.048 × 124 × 1.20 + $130/25. Low = JLCPCB rate card at 50 boards ($104.83 per order + $1.30 per board, assuming ~500 joints and 40 part types) |
| SEA | 13.59 | 8.47 | 33.00 | China rate × 1.175 (SE Asia +15–20%), same method |
| US | 41.53 | 9.00 | 82.12 | $0.185 × 124 × 1.20 + $350/25. Low = Atlas model at 50 boards |
| MX | blank | 12.34 | 41.53 | No Mexican price found. Bounds only (CN to US) |

**Turnkey price per board** (`price_usd`, part_values). Computed as components × small-quantity factor + bare PCB + assembly.

| Region | Value | Low | High |
|---|---|---|---|
| CN | 72.92 | 64.03 | 95.96 |
| SEA | 74.17 | 65.05 | 97.63 |
| US | 106.54 | 91.74 | 150.82 |
| MX | blank | 72.92 | 106.54 |

**Turnkey prices by board class** are real product prices: list or retail, including the maker's design margin.
- They are kept here, not in the CSV, so they don't skew the regional PCBA price.
- The task asked for four classes (the first four rows below). The fifth row, the Jetson carrier board, is an extra class that `bom.csv` also uses.

| Board class | Product | Price | Volume, year | Source | Confidence |
|---|---|---|---|---|---|
| Motor-driver / joint-controller | mjbots moteus r4.11 (CAN-FD BLDC controller) | **$75** (10–99); $79 (1–10); $71 (100–499) | **2024** | PE-54 (mirror of the mjbots blog) | low |
| Motor-driver (humanoid joint) | LeJu humanoid driver board | about $46 | 2025, from bom.md [S8] | existing ref BO-S8 | low |
| Hand controller | Not found | – | – | – | – |
| Sensor-head interface | Leopard Imaging LI-JAG-ADP-GMSL2-8CH (8-camera GMSL2 deserializer for Jetson) | **$557** | qty 1, 2026 | PE-38 | high |
| Jetson carrier board (COMPUTE's PCBA) | Leopard Imaging LI-AGO-CB-GMSL2 (AGX Orin carrier, 8 GMSL2 cameras) | **$699** | qty 1, 2026 | PE-39 | high |
| BMS-class | Daly 16S 60A smart BMS with CAN (complete board) | **$29.81** (INR 2,775) | qty 1, about Jan 2026 | PE-56 | low |

**Make times.** "Consigned" here means the build time once the parts are in hand (`make_weeks`, part_values):

| Region | Value (weeks) | Range | Evidence |
|---|---|---|---|
| CN | 1.0 | 0.4–2.1 | JLCPCB assembly 24–48 h after PCB fab, order-to-delivery 3–7 business days (PE-2, PE-3); PCBWay 3–5 days (PE-5); Altium 15 days (PE-7) |
| SEA | 1.0 | 0.1–1.9 | Vietnam shops, 24 h–13 days (PE-14; vendor blog, low) |
| US | 2.1 | 0.9–2.1 | Altium 15 days; Ponoko minimum 6 days, no setup fee (PE-13) |
| MX | blank | 0.1–4.0 | Pentalogix: assembly from 24 h; quick turn 3–4 weeks including materials (PE-11) |

Model design §5.6 uses a placeholder of 4 weeks at tier 3. Every source here says consigned board assembly takes **1–2 weeks**.

**Turnkey lead time** (`lead_time_weeks`, region `*`): **25 weeks**, range 1–99.
- The value is the median manufacturer lead time over 14 board parts.
- Key chips are out of stock: STM32G474 (52 wk), ICM-45686 (45 wk), L9963E (99 wk).
- If every part is in stock, JLCPCB delivers in about 1 week.
- The 32.5-week market figure on the existing PCBA rows is in the same range.

**New EMS sites** (`suppliers_prices-electronics.csv`). `offers` is not a column in suppliers.csv, so it is stated in the notes.

| Site | Offers | What it publishes |
|---|---|---|
| PCBA.JLCPCB.ZHUHAI | both: its FAQ says customers can consign their own parts | Rate card. City is from its factory pickup address |
| PCBA.PCBWAY.SHENZHEN | both: kitted and turnkey | "$29 for 20 pcs" assembly offer; 3–5 day build |
| PCBA.PCBCART.SAMUT-PRAKAN (Thailand) | turnkey stated; consigned not stated | Fees and small-batch premiums |

- None of them publishes a turnkey per-board price, so `unit_price_usd` is blank. The model's fill rule should take the CN or SEA part_values.
- **Big EMS sites** (Foxconn, Jabil, Benchmark, Kimball ×6, Luxshare): no maker-specific price was found. Kimball's and Benchmark's home pages don't say whether they take consigned builds (PE-59). Benchmark mentions only turnkey.

### POWER-SEMI (priority 2)

For 48 V joint drives (100 V silicon MOSFETs), at 500 units unless noted. All are from DigiKey or ST's own store, read 2 Dec 2026, so confidence is high. Updates go to the maker rows. Which plant makes each part is not confirmed.

| Maker row | Part | $ at 500 | $ at 10 | Largest break | Lead time | Stock | Ref |
|---|---|---|---|---|---|---|---|
| ST (Catania) | STL110N10F7, 100 V 107 A | **1.11** | 1.52 (10–99) | – | in stock (ST eStore) | yes | PE-15 |
| Nexperia (Hamburg) | PSMN3R9-100YSFX | **1.17** | 2.09 | 0.93 (4,500) | 26 wk | 24,002 | PE-18 |
| onsemi (Rožnov) | FDMS86101, 100 V 60 A | **1.23** | 2.20 | 0.98 (3,000) | 78 wk | 4,234 | PE-17 |
| Infineon (Dresden, Kulim) | IPT015N10N5, 100 V 300 A TOLL | **3.01** | 4.48 | 2.46 (2,000) | 8 wk | 31,853 | PE-16 |
| Wolfspeed (Mohawk Valley) | C3M0065090D, 900 V SiC | **11.25** (510) | 13.40 (30) | – | n/a | 751 | PE-19 |
| (EPC, not in network) | EPC2302, 100 V GaN | 4.21 | 5.83 | 3.67 (3,000) | 16 wk | 5,168 | PE-20 |

**Market value** (part_values): **$1.20** at 500, range 0.93–4.48. This is the median of the four 100 V silicon MOSFETs. Not priced: Rohm and Nexperia China.

### COMPUTE and SOC (priority 3)

**NVIDIA's Jetson FAQ (PE-40, read 2 Dec 2026)** confirms the post-July-2026 prices already in suppliers.csv:

| Product | Price | Basis |
|---|---|---|
| T5000 module | $4,999 | 1KU |
| T4000 module | $2,999 | 1KU |
| AGX Orin 64GB module | $2,999 | 1KU |
| AGX Orin 32GB module | $1,799 | 1KU |
| Orin NX 16GB module | $999 | 1KU |
| Orin NX 8GB module | $649 | 1KU |
| Orin Nano 8GB module | $399 | 1KU |
| Orin Nano 4GB module | $349 | 1KU |
| AGX Thor dev kit | $5,499 | single unit |
| AGX Orin dev kit | $3,499 | single unit |
| Orin Nano Super dev kit | $399 | single unit |

- CNX (PE-41) gives the old and new prices.
- No changes to the unit prices. The three NVIDIA SOC rows get `price_low_usd` = $999 (Orin NX 16GB, the AMR/cobot class).
- DigiKey sells Orin modules at its 500-unit break for about NVIDIA's 1KU price or a little above (PE-45):
  - Orin NX 16GB: $999.46 (NVIDIA 1KU $999)
  - Orin Nano 8GB: $506.66 (NVIDIA 1KU $399)
- **No small-quantity T5000 module price was found.** Waveshare's page returned 403.

| Maker row | New value | Volume, year | Source | Confidence |
|---|---|---|---|---|
| COMPUTE.ADVANTECH.TW | **$12,192.79** (MIC-741 system on T5000). Low $8,865.31 (MIC-741 on T4000). Carrier + module kits: $7,948–8,390 (T4000), $11,559–11,623 (T5000). Lead time **10 wk** | qty 1, Dec 2026 | PE-42, PE-43 | high |
| COMPUTE.SEEED.SHENZHEN (new) | **$1,630** (reComputer J4012, Orin NX 16GB). Lead time 5 wk; 102 in stock | qty 1, Dec 2026 | PE-44 | medium |
| SOC.ROCKCHIP.FUZHOU | **$90** (RK3588S compute module, Orange Pi CM5 8GB). Range $70–285 | retail, **2024** | PE-46, PE-47 | low |
| AAEON, the Chinese controller makers, D-Robotics | No new price | – | – | – |

### LIDAR, CAMERA, IMU, BMS, SENSOR-HEAD (priority 4)

| Maker row | Old | New | Volume, year | Source | Confidence |
|---|---|---|---|---|---|
| CAMERA.REALSENSE.TH / .CN | 399 | **371.64** (D435i). $385.34 at 10; $422.42 at 1. Lead time 19 wk | 25 units, 2026 | PE-36 | high |
| CAMERA.LEOPARD-IMAGING.FREMONT | 150 (2025, generic) | **399** (AR0234 stereo GMSL2 with IMU) | qty 1, 2026 | PE-37 | high |
| LIDAR.HESAI.* | 850 (range mid) | **1,260** (JT128, backordered) | reseller, undated | PE-48 | low |
| LIDAR.OUSTER.TH | 500 (generic) | **6,809.14** = €6,292 × 1.0822 (OS1-32 Gen 2). Low $2,171.89 (OS0-32, eBay) | reseller, undated | PE-49, PE-50 | low |
| LIDAR.HOKUYO.OSAKA | 1,200, no year | year **2026** confirmed (UST-10LX $1,200, in stock). High **$2,750** (UAM-05LP safety scanner) | qty 1 | PE-51, PE-52 | medium / low |
| LIDAR.SICK.WALDKIRCH | 3,650 | No change. nanoScan3 €2,951 excl. VAT in NL = $3,193.54, which corroborates the 3,000–4,300 range | snippet | PE-53 | low |
| IMU.MURATA.JP | 400 (ADI-class bound) | **41.94** (SCH16T-K10). Range 34.55–47.04. Lead time 17 wk | 10 units, 2026 | PE-28 | high |
| IMU.ADI.US | 454.5 | **505.26** (ADIS16470). High 547.56. Lead time 21 wk | 10 units, 2026 | PE-29 | high |
| IMU.BOSCH-SENSORTEC | 4 | **5.10** (BMI088). Lead time 16 wk; 0 stock | 10 units, 2026 | PE-30 | high |
| IMU.STMICRO.GENEVA | 5.5 | **7.67** (ISM330DHCX). Lead time 24 wk; 0 stock | 10 units, 2026 | PE-31 | high |
| IMU.TDK-INVENSENSE | 5.75 | **4.53** (ICM-45686). Lead time 45 wk; 0 stock | 10 units, 2026 | PE-32 | high |
| IMU.EPSON.JP | 400 | No change. Epson IMUs are quote-only; none on DigiKey | – | – | – |
| BMS.TI.* | 31.85 | **34.54** = BQ76952 $4.54 + $30 board. Lead time 26 wk | AFE at 10 units, 2026 | PE-24 | estimate |
| BMS.STMICRO.GENEVA | 31.85 | **39.14** = L9963E $9.14 + $30. Lead time 99 wk | as above | PE-25 | estimate |
| BMS.RENESAS.JP | 31.85 | **47.73** = ISL94216 $17.73 + $30. Lead time 24 wk | as above | PE-26 | estimate |
| BMS.ADI.US | 31.85 | No change. LTC6813 and ADBMS6830 are "discontinued at DigiKey", with no backorders accepted (constrained supply) | – | PE-27 | – |
| BMS.DALY.DONGGUAN (new) | – | **29.81** complete 16S smart board. Low 17.39 (basic board) | qty 1, ~Jan 2026 | PE-55–PE-58 | low |

**The BMS board cost** ($10–50, midpoint $30) is kept from the earlier notes' estimate. It is not re-sourced.

**SENSOR-HEAD:** no maker price was found beyond RoboSense AC1 ($1,999, already in the table).

### CHIP and IMG-SENSOR (priority 5)

| Row | New | Volume, year | Source | Confidence |
|---|---|---|---|---|
| CHIP.ST.CROLLES | **6.55** (STM32G474RET6). $10.70 at 1; brokers $11.18–14.36. Lead time 52 wk, 0 stock | 500 units, 2026 | PE-22, PE-21 | high |
| CHIP.TI.SHERMAN | **1.71** (MSPM0G3507). Lead time 26 wk | 500 units, 2026 | PE-23 | high |
| CHIP `*` (part_values) | **4.13**, the mean of the two. Range 1.66–10.70 | 500 units | PE-22, PE-23 | estimate |
| IMG-SENSOR.SONY.* (both fabs) | **7.69** (IMX290LQR-C). High 10.40 | 90+ units, undated snippet | PE-35 | low |
| IMG-SENSOR `*` (part_values) | **30.27** (onsemi AR0234 global shutter). High 35.96 | 50 units, 2026 | PE-33 | medium |
| IMG-SENSOR.ST.CROLLES | No change. The VD56G3 sensor is sold only as a ProMODULE with lens, $21.44 at qty 1. That is an upper bound for the bare sensor, near the existing $20 high | – | PE-34 | – |

Foundry rows (TSMC, Samsung, JASM, SMIC, GlobalFoundries): no per-chip price applies. Left blank.

## Reality checks

These compare each value with the median of the same part's makers after the updates. Anything more than 2× from the median is listed, with the reason it is kept.

**Above the peer median**

| Value | Ratio to peer median | Why it is kept |
|---|---|---|
| COMPUTE.ADVANTECH.TW $12,193 | 4.1× (median $3,000) | Different class. An industrial Thor T5000 system at qty-1 list price; the $4,999 module alone is 41% of it. The $3,000 median is five Morgan Stanley "chips + software" China placeholders. Kept. |
| COMPUTE.AAEON.TW $7,000 | 2.3× | Existing placeholder, not changed. |
| LIDAR.OUSTER.TH $6,809 | 5.5× (median $1,230); 13.6× the old $500 | 3D 32-channel digital lidar, an older Gen 2 model, at an undated reseller price that may include VAT. **Flagged**: it is not the AMR safety-scanner class. Prefer SICK or Hokuyo UAM for the AMR. |
| LIDAR.SICK.WALDKIRCH $3,650 | 3.0× | The safety-rated scanner the AMR needs (MiR250 uses nanoScan3). Corroborated by €2,951 in NL. Kept. |
| IMU.ADI.US $505 | 20× (median $24.80) | Three classes sit in one part: consumer MEMS chip ($4.50–7.70: Bosch, ST, TDK), robot-grade component (Murata $42), and industrial module (ADI $505, Epson $400). Humanoid and AMR boards normally use the chip class. **Flagged for a modeling choice:** split IMU, or keep only one class. |
| IMU.EPSON.JP $400 | 16× | Same as above. Also not Epson-specific: it is a regional placeholder, and Epson is quote-only. |
| POWER-SEMI.WOLFSPEED $11.25 | 5.3× (median $2.12) | 900 V SiC for chargers or high-voltage stages, not 48 V joint inverters. **Flagged**: should not set joint-drive cost. |
| Murata IMU: old $400, new $41.94 | 0.10× of the old value | The old value was ADI's class bound applied to Murata. Corrected. |
| CAMERA.LEOPARD: old $150, new $399 | 2.7× of the old value | The old value was a generic HD camera. The new one is Leopard's own stereo depth camera. Now in line with RealSense ($372) and Stereolabs ($460). |
| CHIP.ST: old $3, new $6.55 | 2.2× of the old value | The old value was an estimate. G474 is a motor-control MCU. |

**Below the peer median**

| Value | Ratio to peer median | Why it is kept |
|---|---|---|
| SOC.ROCKCHIP.FUZHOU $90 | 0.02× (median $4,999); 0.18× the old $500 | Different class (6 TOPS NPU module vs Thor). Also a **2024** retail price, before the 2026 DRAM squeeze. The old $500 was an Orin price, mislabelled. |
| SOC.D-ROBOTICS.CN $560 | 0.11× | Existing; a dev-kit price, different class. Kept. |
| LIDAR.UNITREE.HANGZHOU $419 | 0.34× | Existing; non-safety consumer 4D lidar. Kept. |
| IMU Bosch $5.10, ST $7.67, TDK $4.53 | 0.18–0.31× | Consumer/industrial MEMS chips: see the IMU class split above. |
| CHIP.TI.SHERMAN $1.71 | 0.41× (median of 2 = $4.13) | Small Cortex-M0+ MCU vs ST's motor-control MCU. CHIP mixes classes; kept. |
| POWER-SEMI ST $1.11, Nexperia $1.17, onsemi $1.23 | 0.52–0.58× | Inside 2×. These sit low only because the median of six is pulled up by Wolfspeed's 900 V SiC part. |

**PCBA**

| Value | Ratio | Why it is kept |
|---|---|---|
| US consigned $41.53 | 3.1× (median $13.59 of CN, SEA, US) | Altium measures US per-placement cost at 3.85× China's. Kept. **Flagged:** the two US sources disagree about 3× (Atlas $9–65 at 10–50 boards vs the Altium-based $30–82), so the US value is the least certain. |
| Turnkey CN, SEA, US ($73, $74, $107) | inside 2× | No flag. |
| Leopard sensor-interface board $557 | 7.5× (turnkey median $74) | Specialist high-speed boards at qty-1 list. Correct for their class, not for a generic I/O board. **Flagged.** |
| Leopard carrier board $699 | 9.4× | As above. |
| moteus $75 | 1.0× | Matches. |
| Daly BMS $29.81 | 0.40× | A simple commodity board. |

**Shortage signals.** Several board-critical chips show 0 stock and long lead times:

| Part | Lead time |
|---|---|
| STM32G474 | 52 wk |
| ICM-45686 | 45 wk |
| ISM330DHCX | 24 wk |
| BQ76952 | 26 wk |
| L9963E | 99 wk (in stock) |
| ADI AFEs | lead time not available |

This agrees with the earlier notes' 25–52-week IC lead times. It supports keeping turnkey board quotes long (25–32.5 weeks) while consigned assembly is 1–2 weeks.

## Couldn't access

| URL | Problem | What it likely holds |
|---|---|---|
| https://www.screamingcircuits.com/pricing | 404 (the home page shows no prices) | US small-batch kitted vs turnkey pricing |
| https://macrofab.com/pricing/ | 403 | US (Houston) and Mexico EMS per-board pricing |
| https://www.digikey.com/en/products/detail/epc/EPC2302/15912607 (DigiKey US detail pages) | 403 | Price breaks; worked around with digikey.com.mx |
| https://www.mouser.com/c/?q=STL110N10F7 ; https://www.arrow.com/en/products/stl110n10f7/stmicroelectronics | Timed out | Distributor price breaks; Arrow Jetson T4000/T5000 small-quantity prices |
| https://octopart.com/search?q=EPC2302 | 403 | Multi-distributor price breaks |
| https://www.findchips.com/search/BSC070N10NS5 (and later queries) | Returned "no results" after about 5 queries, probably throttled | Distributor price ranges for Infineon, Nexperia, Rohm, ADI and Epson parts |
| https://www.lcsc.com/search?q=EPC2302 ; https://www.lcsc.com/product-detail/C5249315.html | Search is rendered by script; product page shows no price | Chinese distributor prices (Sony, GalaxyCore sensors; Chinese MOSFETs) |
| https://www.waveshare.com/jetson-thor-t5000.htm | 403 | Thor T4000/T5000 module and kit prices ($3,749–5,959 per snippet) |
| https://www.seeedstudio.com/catalogsearch/result/?q=jetson%20thor | Script-rendered, no products | reComputer Thor and Orin system prices |
| https://mjbots.com/products/moteus-r4-11 ; https://shop.odriverobotics.com/products/odrive-s1 | 429 | Current joint-controller board prices (moteus r4.11, ODrive S1) |
| https://aifitlab.com/products/hesai-jt128-lidar ; https://openelab.io/products/hesai-jt128-3d-lidar-avg | 429 | Hesai JT128 price and stock |
| https://www.nextdayautomation.com/products/new-hokuyo-uam-05lp-t301-safety-laser-scanner-5m-range-270-protection-24vdc | 429 | Hokuyo safety-scanner price |
| https://marketbeat.com/instant-alerts/transcript-ouster-q3-earnings-call-highlights-2026-11-03 | 403 | Ouster Q3 2026 revenue and units, to derive an ASP |
| https://benl.rs-online.com/web/p/light-detection-and-ranging/2856790 | 403 | SICK nanoScan3 EUR price and breaks |
| https://www.newegg.ca/p/2VH-03CF-00GB6 | 403 | Daly 16S smart BMS price and currency |
| https://estore.st.com/en/l9963etr-cpn.html | 404 | ST L9963E price breaks (got DigiKey instead) |
| https://iconnect007.uberflip.com/i/1531014/23 | Image-only magazine page | Source of the "SE Asia +15–20% vs China" figure |
| https://jlcpcb.com/about ; https://www.pcbway.com/about-us.html | 404 | Company and factory locations (got them from other pages) |

## Open gaps

1. **PCBA has no real quote.**
   - Every regional board price is derived from rate cards and a 1,000-unit cost model.
   - **Mexico has bounds only.** No Mexican EMS publishes setup or per-board prices.
   - **The US value rests on two sources that disagree about 3×.**
   - The nine big EMS sites (Foxconn, Jabil, Benchmark, Kimball ×6, Luxshare) have no maker-specific price. Whether they take consigned builds (`offers`) is not confirmed.
   - **No hand-controller board was priced.**
   - Next step: quotes for one reference board from JLCPCB (online), a US quick-turn shop and a Mexican EMS. That would replace most of this.
2. **Class mixing inside one part.**
   - IMU spans $4.50–505, SOC $90–4,999, COMPUTE $1,630–12,193, and LIDAR $419–6,809.
   - The model's median fill rule will mix them. Each robot needs a different class:
     - humanoid: Thor compute, MEMS IMU
     - AMR: Orin compute, safety-rated lidar
   - Splitting these parts, or pinning one class per robot, matters more than more price research.
3. **Maker prices still missing:**
   - SENSOR-HEAD makers (Leopard + ST, Orbbec, Ouster, Stereolabs)
   - AAEON and the five Chinese controller makers (still placeholders)
   - Small-quantity Thor T5000 module price (only 1KU is public)
   - Epson IMU (quote-only)
   - Rohm and Nexperia China power chips
   - BYD Semi and ADI battery chips (ADI parts are constrained)
   - Samsung, OmniVision and GalaxyCore image sensors
   - The lidar volume prices (Hesai, RoboSense, Ouster) are reseller snippets, not quotes.
