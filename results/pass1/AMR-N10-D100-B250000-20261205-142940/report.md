# Pass 1 plan: AMR, N = 10

## Request

- Robot: AMR; order size N = 10; build site: Bay Area own plant.
- Deadline: day 100; budget: $250,000.
- US-content floor: 65% of component cost US-made, modules level (D-041).
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=0.65, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0, tie_break=True)

## Result

- **Total landed cost: $157,382**, or **$15,738 per robot**.
- **Ready on day 93.6** against a deadline of day 100.
- Solver: optimal; LP bound $116,672; gap 0.00%.

## Where the cost goes

| component | US$ | per robot | share |
|---|---|---|---|
| making (prices paid to makers and the own plant) | 76,708 | 7,671 | 48.7% |
| setup charges | 50,634 | 5,063 | 32.2% |
| tariffs | 20,290 | 2,029 | 12.9% |
| freight | 4,011 | 401 | 2.5% |
| port drayage | 2,000 | 200 | 1.3% |
| customs broker | 1,925 | 192 | 1.2% |
| customs bond | 731 | 73 | 0.5% |
| cargo insurance | 388 | 39 | 0.2% |
| carrying cost in transit | 359 | 36 | 0.2% |
| merchandise processing fee | 318 | 32 | 0.2% |
| harbor maintenance fee | 17 | 2 | 0.0% |

Labels (D-031): simulated 59%, sourced 34%, derived 8% of the cost.

## Sourcing plan

| part | need | bought | maker | country | path | unit price | price rule |
|---|---|---|---|---|---|---|---|
| AMR-BASE | 10 | 10 | Own plant (Bay Area) | US | C | $254.56 | own plant: cost per unit |
| AMR-CTRL | 10 | 10 | Own plant (Bay Area) | US | C | $84.85 | own plant: cost per unit |
| AMR-MAST | 10 | 10 | Own plant (Bay Area) | US | C | $84.85 | own plant: cost per unit |
| AMR-POWER | 10 | 10 | Own plant (Bay Area) | US | C | $63.64 | own plant: cost per unit |
| BATT-PACK | 10.8 | 23 | EVE Energy | CN | T | $369.33 | site |
| COMPUTE | 10 | 10 | AAEON | TW | C | $37.31 | make price: part_values:TW |
| DRIVE-UNIT | 20 | 20 | ZLTECH (Shenzhen Zhongling) | CN | T | $260.00 | site |
| FRAME | 1955 | 1955 | Yijin Solution | CN | T | $4.50 | site |
| HARNESS | 40 | 40 | Cloom Tech | US | T | $281.66 | site |
| SENSOR-HEAD | 10 | 10 | RoboSense (Active Camera AC1 / AC2) | CN | T | $1,999.00 | site |
| CASTER | 40 | 40 | Dongguan Carsun Caster | CN | T | $21.20 | site |
| PCBA | 30 | 20 | PCBCart (Sota Electronics Co., Ltd.) | TH | C | $13.59 | make price: part_values:SEA |
| PCBA | 30 | 10 | PCBWay | CN | C | $3.45 | make price: site |
| SOC | 10 | 10 | NVIDIA (Jetson Orin modules) | US | T | $999.00 | site |
| CHIP | 90 | 90 | GigaDevice Semiconductor | CN | T | $1.02 | site |
| POWER-SEMI | 60 | 60 | Wuxi NCE Power Semiconductor | CN | T | $0.40 | site |

## Timeline and critical path

Critical path (robot back to the slowest input): ROBOT-AMR.OWN.BAY-AREA|C ← AMR-CTRL.OWN.BAY-AREA|C ← COMPUTE.AAEON.TW|C ← PCBA.PCBWAY.SHENZHEN|C ← CHIP.GIGADEVICE.BEIJING|T

## What-if values

- One more robot would cost about **$4,944** (valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at their reference values).
- One more AMR-BASE into the robot: $1,198.
- One more AMR-CTRL into the robot: $113.
- One more AMR-MAST into the robot: $2,897.
- One more AMR-POWER into the robot: $92.
- Unused options closest to being worth using (reduced cost, $/unit): SENSOR-HEAD.ORBBEC.BAC-NINH|T>AMR-MAST.OWN.BAY-AREA|C:air -761.52; SENSOR-HEAD.ORBBEC.BAC-NINH|T>AMR-MAST.OWN.BAY-AREA|C:ocean -750.21; SENSOR-HEAD.ORBBEC.SHUNDE|T>AMR-MAST.OWN.BAY-AREA|C:air -309.18; SENSOR-HEAD.ORBBEC.SHUNDE|T>AMR-MAST.OWN.BAY-AREA|C:ocean -306.52; BATT-PACK.EVE.HUIZHOU|T>AMR-POWER.OWN.BAY-AREA|C:ocean -41.63.

## Cost vs deadline

Not requested (`--curve`).

## Other order sizes

Not requested (`--sizes`).

## Solver

- Size: 3096 variables (1413 yes/no), 5829 constraints.
- Optimum $157,382.04; LP bound $116,672.39; 3 branch-and-bound nodes; 0.11 s.
- Timing big-M from 107 to 194 days (horizon 100).

## Checks

- Recompute: the plan's cost and timeline check out step by step.
- **15 reality-check flags, unreviewed: resolve before reporting (D-023).**

  - [faster] BATT-PACK.EVE.HUIZHOU|T is ready in 48 days; the best other path alternative BATT-PACK.INVENTUS.MY|C needs 119, more than 2x: check the quote
  - [cheaper] CHIP.GIGADEVICE.BEIJING|T lands at $1.02 a unit, under 70% of the best other region alternative CHIP.TI.SHERMAN|T at $2.30: artifact or real opportunity?
  - [faster] CHIP.GIGADEVICE.BEIJING|T is ready in 59 days; the best other region alternative CHIP.TI.SHERMAN|T needs 188, more than 2x: check the quote
  - [cheaper] COMPUTE.AAEON.TW|C lands at $1,143.94 a unit, under 70% of the best other path alternative COMPUTE.SEEED.SHENZHEN|T at $1,661.63: artifact or real opportunity?
  - [cheaper] DRIVE-UNIT.ZLTECH.SHENZHEN|T lands at $367.78 a unit, under 70% of the best other region alternative DRIVE-UNIT.ORIENTAL-MOTOR.JP|T at $990.36: artifact or real opportunity?
  - [cheaper] FRAME.YIJIN.SHENZHEN|T lands at $9.59 a unit, under 70% of the best other region alternative FRAME.PRINCE.APODACA|T at $13.78: artifact or real opportunity?
  - [cheaper] PCBA.PCBCART.SAMUT-PRAKAN|C lands at $48.81 a unit, under 70% of the best other path alternative PCBA.PCBCART.SAMUT-PRAKAN|T at $92.82: artifact or real opportunity?
  - [cheaper] PCBA.PCBWAY.SHENZHEN|C lands at $24.70 a unit, under 70% of the best other path alternative PCBA.PCBWAY.SHENZHEN|T at $77.60: artifact or real opportunity?
  - [cheaper] PCBA.PCBWAY.SHENZHEN|C lands at $24.70 a unit, under 70% of the best other region alternative PCBA.PCBCART.SAMUT-PRAKAN|C at $46.85: artifact or real opportunity?
  - [cheaper] POWER-SEMI.NCE-POWER.WUXI|T lands at $0.41 a unit, under 70% of the best other region alternative POWER-SEMI.ST.CATANIA|T at $1.53: artifact or real opportunity?
  - [faster] POWER-SEMI.NCE-POWER.WUXI|T is ready in 59 days; the best other region alternative POWER-SEMI.ST.CATANIA|T needs 188, more than 2x: check the quote
  - [cheaper] SENSOR-HEAD.ROBOSENSE.SHENZHEN|T lands at $5,784.64 a unit, under 70% of the best other path alternative SENSOR-HEAD.ORBBEC.BAC-NINH|C at $10,613.09: artifact or real opportunity?
  - [faster] SENSOR-HEAD.ROBOSENSE.SHENZHEN|T is ready in 48 days; the best other path alternative SENSOR-HEAD.ORBBEC.BAC-NINH|C needs 142, more than 2x: check the quote
  - [faster] SENSOR-HEAD.ROBOSENSE.SHENZHEN|T is ready in 48 days; the best other region alternative SENSOR-HEAD.ORBBEC.BAC-NINH|T needs 132, more than 2x: check the quote
  - [simulated] 59% of the cost rests on simulated numbers

## Notes from the loader

- MOTOR-DRV: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- MAGNET: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU-WIRE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ESTEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- RED-PLAN: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- GEAR-STEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ENCODER: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- WHEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- DRIVER: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- STRUCT: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- AL-ALLOY: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- FE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CABLE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- IMG-SENSOR: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
