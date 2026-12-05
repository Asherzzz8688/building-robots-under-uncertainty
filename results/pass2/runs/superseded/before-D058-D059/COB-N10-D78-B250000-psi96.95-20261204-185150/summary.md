# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --robot COB --n 10 --deadline 78 --budget 250000 --psi 96.95 --growth 1.65 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** the first day late costs ψ = $970 for the order ($97 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 20 is the first to cost $10,000,000 or more, so from day 20 on every day costs $13,144,460.

**Plan** (ef, 100 worlds in sample): 18 lanes, 13 makers, 2 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 7.4e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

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
| stochastic plan (RP) | $159,344,971 (priced: $159,336,389) | $165,350,384 |
| average-world plan (EEV; EV = $296,923) | $160,699,936 | $167,427,788 |
| pass 1's plan | n/a | $244,104,187 |
| robust, Γ = 0 | $181,842 | $243,593,170 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $24,388,102 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 78 when 1 lane(s) or quote(s) go to their bad case, even without the budget.

Perfect forecasts would be worth $134,956,868 (EVPI).

In sample, the average-world plan ($160,699,936) and the stochastic plan ($159,336,389, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $153,561,122 ± $30,622,977, upper bound $163,036,095 ± $14,357,046; gap $9,474,974 (at most $54,454,997). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $163,034,461 ± $14,357,057 on the same fresh worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 16 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
