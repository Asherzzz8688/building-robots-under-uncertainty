# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --S 25 --S-out 500 --pilot --out results/pass2/pilot/runs

**Late cost:** the first day late costs ψ = $2,794 for the order ($279 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 18 is the first to cost $10,000,000 or more, so from day 18 on every day costs $13,916,537.

**Plan** (ef, 25 worlds in sample): 21 lanes, 15 makers, 8 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 1.5e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $788,513 |
| W1 | 0.16 | $799,588 |
| W2 | 0.46 | $799,588 |
| W3 | 0.15 | $799,588 |
| W4 | 0.08 | $799,588 |
| W5 | 0.07 | $799,588 |

**In sample:** expected cost $210,462,090 = plan $798,702 + expediting, lateness and broken promises $209,663,388.
**Out of sample** (500 fresh worlds): expected cost $199,718,080 ± $37,290,955 (95%). The robots are late in 51.2% of worlds, 20.97 days on average; expediting averages $178, new duty $10,168; 11 promise(s) broken.

## Flags

- **promise_broken**: 11 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
