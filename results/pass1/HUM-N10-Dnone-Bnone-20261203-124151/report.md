# Pass 1 plan: HUM, N = 10

## Request

- Robot: HUM; order size N = 10; build site: Bay Area own plant.
- Deadline: none; budget: none.
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=None, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0)

## Result

- **Total landed cost: $640,732**, or **$64,073 per robot**.
- **Ready on day 200.0** (no deadline set).
- Solver: optimal; LP bound $487,750; gap 0.00%.

## Where the cost goes

| component | US$ | per robot | share |
|---|---|---|---|
| making (prices paid to makers and the own plant) | 449,768 | 44,977 | 70.2% |
| tariffs | 103,746 | 10,375 | 16.2% |
| setup charges | 69,941 | 6,994 | 10.9% |
| freight | 4,730 | 473 | 0.7% |
| customs bond | 3,670 | 367 | 0.6% |
| carrying cost in transit | 2,299 | 230 | 0.4% |
| cargo insurance | 2,181 | 218 | 0.3% |
| customs broker | 1,925 | 192 | 0.3% |
| merchandise processing fee | 1,346 | 135 | 0.2% |
| port drayage | 1,000 | 100 | 0.2% |
| harbor maintenance fee | 126 | 13 | 0.0% |

Labels (D-031): simulated 46%, sourced 33%, derived 21% of the cost.

## Sourcing plan

| part | need | bought | maker | country | path | unit price | price rule |
|---|---|---|---|---|---|---|---|
| HAND | 20 | 20 | Hitbot (Huiling Technology) | CN | T | $420.00 | site |
| HUM-ARM | 20 | 20 | Own plant (Bay Area) | US | C | $296.99 | own plant: cost per unit |
| HUM-HEAD | 10 | 10 | Own plant (Bay Area) | US | C | $63.64 | own plant: cost per unit |
| HUM-LEG | 20 | 20 | Own plant (Bay Area) | US | C | $254.56 | own plant: cost per unit |
| HUM-TORSO | 10 | 10 | Own plant (Bay Area) | US | C | $190.92 | own plant: cost per unit |
| ACT-LIN | 140 | 140 | Shuanglin | CN | T | $785.45 | site |
| ACT-ROT | 140 | 140 | Leaderdrive (Suzhou Green Harmonic) | CN | T | $720.00 | site |
| BATT-PACK | 23 | 23 | BAK Battery (RoPower) | CN | T | $369.33 | site |
| COMPUTE | 10 | 10 | Advantech | TW | C | $37.31 | make price: part_values:TW |
| FRAME | 210 | 210 | Own plant (Bay Area) | US | C | $8.06 | own plant: cost per unit |
| HARNESS | 30 | 30 | Cloom Tech | US | T | $306.73 | site |
| SENSOR-HEAD | 10 | 10 | Orbbec | VN | T | $1,777.53 | site |
| FT-SENS | 40 | 40 | Keli Sensing | CN | T | $1,057.58 | site |
| PCBA | 10 | 10 | PCBWay | CN | C | $3.45 | make price: site |
| SOC | 10 | 10 | NVIDIA (Jetson Thor / Orin modules) | CN | T | $4,999.00 | site |
| STRUCT | 210 | 216 | Fictiv (MISUMI) | US | T | $371.92 | factory gate: delivered price less truck freight $0.78 |
| CHIP | 30 | 30 | GigaDevice Semiconductor | CN | T | $1.02 | site |
| POWER-SEMI | 20 | 20 | Wuxi NCE Power Semiconductor | CN | T | $0.47 | site |

## Timeline and critical path

Critical path (robot back to the slowest input): ROBOT-HUM.OWN.BAY-AREA|C ← HUM-TORSO.OWN.BAY-AREA|C ← COMPUTE.ADVANTECH.TW|C ← SOC.NVIDIA.CN|T

## What-if values

- One more robot would cost about **$17,606** (valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at their reference values).
- One more HAND into the robot: $591.
- One more HUM-ARM into the robot: $3,360.
- One more HUM-HEAD into the robot: $72.
- One more HUM-LEG into the robot: $3,326.
- One more HUM-TORSO into the robot: $2,303.
- Unused options closest to being worth using (reduced cost, $/unit): BATT-PACK.BAK.CN|T>HUM-TORSO.OWN.BAY-AREA|C:ocean -41.63; ACT-LIN.SHUANGLIN.NINGBO|T>HUM-ARM.OWN.BAY-AREA|C:ocean -6.99; ACT-LIN.SHUANGLIN.NINGBO|T>HUM-LEG.OWN.BAY-AREA|C:ocean -6.99; POWER-SEMI.NEXPERIA-CHINA.DONGGUAN|T>PCBA.PCBWAY.SHENZHEN|C:truck -0.11; SOC.NVIDIA.VN|T>COMPUTE.ADVANTECH.TW|C:air 0.00.

## Cost vs deadline

| deadline | cost | per robot | ready | changes |
|---|---|---|---|---|
| 88 | $870,302 | $87,030 | 87.5 |  |
| 98 | $870,302 | $87,030 | 87.5 | +BATT-PACK.BAK.CN|T -BATT-PACK.EVE.HUIZHOU|T |
| 108 | $868,301 | $86,830 | 103.5 | +ACT-ROT.LEADSHINE.SHENZHEN|T -ACT-ROT.CUBEMARS.NANCHANG|T |
| 119 | $868,301 | $86,830 | 103.5 |  |
| 129 | $868,301 | $86,830 | 103.5 |  |
| 139 | $786,097 | $78,610 | 131.5 | +ACT-LIN.SCHAEFFLER.HERZOGENAURACH|T +BATT-PACK.EVE.HUIZHOU|T -ACT-LIN.TOLOMATIC.HAMEL|T -BATT-PACK.BAK.CN|T |
| 149 | $778,482 | $77,848 | 142.5 | +BATT-PACK.BAK.CN|T +SENSOR-HEAD.ORBBEC.BAC-NINH|T -BATT-PACK.EVE.HUIZHOU|T -SENSOR-HEAD.ROBOSENSE.SHENZHEN|T |
| 160 | $687,696 | $68,770 | 159.5 | +ACT-LIN.SHUANGLIN.NINGBO|T +ACT-ROT.LEADERDRIVE.SUZHOU|T -ACT-LIN.SCHAEFFLER.HERZOGENAURACH|T -ACT-ROT.LEADSHINE.SHENZH |
| 170 | $687,696 | $68,770 | 159.5 |  |
| 180 | $687,696 | $68,770 | 159.5 |  |
| 190 | $644,163 | $64,416 | 185.5 | +COMPUTE.NVIDIA.CN|T -COMPUTE.ADVANTECH.TW|T |
| 200 | $640,732 | $64,073 | 200.0 | +ACT-ROT.LEADSHINE.SHENZHEN|T +BATT-PACK.EVE.HUIZHOU|T +CHIP.GIGADEVICE.BEIJING|T +COMPUTE.ADVANTECH.TW|C +PCBA.PCBWAY.S |

## Other order sizes

| N | cost | per robot | ready | parts whose maker changes |
|---|---|---|---|---|
| 50 | $2,410,155 | $48,203 | 243.5 | BATT-PACK, CHIP, COMPUTE, FT-SENS, PCBA, POWER-SEMI, SOC |
| 500 | $17,459,441 | $34,919 | 997.0 | ACT-ROT, BEARING, CHIP, COMPUTE, DRIVER, ENCODER, FT-SENS, MOTOR-FL, PCBA, POWER-SEMI, RED-HARM, SOC, STRUCT, TORQUE-SENS |

## Solver

- Size: 5053 variables (2302 yes/no), 9320 constraints.
- Optimum $640,731.73; LP bound $487,750.00; 1 branch-and-bound nodes; 0.10 s.
- Timing big-M from 833 to 923 days (horizon 829).

## Checks

- Recompute: the plan's cost and timeline check out step by step.
- **14 reality-check flags, unreviewed: resolve before reporting (D-023).**

  - [cheaper] ACT-LIN.SHUANGLIN.NINGBO|T lands at $1,175.40 a unit, under 70% of the best other path alternative ACT-LIN.TUOPU.NINGBO|C at $2,571.05: artifact or real opportunity?
  - [cheaper] ACT-LIN.SHUANGLIN.NINGBO|T lands at $1,175.40 a unit, under 70% of the best other region alternative ACT-LIN.HIWIN.TAICHUNG|T at $1,755.15: artifact or real opportunity?
  - [cheaper] ACT-ROT.LEADERDRIVE.SUZHOU|T lands at $1,005.68 a unit, under 70% of the best other path alternative ACT-ROT.MIRLE.RAYONG|C at $2,515.75: artifact or real opportunity?
  - [cheaper] ACT-ROT.LEADERDRIVE.SUZHOU|T lands at $1,005.68 a unit, under 70% of the best other region alternative ACT-ROT.SCHAEFFLER.HERZOGENAURACH|T at $2,104.80: artifact or real opportunity?
  - [faster] BATT-PACK.BAK.CN|T is ready in 48 days; the best other path alternative BATT-PACK.INVENTUS.MY|C needs 214, more than 2x: check the quote
  - [cheaper] CHIP.GIGADEVICE.BEIJING|T lands at $1.02 a unit, under 70% of the best other region alternative CHIP.TI.SHERMAN|T at $2.30: artifact or real opportunity?
  - [faster] CHIP.GIGADEVICE.BEIJING|T is ready in 58 days; the best other region alternative CHIP.TI.SHERMAN|T needs 188, more than 2x: check the quote
  - [cheaper] HAND.HITBOT.SHENZHEN|T lands at $586.35 a unit, under 70% of the best other region alternative HAND.PSYONIC.SAN-DIEGO|T at $6,942.43: artifact or real opportunity?
  - [cheaper] PCBA.PCBWAY.SHENZHEN|C lands at $22.86 a unit, under 70% of the best other path alternative PCBA.PCBWAY.SHENZHEN|T at $77.60: artifact or real opportunity?
  - [cheaper] PCBA.PCBWAY.SHENZHEN|C lands at $22.86 a unit, under 70% of the best other region alternative PCBA.PCBCART.SAMUT-PRAKAN|C at $45.01: artifact or real opportunity?
  - [cheaper] POWER-SEMI.NCE-POWER.WUXI|T lands at $0.47 a unit, under 70% of the best other region alternative POWER-SEMI.ST.CATANIA|T at $1.53: artifact or real opportunity?
  - [faster] POWER-SEMI.NCE-POWER.WUXI|T is ready in 58 days; the best other region alternative POWER-SEMI.ST.CATANIA|T needs 188, more than 2x: check the quote
  - [faster] STRUCT.FICTIV.SAN-FRANCISCO|T is ready in 15 days; the best other region alternative STRUCT.RJC.SHENZHEN|T needs 45, more than 2x: check the quote
  - [flat price] SOC.NVIDIA.CN|T has one price quoted at 1000 units, used for 10 units, with no curve or break table

## Notes from the loader

- IMG-SENSOR: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- AL-ALLOY: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- MAGNET: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU-WIRE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ESTEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- GEAR-STEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CABLE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
