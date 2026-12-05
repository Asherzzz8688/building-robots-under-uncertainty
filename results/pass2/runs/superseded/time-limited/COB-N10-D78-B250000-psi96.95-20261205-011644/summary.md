# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs --robot COB --n 10 --deadline 78 --budget 250000

**Late cost:** every day late costs $970 for the order ($97 per robot), up to a ceiling of $60,000 per world (15% of the order's value, 10 robots at $40,000), reached after 61.9 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 1.3% of cases (weighted).

**Plan** (ef, 100 worlds in sample): 18 lanes, 14 makers, 5 promise(s) to clear customs before a new duty starts.
**Solve:** time_limit, with a MIP gap of 1.2% (best bound $177,593): the plan is the best found, not proven optimal.

**Method:** Benders was asked for, but its cuts would carry coefficients up to 6.4e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $172,857 |
| W1 | 0.16 | $172,857 |
| W2 | 0.46 | $172,857 |
| W3 | 0.15 | $172,857 |
| W4 | 0.08 | $172,857 |
| W5 | 0.07 | $172,857 |

**In sample:** expected cost $179,777 = plan $172,857 + expediting, lateness and broken promises $6,920.
**Out of sample** (5,000 fresh worlds): expected cost $179,818 ± $323 (95%). The robots are late in 50.5% of worlds, 7.32 days on average; expediting averages $25, new duty $1; 38 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $179,777 (priced: $179,777) | $179,818 |
| average-world plan (EEV; EV = $172,775) | $180,044 | $181,125 |
| pass 1's plan | n/a | $181,125 |
| robust, Γ = 0 | $181,842 | $181,151 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $174,819 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 78 when 1 lane(s) or quote(s) go to their bad case, even without the budget.

Perfect forecasts would be worth $4,958 (EVPI).

In sample, the average-world plan ($180,044) and the stochastic plan ($179,777, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $179,519 ± $882, upper bound $179,941 ± $327; gap $422 (at most $1,632). The 1% target is met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
The upper bound is the best of the 10 plans, chosen on one set of fresh worlds and priced on a second, so the choice does not flatter it (A-017).
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $179,941 ± $321 on the same worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 38 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
