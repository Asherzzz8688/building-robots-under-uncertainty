# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --S-out 5000 --robot HUM --n 10 --deadline 144 --budget 800000 --S 100 --time-limit 1200 --growth 1.65 --out results/pass2/sensitivity

**Late cost:** the first day late costs ψ = $2,794 for the order ($279 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 18 is the first to cost $10,000,000 or more, so from day 18 on every day costs $13,916,537, up to a ceiling of $150,000 per world (15% of the order's value, 10 robots at $100,000), reached after 53.7 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 100.0% of cases (weighted).

**Plan** (ef, 100 worlds in sample): 25 lanes, 19 makers, 7 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 1.6e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $643,037 |
| W1 | 0.16 | $647,066 |
| W2 | 0.46 | $655,376 |
| W3 | 0.15 | $683,073 |
| W4 | 0.08 | $677,533 |
| W5 | 0.07 | $732,927 |

**In sample:** expected cost $814,415 = plan $664,415 + expediting, lateness and broken promises $150,000.
**Out of sample** (5,000 fresh worlds): expected cost $806,876 ± $321 (95%). The robots are late in 100.0% of worlds, 98.76 days on average; expediting averages $1, new duty $13,743; 46 promise(s) broken.

## Flags

- **promise_broken**: 46 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
