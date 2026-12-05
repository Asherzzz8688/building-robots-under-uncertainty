# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --S-out 5000 --robot HUM --n 10 --deadline 144 --budget 800000 --S 100 --time-limit 1200 --late-cap-share 0.05 --out results/pass2/sensitivity

**Late cost:** every day late costs $2,794 for the order ($279 per robot), up to a ceiling of $50,000 per world (5% of the order's value, 10 robots at $100,000), reached after 17.9 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 100.0% of cases (weighted).

**Plan** (benders, 100 worlds in sample): 25 lanes, 19 makers, 7 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $643,037 |
| W1 | 0.16 | $647,066 |
| W2 | 0.46 | $655,376 |
| W3 | 0.15 | $683,072 |
| W4 | 0.08 | $677,533 |
| W5 | 0.07 | $732,927 |

**In sample:** expected cost $714,415 = plan $664,415 + expediting, lateness and broken promises $50,000.
**Out of sample** (5,000 fresh worlds): expected cost $706,876 ± $321 (95%). The robots are late in 100.0% of worlds, 98.76 days on average; expediting averages $0, new duty $13,743; 51 promise(s) broken.

## Flags

- **promise_broken**: 51 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
