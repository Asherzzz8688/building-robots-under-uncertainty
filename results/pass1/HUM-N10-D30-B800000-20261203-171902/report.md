# Pass 1 plan: HUM, N = 10

## Request

- Robot: HUM; order size N = 10; build site: Bay Area own plant.
- Deadline: day 30; budget: $800,000.
- US-content floor: 65% of component cost US-made, modules level (D-041).
- Settings: Settings(one_supplier=True, spares=True, lines=1, stock_days=7.0, phi=0.15, rollup_markup=0.25, us_floor=0.65, us_level='modules', tier4_consigned=False, exclude_regions=frozenset(), exclude_companies=frozenset(), flag_time=2.0, flag_cost=0.3, time_limit=300.0, mip_gap=0.0, tie_break=True)

## Result

**No plan fits this request.**

What fails: **deadline**.

| re-solve | status | cost | ready day | short by |
|---|---|---|---|---|
| fastest possible | optimal | $870,302 | 87.5 | 57.50 |
| cheapest | optimal | $640,732 | 200.0 | - |
| cheapest meeting the deadline | infeasible | - | - | - |
| fastest within the budget | optimal | $786,193 | 131.0 | - |
| without the US-content floor | infeasible | - | - | - |

## Notes from the loader

- IMG-SENSOR: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- AL-ALLOY: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- MAGNET: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU-WIRE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- ESTEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- GEAR-STEEL: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CABLE: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
- CU: not bought separately: no maker of a part that uses it builds from bought inputs (pruned)
