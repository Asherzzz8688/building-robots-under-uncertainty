# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --robot AMR --n 10 --deadline 100 --budget 250000 --psi 65.75 --S 25 --S-out 500 --pilot --out results/pass2/pilot/runs

**Late cost:** the first day late costs ψ = $658 for the order ($66 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 21 is the first to cost $10,000,000 or more, so from day 21 on every day costs $14,708,712.

**Plan** (ef, 25 worlds in sample): 17 lanes, 15 makers, 6 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 1.6e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $170,826 |
| W1 | 0.16 | $170,826 |
| W2 | 0.46 | $170,936 |
| W3 | 0.15 | $170,936 |
| W4 | 0.08 | $171,227 |
| W5 | 0.07 | $171,227 |

**In sample:** expected cost $50,391,649 = plan $170,953 + expediting, lateness and broken promises $50,220,696.
**Out of sample** (500 fresh worlds): expected cost $341,817,263 ± $74,539,761 (95%). The robots are late in 53.6% of worlds, 31.42 days on average; expediting averages $30, new duty $267; 54 promise(s) broken.

## Flags

- **promise_broken**: 54 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
