# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --robot AMR --n 10 --deadline 100 --budget 250000 --psi 65.75 --growth 1 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $658 for the order ($66 per robot).

**Plan** (benders, 100 worlds in sample): 17 lanes, 14 makers, 4 promise(s) to clear customs before a new duty starts.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $159,489 |
| W1 | 0.16 | $159,489 |
| W2 | 0.46 | $162,013 |
| W3 | 0.15 | $162,013 |
| W4 | 0.08 | $165,789 |
| W5 | 0.07 | $165,789 |

**In sample:** expected cost $174,120 = plan $161,973 + expediting, lateness and broken promises $12,146.
**Out of sample** (5,000 fresh worlds): expected cost $169,393 ± $944 (95%). The robots are late in 28.1% of worlds, 14.85 days on average; expediting averages $101, new duty $43; 79 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $174,120 | $169,393 |
| average-world plan (EEV; EV = $158,580) | $10,855,904,735 | $177,927 |
| pass 1's plan | n/a | $175,805 |
| robust, Γ = 0 | $162,476 | $175,718 |
| robust, Γ = 1 | infeasible | n/a |
| perfect foresight (WS) | $159,625 | |

Perfect forecasts would be worth $14,494 (EVPI).

**SAA** (10 replications): lower bound $169,240 ± $1,477, upper bound $168,620 ± $693; gap $-619 (at most $1,550). The 1% target is met.

## Flags

- **vss_large**: the average-world plan costs 6234640.6% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 79 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
