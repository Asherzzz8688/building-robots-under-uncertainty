# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --S 100 --S-out 5000 --time-limit 1200 --robot AMR --n 10 --deadline 100 --budget 250000 --late-cap-share 0.20 --out results/pass2/sensitivity

**Late cost:** every day late costs $658 for the order ($66 per robot), up to a ceiling of $70,000 per world (20% of the order's value, 10 robots at $35,000), reached after 106.5 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 0.0% of cases (weighted).

**Plan** (benders, 100 worlds in sample): 17 lanes, 14 makers, 6 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $159,217 |
| W1 | 0.16 | $159,217 |
| W2 | 0.46 | $159,859 |
| W3 | 0.15 | $159,859 |
| W4 | 0.08 | $161,570 |
| W5 | 0.07 | $161,570 |

**In sample:** expected cost $161,880 = plan $159,961 + expediting, lateness and broken promises $1,919.
**Out of sample** (5,000 fresh worlds): expected cost $160,847 ± $152 (95%). The robots are late in 14.1% of worlds, 2.32 days on average; expediting averages $90, new duty $16; 49 promise(s) broken.

## Flags

- **promise_broken**: 49 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
