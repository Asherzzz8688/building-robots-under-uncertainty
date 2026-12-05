# Pass 2: HUM, 100 robots, deadline day 270, budget none

**Request:** python -m network.pass2.run --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs --robot HUM --n 100 --deadline 270

**Late cost:** every day late costs $27,945 for the order ($279 per robot), up to a ceiling of $1,500,000 per world (15% of the order's value, 100 robots at $100,000), reached after 53.7 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 100.0% of cases (weighted).

**Plan** (benders, 100 worlds in sample): 37 lanes, 25 makers, 8 promise(s) to clear customs before a new duty starts.
**Solve:** time_limit, with a MIP gap of 18.8% (best bound $4,918,138): the plan is the best found, not proven optimal.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $4,408,821 |
| W1 | 0.16 | $4,445,649 |
| W2 | 0.46 | $4,498,059 |
| W3 | 0.15 | $4,672,759 |
| W4 | 0.08 | $4,637,819 |
| W5 | 0.07 | $4,987,219 |

**In sample:** expected cost $6,054,174 = plan $4,554,161 + expediting, lateness and broken promises $1,500,012.
**Out of sample** (5,000 fresh worlds): expected cost $7,075,858 ± $3,323 (95%). The robots are late in 100.0% of worlds, 230.13 days on average; expediting averages $150, new duty $113,148; 61 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $6,054,174 (priced: $7,073,909) | $7,075,858 |
| average-world plan (EEV; EV = $4,627,144) | $5,830,163 | $5,805,842 |
| pass 1's plan | n/a | $5,474,868 |
| robust, Γ = 0 | $5,240,989 | $5,438,785 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $4,987,452 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 270 when 1 lane(s) or quote(s) go to their bad case.

Perfect forecasts would be worth $1,066,721 (EVPI).

In sample, the average-world plan ($5,830,163) and the stochastic plan ($7,073,909, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $4,975,936 ± $78,046, upper bound $5,332,529 ± $12,562; gap $356,592 (at most $447,200). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
The upper bound is the best of the 10 plans, chosen on one set of fresh worlds and priced on a second, so the choice does not flatter it (A-017).
Read this gap as a comparison, not an optimality gap (D-060; A-016 finding 4): the lower bound solves a model whose promises hold in every sampled world, while on the fresh worlds the best plan broke 20 promise(s) and paid their duty. A replication whose sample holds a world where a promise cannot be kept is forced to another plan, which can put the lower bound above the upper.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $5,289,032 ± $12,792 on the same worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 61 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
