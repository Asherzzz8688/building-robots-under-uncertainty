# Pass 2: HUM, 10 robots, deadline day 144, budget $800,000

**Request:** python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --growth 1.65 --S 100 --M 10 --S-out 5000 --saa --baselines --out results/pass2/runs

**Late cost:** the first day late costs ψ = $2,794 for the order ($279 per robot times N = 10), and each further day costs 1.65 times the day before (D-054). Day 18 is the first to cost $10,000,000 or more, so from day 18 on every day costs $13,916,537.

**Plan** (ef, 100 worlds in sample): 21 lanes, 15 makers, 8 promise(s) to clear customs before a new duty starts.
**Solve:** optimal (MIP gap 0.00%).

**Method:** Benders was asked for, but its cuts would carry coefficients up to 2.0e+10 (the dearest late day times the longest big-M), above 4e+08, the largest scale at which Benders was checked against the extensive form; past it the Benders master is not numerically reliable; solved as the extensive form.

| tariff state | chance | plan cost in that state |
|---|---|---|
| W0 | 0.08 | $700,326 |
| W1 | 0.16 | $700,326 |
| W2 | 0.46 | $708,635 |
| W3 | 0.15 | $736,332 |
| W4 | 0.08 | $730,793 |
| W5 | 0.07 | $786,186 |

**In sample:** expected cost $195,336,816 = plan $717,997 + expediting, lateness and broken promises $194,618,820.
**Out of sample** (5,000 fresh worlds): expected cost $191,131,069 ± $10,827,935 (95%). The robots are late in 100.0% of worlds, 27.84 days on average; expediting averages $1,506, new duty $10,207; 126 promise(s) broken.

## Comparisons

| plan | in sample | out of sample |
|---|---|---|
| stochastic plan (RP) | $195,336,816 (priced: $195,329,892) | $191,131,069 |
| average-world plan (EEV; EV = $71,971,649) | $224,825,733 | $210,232,433 |
| pass 1's plan | n/a | $351,765,982 |
| robust, Γ = 0 | infeasible (budget) | n/a |
| perfect foresight (WS) | $75,376,957 | |

Robust, Γ = 0: no plan fits. What broke it: the budget: plans on time with 0 bad case(s) exist, but without promises (the robust model makes none) none fits the budget of $800,000 in every tariff state; the cheapest costs $805,677 in W2, $843,837 in W3, $837,916 in W4, $914,236 in W5.

Perfect forecasts would be worth $119,959,859 (EVPI).

In sample, the average-world plan ($224,825,733) and the stochastic plan ($195,329,892, "priced") are priced as out of sample: a broken promise pays the real new duty. Under the model's own rules a broken promise costs ψᵖ, a deterrent rather than a cost.

Pass 1's plan is over the budget in W2 (by $5,677), W3 (by $43,837), W4 (by $37,916), W5 (by $114,236): pass 1 checks the budget at today's duties only. It is priced there with nothing left for expediting.

**SAA** (10 replications): lower bound $275,512,372 ± $163,569,199, upper bound $186,729,963 ± $10,852,035; gap $-88,782,409 (at most $85,638,825). The 1% target is not met. Both bounds price the new duty by the model's duty rule (an entry without a promise pays it in every world of a duty state), so the gap measures how far the plan is from the model's optimum.
Under the real duty step (the duty paid only when the goods arrive after its start day) the same plan expects $186,721,790 ± $10,852,064 on the same fresh worlds: that is the cost to plan around.

## Flags

- **vss_large**: on the same 5,000 fresh worlds the average-world plan costs 10.0% more than the stochastic plan (above 7.9%, A-010's largest spread): check that the gap comes from real tails and not from a modeling artifact (D-023)
- **promise_broken**: 126 promise(s) to clear customs before a new duty were broken in the out-of-sample worlds

## Where the world-driven costs come from

- New duties: simulated best guess, reason written down.
- Expediting prices: simulated best guess, reason written down.
- Late cost per day: simulated best guess, reason written down.
