# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --robot COB --n 10 --deadline 78 --budget 250000 --psi 96.95 --S 25 --S-out 500 --pilot --out results/pass2/pilot/runs

**Late cost:** the first day late costs ψ = $970 for the order ($97 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 20 is the first to cost $10,000,000 or more, so from day 20 on every day costs $13,144,460.

**Plan** (ef, 25 worlds in sample): 18 lanes, 13 makers, 4 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 1.8e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $173,382 |
| W1 | 0.16 | $173,382 |
| W2 | 0.46 | $173,601 |
| W3 | 0.15 | $173,601 |
| W4 | 0.08 | $174,184 |
| W5 | 0.07 | $174,184 |

**In sample:** expected cost $50,011,939 = plan $173,636 + expediting, lateness and broken promises $49,838,303.
**Out of sample** (500 fresh worlds): expected cost $169,548,290 ± $40,799,578 (95%). The robots are late in 41.8% of worlds, 18.75 days on average; expediting averages $26, new duty $13; 0 promise(s) broken.

## Flags

- none

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
