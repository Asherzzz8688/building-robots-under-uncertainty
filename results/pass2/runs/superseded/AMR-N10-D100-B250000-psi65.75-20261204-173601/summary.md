# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --robot AMR --n 10 --deadline 100 --budget 250000 --psi 65.75 --growth 1.65 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** the first day late costs ψ = $658 for the order ($66 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 21 is the first to cost $10,000,000 or more, so from day 21 on every day costs $14,708,712.

**Plan** (ef, 100 worlds in sample): 15 lanes, 13 makers, 4 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 1.9e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $173,355 |
| W1 | 0.16 | $173,355 |
| W2 | 0.46 | $175,423 |
| W3 | 0.15 | $175,423 |
| W4 | 0.08 | $181,378 |
| W5 | 0.07 | $181,378 |

**In sample:** expected cost $95,237,173 = plan $175,820 + expediting, lateness and broken promises $95,061,353.
**Out of sample** (5,000 fresh worlds): expected cost $210,121,533 ± $22,282,802 (95%). The robots are late in 31.7% of worlds, 19.11 days on average; expediting averages $29, new duty $206; 69 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $95,237,173 | $210,121,533 |
| average-world plan (EEV; EV = $159,797) | $11,134,474,894 | $319,126,984 |
| pass 1's plan | n/a | $278,402,661 |
| robust, Γ = 0 | $162,476 | $277,468,162 |
| robust, Γ = 1 | infeasible | n/a |
| perfect foresight (WS) | $3,087,685 | |

Perfect forecasts would be worth $92,149,489 (EVPI).

**SAA** (10 replications): lower bound $95,549,840 ± $24,029,566, upper bound $131,892,730 ± $13,232,544; gap $36,342,889 (at most $73,605,000). The 1% target is not met.

## Flags

- **vss_large**: the average-world plan costs 11591.3% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 69 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
