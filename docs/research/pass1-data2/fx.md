# Track fx: loose ends of milestone 1 (A-007, R-040, D-044)

**Date:** 2026-12-03. Files: `data/network/staging/research3/*_fx.csv`, plus one row in `tariffs_added.csv`.

## Scope

- Minimum orders for every offered site that had none (the code read them as "no minimum").
- Setup charges for the IMU and lidar sites (the code read them as $0).
- The Swiss forced-labor duty row.

## Conventions

- Minimum orders are in units, as in `suppliers.csv`.
- A part-level row (`region *`) applies to every site of the part with no value of its own. A site value or a region row wins over it.
- Every guess is anchored on the closest sourced number and says so in its note.

## Findings by part

| Part | Value | Label | Basis |
|---|---|---|---|
| FT-SENS, Kunwei | 1 | sourced, low | Single units on sale: Rcdrone KWR75EC $6,092 (FX-2), OpenELAB Dobot-Kunwei KWR75B EUR 4,952 (FX-3); Made-in-China FOB per piece (FX-1). No stated minimum |
| FT-SENS, Keli | 1 | simulated | No minimum found (FX-6). Class peers Kunwei and Chengzhou sell single units |
| FT-SENS, other sites | 1 | derived | Break tables from 1: ATI, Bota, Robotiq (PM-26), Chengzhou (SE-25) |
| SENSOR-HEAD, Orbbec | 1 | simulated | No minimum published on Orbbec's OEM and ODM pages (FX-4, FX-5). Anchored on RoboSense's head sold per unit (EL-125); a custom head's one-time cost is the $30,000 setup row |
| SENSOR-HEAD, other sites | 1 | simulated | Same anchor |
| TACTILE | 1 | derived | Break tables from 1: XELA, GelSight (PM-26), PaXini (SE-19) |
| TORQUE-SENS | 1 | simulated | No minimum found; anchored on the same makers' and class peers' six-axis sensors |
| RED-HARM, SCREW-BALL, BEARING, SCREW-PR (non-CN sites) | 1 | simulated | Anchored on the Chinese listings' minimums of 1 (TR-4/5, TR-22/23, TR-30/31, TR-15) |
| ENCODER (non-CN sites) | 1 | derived | RLS AksIM-2 from 1 unit (SE-16, PE-58) |
| CASTER (non-CN sites) | 2 | derived | Uline minimum order 2 (TR-39) |
| IMU, LIDAR setup | $0 | simulated | Catalog sensors sold from 1 unit; catalog parts carry no one-time charge |

**Tariff:** S301-FL, origin CH, 12.5% all-in (9903.05.74), excluding MFN and Section 232 metals, on the same 28 parts as the Korean row (R-021, TA-2, TA-3). The EU row for BMS and TORQUE-SENS goes from 12.5% to the EU's 10% (9903.05.39). It was 12.5% only because the sole EU-region makers of those parts are Swiss.

## Reality checks

- Every new minimum is 1 or 2 units, at or below the need of a 1-robot order, except CASTER at 2 (an AMR uses 4). In effect they equal the old "no minimum", so no plan changes.
- The Swiss row raises Bota's duty from 10% to 12.5%. It reaches the COB case without China: +$1,367.68 (R-041).

## Couldn't access

None. No page was opened; the evidence is search results and the data's own break tables.

## Open gaps

- Keli and Orbbec minimums are guesses; a sales inquiry would settle them.
- The minimums for custom builds (SCREW-PR humanoid screws, custom heads) may be higher in practice. Their one-time costs are carried by the setup rows instead.

## Coverage

- Minimum orders: 1 sourced, 3 derived part rows, 2 site guesses plus 6 part-row guesses (simulated), 1 derived CASTER row.
- Setups: 2 simulated part rows.
- Tariffs: 1 sourced row added, 1 row corrected (sourced).
