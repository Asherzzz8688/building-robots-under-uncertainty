# Pass 1 plan: COB, N = 10

## Request

- Robot: COB; order size N = 10; build site: Bay Area own plant.
- Deadline: day 270; budget: $250,000.
- US-content floor: off.
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=0.0, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0, tie_break=True)

## Result

- **Total landed cost: $168,921**, or **$16,892 per robot**.
- **Ready on day 103.5** against a deadline of day 270.
- Solver: optimal; LP bound $113,128; gap 0.00%.

## Where the cost goes

| component | US$ | per robot | share |
|---|---|---|---|
| making (prices paid to makers and the own plant) | 125,979 | 12,598 | 74.6% |
| tariffs | 21,056 | 2,106 | 12.5% |
| setup charges | 17,457 | 1,746 | 10.3% |
| freight | 1,482 | 148 | 0.9% |
| customs broker | 1,100 | 110 | 0.7% |
| customs bond | 783 | 78 | 0.5% |
| cargo insurance | 454 | 45 | 0.3% |
| carrying cost in transit | 308 | 31 | 0.2% |
| merchandise processing fee | 302 | 30 | 0.2% |

Labels (D-031): sourced 53%, simulated 41%, derived 7% of the cost.

## Sourcing plan

| part | need | bought | maker | country | path | unit price | price rule |
|---|---|---|---|---|---|---|---|
| COB-ARM | 10 | 10 | Own plant (Bay Area) | US | C | $212.13 | own plant: cost per unit |
| COB-CTRL | 10 | 10 | Own plant (Bay Area) | US | C | $127.28 | own plant: cost per unit |
| COB-PENDANT | 10 | 10 | Own plant (Bay Area) | US | C | $42.43 | own plant: cost per unit |
| COB-WRIST | 10 | 10 | Own plant (Bay Area) | US | C | $42.43 | own plant: cost per unit |
| ACT-ROT | 60 | 60 | Leadshine | CN | T | $720.00 | site |
| COMPUTE | 10 | 10 | AAEON | TW | C | $37.31 | make price: part_values:TW |
| FRAME | 70 | 70 | Own plant (Bay Area) | US | C | $8.06 | own plant: cost per unit |
| HARNESS | 20 | 20 | Cloom Tech | US | T | $345.89 | site |
| FT-SENS | 10 | 10 | Keli Sensing | CN | T | $1,196.00 | site |
| PCBA | 50 | 40 | PCBCart (Sota Electronics Co., Ltd.) | TH | C | $13.59 | make price: part_values:SEA |
| PCBA | 50 | 10 | PCBWay | CN | C | $3.45 | make price: site |
| SOC | 10 | 10 | NVIDIA (Jetson Orin modules) | US | T | $999.00 | site |
| STRUCT | 116 | 116 | Fictiv (MISUMI) | US | T | $371.92 | factory gate: delivered price less truck freight $0.78 |
| CHIP | 150 | 160 | GigaDevice Semiconductor | CN | T | $0.89 | site |
| POWER-SEMI | 100 | 100 | Wuxi NCE Power Semiconductor | CN | T | $0.33 | site |

## Timeline and critical path

Critical path (robot back to the slowest input): ROBOT-COB.OWN.BAY-AREA|C ← COB-ARM.OWN.BAY-AREA|C ← ACT-ROT.LEADSHINE.SHENZHEN|T

## What-if values

- One more robot would cost about **$7,202** (valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at their reference values).
- One more COB-ARM into the robot: $6,409.
- One more COB-CTRL into the robot: $176.
- One more COB-PENDANT into the robot: $67.
- One more COB-WRIST into the robot: $67.
- Unused options closest to being worth using (reduced cost, $/unit): ACT-ROT.SANHUA.CN|T>COB-ARM.OWN.BAY-AREA|C:ocean -7.82; ACT-ROT.LEADERDRIVE.SUZHOU|T>COB-ARM.OWN.BAY-AREA|C:ocean -7.82; ACT-ROT.LEADSHINE.SHENZHEN|T>COB-ARM.OWN.BAY-AREA|C:ocean -7.82; ACT-ROT.SANHUA.CN|T>COB-ARM.OWN.BAY-AREA|C:air 0.00; ACT-ROT.LEADERDRIVE.SUZHOU|T>COB-ARM.OWN.BAY-AREA|C:air 0.00.

## Cost vs deadline

Not requested (`--curve`).

## Other order sizes

Not requested (`--sizes`).

## Solver

- Size: 3336 variables (1532 yes/no), 6359 constraints.
- Optimum $168,920.90; LP bound $113,127.88; 3 branch-and-bound nodes; 0.13 s.
- Timing big-M from 277 to 356 days (horizon 270).

## Checks

- Recompute: the plan's cost and timeline check out step by step.
- **12 reality-check flags, unreviewed: resolve before reporting (D-023).**

  - [cheaper] ACT-ROT.LEADSHINE.SHENZHEN|T lands at $1,013.50 a unit, under 70% of the best other path alternative ACT-ROT.MIRLE.RAYONG|C at $2,756.79: artifact or real opportunity?
  - [cheaper] ACT-ROT.LEADSHINE.SHENZHEN|T lands at $1,013.50 a unit, under 70% of the best other region alternative ACT-ROT.SCHAEFFLER.HERZOGENAURACH|T at $2,200.04: artifact or real opportunity?
  - [cheaper] CHIP.GIGADEVICE.BEIJING|T lands at $0.89 a unit, under 70% of the best other region alternative CHIP.TI.SHERMAN|T at $1.89: artifact or real opportunity?
  - [faster] CHIP.GIGADEVICE.BEIJING|T is ready in 59 days; the best other region alternative CHIP.TI.SHERMAN|T needs 188, more than 2x: check the quote
  - [cheaper] COMPUTE.AAEON.TW|C lands at $1,143.94 a unit, under 70% of the best other path alternative COMPUTE.SEEED.SHENZHEN|T at $1,661.63: artifact or real opportunity?
  - [cheaper] FT-SENS.KELI.NINGBO|T lands at $2,657.05 a unit, under 70% of the best other region alternative FT-SENS.BOTA.ZURICH|T at $7,148.40: artifact or real opportunity?
  - [cheaper] PCBA.PCBCART.SAMUT-PRAKAN|C lands at $44.81 a unit, under 70% of the best other path alternative PCBA.PCBCART.SAMUT-PRAKAN|T at $88.82: artifact or real opportunity?
  - [cheaper] PCBA.PCBWAY.SHENZHEN|C lands at $24.70 a unit, under 70% of the best other path alternative PCBA.PCBWAY.SHENZHEN|T at $77.60: artifact or real opportunity?
  - [cheaper] PCBA.PCBWAY.SHENZHEN|C lands at $24.70 a unit, under 70% of the best other region alternative PCBA.PCBCART.SAMUT-PRAKAN|C at $46.85: artifact or real opportunity?
  - [cheaper] POWER-SEMI.NCE-POWER.WUXI|T lands at $0.33 a unit, under 70% of the best other region alternative POWER-SEMI.ST.CATANIA|T at $1.38: artifact or real opportunity?
  - [faster] POWER-SEMI.NCE-POWER.WUXI|T is ready in 59 days; the best other region alternative POWER-SEMI.ST.CATANIA|T needs 188, more than 2x: check the quote
  - [faster] STRUCT.FICTIV.SAN-FRANCISCO|T is ready in 15 days; the best other region alternative STRUCT.RJC.SHENZHEN|T needs 45, more than 2x: check the quote

## Notes from the loader

- MAGNET: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU-WIRE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ESTEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- GEAR-STEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- AL-ALLOY: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CABLE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
