# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --S 25 --S-out 500 --pilot --out results/pass2/pilot/runs

**Late cost:** the first day late costs ψ = $2,794 for the order ($279 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). From day 18 on, every day costs the cap of $10,000,000.

**Plan** (benders, 25 worlds in sample): 21 lanes, 15 makers, 7 promise(s) to clear customs before a new duty starts.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $783,674 |
| W1 | 0.16 | $798,779 |
| W2 | 0.46 | $798,779 |
| W3 | 0.15 | $798,779 |
| W4 | 0.08 | $798,779 |
| W5 | 0.07 | $798,779 |

**In sample:** expected cost $300,262,898 = plan $797,571 + expediting, lateness and broken promises $299,465,328.
**Out of sample** (500 fresh worlds): expected cost $315,609,316 ± $46,345,949 (95%). The robots are late in 73.0% of worlds, 32.32 days on average; expediting averages $747, new duty $13,842; 9 promise(s) broken.

## Flags

- **promise_broken**: 9 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
