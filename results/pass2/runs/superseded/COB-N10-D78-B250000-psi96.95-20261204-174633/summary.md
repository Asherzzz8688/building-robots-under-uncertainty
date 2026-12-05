# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --robot COB --n 10 --deadline 78 --budget 250000 --psi 96.95 --growth 1 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $970 for the order ($97 per robot).

**Plan** (ef, 100 worlds in sample): 18 lanes, 13 makers, 2 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 7.4e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $173,379 |
| W1 | 0.16 | $173,379 |
| W2 | 0.46 | $176,910 |
| W3 | 0.15 | $187,952 |
| W4 | 0.08 | $186,327 |
| W5 | 0.07 | $208,410 |

**In sample:** expected cost $197,846 = plan $180,677 + expediting, lateness and broken promises $17,169.
**Out of sample** (5,000 fresh worlds): expected cost $191,601 ± $1,199 (95%). The robots are late in 41.2% of worlds, 18.74 days on average; expediting averages $28, new duty $27; 16 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $197,846 | $191,601 |
| average-world plan (EEV; EV = $175,506) | $389,151,210 | $191,600 |
| pass 1's plan | n/a | $197,445 |
| robust, Γ = 0 | $181,842 | $197,435 |
| robust, Γ = 1 | infeasible | n/a |
| perfect foresight (WS) | $175,918 | |

Perfect forecasts would be worth $21,928 (EVPI).

**SAA** (10 replications): lower bound $192,629 ± $2,861, upper bound $191,592 ± $1,195; gap $-1,038 (at most $3,019). The 1% target is not met.

## Flags

- **vss_large**: the average-world plan costs 196594.4% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 16 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
