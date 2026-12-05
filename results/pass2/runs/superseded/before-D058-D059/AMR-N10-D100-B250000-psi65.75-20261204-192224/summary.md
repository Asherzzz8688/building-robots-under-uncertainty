# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --robot AMR --n 10 --deadline 100 --budget 250000 --psi 65.75 --growth 1 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $658 for the order ($66 per robot).

**Plan** (benders, 100 worlds in sample): 17 lanes, 14 makers, 4 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $159,489 |
| W1 | 0.16 | $159,489 |
| W2 | 0.46 | $162,013 |
| W3 | 0.15 | $162,013 |
| W4 | 0.08 | $165,789 |
| W5 | 0.07 | $165,789 |

**In sample:** expected cost $174,120 = plan $161,973 + expediting, lateness and broken promises $12,146.
**Out of sample** (5,000 fresh worlds): expected cost $169,392 ± $944 (95%). The robots are late in 28.1% of worlds, 14.85 days on average; expediting averages $101, new duty $42; 79 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $174,120 (priced: $171,724) | $169,392 |
| average-world plan (EEV; EV = $158,580) | $176,446 | $177,922 |
| pass 1's plan | n/a | $175,805 |
| robust, Γ = 0 | $162,476 | $175,718 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $159,625 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 100 when 1 lane(s) or quote(s) go to their bad case, even without the budget.

Perfect forecasts would be worth $14,494 (EVPI).

In sample, the average-world plan ($176,446) and the stochastic plan ($171,724, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $169,240 ± $1,477, upper bound $169,407 ± $686; gap $168 (at most $2,331). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $169,290 ± $687 on the same fresh worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 79 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
