# Speaker script: Building robots under uncertainty

This is what to say while presenting the web page (`report/talk/index.html`).
The page shows bullets, figures and buttons; the sentences are here.

- **Length:** about 11 minutes at a normal speaking pace (about 1,450 spoken words).
- **For a talk of about 8 minutes:** skip 5 (Data), 6.3 (Schedule) and 7.1 (Cost of speed), and say only the first sentence of 8 (Limitations).
- **Moving between screens:** scroll down; each part fills one screen and settles into place. The links in the top bar jump to a section.
- **Figures:** each figure draws itself once when its screen arrives, so pause for a second before speaking. Lines marked **Do** are clicks.
- **Colours:** orange is Model 1, blue is Model 2, on every screen.

---

## Title (0:30)

**Say:**
This project plans how to buy the parts of three robots when the conditions of the year ahead are not known.
We built two optimization models of the same decision.
Model 1 is deterministic: it finds the cheapest plan for nominal conditions.
Model 2 is a two-stage stochastic program: it prices a plan over many sampled scenarios.
The main result is that, on the same 5,000 scenarios, Model 1's plans cost 0.7% to 13.6% more than Model 2's.

## 1 Introduction (0:40)

**Say:**
A plant in the San Francisco Bay Area assembles three robots: a humanoid, a collaborative arm and a mobile robot.
Each dot on the map is a place where a supplier could make a part.
The data set holds 392 supplier offers from 299 companies in 38 countries, connected to the plant by 157 lanes by air, sea and truck.
The difficulty is the order of events. The plan is fixed first. Tariffs, transit times and supplier delays are known only later.

## 2 Problem (0:40)

**Say:**
A plan names three things for every part: the maker, the quantity with its price tier, and the lane and mode to the plant.
The plan has to meet a deadline and a budget. For ten humanoids, that is day 144 and $800,000.
The figure shows the path of one part. The top row is what the plan fixes. The bottom row is what can change afterwards: the maker's lead time, the transit days, and the duty at US customs.

## 3 Model 1: deterministic model (0:50)

**Say:**
Model 1 is a mixed-integer linear program. It finds the cheapest plan under today's tariffs, scheduled transit days and quoted lead times.
It combines several model types from the course. The core is a minimum-cost network flow with recipes. Binary variables select one maker per part. Big-M constraints carry the setup charges, minimum orders and price tiers.
The scheduling constraint comes from the ordering constraints of the travelling salesman problem. There, a variable gives each city its position in the tour. Here, it gives each part its ready day.
The example below is from the humanoid plan. The rotary actuators are ready on day 84, spend 33.5 days at sea, and the arms take 7 days to build, so the arms are ready on day 124.5.

## 4.1 Model 2: sources of uncertainty (0:45)

**Do:** let the animation run once (about eight seconds). **Replay** runs it again.

**Say:**
Model 1 plans on a sea crossing from China of 33.5 days.
This figure shows one hundred crossings drawn from the transit-time distribution.
Only 21 of the 100 arrive within 33.5 days. The median is 37 days, and one crossing in ten takes 46 days or more.
The other inputs behave the same way. Quoted lead times are met in 52% to 100% of cases, and of the six tariff states for the year ahead, today's duties are the lowest.
So nominal conditions sit at the favourable end of what can happen.

## 4.2 Model 2: two stages (0:50)

**Say:**
Model 2 separates the decision into two stages.
On day 0 the plan is fixed, and its budget must hold in all six tariff states.
Then a scenario unfolds: a tariff state, transit days, supplier delays and disruption events.
After that, only two reactions are allowed. The plant can pay to expedite a shipment, or accept a late cost of $2,794 per day for ten humanoids, up to a ceiling of $150,000.
To solve it, we choose the plan on 100 sampled scenarios with branch-and-Benders-cut, then price that plan on 5,000 fresh scenarios. For orders of ten, the plan is within 0.24% of the best plan.

## 5 Data (0:30)

**Say:**
The models read 6,023 input values, and every value carries a label.
2,434 are sourced from a cited document, 1,069 are derived from sourced numbers, and 2,520 are simulated best guesses with the reasoning written down.
The hatched share of each bar is the best-guess share. It is small for tariffs and large for capacity and setup charges.
So the results compare two models on one data set. They are not forecasts.

## 6.1 Results: sourcing plans for ten humanoids (0:50)

**Say (Model 1 view):**
This is Model 1's plan for ten humanoids. It costs $778,482 at today's duties.
It uses nine makers: four in China, two in the US, and one each in Germany, Taiwan and Vietnam. Six parts travel by air, one by sea and two by truck.

**Do:** click **Model 2**.

**Say:**
Model 2 keeps five of those makers and replaces four. Every import now flies.

**Do:** click **Both**.

**Say:**
Grey lanes are used by both plans. China stays in both, because one grade of force sensor is made only there.

## 6.2 Results: what changes between the plans (0:40)

**Do:** click **Rotary actuators**, then **Head camera**. Bold labels are the four parts whose maker changes.

**Say:**
The drawing shows the nine purchased parts. Selecting a part shows who makes it under each model.
For the rotary actuators, Model 1 buys from Leadshine in Shenzhen and ships by sea. Model 2 buys from CubeMars in Nanchang.
For the head camera, Model 1 buys from Orbbec in Vietnam and Model 2 from RoboSense in Shenzhen.
All four replacements are makers in China, and the sea shipment is gone.

## 6.3 Results: schedule of Model 1's plan (0:35)

**Say:**
This is the schedule of Model 1's plan under nominal conditions. Every part is ordered on day 0.
The orange chain sets the ready day. The head camera takes 126 days at the maker and 5.5 days by air. Then the head takes 4 days to build and final assembly takes 7.
The robots are ready on day 142.5, which is 1.5 days before the deadline. A delay of more than 1.5 days on that chain makes the order late.

## 6.4 Results: cost in each tariff state (0:40)

**Say (Model 1 view):**
These are the six tariff states with their probabilities. The line is the $800,000 budget.
Model 1's plan costs $778,482 at today's duties and $914,236 under escalation. It is over budget in four of the six states, and those four carry 76% of the probability.

**Do:** click **Both plans**.

**Say:**
Model 2's plan costs between $697,618 and $783,478, so it is within budget in every state.
That margin has a price. No plan that fits every state is on time, so Model 2 accepts a late cost.

## 6.5 Results: expected cost on 5,000 scenarios (0:45)

**Say:**
Here both plans are priced on the same 5,000 scenarios. Expected cost includes expediting, late cost and new duties.
For the humanoid, Model 1's plan costs $877,268 and Model 2's costs $772,404, a difference of 13.6%.
The reason is in the two columns on the right. Model 1's plan is late in 86% of scenarios, by 34 days on average. Model 2's plan is late in every scenario, but by 25 days.
The collaborative arm has the smallest difference, 0.7%, and the mobile robot is at 5.3%.
One caution: the scenarios come from Model 2's own generator, so Model 2 is expected to do better.

## 7.1 Findings: cost of speed (0:35)

**Say:**
The first finding is the cost of speed, using Model 1 alone.
The cheapest humanoid plan costs $640,732 and is ready on day 200.
Meeting the 144-day deadline adds 21.5%. The fastest plan, ready on day 87.5, adds 36%.
For the collaborative arm and the mobile robot, the fastest plans add 5% and 15%.
Cost rises in steps, not smoothly.

## 7.2 Findings: planning for the average scenario (0:40)

**Say:**
The second finding compares Model 2 with a simpler method: plan for the average scenario.
The grey bars show the extra expected cost of that plan. For the mobile robot it is 17.1%, more than Model 1's 5.3%.
The average-scenario plan for the mobile robot is late in every scenario, by 57.5 days on average.
The reason is that, with every delay at its mean, a plan with no slack looks on time. But a part that waits on several suppliers is ready when the slowest one arrives, and that is later than the average.

## 7.3 Findings: cost of a late day (0:45)

**Say (All view):**
The third finding is how the humanoid plan changes with the cost of a late day. The horizontal axis is that cost per robot, on a log scale.

**Do:** click **Cheapest plan**.

**Say:**
Below about $100 per robot-day, lateness is cheap. The cheapest plan wins and runs 88 days late.

**Do:** click **Buys speed**.

**Say:**
Above that, Model 2 spends $51,000 more up front and cuts lateness to 26 days. The base case, $279, is in this range.

**Do:** click **Pays the ceiling**.

**Say:**
From about $730, paying the ceiling is cheaper than buying speed, and the cheapest plan returns.
Some lateness cannot be bought off at any price: 14 of 100 mobile-robot scenarios and 35 of 100 collaborative-arm scenarios stay late.

## 8 Limitations (0:30)

**Say:**
There are three limitations.
First, 42% of the input values are simulated best guesses, and the largest effect, the mobile robot's 17.1%, rests on the plan with the largest best-guess share of cost.
Second, the models hold no second supplier in reserve, so some scenarios stay late at any price.
Third, the humanoid order of 100 reached a gap of 1.8% against a 1% target.

## 9 Conclusion (0:30)

**Say:**
To conclude, there are three results.
Speed is expensive: Model 1's fastest humanoid plan costs 36% more than its cheapest.
Nominal conditions are optimistic: on the same scenarios, Model 1's plans cost 0.7% to 13.6% more than Model 2's.
And averages hide the risk: modelling the spread of delays is worth 0.7% to 17.1%.
Many inputs are estimates, so these figures describe the method rather than real costs. The paper, the code and the data are in the repository linked here. Thank you.
