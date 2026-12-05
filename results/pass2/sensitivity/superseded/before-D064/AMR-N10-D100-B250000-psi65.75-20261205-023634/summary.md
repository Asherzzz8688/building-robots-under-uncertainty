# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --S 100 --S-out 5000 --time-limit 1200 --robot AMR --n 10 --deadline 100 --budget 250000 --growth 1.65 --out results/pass2/sensitivity

**Late cost:** the first day late costs ψ = $658 for the order ($66 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 21 is the first to cost $10,000,000 or more, so from day 21 on every day costs $14,708,712, up to a ceiling of $52,500 per world (15% of the order's value, 10 robots at $35,000), reached after 79.8 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 7.9% of cases (weighted).

**Plan** (ef, 100 worlds in sample): 17 lanes, 14 makers, 6 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 1.7e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $159,496 |
| W1 | 0.16 | $159,496 |
| W2 | 0.46 | $160,138 |
| W3 | 0.15 | $160,138 |
| W4 | 0.08 | $161,849 |
| W5 | 0.07 | $161,849 |

**In sample:** expected cost $164,730 = plan $160,240 + expediting, lateness and broken promises $4,490.
**Out of sample** (5,000 fresh worlds): expected cost $164,072 ± $400 (95%). The robots are late in 13.7% of worlds, 2.58 days on average; expediting averages $46, new duty $18; 49 promise(s) broken.

## Flags

- **promise_broken**: 49 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
