# Pass 1 plan: AMR, N = 10

## Request

- Robot: AMR; order size N = 10; build site: Bay Area own plant.
- Deadline: day 270; budget: $250,000.
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=None, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0)

## Result

- **Total landed cost: $149,767**, or **$14,977 per robot**.
- **Ready on day 141.5** against a deadline of day 270.
- Solver: optimal; LP bound $115,739; gap 0.00%.

## Where the cost goes

| component | US$ | per robot | share |
|---|---|---|---|
| making (prices paid to makers and the own plant) | 74,493 | 7,449 | 49.7% |
| setup charges | 50,634 | 5,063 | 33.8% |
| tariffs | 15,016 | 1,502 | 10.0% |
| freight | 3,965 | 397 | 2.6% |
| port drayage | 2,000 | 200 | 1.3% |
| customs broker | 1,925 | 192 | 1.3% |
| customs bond | 675 | 67 | 0.5% |
| cargo insurance | 377 | 38 | 0.3% |
| carrying cost in transit | 354 | 35 | 0.2% |
| merchandise processing fee | 310 | 31 | 0.2% |
| harbor maintenance fee | 17 | 2 | 0.0% |

Labels (D-031): simulated 77%, sourced 15%, derived 8% of the cost.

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
| SENSOR-HEAD | 10 | 10 | Orbbec | VN | T | $1,777.53 | site |
| CASTER | 40 | 40 | Dongguan Carsun Caster | CN | T | $21.20 | site |
| PCBA | 30 | 20 | PCBCart (Sota Electronics Co., Ltd.) | TH | C | $13.59 | make price: part_values:SEA |
| PCBA | 30 | 10 | PCBWay | CN | C | $3.45 | make price: site |
| SOC | 10 | 10 | NVIDIA (Jetson Orin modules) | US | T | $999.00 | site |
| CHIP | 90 | 90 | GigaDevice Semiconductor | CN | T | $1.02 | site |
| POWER-SEMI | 60 | 60 | Wuxi NCE Power Semiconductor | CN | T | $0.40 | site |

## Timeline and critical path

Critical path (robot back to the slowest input): ROBOT-AMR.OWN.BAY-AREA|C ← AMR-MAST.OWN.BAY-AREA|C ← SENSOR-HEAD.ORBBEC.BAC-NINH|T

## What-if values

- One more robot would cost about **$2,132** (valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at their reference values).
- One more AMR-BASE into the robot: $1,198.
- One more AMR-CTRL into the robot: $113.
- One more AMR-MAST into the robot: $85.
- One more AMR-POWER into the robot: $92.
- Unused options closest to being worth using (reduced cost, $/unit): BATT-PACK.EVE.HUIZHOU|T>AMR-POWER.OWN.BAY-AREA|C:ocean -41.63; CASTER.CARSUN.DONGGUAN|T>AMR-BASE.OWN.BAY-AREA|C:ocean -18.14; CHIP.SMIC.SHANGHAI|T>PCBA.PCBCART.SAMUT-PRAKAN|C:truck -0.18; CHIP.SMIC.SHANGHAI|T>PCBA.PCBWAY.SHENZHEN|C:truck -0.18; CHIP.SMIC.SHANGHAI|T>PCBA.PCBCART.SAMUT-PRAKAN|C:air -0.18.

## Cost vs deadline

| deadline | cost | per robot | ready | changes |
|---|---|---|---|---|
| 58 | $171,720 | $17,172 | 57.5 |  |
| 66 | $166,706 | $16,671 | 59.5 | +BATT-PACK.EVE.HUIZHOU|T +COMPUTE.AAEON.TW|C +SOC.NVIDIA-ORIN.SANTA-CLARA|T -BATT-PACK.BAK.CN|T -COMPUTE.SEEED.SHENZHEN| |
| 73 | $159,145 | $15,914 | 69.9 | +BATT-PACK.BAK.CN|T +FRAME.YIJIN.SHENZHEN|T -BATT-PACK.EVE.HUIZHOU|T -FRAME.PRINCE.APODACA|T |
| 81 | $158,146 | $15,815 | 79.1 | +CHIP.GIGADEVICE.BEIJING|T +PCBA.JLCPCB.ZHUHAI|T +PCBA.PCBWAY.SHENZHEN|C +POWER-SEMI.NCE-POWER.WUXI|T -PCBA.PCBCART.SAMU |
| 89 | $158,038 | $15,804 | 85.0 | +BATT-PACK.EVE.HUIZHOU|T +PCBA.PCBCART.SAMUT-PRAKAN|C +PCBA.PCBWAY.SHENZHEN|T -BATT-PACK.BAK.CN|T -PCBA.JLCPCB.ZHUHAI|T  |
| 96 | $157,382 | $15,738 | 93.6 | +PCBA.PCBWAY.SHENZHEN|C -PCBA.PCBWAY.SHENZHEN|T |
| 104 | $157,382 | $15,738 | 93.6 |  |
| 111 | $157,382 | $15,738 | 93.6 |  |
| 119 | $157,382 | $15,738 | 93.6 |  |
| 127 | $157,382 | $15,738 | 93.6 |  |
| 134 | $157,382 | $15,738 | 93.6 | +BATT-PACK.BAK.CN|T -BATT-PACK.EVE.HUIZHOU|T |
| 142 | $149,767 | $14,977 | 141.5 | +BATT-PACK.EVE.HUIZHOU|T +SENSOR-HEAD.ORBBEC.BAC-NINH|T -BATT-PACK.BAK.CN|T -SENSOR-HEAD.ROBOSENSE.SHENZHEN|T |

## Other order sizes

| N | cost | per robot | ready | parts whose maker changes |
|---|---|---|---|---|
| 1 | $77,492 | $77,492 | 141.5 | CASTER, HARNESS, PCBA |
| 50 | infeasible | - | - |  |
| 100 | infeasible | - | - |  |

## Solver

- Size: 3096 variables (1413 yes/no), 5826 constraints.
- Optimum $149,766.86; LP bound $115,739.00; 1 branch-and-bound nodes; 0.11 s.
- Timing big-M from 277 to 364 days (horizon 270).

## Checks

- Recompute: the plan's cost and timeline check out step by step.
- **13 reality-check flags, unreviewed: resolve before reporting (D-023).**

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
  - [cheaper] SENSOR-HEAD.ORBBEC.BAC-NINH|T lands at $5,029.50 a unit, under 70% of the best other path alternative SENSOR-HEAD.ORBBEC.BAC-NINH|C at $10,613.16: artifact or real opportunity?
  - [simulated] 77% of the cost rests on simulated numbers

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
