# Does the pass-1 plan hold up when tariffs or lead times change? (A-010, 2026-12-03)

Evidence for the pass-2 algorithm choice. Script: `scenario_test.py` in this folder. Results:
`scenario_test_n10_d270.json` (the three headline requests) and `scenario_test_tight_and_n100.json`.

## What was run

- **Plans:** the pass-1 model (unchanged) solved for each request, then held fixed: nothing is re-ordered once
  placed. Its cost and ready day are rebuilt step by step in each scenario (`recompute`).
- **Each scenario's own best plan:** the pass-1 model solved fresh with that scenario's numbers.
- **Scenarios:** simulated best guesses for this test only. Nothing enters the data or the model.
  - **T10, T25:** a robotics Section 232 duty of 10% or 25% on every imported part. The real rate is due by 26 Apr 2027 and still unknown.
  - **OCN:** ocean transit takes 1.5 times as long.
  - **CN30:** every China turnkey quote is 30 days later (e.g. rare-earth licences after 10 Jan 2027).
  - **T25+OCN:** T25 and OCN together.
  - Lead-time variability is a held-back factor (D-013). This test only looks at it; it does not add it.
- **Candidates:** the pass-1 plan and each scenario's best plan, each held fixed and priced in all six worlds (nominal plus five scenarios), equally weighted.

## Results

| Request | What a 25% duty costs the pass-1 plan beyond the best plan for that world | Late? | Best candidate vs pass-1 plan, mean of 6 worlds |
|---|---|---|---|
| HUM N = 10, D 270 | $10,090 (1.6% of $640,732) | never | $2,114 less on average, $10,689 less in the worst world; never late |
| COB N = 10, D 270 | $0: same plan in every world | never | no better plan |
| AMR N = 10, D 270 | $3 | never | no better plan |
| HUM N = 10, D 210 | $10,090 | pass-1 never late; the tariff-proof plans 5.5 days late under CN30 | cost against on time |
| COB N = 10, D 110 | $0 | 23.5 days late under CN30 | the on-time plan costs $3,295 more on average (+1.9%) |
| AMR N = 10, D 150 | $3 | never | no better plan |
| HUM N = 100, D 270 | **$386,759 (7.9% of $4,895,795)** | 25.5 days late under CN30 | the T10 plan: $144,325 less on average (−2.7%) and $374,758 less in the worst world, but late in 3 of 6 worlds; the CN30 plan: never late, $12,497 more |
| COB N = 100, D 270 | $0 | late in 3 of 6 worlds (up to 17.5 days) | the OCN plan: never late, $2,702 more on average (+0.2%) |
| AMR N = 100, D 270 | $0 | never | same plan in every world |

## Checks on the big number (D-023)

- **HUM N = 100, T25:** $1,218,324 more for the fixed plan. 25% of its imported customs value ($4,837,017) is $1,209,254. The rest is the bond on the extra duty. The figure is consistent.
- **Imported value above the making cost** ($3.67M): the customs value of a module assembled abroad includes the inputs we sent the assembler. This is expected.
- **The US-content floor (65%) is still met:** the modules are assembled in the Bay Area and count as US-made under the D-041 component test (98.4% US by value at the modules level). This is the decided rule, not a fault.
- **What changes under a duty:** HUM moves the compute module from consigned (Advantech TW, with an NVIDIA SoC, PCBA and chips) to turnkey (NVIDIA), and changes battery maker (BAK to EVE). These are first-stage choices: suppliers and paths.

## The average-world check

Pass 1 was also solved once in the average world: a 10% duty, the mean of the six worlds' rates, and ocean days
7/6 as long. That plan was then priced in all six worlds.

| Request | Average-world plan: mean cost, days late (worlds late) | Best of the six candidates on mean cost | Pass-1 plan |
|---|---|---|---|
| HUM N = 10 | $677,691, never late | $677,691 (the same plan) | $679,804, never late |
| HUM N = 100 | $5,240,880, up to 25.5 days (3 of 6) | $5,240,880 (the same plan) | $5,385,205, up to 25.5 days (1 of 6) |
| COB N = 100 | $1,269,796, up to 17.5 days (3 of 6) | $1,269,796 (the same plan) | the same |

Cost is linear in the duty rate and in transit days, so the plan for the average world is the cheapest plan on
average. Tariffs alone need no stochastic model when risk is not a concern: pass 1 run on average values is
enough. What the average misses is lateness. The longest path through the network and "days late" do not average
out, so the plan that is cheapest on average is the one that goes late.

## What it means for the pass-2 algorithm

1. **The uncertainty is worth modeling for HUM and COB, but not for AMR.** HUM is exposed to the tariff; COB is exposed to lead times, and only when the deadline is tight. A pass-2 model has something to win; it would not just reproduce pass 1.
2. **The value is in the commit-now choices:** which supplier and which path (turnkey or consigned). This points to a model with a binary first stage.
3. **The stochastic part is the timeline, not the price.** Pass 1 on average values already gets the cost right (the check above). What is left is lateness, the budget in every world, and any guard against bad worlds.
4. **Cost and on-time pull against each other** (HUM N = 100). The plan that is cheapest on average is late in some worlds, and the plan that is never late costs more. None of the six candidates is best on both. The model has to weigh them, as an expected cost with a lateness penalty or with an on-time probability.
5. **Lead-time risk only shows up through the held-back factor:** without it, COB's lateness never appears.

## Limits

- **The scenarios and their equal weights are made up** for this test.
- **The duty applies to every import**, whatever its entry date. The real duty would apply only to entries after it takes effect.
- **The fixed plan cannot react:** no change of mode or supplier after a surprise. Real recourse would make the pass-1 plan look better than this.
- **Six candidate plans is a heuristic, not the stochastic optimum:** the true gain could be larger.
- **The order size changes the picture:** at N = 1,000 the 270-day deadline cannot be met at all.

**Solve times** (one scenario, Gurobi, gap 0): 0.05–0.4 s at N = 10 to 100; HUM N = 100 up to 1.6 s with the tie-break.

**Model size per scenario:** HUM 5,065–5,277 variables (2,308–2,414 binary) and 9,346–9,558 constraints; COB about 3,400 variables (1,550 binary); AMR about 3,200 variables (1,450 binary).
