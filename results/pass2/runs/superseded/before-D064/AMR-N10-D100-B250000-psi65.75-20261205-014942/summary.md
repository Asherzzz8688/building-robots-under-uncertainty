# Pass 2: AMR, 10 robots, deadline day 100, budget $250,000

**Request:** python -m network.pass2.run --S 100 --S-out 5000 --time-limit 1200 --robot AMR --n 10 --deadline 100 --budget 250000 --M 10 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $658 for the order ($66 per robot), up to a ceiling of $52,500 per world (15% of the order's value, 10 robots at $35,000), reached after 79.8 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 0.0% of cases (weighted).

**Plan** (benders, 100 worlds in sample): 17 lanes, 14 makers, 6 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $159,217 |
| W1 | 0.16 | $159,217 |
| W2 | 0.46 | $159,859 |
| W3 | 0.15 | $159,859 |
| W4 | 0.08 | $161,570 |
| W5 | 0.07 | $161,570 |

**In sample:** expected cost $161,880 = plan $159,961 + expediting, lateness and broken promises $1,919.
**Out of sample** (5,000 fresh worlds): expected cost $160,847 ± $152 (95%). The robots are late in 14.1% of worlds, 2.32 days on average; expediting averages $90, new duty $16; 49 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $161,880 (priced: $161,183) | $160,847 |
| average-world plan (EEV; EV = $157,740) | $186,643 | $188,401 |
| pass 1's plan | n/a | $169,308 |
| robust, Γ = 0 | $162,476 | $169,308 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $159,010 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 100 when 1 lane(s) or quote(s) go to their bad case, even without the budget.

Perfect forecasts would be worth $2,870 (EVPI).

In sample, the average-world plan ($186,643) and the stochastic plan ($161,183, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $161,751 ± $835, upper bound $160,783 ± $153; gap $-968 (at most $20). The 1% target is met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
The upper bound is the best of the 10 plans, chosen on one set of fresh worlds and priced on a second, so the choice does not flatter it (A-017).
Read this gap as a comparison, not an optimality gap (D-060; A-016 finding 4): the lower bound solves a model whose promises hold in every sampled world, while on the fresh worlds the best plan broke 89 promise(s) and paid their duty. A replication whose sample holds a world where a promise cannot be kept is forced to another plan, which can put the lower bound above the upper.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $160,783 ± $153 on the same worlds: that is the cost to plan around.

## Flags

- **vss_large**: on the same 5,000 fresh worlds the average-world plan costs 17.1% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 49 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
