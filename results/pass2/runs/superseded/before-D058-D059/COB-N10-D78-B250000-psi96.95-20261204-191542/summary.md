# Pass 2: COB, 10 robots, deadline day 78, budget $250,000

**Request:** python -m network.pass2.run --robot COB --n 10 --deadline 78 --budget 250000 --psi 96.95 --growth 1 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $970 for the order ($97 per robot).

**Plan** (ef, 100 worlds in sample): 18 lanes, 13 makers, 2 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 7.4e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $173,379 |
| W1 | 0.16 | $173,379 |
| W2 | 0.46 | $176,910 |
| W3 | 0.15 | $187,952 |
| W4 | 0.08 | $186,327 |
| W5 | 0.07 | $208,410 |

**In sample:** expected cost $197,846 = plan $180,677 + expediting, lateness and broken promises $17,169.
**Out of sample** (5,000 fresh worlds): expected cost $191,600 ± $1,199 (95%). The robots are late in 41.2% of worlds, 18.74 days on average; expediting averages $28, new duty $26; 16 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $197,846 (priced: $190,700) | $191,600 |
| average-world plan (EEV; EV = $175,506) | $190,700 | $191,600 |
| pass 1's plan | n/a | $197,445 |
| robust, Γ = 0 | $181,842 | $197,435 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $175,918 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 78 when 1 lane(s) or quote(s) go to their bad case, even without the budget.

Perfect forecasts would be worth $21,928 (EVPI).

In sample, the average-world plan ($190,700) and the stochastic plan ($190,700, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $192,629 ± $2,861, upper bound $191,829 ± $1,194; gap $-800 (at most $3,255). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $191,592 ± $1,195 on the same fresh worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 16 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
