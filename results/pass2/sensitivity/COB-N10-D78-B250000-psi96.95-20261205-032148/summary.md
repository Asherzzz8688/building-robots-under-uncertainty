# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --S-out 5000 --robot COB --n 10 --deadline 78 --budget 250000 --S 100 --time-limit 1200 --growth 1.65 --out results/pass2/sensitivity

**Late cost:** the first day late costs ψ = $970 for the order ($97 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 20 is the first to cost $10,000,000 or more, so from day 20 on every day costs $13,144,460, up to a ceiling of $60,000 per world (15% of the order's value, 10 robots at $40,000), reached after 61.9 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 30.6% of cases (weighted).

**Plan** (ef, 100 worlds in sample): 18 lanes, 13 makers, 5 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 6.4e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $173,379 |
| W1 | 0.16 | $173,379 |
| W2 | 0.46 | $173,379 |
| W3 | 0.15 | $173,379 |
| W4 | 0.08 | $173,379 |
| W5 | 0.07 | $173,379 |

**In sample:** expected cost $190,726 = plan $173,379 + expediting, lateness and broken promises $17,348.
**Out of sample** (5,000 fresh worlds): expected cost $193,364 ± $765 (95%). The robots are late in 39.5% of worlds, 8.00 days on average; expediting averages $6, new duty $0; 0 promise(s) broken.

## Flags

- none

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
