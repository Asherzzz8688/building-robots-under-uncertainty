# Speaker script: Building robots under uncertainty

This is what to say while presenting the web page (`report/talk/index.html`).
The page shows bullets, figures and buttons; the sentences are here.

- **Length:** 7 minutes. That is about 960 spoken words at a normal pace, plus the time to scroll and click.
- **Clock:** each heading gives the time for that screen and, in brackets, where the clock should be when you leave it.
- **Moving between screens:** scroll down; each part fills one screen and settles into place. The links in the top bar jump to a section.
- **Figures:** each figure draws itself once when its screen arrives. Start speaking while it draws. Lines marked **Do** are clicks.
- **Colours:** orange is Model 1, blue is Model 2, on every screen.
- **If you are running late:** shorten 6.3 and 7.1 to their first sentence. Next, drop 5 (Data); Limitations repeats its main figure.

---

## Title · 0:25 (clock 0:25)

**Say:**
This project plans how to buy the parts of three robots when the year ahead is uncertain.
We built two models of the same decision.
Model 1 is deterministic and finds the cheapest plan for nominal conditions.
Model 2 is a two-stage stochastic program.
On the same 5,000 scenarios, Model 1's plans cost 0.7% to 13.6% more.

## 1 Introduction · 0:25 (clock 0:50)

**Say:**
A plant in the San Francisco Bay Area assembles a humanoid, a collaborative arm and a mobile robot.
Each dot is a place where a supplier could make a part: 392 offers from 299 companies in 38 countries.
The difficulty is the order of events. The plan is fixed first. Tariffs, transit times and supplier delays are known only later.

## 2 Optimization problem · 0:30 (clock 1:20)

**Say:**
We state the task as an optimization problem.
The objective is to minimize the landed cost of the order.
The decision variables are, for every part, the maker, the quantity, and the lane and mode to the plant. A solution is called a sourcing plan.
The constraints are the deadline and the budget: for ten humanoids, day 144 and $800,000.
The parameters are lead times, transit days and duty rates. Model 1 takes them as known; Model 2 treats them as uncertain.

## 3 Model 1: deterministic model · 0:35 (clock 1:55)

**Say:**
Model 1 is a mixed-integer linear program. The formula on the right labels each part.
It minimizes landed cost: parts at their price tier, setups, freight, duty and insurance, and customs fees.
Its constraints are course models: a minimum-cost flow with recipes, one maker per input, big-M links and price tiers.
A robot is not built along a tour: its parts travel in parallel and are then joined. So each part gets a ready day and waits for its slowest input.

## 4.1 Model 2: two stages · 0:30 (clock 2:25)

**Say:**
Model 2 has two stages.
Stage one, on day 0, fixes the plan with Model 1's rows, and its budget must hold in all six tariff states.
Stage two runs in each scenario: ready days use that scenario's transit days, less any days bought back by expediting.
The objective adds the expected cost of expediting and of late days: $2,794 per day for ten humanoids, up to $150,000.

## 4.2 Model 2: sources of uncertainty · 0:30 (clock 2:55)

**Do:** nothing; the animation runs by itself for about eight seconds. Speak over it.

**Say:**
The scenarios come from real data. Model 1 plans on a sea crossing of 33.5 days; of one hundred crossings from the distribution, only 21 are that fast.
Quoted lead times are met in 52% to 100% of cases, and today's duties are the lowest of six tariff states.
We choose the plan on 100 sampled scenarios by branch-and-Benders-cut, and price it on 5,000 fresh ones.

## 5 Data · 0:15 (clock 3:10)

**Say:**
Every one of the 6,023 input values carries a label.
42% are simulated best guesses, so the results compare two models on one data set. They are not forecasts.

## 6.1 Results: sourcing plans for ten humanoids · 0:30 (clock 3:40)

**Say (Model 1 view):**
This is Model 1's plan for ten humanoids: $778,482 at today's duties, with nine makers. Six parts travel by air, one by sea and two by truck.

**Do:** click **Model 2**.

**Say:**
Model 2 keeps five makers and replaces four, and every import flies.

**Do:** click **Both**.

**Say:**
China stays in both plans, because one grade of force sensor is made only there.

## 6.2 Results: what changes between the plans · 0:20 (clock 4:00)

**Do:** click **Rotary actuators**.

**Say:**
The bold labels are the four parts whose maker changes.
For example, Model 1 buys the rotary actuators from Leadshine in Shenzhen and ships them by sea. Model 2 buys them from CubeMars in Nanchang.
All four replacements are makers in China, and the sea shipment is gone.

## 6.3 Results: schedule of Model 1's plan · 0:20 (clock 4:20)

**Say:**
This is Model 1's schedule under nominal conditions. The orange chain, led by the head camera's 126 days at the maker, sets the ready day.
The robots are ready on day 142.5, only 1.5 days before the deadline, so any delay on that chain makes the order late.

## 6.4 Results: cost in each tariff state · 0:30 (clock 4:50)

**Say (Model 1 view):**
These are the six tariff states and the $800,000 budget.
Model 1's plan rises from $778,482 to $914,236. It is over budget in four of the six states, which carry 76% of the probability.

**Do:** click **Both plans**.

**Say:**
Model 2's plan stays within budget in every state.
The price is that no plan that fits every state is on time, so Model 2 accepts a late cost.

## 6.5 Results: expected cost on 5,000 scenarios · 0:30 (clock 5:20)

**Say:**
Now both plans are priced on the same 5,000 scenarios.
For the humanoid, Model 1's plan costs $877,268 and Model 2's costs $772,404, so Model 1's costs 13.6% more.
Model 1's plan is late in 86% of scenarios, by 34 days on average. Model 2's is late in all of them, but by 25 days.
The gap is 0.7% for the collaborative arm and 5.3% for the mobile robot.
One caution: the scenarios come from Model 2's own generator.

## 7.1 Findings: cost of speed · 0:25 (clock 5:45)

**Say:**
With Model 1 alone, speed has a price.
The cheapest humanoid plan costs $640,732 and is ready on day 200.
Meeting the 144-day deadline adds 21.5%, and the fastest plan, ready on day 87.5, adds 36%.
Cost rises in steps, because each step switches a maker or a mode to a faster one.

## 7.2 Findings: cost of a late day · 0:30 (clock 6:15)

**Say (All view):**
Last, the cost of a late day changes the plan.

**Do:** click **Cheapest plan**.

**Say:**
Below about $100 per robot-day, the cheapest plan wins and runs 88 days late.

**Do:** click **Buys speed**.

**Say:**
Above it, Model 2 spends $51,000 more up front and cuts lateness to 26 days.

**Do:** click **Pays the ceiling**.

**Say:**
From about $730, paying the ceiling is cheaper, and the cheapest plan returns.

## 8 Limitations · 0:20 (clock 6:35)

**Say:**
There are three limitations.
42% of the inputs are simulated best guesses.
There is no second supplier in reserve, so some scenarios stay late at any price.
And the humanoid order of 100 reached a gap of 1.8%, against a 1% target.

## 9 Conclusion · 0:25 (clock 7:00)

**Say:**
To conclude, there are three results.
Speed is expensive: the fastest humanoid plan costs 36% more than the cheapest.
Nominal conditions are optimistic: on the same scenarios, Model 1's plans cost 0.7% to 13.6% more than Model 2's.
And the price of a late day decides how much speed to buy.
Because many inputs are estimates, these figures describe the method rather than real costs. The paper, the code and the data are in the repository linked here. Thank you.
