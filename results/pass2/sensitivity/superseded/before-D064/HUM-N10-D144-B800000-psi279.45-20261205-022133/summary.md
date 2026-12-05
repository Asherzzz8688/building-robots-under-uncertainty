# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --S 100 --S-out 5000 --time-limit 1200 --robot HUM --n 10 --deadline 144 --budget 800000 --no-late-cap --out results/pass2/sensitivity

**Late cost:** every day late costs $2,794 for the order ($279 per robot).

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

**In sample:** expected cost $788,222 = plan $715,288 + expediting, lateness and broken promises $72,934.
**Out of sample** (5,000 fresh worlds): expected cost $778,498 ± $1,654 (95%). The robots are late in 100.0% of worlds, 24.79 days on average; expediting averages $1,484, new duty $10,050; 55 promise(s) broken.

## Flags

- **promise_broken**: 55 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
