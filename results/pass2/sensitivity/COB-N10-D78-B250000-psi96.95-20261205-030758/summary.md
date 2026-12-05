# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --S-out 5000 --robot COB --n 10 --deadline 78 --budget 250000 --S 100 --time-limit 1200 --late-cap-share 0.05 --out results/pass2/sensitivity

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

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
