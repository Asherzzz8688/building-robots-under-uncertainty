# Research round 2: merge, labels and reality checks

**Date:** 2 Dec 2026. This covers the step after the eight research tracks and the Chrome pass:
- merging the tracks into the network tables;
- labeling every value;
- filling the last gaps;
- checking the result for values that look too good (D-023).

Every edit the main session made to the track files is listed, with its reason, in [`data/network/staging/research3/RECONCILE.md`](../../../data/network/staging/research3/RECONCILE.md).

## How to rebuild

```
python3 network/merge_research.py   # tracks → data/network/*.csv and data/network/inputs/*.csv
python3 network/label_data.py       # → data/network/provenance.csv, provenance_summary.csv
python3 network/check_network.py    # structure checks
python3 network/check_prices.py     # → data/network/price_check.csv (reality check on prices)
```

## What the merge did

- **Inputs:**
  - 8 research tracks (ec, se, ac, tr, sp, mt, op, ln);
  - the Chrome pass ([chrome-pass.md](chrome-pass.md), refs CH-1 to CH-9);
  - a few main-session rows (`*_main.csv`).
- **Totals after the merge:**
  - 889 sources and 403 supplier sites;
  - 3,140 site values set by research;
  - 387 market values per part and region, and 461 price breaks;
  - 171 volume-curve points and 13 import-cost items;
  - 74 tariff rows, 13 of them new and pending;
  - 16 own-plant rows and 193 recipe lines.
- **Conflicts between tracks.**
  - A round-2 value never replaced a better-ranked one already on file; the merge prints every case it kept.
  - The one direct clash was HAND weight: the ac track's 0.54 kg (sourced, medium) beat the op track's 0.6 kg (sourced, low).
- **Fixes to make the merge run:**
  - The lane track gave each lane separate labels for cost and time. lanes.csv now has `data_kind_time` and `data_kind_cost` columns, each with its confidence and source.
  - The lane track also added a new LCL rate (`lcl_usd_per_cbm`) and appended notes on per-shipment minimums.
  - Its "no change" confirmations became `check` rows, which the merge prints rather than writes to a table.
  - Two "derived" capacity values were missing their sources; added.
- **The 13 proposed Section 301 rows** (USTR notices of 2 Dec 2026) went into `tariffs_added.csv` with `use` = pending, so they are left out by default.
  - Each origin is set by country (D-027): VN, TH, SG and MY instead of SEA; IN instead of ROW.
  - The EU notice applies to the EU member states only, so the UK hand maker and the Norwegian sites are not covered.
  - The Swiss notice covers every part it lists.

## Last gaps filled

| Gap | Filled with | Label |
|---|---|---|
| 12 sites' `us_made` | From the site's country | derived |
| 46 round-1 market prices whose quantity was only in words ("25 boards per design") | A number in model units; where the text gives none, a guess, said so in the note | derived, or guess |
| DRIVE-UNIT market price: $1,920 for a **two-wheel** unit, while the recipe counts two drive units per AMR | Removed; the ac track's per-wheel $960 (`*`) and $684 (CN) stand | derived |
| Fallback lead time by tier (design §5.6) | `inputs/lead_times.csv`: median of the sourced site quotes, 25 weeks at tiers 1–2 and 21 at tier 3; 4 weeks at tier 5 | derived; tier 5 simulated |
| Fallback consigned make time by tier | `inputs/make_times.csv`: the design's 3 weeks at tiers 1–2 and 4 at tier 3 | simulated |
| Price curves for the 8 tier-5 raw materials | Flat: market price per kg | simulated |

- **The fallback files are safety nets.** On 2 Dec 2026 no bought part reaches them: every part has a lead time and a consigned make time at site or market level.
- **No `inputs/prices.csv` is built** (D-033): every bought part already has a site price, a market value or price breaks.

## Labels (D-031)

From `data/network/provenance_summary.csv`, over every value of every table:

| Label | Values | Share of the values present |
|---|---|---|
| sourced | 2,410 | 41% |
| derived | 1,023 | 17% |
| simulated | 2,446 | 42% |
| blank: does not apply | 2,496 | — |
| blank: a stated rule fills it when the model is built | 498 | — |
| **blank: gap** | **0** | — |

**Blanks that do not apply:**
- port time on air and truck lanes;
- LCL rates on lanes that are not ocean lanes into the US;
- make-time and assembly-only price at turnkey-only makers;
- price fields at own-plant sites;
- product class for parts with one class;
- tier-5 site fields outside the default model.

**Blanks a rule fills** (design §5.6): a site price, minimum order or setup charge taken from the part's market value, or the default path offer.

- **Where the evidence is weakest:** capacity (273 of 328 values simulated), minimum orders and setup charges at sites, consigned make times, own-plant hours, and lane times on lanes not into the US.
- **Where it is strongest:** site prices (217 sourced of 329), price breaks (373 sourced of 461), US-made flags and tariff rates.

## Reality checks (D-023)

**Method.** `network/check_prices.py` brings every site price to common quantities (10, 100, 1,000 units of the part):
1. Each price sits at the quantity it was quoted for.
2. It moves along the part's volume curve, interpolated in log-log. Past the curve's last point, the ratio is held flat.
3. A site with its own break table uses that table instead (see D-033 for which table).
4. Below a site's minimum order, the site is left out.

The script flags any site below ⅓ or above 3× the part's median at 100 units.

### Artifacts found and fixed

| Finding | Why it was wrong | Fix |
|---|---|---|
| **EV-scale battery packs** ($84–131/kWh, quoted at 1 GWh) scaled to only $153–238/kWh at 100 kWh. The pack curve's own pilot level is about $410 there | The curve stopped at 10,000 kWh, so the 100× step to 1 GWh was lost | Curve point added at 1,000,000 kWh, from the sp track's own note that its 10,000 kWh point is about 2× TrendForce's $104/kWh EV pack. The packs now scale to $306–477/kWh at 100 kWh |
| **RJC machined structure**: its break table priced 10 pieces at 1.08 kg | The table's quantities were kg of a 0.108 kg sample part, not kg of robot sets | Quantities restated as pieces × 21 kg per set: 21, 210, 2,100, 21,000 kg |
| **Fictiv per-piece table** attached to a per-kg site | Per-piece prices of a part with no stated mass | Detached from the site; kept as reference |
| **Break tables for other products** attached to a site: Jetson Orin under the Thor site, the Faulhaber 2232S under a larger Faulhaber motor, GelSight Mini under Digit 360, Hokuyo safety vs non-safety | One site sells one product, but tables for several of its products sat under it | Rule (D-033): a site uses only the table that agrees with its own price, within ½–2× at the quoted quantity. The Arrow T5000 row, a discontinued SKU, is detached |
| **LCSC STM32G474** at $6.31 / $4.65, half of DigiKey | Stale snapshot | Chrome read: now $12.66 at 1 to $9.49 at 100, above DigiKey (CH-4) |
| **GigaDevice GD32F303** about 20% low | Stale snapshot | Chrome read (CH-6) |
| **SICK nanoScan3** tiers derived from one snippet | | Real element14 table read (CH-8): $4,316 at 1 to $3,971 at 50. Lead time 5 weeks, not 11 |
| **DRIVE-UNIT** $1,920 | Priced two wheels per unit | Removed (above) |

### Flags that remain: real, but read the result with care

All 41 sites still flagged are explained: 40 by one of the three causes below, plus the Hitbot hand. None is a units or basis error.

1. **Product class (O-012), 22 flags.** One part number holds products of very different classes:
   - SoC: Rockchip $59 vs Jetson Thor $4,999;
   - IMU: consumer MEMS $5 vs industrial modules $400–505;
   - tactile: $12 vs $1,850;
   - drivers: a $45 joint board vs a $1,628 servo module;
   - motors: $15 commodity vs maxon class;
   - power chips: Si vs SiC;
   - lidar: 2D vs safety vs 3D;
   - hands: 6-DoF at $2,000–4,500 vs research hands at $37,500–80,000.

   **The model, as formulated, buys the cheapest site whatever its class.** That would understate the humanoid's cost and build it from parts it can't use. This is the open decision O-012.

   **Update, 2 Dec 2026:** resolved by D-035. Each robot now buys only the classes it accepts, and the price check compares sites within their class (23 flags remain). See [required-grade.md](required-grade.md).
2. **China market prices, 13 flags.** Bearings, encoders, torque and F/T sensors, roller screws, a hub-motor drive unit, casters and the Linkerbot hand from Chinese makers cost 0.2–0.3× the median. They match published China benchmarks (CMBI, TMTPost) and are the real cost advantage that makes China attractive. They are kept.
3. **Tier-5 raw materials, 5 flags.** Iron, silicon and rare-earth sites mix grades: ore vs steel, polysilicon vs metal, NdPr vs heavy rare earths. They are outside the default model (tier 4 is bought turnkey).

**Hitbot eHand-6 at $420, 1 flag,** needs its own note. It is the same class as Inspire's RH56 (6-DoF linkage, 0.51 kg), at 0.09× the median, and it is a May 2025 launch price for the base version. It is kept at low confidence. If a plan sources every hand there, the report must say so. A quote would settle it.

### Other notes from the tracks, kept as they are

- **Actuator weights.** ACT-ROT and ACT-LIN are now 1.7 kg each (the ac track's sum of sourced components, derived). The op track argues for 0.8–1.0 kg on average, since arm units are well under 1 kg. Weight only moves freight and fees, which are small next to actuator prices.
- **TW→US ocean, 32 days.** This is the median over all sailings, most of them transshipped; a direct service takes 20–24 days. The median is kept, for consistency with the other lanes, so the model is biased against Taiwan by about a week. US→JP has the same issue.
- **KR→CN and KR→JP ocean** ($52 and $217 per FEU) are base freight only; surcharges would add a few hundred dollars per container. Negligible against part values.
- **Die-cast frames and structure** ($20–30/kg) carry a $500k die set and a 10,000 kg minimum order. They are left out below that order size.
- **Sanhua linear actuators** are priced from the Tesla order at about 640,000 units. With the curve held flat past 10,000 units, they price at about $2,900 at 100 units, above every other maker. The quote is likely for a heavier leg-actuator class.
- **Stale notes.** The Neugart, NSK and IKO site notes still say "no price"; their values now come from round 2.
