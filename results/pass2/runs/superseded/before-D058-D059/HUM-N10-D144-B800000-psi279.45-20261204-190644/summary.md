# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --growth 1 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** every day late costs $2,794 for the order ($279 per robot).

**Plan** (benders, 100 worlds in sample): 21 lanes, 15 makers, 8 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $697,634 |
| W1 | 0.16 | $697,634 |
| W2 | 0.46 | $705,943 |
| W3 | 0.15 | $733,640 |
| W4 | 0.08 | $728,100 |
| W5 | 0.07 | $783,494 |

**In sample:** expected cost $796,362 = plan $715,304 + expediting, lateness and broken promises $81,057.
**Out of sample** (5,000 fresh worlds): expected cost $786,207 ± $2,287 (95%). The robots are late in 100.0% of worlds, 27.50 days on average; expediting averages $1,470, new duty $10,207; 126 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $796,362 (priced: $789,437) | $786,207 |
| average-world plan (EEV; EV = $775,397) | $796,936 | $802,366 |
| pass 1's plan | n/a | $904,794 |
| robust, Γ = 0 | infeasible (budget) | n/a |
| perfect foresight (WS) | $766,229 | |

Robust, Γ = 0: no plan fits. What broke it: the budget: plans on time with 0 bad case(s) exist, but without promises (the robust model makes none) none fits the budget of $800,000 in every tariff state; the cheapest costs $805,677 in W2, $843,837 in W3, $837,916 in W4, $914,236 in W5.

Perfect forecasts would be worth $30,133 (EVPI).

In sample, the average-world plan ($796,936) and the stochastic plan ($789,437, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

Pass 1's plan is over the budget in W2 (by $5,677), W3 (by $43,837), W4 (by $37,916), W5 (by $114,236): pass 1 checks the budget at today's duties only. It is priced there with nothing left for expediting.

**SAA** (10 replications): lower bound $808,346 ± $25,782, upper bound $790,043 ± $2,397; gap $-18,303 (at most $9,876). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $789,315 ± $2,374 on the same fresh worlds: that is the cost to plan around.

## Flags

- **promise_broken**: 126 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
