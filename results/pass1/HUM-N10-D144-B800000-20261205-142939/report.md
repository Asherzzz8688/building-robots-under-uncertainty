# Pass 1 plan: HUM, N = 10

## Request

- Robot: HUM; order size N = 10; build site: Bay Area own plant.
- Deadline: day 144; budget: $800,000.
- US-content floor: 65% of component cost US-made, modules level (D-041).
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=0.65, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0, tie_break=True)

## Result

- **Total landed cost: $778,482**, or **$77,848 per robot**.
- **Ready on day 142.5** against a deadline of day 144.
- Solver: optimal; LP bound $487,750; gap 0.00%.

## Where the cost goes

| component | US$ | per robot | share |
|---|---|---|---|
| making (prices paid to makers and the own plant) | 607,009 | 60,701 | 78.0% |
| tariffs | 84,495 | 8,450 | 10.9% |
| setup charges | 69,901 | 6,990 | 9.0% |
| customs bond | 4,349 | 435 | 0.6% |
| freight | 3,054 | 305 | 0.4% |
| cargo insurance | 2,477 | 248 | 0.3% |
| carrying cost in transit | 2,418 | 242 | 0.3% |
| customs broker | 1,925 | 192 | 0.2% |
| merchandise processing fee | 1,727 | 173 | 0.2% |
| port drayage | 1,000 | 100 | 0.1% |
| harbor maintenance fee | 126 | 13 | 0.0% |

Labels (D-031): simulated 38%, derived 34%, sourced 28% of the cost.

## Sourcing plan

| part | need | bought | maker | country | path | unit price | price rule |
|---|---|---|---|---|---|---|---|
| HAND | 20 | 20 | Hitbot (Huiling Technology) | CN | T | $420.00 | site |
| HUM-ARM | 20 | 20 | Own plant (Bay Area) | US | C | $296.99 | own plant: cost per unit |
| HUM-HEAD | 10 | 10 | Own plant (Bay Area) | US | C | $63.64 | own plant: cost per unit |
| HUM-LEG | 20 | 20 | Own plant (Bay Area) | US | C | $254.56 | own plant: cost per unit |
| HUM-TORSO | 10 | 10 | Own plant (Bay Area) | US | C | $190.92 | own plant: cost per unit |
| ACT-LIN | 140 | 140 | Schaeffler (incl. Ewellix) | DE | T | $1,570.39 | site |
| ACT-ROT | 140 | 140 | Leadshine | CN | T | $720.00 | site |
| BATT-PACK | 23 | 23 | EVE Energy | CN | T | $369.33 | site |
| COMPUTE | 10 | 10 | Advantech | TW | T | $9,778.62 | site |
| FRAME | 210 | 210 | Own plant (Bay Area) | US | C | $8.06 | own plant: cost per unit |
| HARNESS | 30 | 30 | Cloom Tech | US | T | $306.73 | site |
| SENSOR-HEAD | 10 | 10 | Orbbec | VN | T | $1,777.53 | site |
| FT-SENS | 40 | 40 | Keli Sensing | CN | T | $1,057.58 | site |
| STRUCT | 210 | 216 | Fictiv (MISUMI) | US | T | $371.92 | factory gate: delivered price less truck freight $0.78 |

## Timeline and critical path

Critical path (robot back to the slowest input): ROBOT-HUM.OWN.BAY-AREA|C ← HUM-HEAD.OWN.BAY-AREA|C ← SENSOR-HEAD.ORBBEC.BAC-NINH|T

## What-if values

- One more robot would cost about **$17,606** (valid while the chosen makers and price tiers stay as chosen; reduced costs ignore timing and fixed charges, and are given for options into makers the plan uses; an unused consigned maker's inputs are counted at their reference values).
- One more HAND into the robot: $591.
- One more HUM-ARM into the robot: $3,360.
- One more HUM-HEAD into the robot: $72.
- One more HUM-LEG into the robot: $3,326.
- One more HUM-TORSO into the robot: $2,303.
- Unused options closest to being worth using (reduced cost, $/unit): BATT-PACK.EVE.HUIZHOU|T>HUM-TORSO.OWN.BAY-AREA|C:ocean -41.63; ACT-ROT.SANHUA.CN|T>HUM-TORSO.OWN.BAY-AREA|C:ocean 0.00; ACT-ROT.LEADERDRIVE.SUZHOU|T>HUM-TORSO.OWN.BAY-AREA|C:ocean 0.00; ACT-ROT.SANHUA.CN|T>HUM-ARM.OWN.BAY-AREA|C:ocean 0.00; ACT-ROT.LEADERDRIVE.SUZHOU|T>HUM-ARM.OWN.BAY-AREA|C:ocean 0.00.

## Cost vs deadline

Not requested (`--curve`).

## Other order sizes

Not requested (`--sizes`).

## Solver

- Size: 5065 variables (2308 yes/no), 9349 constraints.
- Optimum $778,482.30; LP bound $487,750.02; 3 branch-and-bound nodes; 0.16 s.
- Timing big-M from 148 to 238 days (horizon 144).

## Checks

- Recompute: the plan's cost and timeline check out step by step.
- The processing fee cap ($670.86 per entry) binds: the model overstates the fee by $90.72; the capped total is $778,392.
- **7 reality-check flags, unreviewed: resolve before reporting (D-023).**

  - [cheaper] ACT-ROT.LEADSHINE.SHENZHEN|T lands at $1,005.68 a unit, under 70% of the best other path alternative ACT-ROT.MIRLE.RAYONG|C at $2,515.75: artifact or real opportunity?
  - [cheaper] ACT-ROT.LEADSHINE.SHENZHEN|T lands at $1,005.68 a unit, under 70% of the best other region alternative ACT-ROT.SCHAEFFLER.HERZOGENAURACH|T at $2,104.80: artifact or real opportunity?
  - [faster] BATT-PACK.EVE.HUIZHOU|T is ready in 48 days; the best other path alternative BATT-PACK.INVENTUS.MY|C needs 214, more than 2x: check the quote
  - [faster] COMPUTE.ADVANTECH.TW|T is ready in 76 days; the best other path alternative COMPUTE.ADVANTECH.TW|C needs 188, more than 2x: check the quote
  - [faster] COMPUTE.ADVANTECH.TW|T is ready in 76 days; the best other region alternative COMPUTE.NVIDIA.CN|T needs 174, more than 2x: check the quote
  - [cheaper] HAND.HITBOT.SHENZHEN|T lands at $586.35 a unit, under 70% of the best other region alternative HAND.PSYONIC.SAN-DIEGO|T at $6,942.43: artifact or real opportunity?
  - [faster] STRUCT.FICTIV.SAN-FRANCISCO|T is ready in 15 days; the best other region alternative STRUCT.RJC.SHENZHEN|T needs 45, more than 2x: check the quote

## Notes from the loader

- IMG-SENSOR: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- AL-ALLOY: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- MAGNET: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU-WIRE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ESTEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- GEAR-STEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CABLE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
