# Pass-1 code: first runs on the real data

**Status: checks; flags resolved at milestone 1 (R-039, D-040).** These runs test the code on the real data. Every reality-check flag they raise is marked artifact or finding in the milestone-1 report (the Claude Doc "Pass 1, milestone 1: test cases and results"). None is a model artifact. The default plans here are unchanged by the milestone-1 fix (D-040), which touches only runs with spares off.

**Date:** 2026-12-03. **Code:** `network/pass1/` (plan `docs/superpowers/plans/2026-12-02-pass1-model.md`). **Rules the code settled:** D-038. These numbers are from the code after the final review's fixes (D-038, "Review fixes"), solved to the proven best plan (gap 0, D-039).

## How these were run

- **Settings (all defaults):**
  - one supplier per input;
  - spares allowed (the model may buy up to a cheaper break);
  - one own-plant line;
  - no deadline, no budget and no US-content floor;
  - Gurobi 13.0.3, solved to the proven best plan (gap 0, D-039), with a 300 s limit.
- **Order sizes:** N = 1, 10, 500 and 10,000 for each robot. The calls match `network/pass1/tests/test_real_runs.py`.
- **Command-line runs** at N = 10, each with `--curve --sizes 50,500`, write a full results folder (§6 of the design):
  - `results/pass1/HUM-N10-Dnone-Bnone-<timestamp>/`
  - `results/pass1/COB-N10-Dnone-Bnone-<timestamp>/`
  - `results/pass1/AMR-N10-Dnone-Bnone-<timestamp>/`
- **Checked on every run:**
  - the step-by-step recompute gives the model's cost and ready day (no problems on any of the 12 runs);
  - nothing is shipped to a maker that builds nothing;
  - the LP bound is at or below the optimum;
  - every graded part is bought in a class the robot accepts (D-035);
  - the robot gets at least recipe × N of each module, and exactly that from the own plant.

## Instance sizes

The choices, shipping options and customs entries are the same at every N. Variables and constraints change a little with the number of price tiers.

| Robot | Choices | Shipping options | Customs entries | Variables (N=10) | Binaries (N=10) | Constraints (N=10) |
|---|---|---|---|---|---|---|
| HUM | 201 | 1,422 | 248 | 5,053 | 2,302 | 9,320 |
| COB | 124 | 1,043 | 148 | 3,320 | 1,524 | 6,323 |
| AMR | 116 | 941 | 154 | 3,096 | 1,413 | 5,824 |

## Cost, time and solver, per robot and N

**Columns:**
- **Range** is the researched cost per robot in `data/network/inputs/cost_ranges.csv`.
- **LP gap** is (optimum − LP relaxation) / optimum (approach A against B).
- **MIP gap** is Gurobi's gap at the end (0 means the plan is proven the best).

Every run solved at the root node, in under a third of a second.

| Robot | N | Cost | Per robot | Range per robot | Ready day | LP bound | LP gap | MIP gap | Seconds |
|---|---|---|---|---|---|---|---|---|---|
| HUM | 1 | $158,556 | $158,556 | $15,000–150,000: **above** | 201.5 | $80,819 | 49% | 0 | 0.06 |
| HUM | 10 | $640,732 | $64,073 | within | 200.0 | $487,750 | 24% | 0 | 0.10 |
| HUM | 500 | $17,459,441 | $34,919 | within | 997.0 | $16,242,004 | 7.0% | 0 | 0.27 |
| HUM | 10,000 | $309,274,278 | $30,927 | within | 14,201 | $307,118,167 | 0.7% | 0 | 0.10 |
| COB | 1 | $40,658 | $40,658 | $5,000–30,000: **above** | 95.6 | $13,683 | 66% | 0 | 0.04 |
| COB | 10 | $168,921 | $16,892 | within | 131.5 | $113,128 | 33% | 0 | 0.05 |
| COB | 500 | $4,855,921 | $9,712 | within | 901.0 | $4,526,327 | 6.8% | 0 | 0.10 |
| COB | 10,000 | $81,416,867 | $8,142 | within | 14,201 | $81,414,329 | 0.003% | 0 | 0.07 |
| AMR | 1 | $77,492 | $77,492 | $5,000–20,000: **above** | 141.5 | $46,203 | 40% | 0 | 0.06 |
| AMR | 10 | $149,767 | $14,977 | within | 141.5 | $115,739 | 23% | 0 | 0.09 |
| AMR | 500 | $3,591,783 | $7,184 | within | 763.6 | $3,413,841 | 5.0% | 0 | 0.09 |
| AMR | 10,000 | $59,028,278 | $5,903 | within | 14,088 | $58,448,619 | 1.0% | 0 | 0.08 |

**What the solver numbers say:**
- **The LP gap shrinks as N grows.** At N = 1 the fixed charges (setups and customs entries) are most of the cost, and the LP spreads them thinly. At N = 10,000 the plan is almost all per-unit cost.
- **Every plan is the proven best (D-039).**
  - At Gurobi's default gap (0.01%), HUM at N = 10 stopped at a plan $39 more expensive and ready 53 days later (day 253).
  - Solving to gap 0 takes no longer: every run still finishes at the root node.
- **With no deadline, time is worth nothing to the model.** The ready day shown is the best plan's own, but a plan nearly as cheap could be faster. A deadline, or the curve, gives the time that matters.
- **The MPF cap.** Where it binds, the model's cost is above the capped total by:
  - HUM: $62,590 at N = 500 and $1,290,306 at N = 10,000;
  - COB: $21,294 and $470,557;
  - AMR: $5,039 and $149,400.

  This is the expected overstatement of the $670.86 cap (formulation C15). Each report states both totals.

## Where the cost goes at N = 10

| Robot | Making | Setups | Tariffs | Freight | Fees, insurance, carrying | Simulated share | Derived share | Sourced share |
|---|---|---|---|---|---|---|---|---|
| HUM | $449,768 | $69,941 | $103,746 | $4,730 | $12,546 | ~~46%~~ 31% | ~~21%~~ 27% | ~~33%~~ 42% |
| COB | $125,979 | $17,457 | $21,056 | $1,482 | $2,947 | ~~60%~~ 50% | ~~6%~~ 7% | ~~34%~~ 43% |
| AMR | $74,493 | $50,634 | $15,016 | $3,965 | $5,658 | ~~77%~~ 75% | 8% | ~~15%~~ 17% |

**The largest setup charges are all simulated values:**

| Maker | Part | Setup | Used by |
|---|---|---|---|
| Orbbec (Bac Ninh) | SENSOR-HEAD | $30,000 | HUM, AMR |
| BAK (China) | BATT-PACK | $12,000 | HUM, AMR |
| Shuanglin (Ningbo) | ACT-LIN | $10,000 | HUM |
| Keli (Ningbo) | FT-SENS | $10,000 | HUM |
| Kunwei (Changzhou) | FT-SENS | $10,000 | COB |
| Cloom (Medley) | HARNESS | $5,000 | HUM, COB, AMR |

At N = 10 the AMR's setups are a third of its cost. At N = 1, setups like these put all three robots above their research ranges.

## Reality-check flags

The flags are counted by kind (design §6). None is resolved here.

| Robot | N | Cheaper | Faster | Range | Simulated | Flat price | Capacity | Total |
|---|---|---|---|---|---|---|---|---|
| HUM | 1 | 9 | 3 | 1 | 1 | 2 | 0 | 16 |
| HUM | 10 | 9 | 4 | 0 | 0 | 1 | 0 | 14 |
| HUM | 500 | 9 | 5 | 0 | 1 | 2 | 0 | 17 |
| HUM | 10,000 | 10 | 5 | 0 | 1 | 3 | 4 | 23 |
| COB | 1 | 8 | 4 | 1 | 1 | 0 | 0 | 14 |
| COB | 10 | 9 | 3 | 0 | 1 | 0 | 0 | 13 |
| COB | 500 | 11 | 8 | 0 | 1 | 4 | 0 | 24 |
| COB | 10,000 | 12 | 7 | 0 | 0 | 5 | 4 | 28 |
| AMR | 1 | 7 | 3 | 1 | 1 | 0 | 0 | 12 |
| AMR | 10 | 9 | 3 | 0 | 1 | 0 | 0 | 13 |
| AMR | 500 | 8 | 5 | 0 | 1 | 3 | 0 | 17 |
| AMR | 10,000 | 8 | 5 | 0 | 0 | 3 | 1 | 17 |

**What the N = 10 flags point at:**
- **Cheaper than the best other region**, mostly Chinese makers:
  - actuators: LeaderDrive ACT-ROT and Shuanglin ACT-LIN;
  - chips and power parts: GigaDevice CHIP and NCE POWER-SEMI;
  - boards and controllers: PCBWay and PCBCart PCBA, and AAEON COMPUTE (Taiwan, consigned);
  - other parts: Hitbot HAND ($586 landed), ZLTech DRIVE-UNIT, Yijin FRAME, Kunwei FT-SENS and Orbbec SENSOR-HEAD (Vietnam).
- **Faster than the alternatives:**

  | Chosen | Ready in | Best alternative | Ready in |
  |---|---|---|---|
  | GigaDevice CHIP | 58–60 days | TI | 188 days |
  | NCE POWER-SEMI | 58–59 days | ST | 188 days |
  | BAK BATT-PACK | 48 days | Inventus, consigned | 214 days (HUM), 119 days (AMR) |
  | Fictiv San Francisco STRUCT | 15 days | RJC Shenzhen | 45 days |
- **Flat price:** the NVIDIA SOC (China site) has one price, quoted at 1,000 units, used at 10.
- **Simulated:** more than half of the cobot's and the AMR's cost rests on simulated values. The humanoid's share is 46%. *(Corrected 3 Dec, D-045: a duty line summed over many parts took the weakest label of any one of them. Shares are now HUM 31%, COB 50%, AMR 75%.)*
- **Capacity** (N = 10,000 only): chosen makers above their listed capacity. Capacity stays held back (D-013), so this is a warning.

## Findings to take to the milestone-1 step

1. **Simulated setups drive the small orders.**
   - The charges above are synthetic, and they decide which makers win at N ≤ 10.
   - They are a data question, not a code fix.
2. **Own-plant time at large orders.**
   - The ready day is 997 for HUM at N = 500, and 14,201 (about 39 years) for HUM and COB at N = 10,000, with one line.
   - The cause is the D-030 rule as the data fills it. A step takes batch_days for each batch of batch_units, batches run one after another, and each own-plant step finishes all its units before the next starts.
     - HUM at N = 10,000: 1,000 robot batches × 7 days, plus 1,000 arm batches (20 arms each) × 7 days.
   - `--lines k` divides the build time by about k.
   - Whether own-plant steps should overlap, or the number of lines should grow with N, is a modeling question for the user.
3. **Solver-gap artifacts, resolved by solving to gap 0 (D-039, your decision).** At Gurobi's default 1e-4 gap the runs showed:
   - **Idle charges.** At N = 10,000 some plans kept a customs entry open with nothing shipped: $359.58 (broker $275, MPF minimum $34.58, bond minimum $50). The code leaves such charges out of the plan's cost and reports the amount (`idle_fixed_charges_removed` in `solver.json`, D-038). At gap 0 none occur. The check stays as a safety net for a search stopped by the time limit.
   - **A worse plan reported:** HUM at N = 10, as above.
   - **Points that undercut the cheapest plan.** The final review found curve points a few dollars below the "cheapest" plan. At gap 0 each curve falls steadily to the cheapest plan (HUM: $870,302 at day 88 down to $640,732 at day 200).
4. **Spares sent to makers that build nothing (found by the final review, fixed).**
   - Before the fix, the model could ship spares bought to reach a break or a minimum order to an unused maker by local truck, which avoided duty.
   - Three of 15 default runs did this, worth $2.59 to $49.61.
   - Two new constraints (C5b, C6b, D-038) and a recompute check now rule it out.
5. **The Swiss tariff gap.**
   - `tariffs.csv` has no Swiss row for the in-force forced-labor duty (S301-FL), so the six Swiss sites take the EU rows: 10%, or 12.5% for BMS and TORQUE-SENS.
   - The research gives 12.5% all-in for Switzerland (R-021). Four Swiss sites (IMU, MOTOR-CL, SCREW-PR, FT-SENS) are therefore 2.5 points low.
   - **Fixed 2026-12-03 (D-044):** a Swiss row at 12.5% all-in; the EU row for BMS and TORQUE-SENS is back to 10%.
   - This is a data question.
6. **The need count includes parts inside turnkey-bought parents.**
   - The loader counts the need for a part through every parent in the recipe, even where the parent is bought turnkey and the part is never bought separately.
   - Tiers still price the quantity actually bought. Only the customs value per unit, the reference value and the curve's break at the need use the full-recipe count.
   - The effect is small, and §11 of the design lists it.
