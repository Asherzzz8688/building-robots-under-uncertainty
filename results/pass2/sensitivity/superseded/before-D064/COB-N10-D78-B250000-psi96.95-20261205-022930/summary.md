# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --S 100 --S-out 5000 --time-limit 1200 --robot COB --n 10 --deadline 78 --budget 250000 --late-cap-share 0.05 --out results/pass2/sensitivity

**Late cost:** every day late costs $970 for the order ($97 per robot), up to a ceiling of $20,000 per world (5% of the order's value, 10 robots at $40,000), reached after 20.6 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 12.6% of cases (weighted).

**Plan** (ef, 100 worlds in sample): 18 lanes, 14 makers, 5 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).
The solver left tiny flows (at most 9.6e-06 units) at 0 maker(s) and 1 lane(s) whose binary was off, within its integrality tolerance; they were dropped, since the model charged no setup for them (D-062).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 6.4e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $172,857 |
| W1 | 0.16 | $172,857 |
| W2 | 0.46 | $172,857 |
| W3 | 0.15 | $172,857 |
| W4 | 0.08 | $172,857 |
| W5 | 0.07 | $172,857 |

**In sample:** expected cost $177,823 = plan $172,857 + expediting, lateness and broken promises $4,966.
**Out of sample** (5,000 fresh worlds): expected cost $178,251 ± $199 (95%). The robots are late in 50.5% of worlds, 7.85 days on average; expediting averages $18, new duty $1; 38 promise(s) broken.

## Flags

- **promise_broken**: 38 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Recompute problems
- world 13: ready: the LP has the robots ready on day 84.3873, the walk on day 84.3882
- world 13: cost: recomputed 6249.888928, the LP 6249.012358
- world 20: ready: the LP has the robots ready on day 82.7146, the walk on day 82.7155
- world 20: cost: recomputed 4628.197507, the LP 4627.332928
- world 29: ready: the LP has the robots ready on day 84.5691, the walk on day 84.57
- world 29: cost: recomputed 6437.220682, the LP 6436.270872
- world 35: ready: the LP has the robots ready on day 84.7207, the walk on day 84.7216
- world 35: cost: recomputed 6573.058847, the LP 6572.194268
- world 36: ready: the LP has the robots ready on day 89.2042, the walk on day 89.2051
- world 36: cost: recomputed 10919.838563, the LP 10918.955627
- world 39: ready: the LP has the robots ready on day 90.3271, the walk on day 90.328
- world 39: cost: recomputed 12008.541394, the LP 12007.666535
- world 41: ready: the LP has the robots ready on day 91.2806, the walk on day 91.2815
- world 41: cost: recomputed 12932.923569, the LP 12931.905433
- world 44: ready: the LP has the robots ready on day 87.1807, the walk on day 87.1816
- world 44: cost: recomputed 8958.024811, the LP 8957.156193
- world 45: ready: the LP has the robots ready on day 89.4445, the walk on day 89.4454
- world 45: cost: recomputed 11152.830975, the LP 11151.951758
- world 57: ready: the LP has the robots ready on day 85.9098, the walk on day 85.9107
- world 57: cost: recomputed 7725.895021, the LP 7725.020920
- world 59: ready: the LP has the robots ready on day 88.2694, the walk on day 88.2703
- world 59: cost: recomputed 10013.552408, the LP 10012.611161
- world 82: ready: the LP has the robots ready on day 82.8115, the walk on day 82.8124
- world 82: cost: recomputed 4722.082422, the LP 4721.129542
- world 96: ready: the LP has the robots ready on day 78.7898, the walk on day 78.7906
- world 96: cost: recomputed 830.621017, the LP 829.756438

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
