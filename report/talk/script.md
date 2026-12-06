# Speaker script: Building robots under uncertainty

This is what to say while presenting the web page (`report/talk/index.html`).
Each screen shows one sentence and one figure. Everything else is said, not shown: the explanations are here.

- **Length:** 7 minutes, about 960 spoken words, plus the time to scroll and click.
- **Clock:** each heading gives the time for that screen and, in brackets, where the clock should be when you leave it.
- **Moving between screens:** scroll down; each screen settles into place. The links in the top bar jump to a section.
- **Figures:** each figure draws itself when its screen arrives. Start speaking while it draws. Lines marked **Do** are clicks.
- **Colours:** orange is Model 1, blue is Model 2, on every screen.
- **If you are running late:** shorten 6.3 and 7.1 to their first sentence. Next, drop 5 (Data).

## The story in one paragraph

A plant in California builds robots from parts made around the world. For each part we choose a supplier and a shipping route, as cheaply as possible, by a deadline and within a budget. The difficulty: shipping times, supplier delays and tariffs are only known after we order. Model 1 plans as if quoted times and today's tariffs hold. Model 2 plans for many possible futures. Over 5,000 simulated futures, Model 2's choices cost less on average.

## Where each term is first explained

| Term | Screen | In plain words |
|---|---|---|
| supplier, part, plant | 1 | who makes a part; the robot's components; where the robot is assembled |
| route, mode | 2 | the path from supplier to plant, by air, sea or truck |
| total cost | 2 | parts, setup charges, shipping with its tariffs, and customs fees |
| sourcing plan | 2 | one complete answer: a supplier, quantity and route for every part |
| quoted times | 3 | the lead times suppliers promise and the scheduled transit days |
| ready day | 3 | the day a part is finished; a part waits for its slowest input |
| possible future (scenario) | 4.1 | one draw of tariffs, transit days and delays |
| expediting | 4.1 | paying to rush a shipment |
| cap | 4.1 | the most an order pays for being late, $150,000 for ten humanoids; Model 2 has no hard deadline |
| tariff outlook | 4.1 | one of six ways US tariffs could develop over the year |

---

## Title · 0:20 (clock 0:20)

**Say:**
Our project asks one question: which supplier should make each part of a robot, when shipping times, delays and tariffs are uncertain?
We answer it with two optimization models and compare their choices.

## 1 Introduction · 0:25 (clock 0:45)

**Say:**
A plant in the San Francisco Bay Area assembles three robots: a humanoid, a collaborative arm and a mobile robot.
Each dot on the map is a place where a supplier could make one of their parts: 299 suppliers in 38 countries.
So for every part there are several suppliers to choose from, and several ways to ship.

## 2 The decision · 0:30 (clock 1:15)

**Say:**
Here is the decision, for one part. We choose the supplier and the quantity, and the route and mode to the plant: air, sea or truck.
The goal is the lowest total cost: the parts, setup charges, shipping with its tariffs, and customs fees.
The limits are a deadline and a budget. For ten humanoids, day 144 and $800,000.
One complete set of these choices, for every part, is what we call a sourcing plan.
The bottom row shows what we are given: lead times, transit days and tariff rates. Model 1 treats them as known. Model 2 treats them as uncertain.

## 3 Model 1: plan for quoted times · 0:35 (clock 1:50)

**Say:**
Model 1 is a mixed-integer linear program. The objective adds the same four costs: parts, setups, shipping with tariffs, and customs fees.
The constraints: build ten robots from their recipe, one supplier per part, price tiers, the deadline and the budget, and, for two robots, 65% of the value made in the US.
The ready-day row matters most. Parts travel at the same time and are then assembled, so each part waits for its slowest input.
All of it uses quoted times and today's tariffs, as if they were certain.

## 4.1 Model 2: plan for many futures · 0:40 (clock 2:30)

**Say:**
Model 2 is a two-stage stochastic program.
In stage one, on day 0, it chooses the suppliers and routes. The first term averages the plan's cost over six possible tariff outlooks, and the budget must hold in each.
In stage two, one possible future plays out: transit days and supplier delays. The plan can only pay to rush shipments, or pay for each late day: $279 per robot, up to a cap of $150,000.
So Model 2 has no hard deadline; lateness just has a price.
We solve it on 100 sampled futures with Benders decomposition, and test the plan on 5,000 new ones.

## 4.2 What can go wrong · 0:25 (clock 2:55)

**Do:** nothing; the animation runs by itself for about eight seconds. Speak over it.

**Say:**
Why plan for many futures? Model 1 assumes a sea crossing from China takes 33.5 days. Here are one hundred crossings drawn from shipping data: only 21 are that fast.
Supplier lead times and tariffs behave the same way: the quoted values are the optimistic end.

## 5 Data · 0:15 (clock 3:10)

**Say:**
The models use about six thousand numbers, and each bar shows where they come from. 42% are our own best guesses, so the results show how the method works, not real prices.

## 6.1 Results: the two plans for ten humanoids · 0:30 (clock 3:40)

**Say (Model 1 view):**
This is Model 1's plan for ten humanoids. Nine suppliers; the rotary actuators come from China by sea.

**Do:** click **Model 2**.

**Say:**
Model 2 keeps five suppliers, replaces four, and flies every import.

**Do:** click **Both**.

**Say:**
China is in both plans, because one grade of force sensor is made only there.

## 6.2 Results: which parts change · 0:20 (clock 4:00)

**Do:** click **Rotary actuators**.

**Say:**
The four bold parts change supplier. For example, Model 1 buys the rotary actuators in Shenzhen and ships them by sea; Model 2 buys them in Nanchang and flies them.

## 6.3 Results: Model 1's schedule · 0:20 (clock 4:20)

**Say:**
This is Model 1's schedule if every quoted time holds. The orange chain, starting with 126 days to make the head camera, sets the ready day: 142.5, just 1.5 days before the deadline.
Any delay on that chain makes the order late.

## 6.4 Results: cost if tariffs change · 0:30 (clock 4:50)

**Say (Model 1 view):**
These are six possible tariff outlooks for the year, with their chances. If tariffs do not change, Model 1's plan costs $778,482. In the base case, the most likely outlook, it is already over the $800,000 budget, and in four of the six outlooks it is over.

**Do:** click **Both plans**.

**Say:**
Model 2's plan stays within budget in every outlook. The price: it is late in every future, by 25 days on average.

## 6.5 Results: average cost over 5,000 futures · 0:30 (clock 5:20)

**Say:**
Now both plans face the same 5,000 simulated futures, counting rushing, late days and new tariffs.
For the humanoid, Model 1's plan averages $877,268 and Model 2's $772,404: 13.6% more for Model 1.
Model 1 paid for fast suppliers to meet the deadline on paper, and is late anyway, in 86% of futures, by 34 days.
For the other two robots the gap is 0.7% and 5.3%. One caution: the futures come from Model 2's own simulator.

## 7.1 Findings: cost of speed · 0:25 (clock 5:45)

**Say:**
With Model 1 we can also ask what speed costs. The cheapest humanoid plan is ready on day 200.
Meeting the 144-day deadline adds 21.5%, and the fastest plan adds 36%. Cost rises in steps, because each step switches a supplier or a mode.

## 7.2 Findings: cost of a late day · 0:30 (clock 6:15)

**Say (All view):**
Last, the cost of a late day decides how much speed to buy.

**Do:** click **Cheapest plan**.

**Say:**
If a late day costs under about $100 per robot, the cheapest plan wins and runs 88 days late.

**Do:** click **Buys speed**.

**Say:**
Above that, Model 2 spends $51,000 more up front and cuts lateness to 26 days.

**Do:** click **Pays the cap**.

**Say:**
Above about $730, paying the cap is cheaper than speed, and the cheapest plan returns.

## 8 Limitations · 0:20 (clock 6:35)

**Say:**
Three limitations. 42% of the numbers are best guesses.
There is no backup supplier, so in 35 of the 100 sampled futures the collaborative arm is late however much we spend on rushing.
And we also solved an order of 100 humanoids; it stopped at a 1.8% optimality gap, against a 1% target.

## 9 Conclusion · 0:25 (clock 7:00)

**Say:**
To conclude. Speed is expensive: the fastest humanoid plan costs 36% more than the cheapest.
Planning on quoted times is optimistic: Model 1's plans cost 0.7% to 13.6% more than Model 2's over the same futures.
And the cost of lateness decides how much speed to buy.
Because many inputs are estimates, these figures illustrate the method. The paper, code and data are in the repository linked here. Thank you.
