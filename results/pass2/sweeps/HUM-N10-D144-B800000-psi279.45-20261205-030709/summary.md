# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --S-out 5000 --robot HUM --n 10 --deadline 144 --budget 800000 --S 100 --time-limit 1200 --sweep --out results/pass2/sweeps

**Late cost:** every day late costs $2,794 for the order ($279 per robot), up to a ceiling of $150,000 per world (15% of the order's value, 10 robots at $100,000), reached after 53.7 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 9.4% of cases (weighted).

**Plan** (benders, 100 worlds in sample): 21 lanes, 15 makers, 8 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $697,618 |
| W1 | 0.16 | $697,618 |
| W2 | 0.46 | $705,927 |
| W3 | 0.15 | $733,624 |
| W4 | 0.08 | $728,084 |
| W5 | 0.07 | $783,478 |

**In sample:** expected cost $781,724 = plan $715,288 + expediting, lateness and broken promises $66,435.
**Out of sample** (5,000 fresh worlds): expected cost $772,404 ± $1,148 (95%). The robots are late in 100.0% of worlds, 25.03 days on average; expediting averages $1,357, new duty $10,067; 60 promise(s) broken.

## Flags

- **promise_broken**: 60 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
