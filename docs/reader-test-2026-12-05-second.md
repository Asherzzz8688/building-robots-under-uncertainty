# Second reader test of the paper, 5 December 2026: the reader's notes

A second reader with no knowledge of the project (a master's student of the course: no stochastic programming, no Benders, no supply-chain practice) read the revised paper in 83 pieces, in page order, and handed in notes on each piece before seeing the next. These are the notes as written, then the overall report. They describe the paper as it stood before the fixes of D-082 ("Second reader"). See R-056 in research-log.md; the first reader's notes are in reader-test-2026-12-05.md.


### Piece 1 — [Page 1, top of the paper]
GOT: A course project report about buying ("sourcing") the parts for three robots, using two optimization models: one deterministic, one stochastic.
STUCK: "stochastic optimization model" - I have not studied this; I guess it means a model where some data are random.
JUMP: none
CHECK: none
EXPECT: An abstract saying what the uncertainty is and what the two models found.

### Piece 2 — ABSTRACT
GOT: The firm chooses a supplier, a quantity and a shipping mode for each robot part while tariffs and delivery times are uncertain. Model 1 is a deterministic MILP (min landed cost s.t. deadline, budget, US-content rule); Model 2 is a two-stage stochastic MILP that samples the uncertain things and charges per day late. Evaluated on 5,000 scenarios, Model 1's plans cost 0.7-13.6% more. 42% of inputs are guesses.
STUCK: "landed cost" - not defined here; I guess price + shipping + tariff on arrival. "two-stage stochastic MILP", "sample average approximation", "Benders decomposition" - names only, I do not know them; fine in an abstract if explained later. "most where the deterministic plan pays for speed that the scenarios do not deliver" - I had to read this twice; I think it means the gap is largest for robots where Model 1 buys fast shipping that then arrives late anyway. "US-content rule" - guess: a minimum share of the robot's value must come from the US.
JUMP: "Priced on the same 5,000 sampled scenarios" - "priced" is used as a verb for "evaluated"; I guess both plans are costed under the same random draws. "The gap reflects every difference between the two models, not uncertainty alone" - I half understand: the models differ in more than randomness (deadline vs late charge), so the 0.7-13.6% is not a pure value of modelling uncertainty.
CHECK: none
EXPECT: An introduction explaining the robots, the supply network and why tariffs/lead times matter.

### Piece 3 — [A shaded box beside the abstract]
GOT: Four headline numbers: 13.6% extra cost for Model 1's humanoid plan; that plan is late in 86% of scenarios; Model 1's fastest humanoid plan costs 36% more than its cheapest; 42% of 6,023 inputs are guesses.
STUCK: "by 34 days on average" - average over the late scenarios only, or over all 5,000? I guessed over the late ones. "simulated best guesses" - "simulated" and "best guess" together are odd; guess: made-up but plausible values.
JUMP: "Model 1's fastest humanoid plan over its cheapest one" - the abstract gave Model 1 one plan per robot; here it suddenly has a fastest and a cheapest plan. I guess Model 1 is solved with different deadlines, but nothing has said so. "humanoid" - first time one of the three robots is named.
CHECK: 13.6% matches the top of the abstract's 0.7-13.6% range. Fine.
EXPECT: Introduction.

### Piece 4 — ## 1 Introduction
GOT: Robots have dozens of parts sourced worldwide; most of the humanoid supply chain is in China, Chinese parts are much cheaper ($46k vs $130k), and tariffs and delivery times are unstable. This motivates the problem.
STUCK: "a comparable humanoid" - comparable to what? Guess: a humanoid of typical specification. "lead times" vs "transit times" - I guess lead time = time the supplier needs to make the part, transit = shipping time; not said.
JUMP: none serious. "50-70% of the humanoid supply chain" - share of what (value, suppliers)? minor.
CHECK: none
EXPECT: The decision the firm faces and what the paper does about it.

### Piece 5 — We take the view of one buyer: a robot manufacturer in the San Francis
GOT: The viewpoint is one Bay Area robot maker that assembles in its own plant. A "plan" = supplier per part + quantities + how each shipment travels. Two questions: the cheapest plan under deadline/budget/US-content, and how that plan changes and what the change is worth under uncertainty. Model 1 answers the first, Model 2 the second. A glossary exists in Appendix A.
STUCK: "US-content rule" still not defined (third mention). "what is the change worth" - I guess: how much cheaper is the uncertainty-aware plan.
JUMP: "buys most parts from outside suppliers" - "most": so some parts are made in-house? Not mentioned again yet. "For each order" - what an order is (a number of robots of one type?) is not said; the abstract said "orders of ten robots".
CHECK: Abstract said the two models differ in more than uncertainty (deadline vs. late charge), but here question 2 is phrased as if only uncertainty is added. Small tension.
EXPECT: Related work or the problem setup (robots, parts, suppliers, data).

### Piece 6 — ## 2 Problem setting
GOT: Three robots (humanoid, cobot arm, AMR) sharing few parts. Humanoid: 41 parts in five levels with a "recipe" (bill of materials) giving the inputs of each part. Network: 299 suppliers, 38 countries, 157 transport lanes by four modes. The plant builds main modules and does final assembly.
STUCK: "recipe" - I take it to be a bill of materials: for each part, which sub-parts and how many. "five levels" - guess: depth of the assembly tree. "transport lanes" - guess: an origin-destination pair with a mode.
JUMP: "The buyer's own plant builds the main modules" - so parts are themselves made from other parts and the supplier of a module needs its inputs delivered? The idea that suppliers assemble intermediate parts from lower-level parts (so shipments go supplier-to-supplier) is implied by "five levels" but not said outright.
CHECK: Piece 5 said the firm "buys most parts from outside suppliers"; here the plant "builds the main modules". Consistent, but only now do I see what "most" meant.
EXPECT: The costs, the tariffs and the constraints (deadline, budget, US content) in words; maybe a figure of the network.

### Piece 7 — **Decisions, objective and constraints.** For an order of $N$ robots, 
GOT: For an order of N robots, a plan picks one supplier per part, quantity and price tier (pilot/volume), and lane+mode per shipment. Suppliers work turnkey (buy own inputs) or consigned (buyer supplies inputs, supplier charges only assembly). Lead time = days from order to finished part. Objective: total landed cost (parts, setup, freight, tariffs, customs fees, insurance, capital in transit). Constraints: deadline, budget, minimum orders, capacities, and the US-content rule (>= 65% of value domestic for humanoid and AMR).
STUCK: "turnkey" vs "consigned" - understood from the definition, but I do not see yet why this is a decision (who chooses? the plan?) or how it changes cost. "price tier (pilot or volume price)" - guess: small-quantity price vs bulk price; whether the plan "chooses" the tier or the quantity determines it is unclear. "cost of capital in transit" - guess: interest on money tied up in goods while they travel.
JUMP: This paragraph is very dense: seven cost items, five constraints and three new terms in one block. "A new US rule also bars imports of foreign-made humanoids" - the buyer assembles in California, so I had to work out that the point is the 65% test, not the import ban. "landed cost" finally gets a definition here by listing its components (good), though after two earlier uses.
CHECK: Abstract listed "a deadline, a budget and a US-content rule"; here minimum orders and capacities are added. Not a contradiction.
EXPECT: What is uncertain and with what data; or a figure of the network/parts tree.

### Piece 8 — **Factors.** A factor is modelled only if it could change a decision o
GOT: Only factors that could change a decision or feasibility are modelled. Both models have tariffs, US-content, import costs, volume discounts, minimum orders. Model 2 adds four uncertainties: transit delays, supplier delays, tariff changes during an order, disruption events. 13 factors left out are in Appendix B.
STUCK: "Factors" as a heading - a vague word; I guess "real-world features considered for the model". "import costs" - is this the customs fees + insurance from the last paragraph, or something else?
JUMP: "four sources of uncertainty ... disruption events such as cancelled sailings" - the abstract listed three (tariff changes, transit times, supplier delays). Disruption events are new here.
CHECK: Abstract: Model 2 "samples tariff changes, transit times and supplier delays" (three). Here: four sources, adding disruption events. Small mismatch in count.
EXPECT: The data (where the 6,023 inputs come from, the 42% guessed), then Model 1.

### Piece 9 — ## 3 Model 1: a MILP from course models
GOT: Model 1 is one MILP made of course models, solved by branch and bound in Gurobi, planning for "nominal" conditions (today's tariffs, scheduled transit days, quoted lead times). Table 1 lists the building blocks, Figure C.1 shows where they act, Appendix C has the full model.
STUCK: none. "nominal" is defined right away - good.
JUMP: No data paragraph came before the model: I still do not know where the 6,023 inputs come from. The picture of the model is sent to the appendix (Figure C.1) while the main text has only a table - I would have liked to see the picture here.
CHECK: none
EXPECT: Table 1.

### Piece 10 — [That paragraph runs over onto page 2, where this table is at the top 
GOT: Model 1 is assembled from seven course tools: min-cost flow + recipe (units move up the tree), binary logic and a knapsack row (supplier choice, turnkey/consigned, budget), big-M linking (lanes only if used), fixed charges and price tiers, MTZ rows turned into time precedence (ready day of each part), LP duality (value of one more robot) and Phase I (diagnose infeasibility).
STUCK: "a supplier may receive spare units" - why would a supplier get spare units? Guess: flow conservation is an inequality, so more may arrive than is consumed. "prices differ 3-12x" - between what? Guess: pilot price vs volume price. "Ready day" - guess: the day a part is finished and available. "Why a request is infeasible" - "request" is new; guess: an order with its deadline/budget.
JUMP: "One supplier per input" - earlier it was "one supplier for each part"; are "input" and "part" the same thing here? "eq. (1)" is cited before I have seen it. "Many sources" - compared to the single-source course version, I assume.
CHECK: none
EXPECT: Text that walks through the main constraints, with eq. (1) on timing.

### Piece 11 — **Timing: an assembly tree, not a tour.** Unlike the routing problems 
GOT: Timing is not a tour: parts are made in parallel and joined in a tree that converges on final assembly. A step starts when its slowest input arrives, so the robot's ready day is the longest chain of making + transit: the critical path.
STUCK: none. "critical path, as in project scheduling" - I know the phrase vaguely; the sentence before it explains it well enough.
JUMP: none. This paragraph answered my earlier question about levels and suppliers assembling from inputs.
CHECK: none
EXPECT: Equation (1), the MTZ-like precedence constraint for ready days.

### Piece 12 — From the travelling-salesman model we borrow one device, not the tour:
GOT: The MTZ row from TSP is reused as a time precedence: if shipping option a (a lane+mode carrying input i to the step making j) is used, then t_j >= t_i + transit + make time; big-M switches it off otherwise. Over all used options this gives t_j >= max(t_i + tau_a) + m_j, and the robot's ready day must be <= deadline.
STUCK: "m_j the days needed to make part j" - is this the supplier's "lead time" from Section 2? I think so, but the word changed from "lead time" to "days needed to make". Also m_j is indexed by the part only, yet the lead time is quoted by the supplier; I guess j silently means "part j at its chosen supplier". "H the planning horizon" - not introduced; guess: a maximum number of days any plan could take. 
JUMP: "shipping option a" is a new name for "lane and mode"; it is defined in the same sentence, which is fine, but it is the third name (lane, shipment, option). The step from "smallest valid value" to M_a = H + tau_a + m_j was not shown; I could verify it myself (when y_a=0 the row becomes t_j >= t_i - H, always true if t <= H).
CHECK: Table 1 said "Smallest valid M" under big-M linking, and here again for MTZ: consistent.
EXPECT: The other constraints (flow, budget, US content) or straight to results of Model 1.

### Piece 13 — **Beyond the course.** The US-content rule is a linear constraint: the
GOT: The US-content rule is a linear constraint (domestic module value >= 65% of total module value). Because in-plant modules count as domestic, it never binds. Solved to zero optimality gap; ties broken by earliest ready day.
STUCK: "zero optimality gap" - I take it as: branch and bound runs until bound = incumbent, i.e. proven optimal. "the domestic value of the robot's modules" - Section 2 said 65% "of its value"; here it is the value of the modules. Guess: the robot's value is measured as the sum of its top-level modules.
JUMP: "Beyond the course" heading covers three unrelated things (US-content, optimality gap, tie-break); only the first is "beyond the course". The rule "did not bind in any case solved" comes as a surprise after being named in the abstract, intro and Section 2 as a main constraint - a reader may wonder why it matters. "among plans of equal cost, take the one that is ready earliest" - how (a second solve? a small weight?) is deferred to Appendix C; fine.
CHECK: Piece 7: "at least 65% of its value is domestic" vs here "65% of [the modules'] total value". Probably the same, worded differently.
EXPECT: Model 1 results, or Section 4 on Model 2.

### Piece 14 — ## 4 Model 2: a two-stage stochastic MILP
GOT: Model 2 fixes the whole plan on day 0 (suppliers, quantities, lanes, modes, tiers). Then one of six tariff states (a dated path of duties with a probability) happens, plus random transit days and supplier delays = a scenario. In each scenario the only reactions are expediting (3 ways) or paying per day late. Up-front cost is averaged over the six tariff states exactly; expediting+lateness over sampled scenarios. The figure shows day-0 box -> scenarios 1..100 -> a recourse LP -> the objective.
STUCK: "For each import the plan also states whether the shipment is to clear customs before a duty increase that is already scheduled: one that clears in time avoids the new duty, and one that arrives late pays it." I could not fully follow. Is this a day-0 choice (a promise) or an outcome in the scenario? If the plan "states" it but the shipment "arrives late", who pays what, and where does that cost sit - in the up-front cost or in the scenario cost? I guessed: a day-0 binary that claims the lower duty and forces the shipment (by expediting if needed) to clear by that date. "The plan's up-front cost is averaged exactly over the six tariff states" - "exactly" puzzled me until I guessed it means "using the six probabilities, not sampling". "a dated path of US duties" - guess: a timetable of duty rates over the coming months.
JUMP: The figure uses things the text has not introduced: "recourse", "psi per robot-day late", "the ceiling C", and "Scenario 100" (the abstract spoke of 5,000 scenarios - why 100 here?). The figure also says the scenario stage is "a linear program", which the paragraph does not say. "in budget in every tariff state" and "customs dates before duty rises" in the figure do match the text. Section 2 listed four uncertainty sources incl. "disruption events"; this paragraph's scenario has tariff state + transit days + supplier delays only.
CHECK: Disruption events (piece 8) are missing from the scenario definition here. 100 scenarios in the figure vs 5,000 in the abstract (probably training vs evaluation, not yet said).
EXPECT: Explanation of the late charge psi and the ceiling C, then how it is solved (SAA, Benders).

### Piece 15 — **A late cost in place of a hard deadline.** In some scenarios no plan
GOT: Because some scenarios cannot meet the deadline at all, Model 2 charges min(psi*N*days late, C) instead. psi = cost per robot-day from a rental price ($279 for the humanoid); C = 15% of the order's sale value ($150,000 for ten humanoids), the point where customers may cancel. The cap is non-convex, so one binary per scenario marks "pays C"; with those and the plan fixed, each scenario is an LP.
STUCK: "The ceiling makes this cost non-convex" - I had to think: min of a line and a constant is concave, and we minimize, so it is not an LP piece. A half-sentence saying so would help. "a binary variable, solved together with the plan" - I guess these binaries sit in the first stage (the big problem), not in the scenario LP; the wording "solved together with the plan" is how I got there. "omega" - used as the scenario index without saying "omega indexes scenarios" (it is implied by "Scenario omega").
JUMP: "a comparable robot" - comparable to what, again. Otherwise this paragraph is self-contained and it explains the psi and C from Figure 1 - but one paragraph after the figure used them.
CHECK: 15% x 10 x $100,000 = $150,000: correct. So the cap is hit after about 54 late days (150,000 / 2,790). Key results said Model 1's humanoid plan is late "by 34 days on average" - below the cap, plausible.
EXPECT: How Model 2 is solved: sample average approximation and Benders.

> LOOKUP while on piece 16: table e.2

### Piece 16 — **What is uncertain.** The inputs that Model 1 takes as fixed vary in 
GOT: Each scenario draws a tariff state (six, from quiet 8% through base 46% to escalation 7%), transit days per lane (correlated, with 24 disruption events), supplier delays (correlated, 22 supplier events) and expediting prices (20-50% higher in disrupted scenarios). Example: China-US sea takes 32-46 days (10th-90th percentile) and schedules quote the fast end.
STUCK: "correlated across related lanes" - guess: lanes sharing a port or route are delayed together. "24 possible disruption events" / "22 possible supplier events" - what an event is and how it enters (a random on/off that adds days?) is not said; I guess each is a named shock such as a port strike. In Table E.2 (I flipped to it): W0 and W1 have identical rows (0, 0) - what distinguishes them? "robotics 232" is unexplained. W4 "+27.5" has no start day.
JUMP: This paragraph lists what a scenario draws for the second time (piece 14 already did), and now with a fourth item, expediting prices, that neither the abstract nor piece 14 mentioned. Disruption events now appear inside transit days - that resolves my earlier question from piece 8, but the grouping differs each time (abstract: 3 things; Section 2: 4 sources; Section 4 first para: 3; here: 4 with a different fourth).
CHECK: Section 2's four sources = transit delays, supplier delays, tariff changes, disruption events. Here the four bullets = tariff state, transit days, supplier delays, expediting prices. The lists do not match one-to-one. Table E.2 probabilities sum to 100% - fine, and 8% / 46% / 7% match the text.
EXPECT: Solution method: SAA with 100 scenarios, Benders, then evaluation on 5,000.

> LOOKUP while on piece 17: glossary benders

> LOOKUP while on piece 17: glossary saa gap

### Piece 17 — **Solution method.** Written as one MILP that holds every scenario (th
GOT: As one big MILP with all scenarios (extensive form) Model 2 has up to 152,000 variables. Benders instead solves for the plan and adds a cut from a scenario whenever that scenario's cost is underestimated; the scenario problem is an LP whose dual gives the cut. The cobot is solved in extensive form. SAA: solve on 100 scenarios, evaluate ("price") on 5,000 fresh ones; ten more samples give a statistical lower bound, and the distance to it (SAA gap) is aimed below 1%.
STUCK: "whenever the plan underestimates a scenario's cost" - a plan does not estimate anything; I guess the plan-only problem carries a variable that stands for each scenario's cost, and a cut raises it when it is too low. That variable is never mentioned, so the mechanism stayed fuzzy; the glossary (I looked) repeats the same sentence and did not help. "project-crashing LP" - new term; the gloss "buys back days at a price per day" let me guess it is the expediting LP. "an exact cut" - exact in what sense? "added inside one branch-and-bound tree" - guess: cuts are added during a single B&B run rather than re-solving from scratch; I would not have known that was noteworthy. "its cuts grew numerically too large" - guess: big coefficients caused numerical trouble. "Ten further samples give a statistical lower bound on the optimal cost" - I do not see why solving on other samples gives a LOWER bound; taken on trust. Ten samples of what size - 100 scenarios each?
JUMP: "priced" for "evaluated" again (now I am used to it; the glossary also uses it). The paragraph packs extensive form, Benders, cuts, crashing, duals, branch-and-cut, SAA and the SAA gap into six sentences - the hardest paragraph so far for someone without stochastic programming. It answers the 100-vs-5,000 question from Figure 1.
CHECK: Piece 15 said binaries mark scenarios that pay the ceiling, "solved together with the plan"; here "With the plan fixed, each scenario is a ... LP" - consistent only if those binaries live with the plan. OK. "up to 152,000 variables": fine.
EXPECT: Results section: plans and costs for the three robots, Table 2.

### Piece 18 — **How plans are compared.** Every plan is priced on the same 5,000 fre
GOT: All plans are evaluated on the same 5,000 fresh scenarios. Main benchmark: Model 1's plan, which differs from Model 2 in three ways (nominal conditions, hard deadline, budget checked at today's duties only), so the comparison is of the two models as built. Second benchmark: perfect foresight, giving EVPI. Since the scenarios come from the same generator Model 2 optimizes over, Model 2 should win; what matters is by how much.
STUCK: How Model 1's plan is "priced" on a scenario is not said. I guess: fix its day-0 choices, then let it expedite or pay the late cost in each scenario exactly as Model 2's plan would (the same scenario LP). If instead it cannot expedite, the comparison means something else - one sentence is missing. "perfect foresight" - guess: solve a separate plan for each scenario knowing it; the average saving is EVPI. How many scenarios this is done on is not said.
JUMP: "the generator" - first use of this word; guess: the random procedure that produces scenarios.
CHECK: This matches the abstract's "The gap reflects every difference between the two models, not uncertainty alone" - and explains it properly here. Good.
EXPECT: Section 5, results, with the data note (42% guessed) somewhere.

### Piece 19 — ## 5 Data
GOT: 6,023 inputs from 1,038 sources. Public data cover prices, tariffs, freight, lead times; privately negotiated values (setup charges, capacities, minimum orders, consigned terms, delay spread) had to be estimated. Each value is labelled: sourced 40%, derived 18%, simulated best guess 42%, each with an example.
STUCK: "simulated best guess" - now defined; "simulated" still reads oddly for "estimated by judgment" (nothing is simulated). "compiled with an AI research assistant" - noted, fine.
JUMP: "Why three labels" - the heading asks about labels before the reader knows there are labels; minor, the paragraph gets there.
CHECK: 40 + 18 + 42 = 100. 42% and 6,023 match the abstract and Key Results. Good.
EXPECT: Which results depend most on guessed values; then results.

### Piece 20 — **A limitation.** Best guesses account for 31% of the humanoid plan's 
GOT: Guessed values make up 31% / 50% / 75% of the humanoid / cobot / AMR plan's cost; most scenario data and four Model 2 inputs (rental basis of psi, sale prices for C, rise in expediting prices, tariff-state probabilities) are judgment. So results show model behaviour, not real prices.
STUCK: "the humanoid plan's cost" - which plan, Model 1's or Model 2's? Guess: Model 1's. 
JUMP: none
CHECK: Piece 15 said psi is "set from the rental price of a comparable robot" and C from typical contracts, which sounded sourced; here the "rental basis" and "sale prices" are "judgment alone". I think it means the choice of basis is a judgment even if the number is sourced - slightly confusing but not contradictory.
EXPECT: Section 6 Results.

### Piece 21 — ## 6 Results
GOT: Orders of ten of each robot. Deadlines are set halfway between Model 1's cheapest plan's ready day and its fastest plan's ready day (humanoid: cheapest $640,732 on day 200; fastest day 87.5 at +36%; deadline day 144, costing +21.5%). Budgets are round numbers above Model 1's cost at the deadline. SAA gaps <= 0.24%. Appendix G has a 100-humanoid order.
STUCK: "The deadlines follow from what speed costs in Model 1" - an awkward opening; I understood it only after the rest of the sentence. "day 87.5" - a half day; fine but odd next to "day 200". "day 144 adds 21.5% to the cheapest plan" - i.e. Model 1 with deadline 144 costs 21.5% more than $640,732 = about $778,500 (my arithmetic).
JUMP: This is where "Model 1's fastest humanoid plan" and "its cheapest one" from the Key Results box (piece 3) are finally explained: Model 1 run with no deadline and with the tightest one. How the "fastest" plan is found (minimize ready day?) is not said.
CHECK: (200 + 87.5)/2 = 143.75 -> day 144: consistent. 36% matches Key Results. SAA gap <= 0.24% is below the 1% target of piece 17: consistent.
EXPECT: Table 2 with deadlines, budgets and the costs of the two models' plans.

### Piece 22 — ### 6.2 The optimal plans
GOT: Signpost: Table 2 has each model's optimal plan and cost; Figure 2 maps the two humanoid plans.
STUCK: none
JUMP: none
CHECK: none
EXPECT: Table 2.

### Piece 23 — [Table 2 and Figure 2 are at the top of the next page, page 4. You tur
GOT: Table 2: for each robot, deadline and budget, then each model's plan (number of outside suppliers, how many in China, where the others are, modes), Model 1's own nominal cost and ready day, and both plans' expected cost, % scenarios late and mean days late on the 5,000 scenarios. Humanoid: Model 1 $877,268 vs Model 2 $772,404 (+13.6%); cobot +0.7%; AMR +5.3%.
STUCK: Humanoid, Model 2: "Scenarios late 100%". This stopped me. The better plan is late in EVERY scenario (25 days on average) while Model 1's plan is late in 85.9%. I guessed: Model 2 deliberately gives up the deadline because paying $279 x 10 per day is cheaper than buying speed. Nothing so far prepared me for this, and it changes how I read "Model 1's plan is late in 86%" in the Key Results. "Expected cost includes expediting, late cost and new duties" - "new duties" I take as tariff increases that occur in the scenario. "Suppliers shipping by air / sea / truck" - a supplier ships by one mode only? I assumed yes.
JUMP: The budget row: humanoid budget $800,000, but Model 1's plan has expected cost $877,268. So the budget does not apply to expected cost - only to the up-front (plan) cost, I suppose. The table gives no up-front cost for Model 2, so I cannot see how either plan sits against the budget. The plan is described only by supplier counts and modes; price tiers, turnkey/consigned and quantities (announced as decisions) are not shown.
CHECK: 13.6%, 0.7%, 5.3% recompute correctly from the dollar figures. Supplier counts add up in every column (e.g. 4 China + DE, TW, VN, USx2 = 9) and modes add up to the supplier counts. $778,482 agrees with "+21.5% over $640,732" (= $778,489, rounding). Ready day 142.5 <= deadline 144. BUT: Key Results says Model 1's humanoid plan is late in 86% of scenarios "by 34 days on average"; the table note says mean days late is "over all scenarios". So 34 days is the average over all 5,000 including on-time ones, not the average lateness when late (that would be about 40 days). The Key Results wording suggests the other reading.
EXPECT: Figure 2, the map of the two humanoid plans, and text that explains why Model 2 is always late yet cheaper.

### Piece 24 — FIGURE 2. Caption: **Model 2 replaces four of the humanoid's suppliers
GOT: A map of the two humanoid plans. Model 1 only (orange): linear actuators from Schaeffler, Germany; rotary actuators from Leadshine, Shenzhen by sea; battery from EVE, Huizhou; head camera from Orbbec, Bac Ninh, Vietnam. Model 2 only (blue): Shuanglin Ningbo, CubeMars Nanchang, BAK Shenzhen, RoboSense Shenzhen, all by air. Shared (grey): hands, force sensors, compute by air; wiring harness (Florida) and structure (San Francisco) by truck.
STUCK: Caption: "replaces four of the humanoid's suppliers, all with suppliers in China" - I read it twice; it means the four replacements are all Chinese (two of the replaced ones were also Chinese). "ships every import by air" - fine once I saw that the two truck suppliers are domestic. The line from Germany enters from the right edge with the label "from Herzogenaurach, Germany" - clear enough. Legend "air, 5-5.5 days; sea, 33.5 days; truck, 5 days" - useful.
JUMP: The surprising thing the figure shows is that the uncertainty-aware model moves MORE sourcing into China (4 -> 6), where the tariff risk is, and to air. Neither the caption nor the text before it says why; I expect the next paragraph to. Taiwan (Taipei) dot is black/shared, matching "TW" in both columns of Table 2.
CHECK: Agrees with Table 2: Model 1 has DE, VN that Model 2 lacks; China 4 -> 6; modes 6/1/2 -> 7/0/2. The one sea shipment is the Shenzhen rotary actuators. All consistent. Sea 33.5 days here vs "32 to 46 days between the 10th and 90th percentiles" in piece 16: the scheduled figure is near the fast end, as that piece said.
EXPECT: Text explaining the plans: why Model 2 goes to China and air, and why it is late in 100% of scenarios.

### Piece 25 — **Humanoid.** Model 1 buys from nine outside suppliers, four of them i
GOT: In words: Model 1's humanoid plan has nine outside suppliers, four in China, one sea shipment (rotary actuators, 33.5 days), ready day 142.5. Model 2 keeps five suppliers, swaps four for Chinese ones and flies everything. China cannot be avoided because one force-sensor grade exists only there.
STUCK: "one force-sensor grade" - "grade" is new; guess: a quality/spec variant of the part that the recipe requires.
JUMP: The paragraph restates Table 2 and Figure 2 but still does not say WHY Model 2 prefers Chinese suppliers and air, nor why its plan is late in all scenarios. The last sentence (cannot avoid China) is a new fact that seems to belong to a different point.
CHECK: The introduction said a comparable humanoid costs "about $130k without" Chinese parts, which implies one can be built without China; here "No humanoid plan can avoid China". Probably "in this network" vs industry estimate, but it reads as a mild contradiction. Numbers (9, 4, 33.5, 142.5, five kept + four replaced = 9) agree with Table 2 and Figure 2.
EXPECT: Cobot and AMR paragraphs in the same style, then the reasons.

### Piece 26 — **Cobot and AMR.** The cobot plans are nearly identical: Model 2 moves
GOT: Cobot plans are almost the same (Model 2 moves ten circuit boards from Thailand to China). AMR: Model 1 uses two consigned board suppliers that each wait for chips from two Chinese suppliers; Model 2 buys all boards turnkey from one supplier, removing three Chinese suppliers.
STUCK: "each waiting for chips from two Chinese suppliers" - two chip suppliers in total, or two each (four)? I worked back from Table 2 (China 8 -> 5, total 12 -> 9): two board suppliers + two chip suppliers replaced by one turnkey supplier gives -3, so "two in total" and all of them Chinese. I should not have to do that arithmetic. "Model 1 uses two consigned circuit-board suppliers" - Section 2 said a plan chooses ONE supplier for each part; I guess there are several kinds of board.
JUMP: This is the first time turnkey/consigned (defined in Section 2) is used in a result, and it is the whole explanation for the AMR - good that it was defined, but I had to recall it from four pages back. Why Model 2 prefers turnkey ("waiting for chips" hints: fewer links that can be delayed) is implied, not stated.
CHECK: Cobot: Table 2 shows Model 2 with one MORE supplier (8 vs 7; China 3 vs 2) and Thailand still listed, so the Thai supplier must keep some other part. Consistent, but "moves ... from a supplier in Thailand to one in China" made me expect Thailand to disappear. AMR counts agree with Table 2.
EXPECT: Section 6.3 or similar: comparing the plans on the scenarios and explaining the gaps.

### Piece 27 — ### 6.3 Cost on the same scenarios
GOT: Restates the three gaps (13.6%, 0.7%, 5.3%) and announces the humanoid as the explanation.
STUCK: none
JUMP: none
CHECK: Numbers match Table 2 and the abstract.
EXPECT: The explanation for the humanoid: Model 1 pays for a fast plan that is late anyway; Model 2 buys cheaper/slower and pays the late charge.

### Piece 28 — **Model 1 pays for a schedule that does not hold.** Its plan meets day
GOT: Model 1's humanoid plan meets day 144 only nominally, with 1.5 days of slack; its critical chain goes through the head camera (126-day lead time). Nominal values are the fast end of reality (33.5-day sea leg is exceeded by 79% of voyages), so the plan is late in 86% of scenarios and the speed it bought is wasted. Its cost also rises with the tariff state, $778,482 -> $914,236 under escalation, over budget in four of six states.
STUCK: "from $778,482 at today's duties to $914,236 under escalation" - is this the up-front cost only (parts, freight, duties) or does it include late cost and expediting? I guess up-front only, since the budget is compared with it. "late in 86% of cases, by 34 days on average" - same ambiguity as in Key Results: Table 2's note says 34.0 is the mean over ALL scenarios.
JUMP: "the chain that sets its ready day" - nice plain wording for critical path. "the speed it paid for" - which speed exactly? I infer: Model 1 paid 21.5% over its cheapest plan to hit day 144 (piece 21); a reminder of that number here would close the loop.
CHECK: 144 - 142.5 = 1.5: ok. "over budget in four of six states": Table E.2 has two states with zero extra duty (W0, W1) so $778,482 < $800,000 holds in exactly two - consistent. 79% exceeding 33.5 days is consistent with a 10th percentile of 32 days (piece 16). 86% vs 85.9% in Table 2: rounding.
EXPECT: The matching paragraph for Model 2: what it does differently and why being late in 100% of scenarios is still cheaper.

### Piece 29 — **Model 2 buys less speed.** No plan that fits the budget in every tar
GOT: No plan that stays within budget in every tariff state can be on time even nominally. So Model 2 picks cheaper suppliers (up-front $697,618-$783,478 across tariff states), accepts being late in every scenario (25 days on average, late cost on average under half of C), still flies every import because a late day costs $2,794 and eight shipments are timed to clear customs before a duty rise. EVPI is 1.8-2.9% of expected cost across the robots.
STUCK: "No plan that fits the budget in every tariff state is on time even under nominal conditions." This is the key sentence of the results and I nearly missed its weight. It means Model 2's 100% lateness is forced by its stricter budget rule (budget in all six states), not only chosen because lateness is cheap. Then how much of the 13.6% comes from the budget rule vs. from uncertainty? Not said here. "eight of its shipments are scheduled to clear customs before a duty increase" - Table 2 shows seven suppliers shipping by air; eight shipments from seven importing suppliers? I guess a supplier can send more than one shipment or some shipments go between suppliers.
JUMP: "Model 2 buys less speed" - yet it "flies every import" while Model 1 used one sea leg. "Less speed" must mean slower/cheaper suppliers (longer lead times), not slower transport; the paragraph does not say that the new Chinese suppliers are slower or cheaper, I inferred it. EVPI sentence is tacked on at the end and belongs to all three robots, not to the humanoid story.
CHECK: "each day late costs $2,794" vs piece 15: psi = $279 per robot-day, N = 10 gives $2,790. Small mismatch (psi is presumably $279.4). 25 days x $2,794 = about $70,000 < $75,000 = half of C: consistent with "less than half the ceiling". Up-front max $783,478 < $800,000 budget: consistent. 100% and 25 days match Table 2.
EXPECT: A sentence splitting the 13.6% into its causes, or the cobot/AMR explanation; then a figure of cost distributions.

### Piece 30 — ### 6.4 The price of a late day
GOT: Varying psi for the humanoid gives three regimes (in sample, on the 100 solve scenarios): below $100 the cheapest plan, ~88 days late; from $100 to $279, $51,000 more up front cuts lateness to 26 days; at $730 and above, paying the ceiling C is cheaper than speed, so the cheapest plan comes back and runs 99 days late.
STUCK: What happens between $279 and $730? The text names three regimes with ranges "<100", "100 to 279", ">=730" and leaves a hole. I guess the middle regime continues up to about $730. "in sample" - defined in the bracket (on the 100 scenarios of the solve) - good. Why 99 days late in the last regime but 88 in the first if it is "the cheapest plan" both times? The words "with nothing expedited" hint that in the first regime some expediting is still done; I had to guess.
JUMP: Figure G.1 is in the appendix; the three regimes would be easier to see in a picture here.
CHECK: 26 days late here vs 25 days in Table 2 and piece 29 - I take the difference as in-sample (100) vs the 5,000 scenarios; the bracket covers it but a reader may trip. At psi = $730, C is reached after 150,000/7,300 = about 20.5 days, so "paying the ceiling is cheaper" is plausible.
EXPECT: Discussion / limitations / conclusion.

### Piece 31 — ## 7 Limitations
GOT: Four limitations: (1) guessed inputs - the humanoid result flips if C is 10% instead of 15% of sale value; (2) the three model differences are not separated; (3) no backup supplier, so ~14% of AMR and ~35% of cobot scenarios are late whatever psi; sampled delays are capped, and the premium that cap would imply (0.2-0.7% of cost) is not charged; (4) the 100-humanoid order has an SAA gap of 1.8% (> 1% target), and humanoid/AMR gaps are estimates.
STUCK: "Sampled delays are capped as if a late part were bought elsewhere, at a premium that is not charged" - first mention of any cap on delays. I guess: when a sampled delay is extremely long, it is cut off at some maximum, reasoning that the buyer would then buy the part from someone else; the extra price of doing so is ignored. This needed two readings. "humanoid and AMR gaps are estimates, not proofs" - guess: the lower bound is statistical (from samples), whereas the cobot, solved in extensive form, has a proven bound? Not clear to me what is "proven" for the cobot.
JUMP: "(Section 4)" for the three differences - yes, piece 18. The "One comparison" bullet is the answer to my question at piece 29 (how much of 13.6% is due to the budget rule): the paper says it cannot tell. Honest, but it is the main result, so I would have wanted this stated next to Table 2.
CHECK: AMR "about 14 of 100" matches Model 2's AMR "Scenarios late 14.1%" in Table 2. Cobot 35 of 100 vs 50.5% late in Table 2 - not a contradiction (35% unavoidable, rest chosen). "99 days late" matches piece 30. SAA gaps "at most 0.24%" (piece 21) were for the orders of ten; the 1.8% is the order of 100 - consistent.
EXPECT: Conclusion.

### Piece 32 — ## 8 Conclusion
GOT: Conclusion: Model 1 gives the cheapest nominal plan and shows speed is costly (up to +36% for the humanoid). On the same scenarios its plans cost 0.7-13.6% more than Model 2's, most where it pays for speed that is not delivered. The gap is between the models as built and inputs are partly guessed, so the figures describe the method.
STUCK: none
JUMP: The conclusion does not mention the fact I found most striking: Model 2's humanoid plan is late in every scenario and wins by accepting lateness under a stricter budget rule. "pays for speed that the scenarios do not deliver" tells Model 1's half only.
CHECK: All numbers agree with the abstract, Key Results and Table 2.
EXPECT: Comprehension check, then references and appendices.

### Piece 33 — [END OF THE MAIN BODY — a pause before the references and the appendix
COMPREHENSION CHECK (from memory)

Q1 (confident). A Bay Area robot manufacturer decides, for an order of N robots, which supplier makes each part, how much to buy at which price tier, and by which lane and mode each shipment travels; it minimizes total landed cost (parts, setups, freight, tariffs, customs fees, insurance, capital in transit) - in Model 2 the expected cost including expediting and late charges.

Q2 (confident). One complete set of day-0 choices: a supplier for each part (used turnkey or consigned), the quantity and price tier, and a lane and transport mode for every shipment. In Model 2 it also includes, per import, whether the shipment is to clear customs before a scheduled duty rise (unsure about that last piece).

Q3 (confident). Because parts are made in parallel by different suppliers and joined in an assembly tree; a step starts when its slowest input arrives, so the ready day is the longest chain of making + transit (the critical path), not the sum.

Q4 (confident). It meets day 144 only under nominal conditions (today's tariffs, scheduled transit days, quoted lead times), ready on day 142.5, 1.5 days of slack. Nominal values are the fast end of what actually happens (e.g. the 33.5-day sea leg is exceeded by 79% of voyages), so when real delays are sampled the plan is late in 86% of the 5,000 scenarios.

Q5 (confident on the measure, unsure on the full why). Measure: expected total cost over the same 5,000 scenarios, including expediting, late cost and new duties: $772,404 vs $877,268, i.e. Model 1 is 13.6% dearer. Why: Model 2 buys cheaper (slower) suppliers, stays inside the $800,000 budget in every tariff state, and pays the per-day late charge (25 days on average, less than half the ceiling) instead of paying for speed that would be lost anyway. The paper also says no plan that fits the budget in all six tariff states can be on time, so the lateness is partly forced. "Better" is in cost only; it is not better in punctuality.

Q6. 13.6% (confident): extra expected cost of Model 1's humanoid plan over Model 2's on the same 5,000 scenarios. 36% (confident): extra cost of Model 1's fastest humanoid plan (ready day 87.5) over its cheapest (day 200, $640,732), with no deadline or budget. 42% (confident): share of the 6,023 input values that are "simulated best guesses". $150,000 (confident): the ceiling C on the late cost for ten humanoids = 15% of the order's sale value (10 x $100,000), the point where a customer could cancel.

Q7 (confident). Not a clean one, and the paper says so: Model 1's plan differs from Model 2's in three ways at once (plans on nominal conditions, hard deadline instead of a late charge, budget checked at today's duties only), and the experiments do not separate them; the scenarios also come from the same generator Model 2 optimizes over, so Model 2 is expected to win. The paper says the gap measures "the two models as built, not uncertainty alone".

Q8 (unsure). It wants me to conclude that a plan made for nominal conditions pays for speed it does not get, and that a stochastic model that prices lateness finds a cheaper plan - 0.7-13.6% cheaper - while the numbers illustrate the method, not real costs. I believe the direction and the mechanism. What most weakens my trust: the headline 13.6% rests on the late-cost rule (psi and above all the ceiling C, which are judgment: at 10% instead of 15% the humanoid plan flips) and on a different deadline/budget treatment, so I cannot tell how much of it is "uncertainty".

Q9. (1) "exact cut" / how a Benders cut actually corrects an "underestimate" - what is being underestimated by what. (2) "statistical lower bound" - why ten further samples give a LOWER bound. (3) "project-crashing LP". (4) the customs-before-a-duty-increase decision - is it a promise, and who pays when it fails. (5) "delays are capped as if a late part were bought elsewhere".

Q10. The first paragraph of Section 4 ("Two stages"), specifically "The plan's up-front cost is averaged exactly over the six tariff states, and the budget must hold in each ... For each import the plan also states whether the shipment is to clear customs before a duty increase". It introduces tariff states, scenarios, expediting, two different kinds of averaging and the customs-date decision in one paragraph, and the figure beside it uses psi, C and "recourse" before the text does. Second: the Solution method paragraph. Third, a different kind of effort: Table 2's "100%" late for Model 2, which nothing had prepared me for.

### Piece 34 — [Page 5 begins the back matter]
GOT: 13 references: industry articles on humanoid cost, the US rule, tariff schedule and tariff news, freight and supplier reliability indices, three contract/damages sources, and two stochastic-programming sources.
STUCK: [3] "Federal Communications Commission ... as summarized in the humanoid robot import guide ... theresarobotforthat.com" - a robot import rule from the FCC surprised me, and it is cited through a third-party summary. [7] Freightos Baltic Index is described as a "container pricing index", but it was cited in Section 4 for transit DAYS.
JUMP: No textbook or paper reference for Benders decomposition or SAA themselves; [12] is a conference talk and [13] a survey. A newcomer like me has nowhere to go to learn the two methods the paper relies on. No reference for the course models either (fine for a course report).
CHECK: [7] pricing index vs its use for transit times in piece 16.
EXPECT: Appendix A, the glossary.

### Piece 35 — ## Appendix A: Glossary
GOT: A glossary of 22 terms. Useful new clarity: "Customs entry" (the goods of one supplier site arriving by one mode; duty at the rate on the day it clears), "A shipping option is a lane used for one part", "Lead time ... A supplier delay is the days beyond it", "Recourse", "Project crashing".
STUCK: "Benders decomposition ... whenever the plan underestimates that scenario's cost" - same wording as the main text, same gap (what holds the estimate). "Robust (Gamma)" and "WS" - not used anywhere in the main body; I assume they appear in later appendices. "Section 301, 232" - also not in the main body (only "robotics 232" in Table E.2).
JUMP: Terms the main body uses that are NOT here: "plan", "recipe", "price tier (pilot/volume)", "expedite", "cut", "ready day", "critical path", "tariff"/"duty" (used interchangeably), "US-content rule", "module", "disruption event", "generator", "order", "priced" (as "evaluated"), "optimality gap", "up-front cost". "Customs entry" would have rescued me at piece 14 (the customs sentence), but the main text never uses the term "customs entry" so I would not have known to look it up.
CHECK: Glossary "Scenario" = tariff state + transit days + supplier delay + disruption events; Section 4's bullet list = tariff state, transit days, supplier delays, expediting prices. A third variant of the list. Glossary "Landed cost" lists the same seven items as Section 2 - consistent.
EXPECT: Appendix B, the 13 factors left out.

### Piece 36 — ## Appendix B: Factor screening
GOT: 22 candidate factors: 3 required (tariffs, US-content, import costs), 2 added in Model 1 (volume discounts, minimum orders), 4 in Model 2 (the four uncertainties), 9 left for future work (e.g. Mexico's duties on Chinese inputs, UFLPA), 4 excluded (trade zones/drawback, income tax/transfer pricing, carbon reporting, political/IP risk).
STUCK: "duty drawback" - guess: a refund of duty when goods are re-exported. "transfer pricing" - guess only. "they do not lower Section 232 or 301 duties" - understood with the glossary entry I just read.
JUMP: "Section 232 or 301" used here; a reader who skipped the glossary would not know them.
CHECK: 3 + 2 + 4 + 9 + 4 = 22 and 9 + 4 = 13 "candidate factors left out" (piece 8): consistent. The four Model 2 sources match Section 2 exactly.
EXPECT: Appendix C, Model 1 in full, with Figure C.1.

### Piece 37 — ## Appendix C: Model 1: full formulation
GOT: Setup for the full model: one order of N robots of one type; day 0 = all orders placed; a "choice" i = a supplier site + a way of using it (turnkey or consigned); the plant's own steps are consigned choices; an "option" a=(i,j,m) ships choice i's part to consigned choice j by mode m. Constraints (C1)-(C22) across both models.
STUCK: none really; this is clearer than the main text. "as in the published code" - no link given here.
JUMP: New name: "choice". In the main text, eq. (1) said "t_j is the day part j is ready" and "m_j the days needed to make part j"; here i and j are choices (supplier site + turnkey/consigned), not parts. That answers my doubt at piece 12 (why m_j is indexed by part), but it means the main text simplified i, j to "part" without saying so.
CHECK: Main text eq. (1) indices = parts; Appendix C indices = choices. Not wrong, but two meanings for the same letters.
EXPECT: Sets, parameters, variables, then objective and constraints.

### Piece 38 — TABLE C.1. Sets of Model 1
GOT: Sets: choices K (turnkey K^T, consigned K^C, final assembly r), part made by a choice p(i) and inputs C(p) of a part, price tiers T_i, options A with subsets (into j carrying input c, out of i, imports, border-crossing), customs entries E with their options A_k.
STUCK: "A^imp: imports into the US; A^x: options that cross a border" - the difference: I guess A^x also includes e.g. China-to-Vietnam shipments. "Customs entries k (one supplier site, one mode, into the plant)" - only into the plant, so imports into a US turnkey supplier are not entries? Guess: turnkey suppliers handle their own.
JUMP: C is used for the ceiling in the main text and here as script C(p) for the inputs of a part, and "C" as superscript for consigned. Distinguishable by font, but three C's.
CHECK: none
EXPECT: Parameters table.

### Piece 39 — TABLE C.2. Parameters of Model 1
GOT: Parameters: N, D, B; recipe coefficients b_pc; tier bounds (first tier start = minimum order); capacity; unit cost per tier; setup charge; per-unit shipping cost lambda_a; lead time Q_i (turnkey), make time m_j (consigned), transit tau_a; customs value, duty rate; fixed entry charges; fee and bond rates; US-made flag u_i and floor alpha = 65%; horizon H and M_a.
STUCK: "drayage" - unknown word; guess: trucking a container from the port. "customs bond" - guess: a guarantee paid to customs. "each with a minimum F-underbar" - one common minimum for both the fee and the bond? "Horizon" H - still not given a value or a definition (longest allowed plan length?).
JUMP: Here lead time Q_i belongs to turnkey choices and make time m_j to consigned choices - two different quantities. In the main text (piece 12) I took m_j to be "the lead time"; the main text never said that a quoted lead time applies to turnkey suppliers and a make time to consigned steps. "lambda_a ... defined under the objective" - forward reference, acceptable.
CHECK: alpha = 65% matches Section 2. M_a formula matches eq. (1) text.
EXPECT: Variables table.

### Piece 40 — **Decision variables.** $q_i\ge0$: units bought from choice $i$, of wh
GOT: Variables: q_i (units from choice i) split into q_it by tier, sigma_it (tier applies), z_i (choice used), x_a (units shipped), y_a (option used), t_i in [0,H] (ready day), delta_k (customs entry used), c^mpf_k and c^bond_k (fee and bond on entry k).
STUCK: "c^mpf" - "mpf" not spelled out; guess: merchandise processing fee. 
JUMP: The letter t is both the tier index (q_it, sigma_it) and the ready-day variable (t_i). I noticed and coped, but q_it next to t_i is awkward. Quantities are continuous (q_i >= 0, x_a >= 0) though parts are whole units - not commented on.
CHECK: y_a and t_i match eq. (1) in the main text.
EXPECT: Objective.

### Piece 41 — **Objective: total landed cost.** 
GOT: Objective = making cost by tier + setup charges + per-unit shipping cost + per-entry charges. lambda_a = freight (per kg x weight) + duty and harbor fee on imports (harbor fee by sea only) x customs value + insurance across borders + 15%/year carrying cost on transit days.
STUCK: none; the underbraces make this easy to read. "harbor fee" is new (not in the landed-cost list of Section 2, which said "customs fees").
JUMP: f_a, w_c, eta, iota, rho are defined right under the formula though they were not in Table C.2 - fine. "c" here is the part carried (while c^mpf is a cost) - minor.
CHECK: Seven landed-cost items of Section 2 (parts, setup, freight, tariffs, customs fees, insurance, capital in transit) are all visible. Consistent.
EXPECT: Constraints C1 onward.

### Piece 42 — **Flow and recipe**  (minimum-cost flow, product–resource recipes).
GOT: C1: final assembly makes exactly N. C2: everything a choice makes is shipped out. C3: each consigned choice receives at least recipe amount of every input; surplus = spares, bought only when a price break makes a larger order cheaper.
STUCK: none. The sentence after the equations explains each row in order - this format works well.
JUMP: This explains "a supplier may receive spare units" from Table 1 (piece 10), which I could not follow there.
CHECK: none
EXPECT: Supplier-choice and tier constraints.

### Piece 43 — **Linking and logic**  (big-M linking, binary logic).
GOT: C4: ship only on a used option (capacity as M). C5/C5b: an option needs both end choices in use. C6/C6b: buy nothing from an unused choice, at least a token amount from a used one. C7: a site is turnkey or consigned, not both. C8: each input of each consigned choice comes by exactly one option (one supplier, one mode).
STUCK: "a token amount q-underbar_i" - not in the parameter table; why a token amount is needed (to stop z_i = 1 with q_i = 0?) is not said.
JUMP: Numbering "C5, C5b", "C6b, C6" - the b-suffixes and reversed order look like internal code labels.
CHECK: C8 is "one supplier per input of each consigned choice", which is what Table 1 said ("One supplier per input"). The main text (Section 2) said "one supplier for each part". These differ: the same part needed by two different consigned choices could come from two suppliers - which would explain the AMR's "two consigned circuit-board suppliers" only if they make different boards. Wording in Section 2 is looser than the model.
EXPECT: Price tiers and customs fee constraints.

### Piece 44 — **Timing**  (precedence constraints, switched by big-M).
GOT: C9: a turnkey part is ready after its quoted lead time. C10: the precedence row of eq. (1). C12: final assembly ready by the deadline D. Then a repeat of the assembly-tree / critical-path explanation, a remark that no subtour can arise since the recipe has no cycles, and notes on in-plant steps and raw materials; (C11) is unused.
STUCK: "Steps in the buyer's own plant run one after another: each step's make time covers its whole batch, and (C10) makes final assembly wait for every module." If the plant's steps (arms, legs, torso, head) run one after another, their times should ADD, but (C10) only takes the max over inputs. I guess it means: within one step the N units are made one after another (so make time covers the batch), while different modules are still built in parallel. As written it seems to contradict "parallel inputs do not add up" two sentences earlier.
JUMP: "the number (C11), reserved for them in the code, is not used" - an internal bookkeeping fact; a reader does not need it. Much of this paragraph repeats Section 3 nearly word for word (tree not route, slowest input, critical path, MTZ) - fine for an appendix reader who skipped, a little long for one who did not.
CHECK: C10 is identical to eq. (1). C9 confirms: lead time Q for turnkey, make time m for consigned (see my note at piece 39).
EXPECT: Tier, budget, customs fee, US-content constraints.

### Piece 45 — **Budget and import fees**  (knapsack row, fixed charges).
GOT: C13: total cost Z <= budget B (since Z is also the objective, it can only make Model 1 infeasible; it matters in Model 2 where it must hold in every tariff state). C14: any import on an entry opens that entry and pays its fixed charge once. C15/C16: processing fee and bond = max(rate x value, minimum), modelled with two lower bounds each.
STUCK: none. "exact because the cost is minimized" - I follow: the variable sinks to the larger of the two bounds.
JUMP: The remark that the budget row "can only make Model 1 infeasible" is an important insight for understanding the comparison (the budget does nothing in Model 1 but bites in Model 2). It is only here in the appendix; in the main body I had to discover the budget's role at piece 29.
CHECK: Table C.2 said mu and beta each have "a minimum F-underbar"; here there are two separate minima F^mpf and F^bond. Tiny notation mismatch.
EXPECT: Price tiers and the US-content row.

### Piece 46 — **US content**  (humanoid and AMR only).
GOT: C17: among the choices that feed final assembly (set L), the US-made value must be at least 65% of total value. Checked at module level; never binds because the plant builds the modules.
STUCK: "V_it their value per unit" - not in the parameter table; is it the price kappa_it, or the customs value V-hat_i? Guess: the module's cost.
JUMP: Script L for a set, while L_it was the start of a price tier in Table C.2.
CHECK: Agrees with Section 3 ("did not bind in any case solved"). The rule being checked only on top-level modules built in the buyer's own US plant makes it trivially satisfied - then it is odd that the abstract lists it among three headline constraints.
EXPECT: Price tier constraints.

### Piece 47 — **Price tiers**  (fixed charges and tiered prices).
GOT: C18-C20: quantity is split over tiers, exactly one tier is active per used choice, the quantity must lie in that tier's range, and all units pay that tier's price (all-units discount). Minimum order = start of tier 1.
STUCK: none. "all-units discount" is explained in the same sentence.
JUMP: This settles a question from Section 2: the plan does not freely "choose" a price tier; the quantity determines it. The main text's "the quantity bought and its price tier (pilot or volume price)" made the tier sound like a separate decision. Combined with C3's spares, I now see a plan can deliberately over-buy to reach a cheaper tier.
CHECK: If (C6b) forces a token amount and tier 1 starts at the minimum order, C6b seems redundant - not a reading problem.
EXPECT: How the tie-break (earliest ready day) is done; model size; then Figure C.1.

### Piece 48 — **Ties and the optimality gap.** Among plans of equal cost, the model 
GOT: Tie-break by three solves: min Z; min t_r with Z fixed at optimum; min Z again with t_r fixed. Zero optimality gap is used because Gurobi's default gap accepted a humanoid plan $39 dearer but ready 53 days later.
STUCK: Why the third solve (min Z again with t_r held)? If Z was already held at its optimum in step two, Z cannot improve. Guess: a numerical clean-up. Not explained.
JUMP: none. The $39 / 53 days example is a vivid justification - good.
CHECK: Consistent with Section 3's one-line version.
EXPECT: Figure C.1.

### Piece 49 — FIGURE C.1. Caption: **Model 1 is assembled from course models, one pe
GOT: A vertical chain: Input suppliers -> Part supplier (turnkey or consigned) -> Ready day -> Lane and mode -> Robot plant, with an orange course-model label beside each (Flow + recipe L19, L3; One supplier per part L8; Price tiers + setups L10; MTZ ready day L20; Big-M link L10; Deadline L20, budget L8) and "The whole plan: Duality, Phase I".
STUCK: The chain mixes kinds of things: two boxes are places (suppliers, plant), one is a quantity ("Ready day") and one a decision ("Lane and mode"), yet arrows join them as if goods flowed through "Ready day". I read it as a list of model steps rather than a supply chain. 
JUMP: none; it is readable alone after Table 1. It would have helped me in Section 3 more than here, after the full formulation.
CHECK: Label "One supplier per part" vs Table 1 "One supplier per input" (and C8 is per input). "sea, air or truck" omits rail, which Section 2 and Table C.1 list. "Deadline L20" - Table 1 did not list the deadline as a separate item. All lecture numbers agree with Table 1.
EXPECT: Appendix D, Model 2 in full.

### Piece 50 — ## Appendix D: Model 2: full formulation
GOT: Model 2 = Model 1's network + two stages. S = 100 scenarios; each has a tariff state xi(omega) with probability P_xi; a scenario's weight is P_xi divided by the number of sampled scenarios in that state. A scenario fixes transit days per option, turnkey lead times (quoted + delay) and what expediting can buy back and at what price.
STUCK: "scenarios are drawn in proportion to these probabilities, and scenario omega has weight p_omega = P_xi(omega)/|Omega_xi(omega)|" - I worked it out: scenarios are grouped by tariff state, each group's weights sum to the state's probability. Omega_xi (the scenarios in state xi) is not defined in words.
JUMP: Only turnkey lead times Q are random; consigned make times m_j (including the plant's own steps) seem fixed - not stated either way. "($S=100$ for the plan)" - terse; I read it as "100 scenarios when solving for the plan".
CHECK: Matches piece 17 (100 scenarios) and piece 14 ("averaged exactly over the six tariff states" - this weighting is what makes it exact, I now see).
EXPECT: First-stage variables including the customs-date binary and the ceiling binary; then second-stage LP.

### Piece 51 — **First-stage variables**  (decided on day 0, before the scenario is k
GOT: First stage = Model 1's variables without ready days, plus: w_kn (entry k promises to clear before new duty n starts), V^new_kn (customs value of entry k exposed to new duty n), c^bond per tariff state, and z^c_omega (scenario omega pays the ceiling) - indexed by scenario but solved with the plan.
STUCK: "V^new_kn: the customs value of entry k exposed to new duty n" - guess: zero if the entry promised to clear early, else the entry's full value. "new duty n" - n indexes the dated duty increases of a tariff state, I assume; not said.
JUMP: "promises to clear before new duty n starts" - the word "promises" is what I missed at piece 14 (main text: "states whether the shipment is to clear customs"). This confirms my guess there. "Why this structure" is referred to by a quoted heading not yet seen.
CHECK: Matches the main text's statement that the ceiling binary is "solved together with the plan".
EXPECT: Second-stage variables.

### Piece 52 — **Second-stage variables**  (one copy per scenario): $t_{i\omega}$, re
GOT: Per-scenario variables: ready days t_i,omega; days bought back e_as,omega on option a by expediting segment s (three ways); days late l_omega; days l^p by which entry k misses its promise for duty n.
STUCK: "days by which entry k misses its promise" - so a promise CAN be missed. Then what does it cost - the new duty, or a per-day penalty? I expect the objective to tell me.
JUMP: "segment s" - "segment" for "way to expedite" is new; s (segment) next to S (number of scenarios) and "sites s" in C7.
CHECK: Three ways to expedite matches Section 4 and Figure 1.
EXPECT: Objective of Model 2.

### Piece 53 — **Objective: expected cost.** 
GOT: Objective = sum over tariff states of P_xi * Z_xi (plan cost in that state = Model 1 cost base + that state's bond + new duties on exposed value) + sum over scenarios of p_omega * (C z^c + Q_omega), where Q_omega is the LP value: expediting + psi N l + a very high price psi^p on missed customs promises. In sample, promises are never missed; on fresh scenarios a missed promise simply pays the new duty.
STUCK: "(0 if the state does not hold it)" - guess: zero if that duty increase is not part of tariff state xi. "Together with z^c_omega, the late cost of a scenario is min(psi N l, C)" - the objective has C z^c + psi N l; for this to be a min, l must be released from counting when z^c = 1. The constraint that does this has not appeared yet, so I take it on trust for now.
JUMP: Script Q_omega (scenario cost) vs Q_i (quoted lead time) - same letter, different font. "with the capital in transit priced at each option's mean transit days" - so Model 2's base cost is not exactly Model 1's objective (mean instead of scheduled days); a small fourth difference between the models that the main text's "three ways" does not list.
CHECK: The customs promise is finally fully explained here: a day-0 binary; kept in every training scenario by a huge penalty; if missed out of sample, the new duty is paid. This matches my guess at piece 14, and the main-text sentence ("one that clears in time avoids the new duty, and one that arrives late pays it") is correct but far too compressed. psi = $279 matches.
EXPECT: Constraints of Model 2 (C21, C22 ...).

### Piece 54 — **First-stage constraints.** Model 1's (C1)–(C8), (C14), (C15), (C17) 
GOT: First-stage constraints: Model 1's flow, linking, fee, US-content and tier rows unchanged; timing moves to the second stage; budget (C13') and bond (C16') hold in every tariff state; (C21) only a used entry can promise; (C22) the entry's full value is exposed to a new duty unless it promised (big-M with V-bar_k).
STUCK: none. C22 is a clean big-M row and the sentence under it says what it does.
JUMP: none
CHECK: My guess for V^new at piece 51 was right. (C13') confirms the main-text claim that the budget holds in each tariff state.
EXPECT: Second-stage constraints: timing with expediting, lateness, promises, and the link between l and z^c.

### Piece 55 — **Second-stage constraints,**  in each scenario $\omega$, with tariff 
GOT: Per scenario: S1/S2 = Model 1's timing rows with the scenario's lead times and transit days minus days bought back; S3 limits each expediting segment and requires a used option; S4 defines days late, switched off when the scenario pays the ceiling; S5 makes a promised entry arrive before the duty's start day (misses priced by psi^p); S6 keeps expediting spend within what is left of the budget in that tariff state. The three segments are a rush customs filing (up to 1.5 days, sea), a premium service on the same mode, and a switch to the fastest mode (only for delays known before departure).
STUCK: "the switch can buy back only delays known before departure, such as a cancelled sailing" - I follow the idea; how the model knows which delays are "known before departure" is not shown (I guess it is inside e-bar). "T^eff" - guess: effective date of duty n.
JUMP: (S4): with z^c = 1 the right side is t_r - H <= 0, so l can be 0 - that is the missing link for min(psi N l, C) I noted at piece 53. Good. (S6) says expediting is paid within the budget: the main text said "the budget must hold in each [tariff state]" for the up-front cost but never said the budget also limits expediting (and evidently does not limit late cost). That would have answered my question at Table 2 about what the budget covers.
CHECK: "a faster mode" (Section 4) vs "the fastest mode" here. Rush filing "on sea imports" only, while Model 2's humanoid plan has no sea imports - no conflict. Constraint labels: the appendix intro promised numbering (C1)-(C22) across both models; the second stage uses (S1)-(S6) - harmless.
EXPECT: "Why this structure" and the Benders details.

### Piece 56 — **Why this structure.** With the plan fixed, each scenario's problem i
GOT: Reasons for the structure: with the plan fixed each scenario is an LP (project crashing), so its dual gives a Benders cut; the ceiling switch is put in the first stage to keep scenarios LPs; every scenario is always feasible (no expediting, ready days from the longest chain, budget row S6 has non-negative right side), so only "optimality cuts" are needed.
STUCK: "an exact Benders cut" and "optimality cuts" - still no statement of what a cut is: an inequality on which variable? I guess: the first stage carries a variable for each scenario's cost, and the cut says "that variable >= (dual-based linear function of the plan)". "optimality cuts" as opposed to what - feasibility cuts, I suppose; not named.
JUMP: Assumes the reader knows the two kinds of Benders cut.
CHECK: Consistent with pieces 15 and 17.
EXPECT: How the model is solved in more detail; SAA bounds.

### Piece 57 — **Solution accuracy.** SAA bounds the plan's distance from the optimum
GOT: SAA accuracy: lower bound = average of the optima of M = 10 samples of S = 100 scenarios each; upper bound = average cost of the chosen plan x-hat on S' = 5,000 fresh scenarios. x-hat is the best of the 10 plans, chosen on one fresh set and priced on another.
STUCK: Why the average of sample optima is a LOWER bound on the true optimal cost is asserted, not explained (I guess: optimizing on a small sample is over-optimistic on average). One clause would do.
JUMP: Letters reused: M = 10 samples here vs M_a big-M; m = sample index here vs m = mode in a=(i,j,m) vs m_j make time.
CHECK: Section 4 said "the model is solved on 100 sampled scenarios and its plan is priced on 5,000 fresh ones. Ten further samples give a statistical lower bound". Here the reported plan is "the best of the M plans" from the ten samples, selected on a separate fresh set. So is it one solve plus ten further (11), or ten solves with the best taken? The two descriptions do not quite match.
EXPECT: Table of model sizes or the algorithm; then Appendix E data.

### Piece 58 — TABLE D.1. How Model 2 differs from Model 1
GOT: A side-by-side of the two models: future (nominal vs sampled), deadline (hard vs charged per day up to a ceiling), budget (today's duties vs every tariff state), per-scenario decisions (none vs ready days, expediting, days late), size (3,100-5,100 variables vs 11,800-18,500 master / 152,000 extensive form) and solve time (under half a second vs 16-224 s plus 6-42 min of SAA checks).
STUCK: "Benders master" - "master" is new; I take it to be the plan-only problem ("first stage alone").
JUMP: This table is the clearest statement in the paper of the three differences. It would have helped a great deal in the main body next to "How plans are compared" (piece 18), before Table 2.
CHECK: First three rows = the "three ways" of Section 4. 152,000 matches piece 17.
EXPECT: Appendix E, data.

### Piece 59 — TABLE D.2. Algorithm families considered for Model 2: 14 in all, group
GOT: Methods considered for Model 2 and why SAA + branch-and-Benders-cut was chosen; extensive form is the check and the fallback (cobot, humanoid 100); progressive hedging, robust optimization, chance constraints and metaheuristics/LLM methods are dismissed with one-line reasons.
STUCK: "allowing one slip puts every lane at its worst" - could not parse; guess: with a robust budget of one deviation, the worst case effectively delays everything on the critical path. "about 344,000 samples" - no idea where it comes from. "43% formulation accuracy" - guess: LLMs write a correct model 43% of the time.
JUMP: "14 in all, grouped" - six rows are shown. Most of these method names (progressive hedging, chance constraints, distributionally robust) are unknown to me; as a "considered and rejected" table that is acceptable. "branch-and-Benders-cut" is the name for what the main text called "added inside one branch-and-bound tree".
CHECK: Section 4 said only the cobot is solved in extensive form; here also "humanoid 100" - not a conflict since Section 4 was about orders of ten.
EXPECT: Appendix E, data.

### Piece 60 — **An earlier late cost.** An earlier version of the late cost rose 65%
GOT: An earlier late cost grew 65% per day (day k cost psi * 1.65^(k-1)); it gave absurd costs ($191.1M +/- $10.8M) and SAA gaps of 33-56%, so it was replaced by the linear cost with a ceiling.
STUCK: none. "k" here is a day, while k is a customs entry elsewhere.
JUMP: This is a piece of project history. It explains why the ceiling exists but a reader of the final paper could live without it; it also slightly undermines confidence (the late-cost form was changed after seeing results).
CHECK: none
EXPECT: Appendix E.

### Piece 61 — ## Appendix E: Data
GOT: The data were compiled by an AI assistant (Claude) from 1,038 sources, each recorded with the value it supports; disagreements are resolved toward the better-documented value; scripts flag outliers and inconsistent tables.
STUCK: none
JUMP: none
CHECK: 1,038 matches Section 5.
EXPECT: Table E.1 and Figure E.1 on the labels.

### Piece 62 — FIGURE E.1. Caption: **Tariffs and prices are mostly sourced; best gue
GOT: Stacked bars for eleven kinds of input showing the share sourced / derived / best guess, sorted from tariff and fee rates (3% guessed) to setup charges (97%) and own-plant hours (100%); all values together 42%.
STUCK: none; readable alone. In the image the right-hand percentage column looks cut at the edge (the "%" signs touch or pass the border).
JUMP: "Recipe quantities 63%" guessed - the bill of materials itself is mostly a best guess; that is a bigger caveat than the main text's examples (setup charges) suggest. "Own-plant hours" - a kind of input the main text never mentioned.
CHECK: 42% matches. Caption says the eleven kinds hold 3,272 of the 6,023 values, yet the top bar is "All 6,023 values" - fine, it is labelled.
EXPECT: Table E.1.

### Piece 63 — TABLE E.1. Input values by kind and label
GOT: Counts behind Figure E.1: per kind of value, how many are sourced / derived / best guess and the best-guess share; "Other fields" (locations, weights, grades, quote terms) hold 2,751 values; totals 2,434 / 1,069 / 2,520 = 6,023.
STUCK: none
JUMP: none
CHECK: I added the columns: sourced 1,133 + 1,301 = 2,434; derived 685 + 384 = 1,069; best guess 1,454 + 1,066 = 2,520; total 6,023; eleven kinds = 3,272 as the Figure E.1 caption says. Shares 40% / 18% / 42% agree with Section 5. All consistent.
EXPECT: Scenario data: Figure E.2 and Table E.2.

### Piece 64 — TABLE E.2. Tariff states: extra duty, in percentage points over today'
GOT: The six tariff states with probabilities and the extra duty (percentage points over today's rate, with start days) on Chinese motion parts and Chinese chips. (I had already flipped to this at piece 16.)
STUCK: W0 "quiet" and W1 "China deal" have identical entries (0, 0): what separates them? W4 "+27.5" and "+90" have no start day - from day 0? "then +25 from day 210" (W3) and "then +50 from day 180" (W5): is that a further +25/+50 on top, or a rise TO +25/+50? W2 says "+25 more", which suggests the others are different. "robotics 232" needs the glossary (Section 232).
JUMP: "China motion parts" - "motion parts" is new (actuators, motors?). Only Chinese goods change; fine.
CHECK: Probabilities sum to 100%. With the base-case duty rise at day 112 and the humanoid deadline at day 144, I now understand why Model 2 schedules entries to clear "before a duty increase" (piece 29) - the main text never mentioned day 112.
EXPECT: Figure E.2, the sea-voyage distribution.

### Piece 65 — The Section 301 rates and their day 112 are sourced; the other rates, 
GOT: Of Table E.2, only the Section 301 rates and their start on day 112 are sourced; all other rates, days and the probabilities are best guesses.
STUCK: "The Section 301 rates" - the table does not say which entries are Section 301; I guess the "+7.5 from day 112" and "+10 from day 112".
JUMP: The table has no column or mark identifying Section 301 vs 232 entries.
CHECK: Agrees with Section 5 ("tariff-state probabilities" rest on judgment).
EXPECT: Figure E.2.

### Piece 66 — FIGURE E.2. Caption: **Model 1 plans on a fast crossing: 79% of China–
GOT: A one-row distribution of China-US sea transit days: grey band P10 = 32 to P90 = 46, median 37, whisker to P99 = 56.5. Model 1's planned 33.5 days sits at P21, so 79% of voyages are slower. A dashed line marks "its bad case 47.5 (P93)".
STUCK: "its bad case 47.5 (P93)" - not explained in the caption or anywhere I have read. The glossary's "Robust (Gamma)" mentions lanes that "hit their bad case", so I guess each lane has a nominal and a "bad case" duration for some robust variant; here it is an unexplained extra mark.
JUMP: The axis has no label (days) but the caption says "Days in transit". P10/P90/P99 notation is in the glossary.
CHECK: P21 <-> "79% of voyages exceed" (piece 28): consistent. 32-46 days between P10 and P90 matches Section 4. 33.5 matches Figure 2's legend.
EXPECT: More on how delays and events are sampled, and the delay cap mentioned in Limitations.

### Piece 67 — **Delay caps.** Each supplier's delay is capped at 1.5 times its quote
GOT: Supplier delays are capped at 1.5x the quoted lead time (within a floor and a maximum by part family); lane delays at median + 60 days by sea / 14 by air, never below P99. A part hitting its cap is assumed bought elsewhere at a 5-100% premium, which the model does not charge: on the final plans it would be $2,122 / $1,235 / $344 per order, 0.2-0.7% of expected cost.
STUCK: "within a floor and a maximum by part family" - a floor on the cap? Guess: the cap itself is at least some days and at most some days depending on the family. "part family" - new term; guess: electronics, mechanical, etc.
JUMP: This is the explanation the Limitations bullet needed ("Sampled delays are capped as if a late part were bought elsewhere"); here it is clear.
CHECK: $2,122 / $772,404 = 0.27%, $1,235 / $179,818 = 0.69%, $344 / $160,847 = 0.21%: matches "0.2-0.7%" here and in Section 7.
EXPECT: Appendix F: Model 1 extras (Figure F.1, duality, Phase I).

### Piece 68 — ## Appendix F: Model 1 results (orders of 10)
GOT: Step curves of Model 1's extra cost (over the cheapest plan) against the deadline, for the three robots: humanoid from +36% at about day 87 down to 0 at about day 200; AMR from +15% at about day 58 to 0 at about day 142; cobot from +5% at about day 52 to 0 at about day 104.
STUCK: none. Clear on its own; each step = a cheaper plan becoming feasible, as the caption says.
JUMP: This figure is the basis of the experimental setup (how deadlines were chosen) and of a Key Result (36%), yet it is in the appendix. In Section 6.1 I had to imagine it.
CHECK: Humanoid at day 144 reads about +21.5%: matches piece 21. Midpoints: cobot (52 + 104)/2 = 78, AMR (58 + 142)/2 = 100: match the deadlines in Table 2. The step edges near day 142.5 (humanoid) and 61.5 (cobot) match the ready days in Table 2. 36 / 15 / 5% match Section 6.1.
EXPECT: Duality (value of one more robot) and Phase I results promised in Table 1.

### Piece 69 — Table F.1 gives Model 1's cheapest plan, its fastest plan, and the pla
GOT: Table F.1 will give Model 1's cheapest, fastest and at-deadline plans, plus two infeasible requests diagnosed by Phase I (shortfall in days for a 30-day deadline; shortfall in dollars for a budget at 80% of cheapest cost). With binaries fixed, the LP dual prices one more robot at $17,606 / $7,533 / $4,944, far below the average cost per robot because setups and tiers are already paid.
STUCK: "LP duality prices one more robot" - the dual of constraint (C1) q_r = N, I assume; not said which row.
JUMP: none. "request" = an order with its deadline and budget, now clear.
CHECK: Average cost per robot = $778,482 / 10 = $77,848, $172,726 / 10 = $17,273, $157,382 / 10 = $15,738: all match Table 2.
EXPECT: Table F.1.

### Piece 70 — TABLE F.1. Model 1 plans for orders of 10 robots
GOT: Model 1's cheapest plan, fastest plan and at-deadline plan for each robot (cost and ready day), plus the Phase I shortfalls for a 30-day deadline and an 80% budget.
STUCK: none
JUMP: The Phase I rows are simply (fastest ready day - 30) and (20% of cheapest cost) - e.g. 87.5 - 30 = 57.5, 0.2 x $640,732 = $128,146. They show the tool works but tell me nothing I could not subtract myself; a reader may wonder what Phase I added.
CHECK: $870,302 / $640,732 = +35.8% (36%); cobot +5.2%; AMR +14.7% (15%): match Section 6.1. Deadlines = midpoints: (200 + 87.5)/2 = 143.75, (103.5 + 52.5)/2 = 78, (141.5 + 57.5)/2 = 99.5: match. At-deadline costs and ready days match Table 2. All consistent.
EXPECT: Appendix G: Model 2 results, Figure G.1, the 100-robot order.

### Piece 71 — Cost per robot at 1 / 10 / 100 / 1,000 / 10,000 robots: humanoid $158,
GOT: Model 1's cost per robot falls with order size (1 / 10 / 100 / 1,000 / 10,000 robots): humanoid $158,556 -> $30,927; cobot $40,658 -> $8,142; AMR $77,492 -> $5,903.
STUCK: Which plan - cheapest (no deadline)? The values at 10 ($64,073, $16,892, $14,977) equal Table F.1's cheapest plans / 10, so yes, but the sentence does not say.
JUMP: A bare sentence of fifteen numbers with no lead-in and no verb; it reads like a table that lost its frame. It is not referred to from the main text.
CHECK: Values at 10 robots agree with Table F.1.
EXPECT: Appendix G.

### Piece 72 — ## Appendix G: Model 2 results
GOT: Table G.1 will set each Model 2 plan beside Model 1's plan, the foresight (WS) cost and EVPI (both in sample), and a "Robust" comparison model (hard deadline that must hold when at most Gamma lanes or suppliers are at their bad case; with Gamma = 1 no plan is on time). Also: 95% half-widths for Model 1 plan costs, and the 100-humanoid order was solved on 50 scenarios to a 1% solver gap.
STUCK: "so EVPI is not a difference of the upper rows" - I follow only because of the preceding clause (in sample vs fresh). "bad case" - used again without a definition of what a lane's or supplier's bad case is (Figure E.2 showed one: 47.5 days, P93). "The 95% half-widths" - of a confidence interval on the mean over 5,000 scenarios, I assume. "1% solver gap" vs "SAA gap" - two different gaps; guess: the MILP was stopped at 1% optimality gap.
JUMP: The Robust model appears here for the first time as a full comparison (the main text never mentions it; only the glossary and Table D.2 hint). Its key finding - "with Gamma = 1 no plan is on time" - seems to be the evidence behind the main text's "In some scenarios no plan meets the deadline (Appendix G)".
CHECK: Section 4 said plans are solved on 100 scenarios; the 100-robot order uses S = 50 - stated as an exception, fine.
EXPECT: Table G.1.

### Piece 73 — TABLE G.1. Model 2 plans and benchmarks: expected cost on 5,000 fresh 
GOT: For four cases (three orders of 10 and a humanoid order of 100 with deadline 270): Model 2's expected cost with half-width, % late and mean days late; Model 1's plan and its excess (13.6 / 0.7 / 5.3 / 4.3%); the Robust model for Gamma = 0 and 1; in sample: Model 2 optimum, foresight cost, EVPI and its share; and the solver used.
STUCK: "Robust, Gamma = 0 ... none in budget" (humanoid) - a robust plan with zero bad cases should be Model 1's plan, which exists; so the Robust model must also demand the budget in every tariff state. Not said. For the AMR, Robust Gamma = 0 equals Model 1's plan cost exactly ($169,308), for the cobot it is slightly different ($181,151 vs $181,125) - unexplained. The dash under humanoid Gamma = 1 presumably means "not run".
JUMP: The humanoid's in-sample optimum ($781,724) is HIGHER than its cost on fresh scenarios ($772,404); I expected in-sample to look better, not worse. No comment in the text.
CHECK: EVPI rows recompute: 781,724 - 759,269 = 22,455 (2.9%); 4,958 (2.8%); 2,870 (1.8%); 174,254 (3.4%). The main text's "1.8-2.9% ... across the three robots" matches the orders of ten. 4.3% for the order of 100 recomputes. Top block matches Table 2. "Solved by": cobot EF, as Section 4 said. "none in budget" for the humanoid robust plan fits the main text's "No plan that fits the budget in every tariff state is on time even under nominal conditions" (piece 29) - this is evidently where that sentence comes from.
EXPECT: Figure G.1 (the psi sweep) and the ceiling sensitivity.

### Piece 74 — FIGURE G.1. Caption: **A higher late cost first buys speed; once it is
GOT: Mean days late (in sample) against psi on a log axis, in three labelled bands: "Cheapest plan, 88 days late" (points from about $5 to $75), "Buys speed, +$51k, 26 days" (points at about $100, $150 and the base case $279), "Ceiling caps lateness at $150k" (points at about $730, $1,500, $3,000 at 99 days).
STUCK: none; the figure reads well alone and the band labels do the work.
JUMP: There are no points between $279 and about $730, and the shaded middle band ends at about $450 - so where the switch to the ceiling regime actually happens is not known; the band edge looks drawn by eye. This explains the hole I noticed in Section 6.4 ("From $100 to the base value of $279 ... At $730 and above"). Caption says plans up to "$750,000 per robot-day" but the axis stops at $3,000.
CHECK: 88 / 26 / 99 days, $51k and $279 match Section 6.4. $150k matches C.
EXPECT: Text on the ceiling sensitivity (10% vs 15%) and the 100-robot order.

### Piece 75 — Across the same sweep the cobot and AMR plans change their up-front co
GOT: In the psi sweep the cobot and AMR plans barely change (up-front cost within 1.2%). Two cobot runs hit the time limit. Humanoid and AMR plans missed a customs promise in some fresh scenarios, which is why their SAA gaps are "estimates rather than proofs". The 100-humanoid order misses the 1% target because its sample problems stopped at 1% solver gap. Of the always-late scenarios (14 AMR, 35 cobot of 100), only 5 and 10 contain a delay that no in-budget plan avoids.
STUCK: "Of the scenarios that stay late at any price (14 of 100 for the AMR, 35 of 100 for the cobot), only 5 and 10 hold a delay that no plan within budget avoids." If only 5 and 10 are unavoidable, why do the other 9 and 25 stay late "at any price"? Guess: at any psi the ceiling makes it cheaper to stay late in those scenarios than to change the whole plan for them. I could not resolve it. "returned the plan of their proven neighbours" - guess: the same plan as the neighbouring psi values whose solves finished.
JUMP: "so their SAA gaps are estimates rather than proofs" - this is the explanation of the Limitations bullet I could not follow (piece 31). It depends on the customs-promise mechanism, which the main text barely explains.
CHECK: Limitations said "about 14 of 100 AMR and 35 of 100 cobot scenarios stay late however high psi is set" because "a plan holds no second supplier in reserve"; here only 5 and 10 of them are truly unavoidable. The two statements pull in different directions.
EXPECT: Ceiling sensitivity; code/data availability; end.

### Piece 76 — TABLE G.2. SAA bounds on Model 2's optimal cost, with 95% half-widths
GOT: SAA lower and upper bounds with half-widths for the four cases, and the gap's 95% upper end: 0.17%, 0.24%, 0.01% and 2.8%.
STUCK: For all three orders of ten the LOWER bound is larger than the UPPER bound (e.g. humanoid LB $776,314 > UB $772,003). I understand both are statistical estimates so this can happen by noise, but nothing in the text says so, and a reader who knows bounds from LP will stop here. "Gap, 95% upper end" - guess: (UB - LB + both half-widths)/something; not defined.
JUMP: none beyond the above.
CHECK: (1) The upper bounds here ($772,003, $179,941, $160,783, $5,257,980) are not the "Model 2 plan" costs of Table G.1 ($772,404, $179,818, $160,847, $5,210,167), although Appendix D defined UB as the plan's cost on the 5,000 fresh scenarios. Probably a different fresh set, but unexplained; for the order of 100 the difference is about $48,000. (2) Limitations says the 100-humanoid order "has an SAA gap of 1.8%"; this table says 2.8% (95% upper end). (5,257,980 - 5,162,464)/5,257,980 = 1.8%, so 1.8% is the point estimate, while the "at most 0.24%" quoted in Section 6.1 for the orders of ten is the 95% upper end. Two different measures are quoted under one name.
EXPECT: Ceiling sensitivity, code availability, end of paper.

### Piece 77 — In Table G.2, the upper bound of each order of 10 falls below its lowe
GOT: The explanation I wanted: UB below LB is sampling noise, so the gap's upper end is what certifies the plan; the order of 100 has a point gap of 1.8%. The UB is the best of the ten sample plans priced on a second set of 5,000 scenarios, hence the small difference from Table G.1, which prices the plan of the main sample.
STUCK: "the plan of the main sample" vs "the best of the ten sample plans" - so there IS a main sample plus ten further samples (11 solves), and the plan reported in Table 2 is the main sample's plan, while the SAA upper bound is about a possibly different plan (best of ten)? Then the SAA gap certifies a plan that may not be the plan in Table 2. I am not sure I read this right.
JUMP: This paragraph comes after the table; both my STUCK items at piece 76 are answered, but a reader meets the odd table first. Putting these two sentences in the table note would prevent the stop.
CHECK: Resolves the 1.8% vs 2.8% question (point vs upper end), but the main text still quotes "at most 0.24%" (upper ends) and "1.8%" (point) as if the same measure. Appendix D said "x-hat is the best of the M plans"; Section 4 said the model's plan from 100 scenarios is priced on 5,000 - the "main sample" plan. Slight mismatch remains about which plan is certified.
EXPECT: Ceiling sensitivity.

### Piece 78 — Table G.3 varies the ceiling $C$. For the humanoid, a ceiling of 10% o
GOT: Table G.3 will vary the ceiling C; for the humanoid, C at 10% of sale value or less returns the cheapest plan (99 days late); a last row restores the old exponential late cost.
STUCK: none
JUMP: none
CHECK: Matches Limitations (10% -> cheapest plan, 99 days late).
EXPECT: Table G.3.

### Piece 79 — TABLE G.3. The late-cost ceiling: expected cost on fresh scenarios and
GOT: Expected cost and mean days late as the ceiling varies (5%, 10%, 15% base, 20%, none, and the old exponential late cost with a 15% ceiling). Humanoid: at 5-10% the plan is the cheapest one, 98.8 days late; from 15% up it is about 25 days late and cost levels off near $778,000. Cobot and AMR hardly move.
STUCK: none. Easy to read.
JUMP: none
CHECK: Humanoid rows at 5%, 10% and the exponential row differ by exactly $50,000 steps ($706,876, $756,876, $806,876), i.e. a fixed plan cost of about $656,876 plus the full ceiling in every scenario - consistent with "every scenario at the ceiling". 15% row matches Table 2 ($772,404, 25.0). 98.8 days here vs "99 days late" in the text: rounding. Good.
EXPECT: Code/data availability or acknowledgements; the end.

### Piece 80 — ## Appendix H: Faults found by questioning results
GOT: Eight faults found by distrusting results that looked too good or too bad: duty-free spares to unused suppliers; default solver gap; exponential late cost; Benders vs extensive form at large cut scale; SAA upper bound chosen and priced on the same scenarios; setups charged for tolerance-level flows; a near-1 binary loosening a timeline row; unproven sample optima averaged into the lower bound.
STUCK: "the winner's curse" - guess: picking the best plan on a sample and reporting its cost on that same sample is optimistically biased. "Flows left at solver tolerance" - guess: tiny non-zero numbers. "cuts grew past about 10^9 in scale" - the size of coefficients, I assume; this is the plain statement behind "its cuts grew numerically too large" in Section 4.
JUMP: This appendix is not referred to from the main body as far as I recall. It is a debugging log; several items explain choices I met earlier (Table 1's "a lane needs both its ends in use" = item 1; zero gap = item 2; the ceiling = item 3; EF for the cobot = item 4; "chosen on one fresh set and priced on another" = item 5; "its proven bound" = item 8).
CHECK: $39 / 53 days matches Appendix C. $5,162,464 matches Table G.2's lower bound. Consistent.
EXPECT: Code and data availability; end.

### Piece 81 — ## Appendix I: Decisions that shaped the model
GOT: Signpost: modelling decisions are logged in the project's decision log; Table I.1 lists the main ones.
STUCK: "the project's decision log" - where a reader can find it is not said.
JUMP: none
CHECK: none
EXPECT: Table I.1.

### Piece 82 — TABLE I.1. Decisions that shaped the models most
GOT: Ten modelling decisions in one line each: one buyer, two models, turnkey or consigned, labels on every value, US content at module level, SAA with Benders, make times fixed, linear late cost with ceiling, delay caps, the 100-humanoid order in extensive form at S = 50.
STUCK: none
JUMP: "Make times fixed" confirms what I had to guess at piece 50 (consigned make times are not random). 
CHECK: "Only transit days, supplier delays and tariffs vary between scenarios" - Section 4 also lists expediting prices (20-50% higher in disrupted scenarios) as drawn per scenario. Small mismatch. "Model 1 uses course models only" - but Section 3's "Beyond the course" puts the US-content row in Model 1; trivial.
EXPECT: The end; maybe code availability.

### Piece 83 — ## Appendix J: Code
GOT: The code (Python, Gurobi 13) will be published on GitHub; folders pass1 and pass2 hold Models 1 and 2; 406 automated tests; every run writes its request, plan and results; the paper is typeset from a LaTeX file and figures from a build script.
STUCK: none
JUMP: "The code will be published on GitHub" - no link, future tense; Appendix C said "as in the published code". "working names pass1 and pass2" - an internal detail, harmless here since it is explained.
CHECK: Appendix C: "the published code" vs here "will be published".
EXPECT: End of paper.


# OVERALL REPORT
OVERALL REPORT - READER C (master's student, first optimization course; no stochastic programming, no Benders, no supply-chain practice)

1. THE READING EXPERIENCE

The paper flowed from the title through Section 3. The introduction, the definition of a "plan", the assembly-tree paragraph and equation (1) were the best part: each idea was introduced, named and then used, and I could verify the big-M myself. Section 5 (data labels) and Sections 6.1, 6.4, 7 and 8 also read smoothly. I was stopped in three places. First, the opening paragraph of Section 4 ("Two stages"), which packs tariff states, scenarios, expediting, two kinds of averaging and a customs-date decision into one block, next to a figure that already uses psi, C, "recourse" and "Scenario 100" before the text has introduced them. Second, the "Solution method" paragraph, where Benders, cuts, project crashing, branch-and-cut, SAA and the statistical lower bound arrive in six sentences; I took most of it on trust. Third, and the stop that mattered most for understanding the result: Table 2 shows Model 2's humanoid plan late in 100% of scenarios. Nothing before the table prepares the reader for it, and the reason (no plan that fits the budget in every tariff state can be on time) comes six pieces later in a single sentence. Up to that point the abstract, the Key Results box and Section 6.3's heading had told only Model 1's half of the story ("late in 86%"). The appendices are generally clearer than the main body on the points where the main body is compressed (Appendix D on the customs promise, Table D.1 on the three differences, (C13) on the budget, (S6) on what the budget covers), and almost every number I recomputed agreed.

2. PROBLEMS, RANKED BY HOW MUCH THEY HURT

P1. Pieces 23 and 29 (Table 2; "Model 2 buys less speed"). "Scenarios late | 85.9% | 100%" and, later, "No plan that fits the budget in every tariff state is on time even under nominal conditions."
What went wrong: the better plan being late in every scenario is the most surprising fact in the paper and it is met cold in a table cell. The sentence that explains it is easy to read past, and it reveals that the stricter budget rule, not only uncertainty, forces the lateness. The abstract, Key Results and Conclusion mention only Model 1's lateness.
Smallest fix: one sentence before Table 2 (and one clause in the abstract/conclusion): "Model 2's humanoid plan is late in every scenario by design: no plan that stays within budget in all six tariff states can meet day 144, so it buys cheaper suppliers and pays the late charge."

P2. Piece 14 (Section 4, "Two stages"). "The plan's up-front cost is averaged exactly over the six tariff states, and the budget must hold in each ... For each import the plan also states whether the shipment is to clear customs before a duty increase that is already scheduled: one that clears in time avoids the new duty, and one that arrives late pays it."
What went wrong: I could not tell whether the customs statement is a day-0 decision or a scenario outcome, who pays when it fails, or where that cost sits. "Averaged exactly" needed a guess (weights = the six probabilities, no sampling). Appendix D's word "promises" and its explanation made it clear at once.
Smallest fix: give the customs decision its own two sentences using the appendix's wording: "On day 0 the plan may also promise that an import clears customs before a scheduled duty rise (day 112 in the base case). A promised import avoids the new duty, and the model makes it arrive in time in every sampled scenario." Replace "averaged exactly over" by "weighted by the probabilities of".

P3. Piece 17 (Section 4, "Solution method"). "whenever the plan underestimates a scenario's cost, adds a constraint (a cut) from that scenario ... its dual gives an exact cut, added inside one branch-and-bound tree ... Ten further samples give a statistical lower bound on the optimal cost".
What went wrong: a plan does not estimate anything; the variable that holds the estimate is never mentioned, so the mechanism of a cut stayed fuzzy (the glossary repeats the same sentence). "Exact", "inside one branch-and-bound tree" and "numerically too large" assume background. Why the average of sample optima is a LOWER bound is not said.
Smallest fix: "The plan-only problem carries one variable per scenario for that scenario's cost; when it is below the true cost, the scenario LP's dual gives a linear inequality (a cut) that raises it." And: "A plan fitted to 100 scenarios looks cheaper on them than it truly is, so the average optimum of ten such samples is a lower bound."

P4. Piece 14 (Figure 1). Figure text: "recourse", "pay psi per robot-day late", "up to the ceiling C", "Scenario 100".
What went wrong: the figure sits above the paragraph that introduces none of these; psi and C are defined one paragraph later, 100-vs-5,000 three paragraphs later, "recourse" only in the glossary.
Smallest fix: in the figure write "pay a charge per day late, up to a ceiling" and "react (expedite or pay)" in words, and add to the caption "100 sampled scenarios are used to choose the plan; 5,000 fresh ones to price it" - or move the figure after the late-cost paragraph.

P5. Pieces 3 and 28 against piece 23. "86% of the 5,000 scenarios in which Model 1's humanoid plan is late, by 34 days on average" / "late in 86% of cases, by 34 days on average"; Table 2 note: "Mean days late is over all scenarios."
What went wrong: the sentence reads as "34 days when late"; the table says 34.0 is the mean over all 5,000 scenarios (when late it would be about 40).
Smallest fix: "late in 86% of scenarios; 34 days late on average over all scenarios".

P6. Pieces 18 and 23. "Every plan is priced on the same 5,000 fresh scenarios." Table 2: budget $800,000 but Model 1 expected cost $877,268.
What went wrong: the paper never says how Model 1's plan is priced on a scenario (may it expedite? does it pay the same late charge?), and never says what the budget covers. I learned only from (S6) in Appendix D that the budget covers up-front cost plus expediting but not late cost. Table 2 gives no up-front cost, so the budget row cannot be read against anything.
Smallest fix: one sentence in "How plans are compared": "To price a plan on a scenario, its day-0 choices are fixed and the same scenario LP is solved: it may expedite within what is left of the budget and pays the late cost." Add a Table 2 row "Up-front cost across tariff states" ($778,482-$914,236 vs $697,618-$783,478; the numbers are already in the text).

P7. Pieces 2, 8, 14, 16, 35, 82 (the list of what is uncertain). Abstract: "tariff changes, transit times and supplier delays"; Section 2: "four sources ... transit delays, supplier delays, tariff changes during an order and disruption events"; Section 4 first paragraph: tariff state + transit days + supplier delays; Section 4 bullets: tariff state, transit days, supplier delays, "expediting prices"; glossary: "... and any disruption events"; Table I.1: "Only transit days, supplier delays and tariffs vary".
What went wrong: five versions of one list; each time I checked whether something had been added or dropped.
Smallest fix: fix one list (e.g. "a tariff state, transit days and supplier delays, each including disruption events; expediting prices rise in disrupted scenarios") and reuse it word for word.

P8. Piece 12 against pieces 37, 39, 44 (equation 1). "t_j is the day part j is ready ... m_j the days needed to make part j".
What went wrong: I took m_j to be the "lead time" defined in Section 2 and wondered why it carries no supplier index. Appendix C shows that i, j are "choices" (supplier + way of use), that a quoted lead time Q_i applies to turnkey parts (C9) and a make time m_j to consigned steps. The main text has the precedence row but not its starting point.
Smallest fix: add after eq. (1): "Here j is a step that assembles inputs (a consigned supplier or the plant's own step); a part bought turnkey is simply ready after its quoted lead time." Define H in three words ("H, the longest plan allowed").

P9. Piece 30 (Section 6.4). "Below $100 ... From $100 to the base value of $279 ... At $730 and above".
What went wrong: three regimes with a hole between $279 and $730; Figure G.1 shows there are no runs in between and its shaded band ends near $450 by eye. Also "the cheapest plan" is 88 days late in the first regime and 99 in the third, explained only by "with nothing expedited".
Smallest fix: "From $100 up to at least the base value of $279 ...; somewhere between $279 and $730 (not sampled) the ceiling takes over ... the same cheapest plan, now with nothing expedited, runs 99 days late."

P10. Piece 31 (Limitations), with pieces 67, 75. "Sampled delays are capped as if a late part were bought elsewhere, at a premium that is not charged"; "humanoid and AMR gaps are estimates, not proofs"; "about 14 of 100 AMR and 35 of 100 cobot scenarios stay late however high psi is set".
What went wrong: delay caps are mentioned here for the first time and the sentence needs Appendix E to decode; "estimates, not proofs" needs Appendix G (missed customs promises) to decode; and Appendix G then says "only 5 and 10 hold a delay that no plan within budget avoids", which pulls against "stay late however high psi".
Smallest fix: "Very long sampled delays are cut off at a cap, on the assumption that the buyer would then buy the part elsewhere; the premium for doing so is not charged (an estimated 0.2-0.7%)." For the gaps: "... are estimates, because on fresh scenarios some shipments miss a customs date the model treated as certain." Reconcile 14/35 with 5/10 in one clause.

P11. Pieces 76-77 with 21 and 31 (SAA gap). Table G.2: lower bound $776,314 > upper bound $772,003; "Gap, 95% upper end 2.8%" vs Limitations "an SAA gap of 1.8%"; Section 6.1 "SAA gaps are at most 0.24%".
What went wrong: the table with LB above UB comes before the paragraph that explains it; 0.24% is a 95% upper end while 1.8% is a point gap, quoted under one name; and Section 4 ("solved on 100 ... Ten further samples") vs Appendix D ("x-hat is the best of the M plans") vs piece 77 ("the plan of the main sample") left me unsure whether the certified plan is the plan of Table 2.
Smallest fix: move the two explaining sentences into the note of Table G.2; quote one measure in the main text ("at most 0.24% at the 95% level; 2.8% for the order of 100"); say once which plan is reported and which is certified.

P12. Pieces 2, 5, 7, 13, 46 (US-content rule). Listed as one of three headline constraints in the abstract, introduction and Section 2; then "the rule did not bind in any case solved", because it is checked on modules built in the buyer's own plant.
What went wrong: a reader carries the rule as important for three pages and then learns it is satisfied automatically; the heading "Beyond the course" also covers the zero gap and the tie-break, which are not beyond the course.
Smallest fix: in Section 2 add "(it turns out never to bind, since the plant builds the modules)"; drop it from the abstract or keep it with that clause.

P13. Pieces 3 and 21 (the 36%). "36% extra cost of Model 1's fastest humanoid plan over its cheapest one".
What went wrong: in the Key Results box Model 1 has had one plan per robot; a fastest and a cheapest plan appear from nowhere and are explained only in Section 6.1, whose first sentence ("The deadlines follow from what speed costs in Model 1") is itself awkward; the figure that shows it (F.1) is in the appendix.
Smallest fix: Key Results: "36%: what the fastest possible humanoid plan (ready day 87.5) costs over the cheapest (day 200) in Model 1". Section 6.1 opening: "We set each deadline halfway between Model 1's fastest and cheapest ready days (Figure F.1)."

P14. Pieces 7, 10, 26, 43, 47, 49 (one supplier per what; price tier). "a plan chooses one supplier for each part, the quantity bought and its price tier"; Table 1 "One supplier per input"; Figure C.1 "One supplier per part"; (C8) one option per input of each consigned choice; "Model 1 uses two consigned circuit-board suppliers, each waiting for chips from two Chinese suppliers".
What went wrong: part/input wording changes; the AMR sentence needed arithmetic against Table 2 to see that there are two chip suppliers in total, all four in China; the tier sounds like a free choice but (C18)-(C20) show it follows from the quantity (and that over-buying to reach a tier is why "spare units" exist in Table 1).
Smallest fix: use "one supplier for each input of each assembly step" once and keep it; AMR: "two consigned board suppliers and the two Chinese chip suppliers that feed them (four suppliers) are replaced by one turnkey board supplier"; Section 2: "the quantity bought, which sets its price tier".

P15. Small frictions.
- Piece 29: "each day late costs $2,794" vs psi = $279 x 10 = $2,790 (piece 15). Give psi as $279.4 or the day cost as "about $2,790".
- Piece 29: "eight of its shipments are scheduled to clear customs" vs seven suppliers shipping by air in Table 2; say "eight customs entries" or explain.
- Piece 29: "Model 2 buys less speed" while it "flies every import"; say that the speed given up is supplier lead time, not transport.
- Piece 25: "No humanoid plan can avoid China" vs the introduction's "$130k without them"; add "in this network".
- Piece 26: cobot "moves ten circuit boards from a supplier in Thailand to one in China" while Table 2 still lists TH under Model 2 and one more supplier.
- "priced" (= evaluated) is used from the abstract on and never defined; "simulated best guess" - nothing is simulated.
- Piece 44: "Steps in the buyer's own plant run one after another" seems to contradict "parallel inputs do not add up"; say "the N units of a step are made one after another".
- Piece 71: fifteen numbers in a verbless sentence; make it a small table and say "cheapest plan".
- Piece 66: "its bad case 47.5 (P93)" in Figure E.2 is not explained.
- Pieces 37 and 83: "as in the published code" vs "The code will be published".
- Internal items a reader does not need: "(C11), reserved for them in the code, is not used"; labels C5b/C6b; "An earlier late cost" (piece 60) repeats Appendix H.

3. TERMS AND SYMBOLS USED BEFORE THEY ARE EXPLAINED, OR NEVER EXPLAINED

Used before explained:
- "landed cost" (abstract, Section 1; components listed in Section 2).
- "US-content rule" (abstract, Section 1; defined at the end of Section 2).
- "Model 1's fastest / cheapest plan" (Key Results; explained in 6.1).
- psi, C, "recourse", "Scenario 100" (Figure 1; text one to three paragraphs later; "recourse" only in the glossary).
- "eq. (1)" cited in Table 1 before it appears.
- "disruption events" (Section 2; placed inside transit and supplier delays only in Section 4).
- "delay caps" (Limitations; explained in Appendix E).
- "robust", "WS", "customs entry", "Section 301/232", "master" (glossary or appendix tables only; "bad case" used in Figure E.2 and Appendix G).
- "turnkey/consigned" is defined in Section 2 but not used again until the AMR result four pages later.
Never explained (or only by my guess):
- "priced on" as a verb for "evaluated on"; "up-front cost"; "order"; "request"; "generator"; "grade" (force-sensor grade); "module" vs "part"; "part family"; "motion parts".
- H "the planning horizon" (no meaning or value); the token amount q-underbar_i; V_it in (C17); "mpf"; "drayage"; "customs bond"; T^eff.
- "exact cut", "optimality cuts" (as opposed to what), "statistical lower bound" (why lower), "numerically too large", "solver gap" vs "SAA gap", "95% upper end" of the gap.
- "a comparable humanoid/robot" - comparable to what.
- In Table E.2: what separates W0 from W1 (identical rows), "robotics 232", the missing start day in W4, whether "then +25" means a further 25 or a rise to 25, and which entries are Section 301.
Reused letters: t (tier index and ready day); C (ceiling, script C(p) inputs, superscript consigned); L (tier start L_it and script L in C17); Q (lead time Q_i and scenario cost script Q); M and m (big-M, number of samples; mode, make time, sample index); k (customs entry, day in piece 60); s/S (site, segment, number of scenarios).

4. NUMBERS OR STATEMENTS THAT DISAGREE

- "late in 86% ..., by 34 days on average" (Key Results, 6.3) vs Table 2 note "Mean days late is over all scenarios".
- psi = $279 and N = 10 give $2,790 per day; Section 6.3 says $2,794.
- SAA gap: "at most 0.24%" (95% upper ends) and "1.8%" for the order of 100 (point gap; its upper end is 2.8% in Table G.2).
- Table G.2 upper bounds ($772,003; $179,941; $160,783; $5,257,980) vs Table G.1 Model 2 costs ($772,404; $179,818; $160,847; $5,210,167): explained afterwards (different plan/sample), but Appendix D defines UB as the plan's cost, and Section 4 / Appendix D / piece 77 describe "one solve + ten further samples", "best of the M plans" and "the plan of the main sample" differently.
- The list of uncertain things: five versions (see P7); Table I.1 omits expediting prices.
- "three ways" the models differ (Section 4, Table D.1) vs a fourth small one in Appendix D: Model 2 prices capital in transit at mean, not scheduled, transit days.
- "one supplier for each part" (Section 2), "One supplier per part" (Figure C.1) vs "One supplier per input" (Table 1, C8) and two board suppliers in the AMR plan.
- "eight of its shipments" vs seven importing suppliers (Table 2).
- "No humanoid plan can avoid China" vs "$130k without them" in the introduction.
- "stay late however high psi is set" (14 and 35 of 100) vs "only 5 and 10 hold a delay that no plan within budget avoids".
- Table C.2 "each with a minimum F-underbar" vs two separate minima in (C15), (C16); "(C1)-(C22) across both models" vs (S1)-(S6).
- Figure C.1 "sea, air or truck" omits rail; [7] is a container pricing index cited for transit days; "published code" vs "will be published".
- 26 days late (6.4, in sample) vs 25 days (Table 2, fresh): covered by the bracket "in sample" but easy to trip on.
Things I recomputed that agree: 13.6 / 0.7 / 5.3 / 4.3%; 21.5% and $778,482; the midpoint deadlines 144, 78, 100; 36 / 5 / 15%; supplier and mode counts in Table 2 against Figure 2 and the text; "over budget in four of six states" against Table E.2; 79% against P21; $150,000; all column sums of Table E.1 (6,023; 3,272; 40/18/42%); EVPI differences and shares; cost per robot; Phase I shortfalls; 0.2-0.7% premium; the $50,000 steps in Table G.3.

5. FIGURES AND TABLES IN THE MAIN BODY

- Key Results box (piece 3): readable alone except "fastest ... over its cheapest" (unprepared) and "by 34 days on average" (ambiguous). It gives Model 1's lateness without Model 2's 100%, which misleads.
- Table 1 (course models): mostly readable alone and the text prepared me for it. Not readable alone: "a supplier may receive spare units", "prices differ 3-12x" (between what), "a request", and "eq. (1)" not yet seen. "One supplier per input" differs from the text's "per part".
- Figure 1 (two stages): the shape (one plan -> scenarios -> react -> objective) is clear alone. Not prepared: psi, C, "recourse", "a linear program", "Scenario 100". The bottom "Minimize" strip is good and clearer than the paragraph's "averaged exactly".
- Table 2 (optimal plans): well built - plan block, Model 1's own estimate, then both plans on the same scenarios; every count checks. Readable alone except: the 100% late cell is unprepared; the budget row has nothing to be compared with (no up-front cost row); the plan block shows only supplier counts and modes, not tiers, quantities or turnkey/consigned, which Section 2 announced as decisions.
- Figure 2 (map): readable alone and the best figure in the paper. The inset table of the four changed parts with supplier names, the legend with transit days and the note "lines ... do not trace routes" all helped. The caption's "replaces four of the humanoid's suppliers, all with suppliers in China" needs a second read ("each by a supplier in China"). Neither caption nor text says why the uncertainty-aware model moves more sourcing into China.
- Figures the main text leans on but keeps in the appendix: F.1 (basis of the deadlines and of the 36%), G.1 (the three regimes of 6.4) and C.1 (pointed to from Section 3). Each is clear on its own; I missed F.1 and G.1 while reading Sections 6.1 and 6.4. Table D.1 (how the models differ) would be worth more in the main body than where it is.

6. WHAT WORKED WELL AND SHOULD NOT BE CHANGED

- The definition of a "plan" and the two questions in the introduction; I carried them through the whole paper.
- "Timing: an assembly tree, not a tour" and equation (1) set beside the MTZ row, with "the '+1' becomes tau_a + m_j" and the resulting max over options. For a reader who knows MTZ this is exactly the right bridge. "the chain that sets its ready day" is a good plain phrase.
- "nominal" defined in the same sentence it is introduced, and repeated in Table 2's sub-heading.
- The late-cost paragraph: formula, where psi and C come from, the worked $150,000, and why a binary is needed.
- "How plans are compared": naming the three differences and saying Model 2 is expected to win and "the result is the size of the gap". This candour, repeated in the abstract, Limitations and Conclusion, raised my trust.
- Section 5: three labels, each with a concrete example, and the 31/50/75% shares of plan cost.
- Table 2's three-block layout and its note; Figure 2.
- "Model 1 pays for a schedule that does not hold": 1.5 days to spare, head camera at 126 days, 33.5 days exceeded by 79% of voyages - concrete and checkable.
- In the appendix: equations followed by one sentence per row in the same order; the underbraces in the objectives; the $39 / 53 days example for the zero gap; Table D.1; Table G.3; Appendix H as evidence of care.
- Internal consistency of the numbers: nearly everything I recomputed matched.

7. COMPREHENSION CHECK - MY ANSWERS (given from memory at the end of the main body)

Q1 (confident). A Bay Area robot manufacturer decides, for an order of N robots, which supplier makes each part, how much to buy at which price tier and by which lane and mode each shipment travels; it minimizes total landed cost (in Model 2, expected cost including expediting and late charges).
Q2 (confident; unsure on the last element). One complete set of day-0 choices: a supplier for each part (turnkey or consigned), quantity and price tier, lane and mode for every shipment; in Model 2 also, per import, whether it is to clear customs before a scheduled duty rise.
Q3 (confident). Parts are made in parallel and joined in an assembly tree; a step waits for its slowest input, so the ready day is the longest chain of making and transit (the critical path), not the sum.
Q4 (confident). It meets day 144 only under nominal conditions (ready day 142.5, 1.5 days of slack); nominal values are the fast end of reality (the 33.5-day sea leg is exceeded by 79% of voyages), so under sampled delays it is late in 86% of scenarios.
Q5 (confident on the measure, unsure on the full why). Better by expected total cost on the same 5,000 scenarios ($772,404 vs $877,268; Model 1 is 13.6% dearer). It buys cheaper, slower suppliers, stays within budget in every tariff state and pays the per-day late charge (25 days on average, under half the ceiling) instead of paying for speed that is lost anyway; the paper also says no in-budget plan can be on time, so the lateness is partly forced. It is better in cost, not in punctuality.
Q6. 13.6% (confident): extra expected cost of Model 1's humanoid plan over Model 2's on the 5,000 scenarios. 36% (confident): extra cost of Model 1's fastest humanoid plan over its cheapest. 42% (confident): share of the 6,023 input values that are simulated best guesses. $150,000 (confident): the ceiling C on late cost for ten humanoids, 15% of the order's sale value.
Q7 (confident). Not a clean comparison, and the paper says so: the models differ in three ways at once (nominal vs sampled conditions, hard deadline vs late charge, budget at today's duties vs in every tariff state), the experiments do not separate them, and the test scenarios come from the generator Model 2 optimizes over, so Model 2 is expected to win.
Q8 (unsure). That a plan built for nominal conditions pays for speed it does not get and that a stochastic model which prices lateness finds a cheaper plan (0.7-13.6%), as an illustration of method, not real costs. I believe the direction and the mechanism. What most weakens my trust: the headline 13.6% depends on judgment inputs (psi and above all the ceiling C; at 10% instead of 15% the humanoid plan flips) and on the different budget and deadline rules, so I cannot tell how much of it is due to uncertainty.
Q9. (1) "exact cut" and what a Benders cut corrects; (2) "statistical lower bound" - why lower; (3) "project-crashing LP"; (4) the customs-before-a-duty-increase decision (clear to me only after Appendix D); (5) "delays are capped as if a late part were bought elsewhere" (clear only after Appendix E).
Q10. The first paragraph of Section 4 ("Two stages") with Figure 1 beside it; second, the "Solution method" paragraph; third, the 100% late cell in Table 2.
