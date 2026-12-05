# Pass 2: HUM, 100 robots, deadline day 270, budget none

**Request:** python -m network.pass2.run --S-out 5000 --robot HUM --n 100 --deadline 270 --method ef --mip-gap 0.01 --time-limit 1800 --S 25 --sweep --out results/pass2/sweeps

**Late cost:** every day late costs $27,945 for the order ($279 per robot), up to a ceiling of $1,500,000 per world (15% of the order's value, 100 robots at $100,000), reached after 53.7 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 2.0% of cases (weighted).

**Plan** (ef, 25 worlds in sample): 27 lanes, 21 makers, 9 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.97%).
The solver left tiny flows (at most 0.0017 units) at 1 maker(s) and 2 lane(s) whose binary was off, within its integrality tolerance; they were dropped, since the model charged no setup for them (D-062).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $4,985,375 |
| W1 | 0.16 | $4,985,375 |
| W2 | 0.46 | $5,050,062 |
| W3 | 0.15 | $5,050,062 |
| W4 | 0.08 | $5,222,558 |
| W5 | 0.07 | $5,222,558 |

**In sample:** expected cost $5,204,504 = plan $5,060,411 + expediting, lateness and broken promises $144,092.
**Out of sample** (5,000 fresh worlds): expected cost $5,209,364 ± $11,003 (95%). The robots are late in 27.9% of worlds, 6.93 days on average; expediting averages $3,277, new duty $37,204; 75 promise(s) broken.

## Flags

- **promise_broken**: 75 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
