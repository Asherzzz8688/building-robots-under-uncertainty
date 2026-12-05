# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --robot COB --n 10 --deadline 78 --budget 250000 --psi 96.95 --growth 1.65 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** the first day late costs ψ = $970 for the order ($97 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 20 is the first to cost $10,000,000 or more, so from day 20 on every day costs $13,144,460.

**Plan** (ef, 100 worlds in sample): 18 lanes, 13 makers, 2 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 7.4e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $176,700 |
| W1 | 0.16 | $176,700 |
| W2 | 0.46 | $181,549 |
| W3 | 0.15 | $192,590 |
| W4 | 0.08 | $194,917 |
| W5 | 0.07 | $217,000 |

**In sample:** expected cost $159,344,971 = plan $185,592 + expediting, lateness and broken promises $159,159,379.
**Out of sample** (5,000 fresh worlds): expected cost $165,350,384 ± $14,403,634 (95%). The robots are late in 39.7% of worlds, 18.15 days on average; expediting averages $30, new duty $222; 16 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $159,344,971 | $165,350,384 |
| average-world plan (EEV; EV = $296,923) | $991,926,022 | $167,427,789 |
| pass 1's plan | n/a | $244,104,187 |
| robust, Γ = 0 | $181,842 | $243,593,170 |
| robust, Γ = 1 | infeasible | n/a |
| perfect foresight (WS) | $24,388,102 | |

Perfect forecasts would be worth $134,956,868 (EVPI).

**SAA** (10 replications): lower bound $153,561,122 ± $30,622,977, upper bound $163,034,462 ± $14,357,057; gap $9,473,341 (at most $54,453,375). The 1% target is not met.

## Flags

- **vss_large**: the average-world plan costs 522.5% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 16 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
