# Edits the main session made to the track files

These are edits to the research agents' files in this folder, made before the merge. Each one is listed so the appendix can trace it.

| File | Row | Edit | Why |
|---|---|---|---|
| `updates_ec.csv` | CHIP.TSMC.PHOENIX, CHIP.JASM.KIKUYO `capacity` | Added source_ref MA-50;MA-52;MA-55 and MA-61;MA-52 | "Derived" values need their inputs cited. The wafer-start figures come from the sites' own sources, which the row notes use |
| `tariff_changes_ln.csv` | S301-FL, S301-EC MX, S232 `status`; S301-CN motors `effective_to` "no change" | Field renamed to `check` | Confirmations that nothing changed. They are not table edits; the merge prints them as checks |
| `tariff_changes_ln.csv` | S301-BR ROW BATT-PACK `notes` | old_value set to the full note; new_value edits only the "not reviewed" clause | The track's new value would have replaced the whole note and lost the stacking arithmetic |
| `parts_op.csv` | HAND `kg_per_unit` 0.6 (sourced, low, MO-2) | Removed | Conflicts with `parts_ac.csv` 0.54 (sourced, medium, AC-17). The better-ranked value is kept; both are the same class (RH56 6-DoF vs Zhaowei B20), 0.51–0.60 kg |
| `price_breaks_tr.csv`, `price_breaks_ec.csv`, `price_breaks_se.csv`, `updates_ec.csv`, `updates_se.csv`, `part_values_ec.csv` | Rows read in the Chrome pass | Values, refs and notes per `docs/research/pass1-data2/chrome-pass.md` (CH-1 to CH-9) | Pages the agents could not read |
| `price_breaks_chrome.csv`, `sources_chrome.csv` | New | ADI ADIS16470 1ku, Arrow Jetson T5000 | Same |
| `tariffs_added.csv` | New: the 13 proposed S301-EC rows from `tariff_changes_ln.csv` | `use` = pending. Origins set by country (D-027): VN, TH, SG, MY from the SEA proposals, IN for ROW PCBA, the EU member states in our data for the EU notice (so the UK and Norway sites are not covered), CH for the Swiss notice with its part list widened to all parts the Swiss notice covers | Each notice names one country; a region-level origin would have applied it to the wrong sites |
| `updates_main.csv` | New: 12 sites' `us_made` | Set from the site's country (derived) | The last blanks in that field |
| `volume_curves_main.csv` | New: flat curves for the 8 tier-5 raw materials | Ratio 1 at every quantity (simulated) | Market-priced per kg; no curve existed, so the report would have flagged a flat price |
| `volume_curves_main.csv` | New: BATT-PACK point at 1,000,000 kWh, ratio 0.2365 (derived) | The sp track's own note puts its 10,000 kWh ratio at about 2× the TrendForce EV pack price | The pack site prices are EV benchmarks quoted at 1 GWh, past the curve's last point. Without this point, a 10-robot pack would price at about half the curve's own pilot level (reality check, D-023) |
| `price_breaks_sp.csv` | STRUCT.RJC.SHENZHEN (4 rows) | qty restated from kg of the 0.108 kg sample part to kg of robot sets (pieces per part number × 21 kg): 21, 210, 2,100, 21,000 kg | The site price ($208.3/kg at 210 kg = 10 sets) and the table were on different quantity bases, so the table's 10-piece price sat at 1.08 kg |
| `price_breaks_sp.csv` | STRUCT.FICTIV.SAN-FRANCISCO (per-piece table) | node_id blanked | Per-piece prices of an illustrative part with no mass; they can't be put on the site's per-kg basis. Kept as reference |
| `price_breaks_chrome.csv` | Arrow Jetson T5000 | node_id blanked | Discontinued distributor SKU; not an offer for new orders |
| `../research2/part_values_*.csv` (round 1) | 46 market prices with the quantity only in words | `qty` set from the `volume` text, in model units (boards, units, kg, kWh). Where the text gives no number, the note says "guess" | Every price keeps the quantity it was quoted for (design 5.6); without a number the price can't be placed on its curve |
| `../research2/part_values_prices-motion.csv` (round 1) | DRIVE-UNIT `*` $1,920 | Removed | It prices a two-wheel differential unit; the recipe counts two drive units per AMR. Replaced by the ac track's $960 per wheel (`*`, derived) and $684 (CN) |

**Incident, 2 Dec 2026.** The first run of the round-1 quantity edit crashed while writing, because the files had no `qty` column. It left `part_values_prices-electronics.csv` empty (16 rows lost). The file was rebuilt exactly by rerunning the round-1 agent's own writer script, `write_partvalues.py`, from the session scratchpad. Its rows match the text of those rows seen earlier in the session. The edit was then redone safely: backup first, write to a temp file, check the row count, then replace. The merge now accepts an optional `qty` column in round-1 part-value files.

## Required grade (D-035), 2 Dec 2026

| File | Row | Edit | Why |
|---|---|---|---|
| `suppliers_main.csv`, `updates_main.csv`, `sources_main.csv` | New: 5 sites, their 56 labeled values, sources MN-1 and MN-2 | SOC.NVIDIA-ORIN.SANTA-CLARA (orin-class); LIDAR.HOKUYO-UAM.OSAKA (safety-2d); welded-steel frame makers FRAME.PRINCE.MILLS-RIVER, FRAME.PRINCE.APODACA and FRAME.YIJIN.SHENZHEN | With the required grade on, the cobot and the AMR had no Orin-class SoC site, the AMR had no welded-steel frame maker, and only SICK sold the AMR's safety scanner. The Orin and UAM sites are split from existing sites, whose notes and break tables already held those products |
| `price_breaks_ec.csv` | 5 Jetson Orin rows (Orin NX 16GB, Orin Nano 8GB) | node_id SOC.NVIDIA.SANTA-CLARA → SOC.NVIDIA-ORIN.SANTA-CLARA | One site sells one product (D-033); the Santa Clara site's price is Jetson Thor. D-033's ½–2× rule leaves the Orin Nano rows unused at the Orin site, as before |
| `price_breaks_se.csv` | Hokuyo UAM-05LP-T301 row | node_id LIDAR.HOKUYO.OSAKA → LIDAR.HOKUYO-UAM.OSAKA | Same: the Osaka site's price is the non-safety UST-10LX |
| `price_breaks_main.csv` | New: 15 rows, welded-steel frame per kg at 1, 10, 100, 1,000 and 10,000 chassis (158 kg each) for the 3 welded sites | The sp track's lot-size table (simulated); MX = its 10-set value × the US table's ratios | The FRAME volume curve is for machined aluminium at 21 kg per set; on a 158 kg chassis it would misprice the welded frame |

Backups of the edited files from before these edits: session scratchpad, `backup_research3/`.

## Frames built in the own plant (D-036), 2 Dec 2026

| File | Row | Edit | Why |
|---|---|---|---|
| `../research2/own_plant.csv` (round 1) | New FRAME row: wage $28.36/h and benefits 0.496, as the other rows | Added | Own-plant rows start in round 1's file; round 2 can only set fields of existing rows. The row's other values are in `own_plant_main.csv` |
| `own_plant_main.csv` | New: FRAME hours 0.19/kg, wage, benefits, batch 5 days per 210 kg, setup $322.36 | Labeled values | The research notes say frames are mostly built in-house from STRUCT parts; without an own-plant path, small orders had to buy a frame maker's 2,100 kg minimum |
| `suppliers_main.csv` | New site FRAME.OWN.BAY-AREA | Added | The own-plant site for that row |
| `updates_main.csv` | FRAME.OWN.BAY-AREA and HAND.OWN.BAY-AREA `spec_class` | machined-al (simulated); 6dof-linkage (derived) | Own-plant sites carry the class their recipe builds, so the AMR cannot build an aluminium frame in-house |
| `updates_sp.csv` | STRUCT.RJC.SHENZHEN and STRUCT.FICTIV.SAN-FRANCISCO `moq` | 21 → 7 kg | Job shops take one piece per part number, i.e. one robot set; the smallest set is the cobot's 7 kg |
| `updates_main.csv`, `price_breaks_main.csv`, `suppliers_main.csv` | The 3 welded-steel sites | `price_qty` 1,580 → 1,955 kg, `moq` 158 → 195.5 kg, break quantities = sets × 195.5 kg; notes say so | The recipe has 195.5 kg of FRAME per AMR after the op track's mass balance; the sp track's 158 kg predates it. Per-kg prices kept |
| `../../inputs/required_class.csv` | AMR FRAME note | 158 → 195.5 kg | Same |

Backups from before these edits: session scratchpad, `backup_frame/`.

## Section 232 on structure and frames (D-037), 2 Dec 2026

| File | Row | Edit | Why |
|---|---|---|---|
| `../research2/tariffs.csv` (round 1) | S232-METALS, `*`, STRUCT;FRAME, 50% | `use` alternative → default; note says so | The tariff research applies the duty to both parts on either tariff line (77.5% for China); `alternative` was a data error |

Backup from before this edit: session scratchpad, `tariffs_research2_before_232fix.csv`.


## Loose ends of milestone 1 (D-044, R-040), 3 Dec 2026

| File | Row | Edit | Why |
|---|---|---|---|
| `sources_fx.csv`, `updates_fx.csv`, `part_values_fx.csv` | New track `fx`: sources FX-1 to FX-6; minimum orders for Kunwei, Keli and the two Orbbec sites; part-level minimum orders for FT-SENS, TACTILE, SENSOR-HEAD, TORQUE-SENS, RED-HARM, SCREW-BALL, BEARING, SCREW-PR, ENCODER and CASTER; $0 setup for IMU and LIDAR | Labeled values with their reasons | The code read a missing minimum as "no minimum" (70 offered choices) and a missing setup as $0 (6 sites) without a label or reason (A-007) |
| `tariffs_added.csv` | New row S301-FL CH, 12.5% all-in | Added | R-021 found 12.5% for Switzerland; without a row, the six Swiss sites took the EU's 10% |
| `tariff_changes_fx.csv` | S301-FL EU, BMS;TORQUE-SENS: rate 0.125 → 0.1, hts 9903.05.74 → 9903.05.39 | Changed | The row was 12.5% only because the sole EU-region makers were Swiss; they now have their own row |

Backups from before these edits: session scratchpad, `backup_fx/`.
