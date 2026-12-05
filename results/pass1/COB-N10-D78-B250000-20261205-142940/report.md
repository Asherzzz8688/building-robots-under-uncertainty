# Pass 1 plan: COB, N = 10

## Request

- Robot: COB; order size N = 10; build site: Bay Area own plant.
- Deadline: day 78; budget: $250,000.
- US-content floor: off.
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=0.0, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0, tie_break=True)

## Result

- **Total landed cost: $172,726**, or **$17,273 per robot**.
- **Ready on day 61.5** against a deadline of day 78.
- Solver: optimal; LP bound $113,128; gap 0.00%.

## Where the cost goes

| component | US$ | per robot | share |
|---|---|---|---|
| making (prices paid to makers and the own plant) | 129,572 | 12,957 | 75.0% |
| tariffs | 21,295 | 2,129 | 12.3% |
| setup charges | 17,417 | 1,742 | 10.1% |
| freight | 1,482 | 148 | 0.9% |
| customs broker | 1,100 | 110 | 0.6% |
| customs bond | 790 | 79 | 0.5% |
| cargo insurance | 457 | 46 | 0.3% |
| carrying cost in transit | 309 | 31 | 0.2% |
| merchandise processing fee | 304 | 30 | 0.2% |

Labels (D-031): simulated 49%, derived 43%, sourced 8% of the cost.

## Sourcing plan

| part | need | bought | maker | country | path | unit price | price rule |
|---|---|---|---|---|---|---|---|
| COB-ARM | 10 | 10 | Own plant (Bay Area) | US | C | $212.13 | own plant: cost per unit |
| COB-CTRL | 10 | 10 | Own plant (Bay Area) | US | C | $127.28 | own plant: cost per unit |
| COB-PENDANT | 10 | 10 | Own plant (Bay Area) | US | C | $42.43 | own plant: cost per unit |
| COB-WRIST | 10 | 10 | Own plant (Bay Area) | US | C | $42.43 | own plant: cost per unit |
| ACT-ROT | 60 | 60 | CubeMars (Sanrui Intelligent, T-MOTOR group) | CN | T | $730.62 | factory gate: delivered price less air freight $18.27 |
| COMPUTE | 10 | 10 | AAEON | TW | C | $37.31 | make price: part_values:TW |
| FRAME | 70 | 70 | Own plant (Bay Area) | US | C | $8.06 | own plant: cost per unit |
| HARNESS | 20 | 20 | Cloom Tech | US | T | $345.89 | site |
| FT-SENS | 10 | 10 | Kunwei | CN | T | $1,196.00 | site |
| PCBA | 50 | 50 | PCBCart (Sota Electronics Co., Ltd.) | TH | T | $74.17 | part_values:SEA |
| SOC | 10 | 10 | NVIDIA (Jetson Orin modules) | US | T | $999.00 | site |
| STRUCT | 116 | 116 | Fictiv (MISUMI) | US | T | $371.92 | factory gate: delivered price less truck freight $0.78 |

## Timeline and critical path

Critical path (robot back to the slowest input): ROBOT-COB.OWN.BAY-AREA|C ← COB-CTRL.OWN.BAY-AREA|C ← COMPUTE.AAEON.TW|C ← SOC.NVIDIA-ORIN.SANTA-CLARA|T

## What-if values

- One more robot would cost about **$7,533** (valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at their reference values).
- One more COB-ARM into the robot: $6,498.
- One more COB-CTRL into the robot: $297.
- One more COB-PENDANT into the robot: $127.
- One more COB-WRIST into the robot: $127.
- Unused options closest to being worth using (reduced cost, $/unit): PCBA.PCBWAY.SHENZHEN|C>COMPUTE.AAEON.TW|C:air -54.16; PCBA.PCBWAY.SHENZHEN|C>COMPUTE.AAEON.TW|C:ocean -54.08; PCBA.JLCPCB.ZHUHAI|C>COMPUTE.AAEON.TW|C:air -52.12; PCBA.JLCPCB.ZHUHAI|C>COMPUTE.AAEON.TW|C:ocean -52.04; PCBA.KIMBALL.NANJING|C>COMPUTE.AAEON.TW|C:air -45.27.

## Cost vs deadline

Not requested (`--curve`).

## Other order sizes

Not requested (`--sizes`).

## Solver

- Size: 3336 variables (1532 yes/no), 6359 constraints.
- Optimum $172,725.52; LP bound $113,127.88; 3 branch-and-bound nodes; 0.04 s.
- Timing big-M from 85 to 164 days (horizon 78).

## Checks

- Recompute: the plan's cost and timeline check out step by step.
- **9 reality-check flags, unreviewed: resolve before reporting (D-023).**

  - [cheaper] ACT-ROT.CUBEMARS.NANCHANG|T lands at $1,028.19 a unit, under 70% of the best other path alternative ACT-ROT.MIRLE.RAYONG|C at $2,756.79: artifact or real opportunity?
  - [faster] ACT-ROT.CUBEMARS.NANCHANG|T is ready in 12 days; the best other path alternative ACT-ROT.MIRLE.RAYONG|C needs 75, more than 2x: check the quote
  - [cheaper] ACT-ROT.CUBEMARS.NANCHANG|T lands at $1,028.19 a unit, under 70% of the best other region alternative ACT-ROT.SCHAEFFLER.HERZOGENAURACH|T at $2,200.04: artifact or real opportunity?
  - [faster] ACT-ROT.CUBEMARS.NANCHANG|T is ready in 12 days; the best other region alternative ACT-ROT.SCHAEFFLER.HERZOGENAURACH|T needs 117, more than 2x: check the quote
  - [cheaper] COMPUTE.AAEON.TW|C lands at $1,143.94 a unit, under 70% of the best other path alternative COMPUTE.SEEED.SHENZHEN|T at $1,661.63: artifact or real opportunity?
  - [cheaper] FT-SENS.KUNWEI.CHANGZHOU|T lands at $2,657.05 a unit, under 70% of the best other region alternative FT-SENS.BOTA.ZURICH|T at $7,148.40: artifact or real opportunity?
  - [faster] PCBA.PCBCART.SAMUT-PRAKAN|T is ready in 26 days; the best other path alternative PCBA.PCBCART.SAMUT-PRAKAN|C needs 75, more than 2x: check the quote
  - [faster] PCBA.PCBCART.SAMUT-PRAKAN|T is ready in 26 days; the best other region alternative PCBA.PCBWAY.SHENZHEN|C needs 97, more than 2x: check the quote
  - [faster] STRUCT.FICTIV.SAN-FRANCISCO|T is ready in 15 days; the best other region alternative STRUCT.RJC.SHENZHEN|T needs 45, more than 2x: check the quote

## Notes from the loader

- MAGNET: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU-WIRE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ESTEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- GEAR-STEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- AL-ALLOY: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CABLE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
