# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --growth 1.65 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** the first day late costs ψ = $2,794 for the order ($279 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 18 is the first to cost $10,000,000 or more, so from day 18 on every day costs $13,916,537.

**Plan** (ef, 100 worlds in sample): 21 lanes, 15 makers, 8 promise(s) to clear customs before a new duty starts.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 2.0e+10 (the dearest late day times the longest big-M), above 1e+09, where the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $700,326 |
| W1 | 0.16 | $700,326 |
| W2 | 0.46 | $708,635 |
| W3 | 0.15 | $736,332 |
| W4 | 0.08 | $730,793 |
| W5 | 0.07 | $786,186 |

**In sample:** expected cost $195,336,816 = plan $717,997 + expediting, lateness and broken promises $194,618,820.
**Out of sample** (5,000 fresh worlds): expected cost $191,131,070 ± $10,827,935 (95%). The robots are late in 100.0% of worlds, 27.84 days on average; expediting averages $1,506, new duty $10,208; 126 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $195,336,816 | $191,131,070 |
| average-world plan (EEV; EV = $71,971,649) | $224,825,733 | $210,232,434 |
| pass 1's plan | n/a | $351,765,982 |
| robust, Γ = 0 | infeasible | n/a |
| perfect foresight (WS) | $75,376,957 | |

Perfect forecasts would be worth $119,959,859 (EVPI).

Pass 1's plan is over the budget in W2 (by $5,677), W3 (by $43,837), W4 (by $37,916), W5 (by $114,236): pass 1 checks the budget at today's duties only. It is priced there with nothing left for expediting.

**SAA** (10 replications): lower bound $275,512,372 ± $163,569,199, upper bound $186,721,791 ± $10,852,064; gap $-88,790,581 (at most $85,630,682). The 1% target is not met.

## Flags

- **vss_large**: the average-world plan costs 15.1% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 126 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
