# Speaker script: Building robots under uncertainty

This is what to say while presenting the web page (`report/talk/index.html`).
Each screen shows one sentence and one figure. Everything else is said, not shown: the explanations are here.
Most figures answer a click or a pointer: buttons switch views, blocks open a pop-up (close it with **Close** or Esc), and pointing at a row or column shows its details.

- **Length:** 7 minutes, about 1,000 spoken words, plus the time to scroll and click.
- **Clock:** each heading gives the time for that screen and, in brackets, where the clock should be when you leave it.
- **Moving between screens:** scroll down; each screen settles into place. The links in the top bar jump to a section.
- **Robots:** screens 2, 4.2, 6.1 to 6.5, 7.1 and 7.2 have Humanoid, Collaborative arm and Mobile robot buttons; on 4.2 to 7.2 they act as one switch. The talk uses the humanoid; the other two are for questions.
- **Figures:** each figure draws itself when its screen arrives. Start speaking while it draws. Lines marked **Do** are clicks. Every pop-up and hover is optional: skip it if time is short.
- **Colours:** orange is Model 1, blue is Model 2, on every screen.
- **If you are running late:** shorten 6.3 and 7.1 to their first sentence. Next, skip the factor view on 2.1, then drop 5 (Data).

## The story in one paragraph

A plant in California builds robots from parts made around the world. For each part we choose a supplier and a shipping route, as cheaply as possible, by a deadline and within a budget. The difficulty: shipping times, supplier delays and tariffs are only known after we order. Model 1 plans as if quoted times and today's tariffs hold. Model 2 plans for many possible futures. Over 5,000 simulated futures, Model 2's choices cost less on average.

## Where each term is first explained

| Term | Screen | In plain words |
|---|---|---|
| supplier, part, plant | 1 | who makes a part; the robot's components; where the robot is assembled |
| route, mode | 2 | the path from supplier to plant, by air, sea or truck |
| sourcing plan | 2 | one complete answer: a supplier, quantity and route for every part |
| landed cost | 2.1 | a part's price plus duties, customs fees and shipping, delivered to the plant |
| total cost | 3 | parts, setup charges, shipping with its tariffs, and customs fees |
| quoted times | 3 | the lead times suppliers promise and the scheduled transit days |
| ready day | 3 | the day a part is finished; a part waits for its slowest input |
| possible future (scenario) | 4.1 | one draw of tariffs, transit days and delays |
| expediting | 4.1 | paying to rush a shipment |
| cap | 4.1 | the most an order pays for being late, $150,000 for ten humanoids; Model 2 has no hard deadline |
| tariff outlook | 4.1 | one of six ways US tariffs could develop over the year |

---

## Title · 0:15 (clock 0:15)

**Say:**
Our project asks one question: which supplier should make each part of a robot, when shipping times, delays and tariffs are uncertain?
We answer it with two optimization models.

## 1 Introduction · 0:20 (clock 0:35)

**Say:**
A plant in the San Francisco Bay Area assembles three robots: a humanoid, a collaborative arm and a mobile robot.
Each dot on the map is a place where a supplier could make one of their parts: 299 suppliers in 38 countries.

## 2 The decision · 0:40 (clock 1:15)

**Say:**
This is the humanoid as an assembly tree. Each row is a purchased part: the circles are suppliers that could make it, the filled one is our pick, and the line is its route to the plant by air, sea or truck. The plant joins the parts into modules, then the robot.
We choose a supplier and a route for every part, for the lowest total cost, by a deadline and within a budget: for ten humanoids, day 144 and $800,000. One full set of choices is a sourcing plan.

**Do:** click **Uncertain**.

**Say:**
Model 1 treats every time and tariff as one known number. Model 2 treats each as uncertain: the head camera takes 126 to 174 days, the sea crossing 34 to 53.

**Do:** click **Collaborative arm**, then **Mobile robot**.

**Say:**
The other two robots have their own trees: the cobot is due on day 78 and the mobile robot on day 100, each within $250,000.

## 2.1 Real-world factors · 0:25 (clock 1:40)

**Say:**
Here is one part's real cost: the humanoid's rotary actuators from Shenzhen. On a $10,080 price, today's Section 301 duties add 37.5%; customs fees and shipping add about $500 more.

**Do:** click **All 22 factors**.

**Say:**
We screened 22 real-world factors and kept the 9 that could change a choice. Nine more are recorded for later.

**If asked:** each block opens how the factor enters the models, for example **Tariffs** or **Import costs**.

## 3 Model 1: plan for quoted times · 0:30 (clock 2:10)

**Say:**
Model 1 is a mixed-integer linear program. Its cost adds parts, setups, shipping with tariffs, and customs fees. Each block on the left is a technique from the course, wired to the rows that use it: network flow for the recipe, fixed charges with big-M, assignment, quantity discounts, and knapsack-style limits.

**Do:** click **Precedence, MTZ form**; close it after a few seconds.

**Say:**
This one matters most. Parts travel at the same time, so the torso starts only when its slowest input arrives. It is the MTZ constraint from the tour problems, with time in place of tour order.

## 4.1 Model 2: plan for many futures · 0:35 (clock 2:45)

**Say:**
Model 2 is a two-stage stochastic program. Each block on the right is one change from Model 1.
Two stages: suppliers are fixed on day 0, before anything is known. Then one of many futures plays out, and the plan can only react.
It averages its cost over six tariff outlooks, and the budget must hold in each. In each future it can pay to rush a shipment.

**Do:** click **A price per late day**; close it.

**Say:**
And instead of a hard deadline, each late day costs $279 per robot, up to a cap of $150,000.

## 4.2 What can go wrong · 0:30 (clock 3:15)

**Say:**
The orange line is the one number Model 1 plans on; the blue dots are one hundred possible futures. Model 1 assumes a sea crossing from China takes 33.5 days; only 9 of 100 futures are that fast.

**Do:** click **Supplier lead time**, then **Robot ready day**.

**Say:**
Suppliers are on time in 60 of 100. Put together, Model 1's robots are ready by the deadline in only 8 of 100 futures.

**If asked:** **How it is drawn** opens the method behind the spread on screen.

## 5 Data · 0:15 (clock 3:30)

**Say:**
The models use about six thousand numbers. 42% are our own best guesses, so the results show how the method works, not real prices.

**Do (optional):** point at **Supplier lead times** to show where its numbers come from.

## 6.1 Results: the two plans for ten humanoids · 0:30 (clock 4:00)

**Say (Model 1 view):**
Model 1's plan for ten humanoids: the rotary actuators come from Shenzhen by sea. On the left, its cost at today's tariffs, $778,000, and its ready day, 142.5.

**Do:** click **Model 2**.

**Say:**
Model 2 keeps five suppliers, replaces four, and flies every import. It costs $698,000, but even on quoted times it is ready on day 159.5, 15 days late: late days are cheaper than speed.

**If asked:** the robot buttons at the top right of 6.1 to 6.5 show the same screens for the other two robots. For the collaborative arm the plans nearly coincide: Model 2 has the compute's circuit boards made in China, not Thailand, and times its imports to clear customs before new duties. For the mobile robot, Model 2 changes three parts: a new battery supplier, and all boards bought finished from one supplier in Thailand. It is ready 24 days sooner, on day 69.9 against 93.6.

## 6.2 Results: which parts change · 0:20 (clock 4:20)

**Do:** click **Model 2**.

**Say:**
Here are the four parts that change, in blue: the head camera, the rotary actuators, the linear actuators and the battery. For example, the rotary actuators move from Leadshine in Shenzhen by sea to CubeMars in Nanchang by air.

## 6.3 Results: Model 1's schedule · 0:20 (clock 4:40)

**Say:**
This is Model 1's schedule if every quoted time holds. The orange chain, starting with 126 days to make the head camera, sets the ready day: 142.5.

**Do:** drag the slider to 10 days.

**Say:**
Ten days of delay on that chain, and the order is 8.5 days late.

## 6.4 Results: cost if tariffs change · 0:20 (clock 5:00)

**Say (Model 1 view):**
These are six possible tariff outlooks for the year, with their chances. At today's tariffs Model 1's plan costs $778,482; in four of the six outlooks, the most likely among them, it is over the $800,000 budget.

**Do:** click **Both plans**.

**Say:**
Model 2's plan stays within budget in every outlook.

## 6.5 Results: cost over 5,000 futures · 0:30 (clock 5:30)

**Say:**
Now both plans face the same 5,000 simulated futures, counting rushing, late days and new tariffs.
For the humanoid, Model 1's plan averages $877,268 and Model 2's $772,404: 13.6% more for Model 1. Model 1 paid for fast suppliers to meet the deadline on paper, and is late anyway, in 86% of futures.

**Do:** click **Three robots, averages**.

**Say:**
For the other two robots the gap is 0.7% and 5.3%. One caution: the futures come from Model 2's own simulator.

## 7.1 Findings: cost of speed · 0:15 (clock 5:45)

**Say:**
With Model 1 we can also ask what speed costs. The cheapest humanoid plan is ready on day 200. Meeting the 144-day deadline adds 21.5%, and the fastest plan adds 36%.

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

**If asked:** **Why the cap flips it** opens the reason. For the collaborative arm and the mobile robot there is no flip: once a late day costs about $10 per robot, both buy speed and keep it, because speed costs them only $2,900 and $5,600, far below their caps of $60,000 and $52,500.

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
