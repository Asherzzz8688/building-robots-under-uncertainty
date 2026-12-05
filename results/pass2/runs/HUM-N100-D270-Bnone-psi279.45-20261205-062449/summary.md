# Pass 2: HUM, 100 robots, deadline day 270, budget none

**Request:** python -m network.pass2.run --S-out 5000 --robot HUM --n 100 --deadline 270 --method ef --mip-gap 0.01 --time-limit 1800 --S 50 --M 10 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $27,945 for the order ($279 per robot), up to a ceiling of $1,500,000 per world (15% of the order's value, 100 robots at $100,000), reached after 53.7 days at the first day's price (D-058): past it a late day costs nothing more, as under a contract's cap on delay damages. Fresh worlds reach the ceiling in 2.0% of cases (weighted).

**Plan** (ef, 50 worlds in sample): 27 lanes, 21 makers, 9 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.87%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $4,985,853 |
| W1 | 0.16 | $4,985,853 |
| W2 | 0.46 | $5,050,539 |
| W3 | 0.15 | $5,050,539 |
| W4 | 0.08 | $5,223,035 |
| W5 | 0.07 | $5,223,035 |

**In sample:** expected cost $5,172,098 = plan $5,060,889 + expediting, lateness and broken promises $111,209.
**Out of sample** (5,000 fresh worlds): expected cost $5,210,167 ± $11,043 (95%). The robots are late in 28.0% of worlds, 6.95 days on average; expediting averages $3,308, new duty $37,256; 76 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $5,172,098 (priced: $5,132,154) | $5,210,167 |
| average-world plan (EEV; EV = $4,687,455) | $5,874,585 | $5,805,861 |
| pass 1's plan | n/a | $5,436,986 |
| robust, Γ = 0 | $5,241,116 | $5,391,251 |
| robust, Γ = 1 | infeasible (deadline) | n/a |
| perfect foresight (WS) | $4,997,844 | |

Robust, Γ = 1: no plan fits. What broke it: the deadline: no plan reaches the robot by day 270 when 1 lane(s) or quote(s) go to their bad case.

Perfect forecasts would be worth $174,254 (EVPI).

In sample, the average-world plan ($5,874,585) and the stochastic plan ($5,132,154, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

**SAA** (10 replications): lower bound $5,162,464 ± $40,081, upper bound $5,257,980 ± $11,031; gap $95,516 (at most $146,628). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
10 of the 10 replications stopped at the MIP gap of 1% (--mip-gap) before proving their sample's optimum (seed 20261203: found $5,172,098, proven bound $5,126,934; seed 20261204: found $5,198,513, proven bound $5,157,850; seed 20261205: found $5,213,480, proven bound $5,176,393; seed 20261206: found $5,132,652, proven bound $5,092,826; seed 20261207: found $5,186,703, proven bound $5,136,594; seed 20261208: found $5,141,729, proven bound $5,091,415; seed 20261209: found $5,255,028, proven bound $5,210,818; seed 20261210: found $5,192,359, proven bound $5,142,727; seed 20261211: found $5,293,999, proven bound $5,242,151; seed 20261212: found $5,291,469, proven bound $5,246,933). Each adds its proven bound, not its value, which can sit up to the gap above the optimum: the lower bound is then valid but looser by up to the gap (D-065).
The upper bound is the best of the 10 plans, chosen on one set of fresh worlds and priced on a second, so the choice does not flatter it (A-017).
Read this gap as a comparison, not an optimality gap (D-060; A-016 finding 4): the lower bound solves a model whose promises hold in every sampled world, while on the fresh worlds the best plan broke 87 promise(s) and paid their duty. A replication whose sample holds a world where a promise cannot be kept is forced to another plan, which can put the lower bound above the upper.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $5,219,550 ± $11,281 on the same worlds: that is the cost to plan around.

## Flags

- **vss_large**: on the same 5,000 fresh worlds the average-world plan costs 11.4% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 76 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
