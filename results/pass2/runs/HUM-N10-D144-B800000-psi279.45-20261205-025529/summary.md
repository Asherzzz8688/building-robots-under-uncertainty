# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --S-out 5000 --robot HUM --n 10 --deadline 144 --budget 800000 --S 100 --time-limit 1200 --M 10 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $2,794 for the order ($279 per robot), up to a ceiling of $150,000 per world (15% of the order's value, 10 robots at $100,000), reached after 53.7 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 9.4% of cases (weighted).

**Plan** (benders, 100 worlds in sample): 21 lanes, 15 makers, 8 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $697,618 |
| W1 | 0.16 | $697,618 |
| W2 | 0.46 | $705,927 |
| W3 | 0.15 | $733,624 |
| W4 | 0.08 | $728,084 |
| W5 | 0.07 | $783,478 |

**In sample:** expected cost $781,724 = plan $715,288 + expediting, lateness and broken promises $66,435.
**Out of sample** (5,000 fresh worlds): expected cost $772,404 ± $1,148 (95%). The robots are late in 100.0% of worlds, 25.03 days on average; expediting averages $1,357, new duty $10,067; 60 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $781,724 (priced: $774,523) | $772,404 |
| average-world plan (EEV; EV = $672,347) | $804,578 | $804,598 |
| pass 1's plan | n/a | $877,268 |
| robust, Γ = 0 | infeasible (budget) | n/a |
| perfect foresight (WS) | $759,269 | |

Robust, Γ = 0: no plan fits. What broke it: the budget: plans on time with 0 bad case(s) exist, but none fits the budget of $800,000 at the mean duty (D-060); the cheapest costs $817,469 on average ($778,482 in W0, $793,587 in W1, $805,677 in W2, $843,837 in W3, $837,916 in W4, $914,236 in W5).

Perfect forecasts would be worth $22,455 (EVPI).

In sample, the average-world plan ($804,578) and the stochastic plan ($774,523, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

Pass 1's plan is over the budget in W2 (by $5,677), W3 (by $43,837), W4 (by $37,916), W5 (by $114,236): pass 1 checks the budget at today's duties only. It is priced there with nothing left for expediting.

**SAA** (10 replications): lower bound $776,314 ± $4,431, upper bound $772,003 ± $1,187; gap $-4,312 (at most $1,306). The 1% target is met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
The upper bound is the best of the 10 plans, chosen on one set of fresh worlds and priced on a second, so the choice does not flatter it (A-017).
Read this gap as a comparison, not an optimality gap (D-060; A-016 finding 4): the lower bound solves a model whose promises hold in every sampled world, while on the fresh worlds the best plan broke 104 promise(s) and paid their duty. A replication whose sample holds a world where a promise cannot be kept is forced to another plan, which can put the lower bound above the upper.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $772,003 ± $1,142 on the same worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 60 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
