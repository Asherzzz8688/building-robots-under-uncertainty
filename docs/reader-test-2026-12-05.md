# Reader test of the paper, 5 December 2026: the reader's notes

A reader with no knowledge of the project (a student of the course who has not studied stochastic programming) read the paper in 79 pieces, in page order, and handed in notes on each piece before seeing the next. These are the notes as written, then the overall report. See R-055 in research-log.md.

### Piece 1 — [Page 1, top of the paper]
GOT: A course project report about buying ("sourcing") the parts for three robots, solved with two optimization models, one deterministic and one stochastic.
STUCK: "Sourcing" - I guess it means choosing where to buy parts from. "stochastic optimization model" - not in my course; I guess "with random data". "under uncertainty" - uncertain what? Not said yet (fine for a title).
JUMP: none (title only).
CHECK: none.
EXPECT: An abstract saying what the problem is, what is uncertain, and the main result.

### Piece 2 — ABSTRACT
GOT: A robot maker chooses supplier, quantity and shipping for each part; Model 1 (deterministic MILP) and Model 2 (stochastic, with random tariffs and delays) are compared on 5,000 scenarios, and Model 1's plans cost 0.7-13.6% more.
STUCK: "landed cost" (guess: cost of a part after it arrives, including shipping and tax?); "lead times" vs "transit times" (two different things? not sure); "US-content rule" (guess: some share must be American); "two-stage", "sample average approximation", "Benders decomposition" (unknown to me, I accept they will be explained); "Priced on the same 5,000 sampled scenarios" - had to reread, "priced" = cost evaluated?; "pays for speed that the scenarios do not deliver" - reread twice, I think: buys fast shipping but still arrives late.
JUMP: "orders of ten robots" appears suddenly; is ten the only order size? "42% of the input values are estimates" - estimates versus what?
CHECK: Title says "sourcing the parts"; abstract adds shipping too. Minor.
EXPECT: Introduction: the company, the three robots, why tariffs matter.

### Piece 3 — [A shaded box beside the abstract]
GOT: Four headline numbers: for the humanoid robot Model 1's plan costs 13.6% more and is late in 86% of scenarios; fastest plan is 36% dearer than cheapest; 42% of inputs are guesses.
STUCK: "humanoid" - first time I learn one of the three robots is a humanoid; the other two not named. "the fastest humanoid plan ... the cheapest one" - which model makes these? I do not know yet. "simulated best guesses" - "simulated" and "best guess" together confuse me a little (the abstract said "estimates").
JUMP: The 36% line does not connect to the abstract; a new idea (speed versus cost trade-off) with no preparation.
CHECK: "estimates" (abstract) vs "simulated best guesses" (box) - same thing I assume. 13.6% and 42% match the abstract.
EXPECT: Introduction section.

### Piece 4 — ## 1 Introduction
GOT: Robots are built from many parts sourced worldwide, mostly China; Chinese parts make a humanoid much cheaper ($46k vs $130k), but tariffs and delivery times keep changing.
STUCK: "lead times" still not defined (second use; I guess time the supplier needs to make the part, and transit = time on the ship). "$46k" fine. "tariffs" I know roughly as import tax.
JUMP: Reads smoothly. Small gap: "50-70% of the humanoid supply chain in China" - percent of what (parts, value)? Not important.
CHECK: none.
EXPECT: The decision problem stated and what the paper contributes.

> LOOKUP while on piece 5: glossary lead time
  (no glossary entry)

> LOOKUP while on piece 5: glossary landed cost

> LOOKUP while on piece 5: glossary two-stage
  (no glossary entry)

### Piece 5 — We take the view of one buyer: a robot maker in the San Francisco Bay 
GOT: The buyer is one Bay Area robot maker; two questions (cheapest feasible plan; how the plan changes and what the change is worth under uncertainty), answered by Model 1 and Model 2.
STUCK: Because the piece says "Appendix A defines technical terms" I flipped: "landed cost" is defined there (helpful: price, setup, freight, duties...). But the glossary has NO entry for "lead time" and none for "two-stage", the two words I most needed. "makers" - here used for suppliers ("outside makers"), while "robot maker" is the buyer; I stumbled once on "which maker supplies each part".
JUMP: "what is the change worth" - idiom, reread; I take it as "how much money the better plan saves". "US trade rules" - which rules? Abstract said "US-content rule".
CHECK: "supplier" (abstract) vs "maker" (here) for the same thing; "robot maker" is the buyer. "US-content rule" vs "US trade rules".
EXPECT: Contributions list or roadmap, then the problem description (Section 2).

### Piece 6 — ## 2 Problem setting
GOT: The three robots are a humanoid, a cobot arm and an AMR; the humanoid has 41 parts in five tiers; the network has 409 candidate sites in 38 countries and 157 lanes; the buyer builds main modules itself.
STUCK: "tiers" - guess: levels of a tree, low parts go into higher parts; this means parts are made from other parts, which was not said before. "transport lanes" - guess: an arc from one place to another with a mode. "candidate production sites" - yet another name (supplier / maker / production site).
JUMP: "share few parts" - why does this matter? Not said. Up to now I thought the buyer only buys parts; now "the buyer's own plant builds the main modules", so some parts are made, not bought - who then supplies the things for those modules? I fill in: lower-tier parts are bought and shipped to the plant.
CHECK: "supplier" / "maker" / "production site" - three words. Is a site one supplier?
EXPECT: A figure of the network or part tree, and the data sources.

### Piece 7 — **Decisions, objective and constraints.** For an order of $N$ robots, 
GOT: A plan picks one maker per part, quantity, pilot or volume price, and lane/mode per shipment; minimizes landed cost; must meet deadline, budget, minimum orders, capacities and a 65% US-value rule.
STUCK: "price tier (pilot or volume price)" - "tier" was used one paragraph earlier for levels of the part tree ("41 parts in five tiers"); now it means price level. I reread. "turnkey" / "consigned" - defined here but compressed; "buying its own inputs" - inputs = lower-tier parts, I guess. "cost of capital in transit" - guess: interest on money while goods travel. "bars imports" - "bars" = forbids, had to think.
JUMP: The rule "bars imports of foreign-made humanoids" - but the buyer assembles in California, so nothing is imported as a robot. I had to fill in: so the robot must be 65% domestic to count as US-made. Why does the buyer need "US-made" status? Left open. Is the cobot exempt (only "humanoids and mobile robots")?
CHECK: "tier" two meanings. "landed cost" list here matches glossary roughly ("setup charges" new: what is set up?).
EXPECT: What is uncertain, or a figure of the part tree / map.

### Piece 8 — **Factors.** A factor is modelled only if it could change a decision o
GOT: Lists which real-world things (factors) each model contains: both have tariffs, US-content rule, import costs; Model 1 has discounts and minimum orders; Model 2 additionally has delays, tariff changes and disruptions.
STUCK: "Factors" as a heading with no introduction - a "factor" = a real-world effect to model, I guess. "cancelled sailings" - guess: a ship trip cancelled. "the 13 candidates" - candidates for what? I guess candidate factors; the word "candidate" was used before for production sites, so I hesitated.
JUMP: Logic of the sentence confused me: "Both models include ... Model 1 adds volume discounts and minimum orders; Model 2 further adds ..." If both include A, and Model 1 "adds" B, does Model 2 also have B? "further" suggests yes, but then why say "Model 1 adds"? I had to guess: Model 2 = Model 1 + uncertainty.
CHECK: "US-content rule" is back (piece 5 said "US trade rules"). "supplier delays" here vs "lead times vary" earlier - same thing?
EXPECT: Data section or a figure of the network.

### Piece 9 — ## 3 Model 1: a MILP from course models
GOT: Model 1 is one MILP made of course models, solved by Gurobi branch and bound, planning for "nominal" conditions (today's tariffs, scheduled transit, quoted lead times).
STUCK: "nominal" - explained right after the colon, good. "quoted lead times" - lead time still not defined, but "quoted" tells me it is a number the supplier promises, so I now guess: days from order to part ready. "L is the lecture number" - fine, but only meaningful to someone in that course.
JUMP: Section 2 ended without any figure of the network and without the data (where numbers come from, the 42% guesses). I expected data before the model. Also no deadline/budget values yet. Not blocking.
CHECK: none.
EXPECT: Table 1 with course models (network flow, knapsack, big-M, maybe TSP?) and their roles.

### Piece 10 — [You turn to page 2. This table is at the top of the page.]
GOT: Table mapping seven course tools (min-cost flow, binary logic/knapsack, big-M, fixed charges, MTZ, duality, Phase I) to what each does in Model 1.
STUCK: "recipe (L3)" - not a term I know; guess: how many units of each input one unit of a part needs (like the diet/blending LP?). "inputs >= recipe, so spares may ship" - reread twice; I think: the model may send more inputs than needed. "a second link stops duty-free spares to unused makers" - I could not decode this at all; what is a duty-free spare and why would it go to an unused maker? "broker fees" - new cost not in piece 7's list (maybe "customs fees"). "Ready day" - guess: day the part is finished. "Read with binaries fixed" - compressed; I guess duals are taken from the LP after fixing integer variables.
JUMP: MTZ for time instead of tour order - interesting but I cannot picture it until eq. (1). The duality and Phase I rows are analyses, not parts of the model; mixing them in one table made me wonder if they are constraints.
CHECK: "one supplier per input" vs piece 7 "one maker for each part" - supplier/maker, input/part. "price tiers" and "tiers" (levels) both in this table.
EXPECT: Text explaining the rows, with eq. (1) and Figure C.1.

> LOOKUP while on piece 11: figure c.1

### Piece 11 — **Timing: an assembly tree, not a tour.** Here a robot differs from th
GOT: Parts are made in parallel and joined in a tree, so a part waits for its slowest input and the robot's ready day is the longest chain (critical path), not a sum as in a tour.
STUCK: "critical path, as in project scheduling" - not in my course, but the sentence before explains it, OK. "inputs that travel at the same time do not add up" - reread; means their times are not summed. "rotary actuators" - unknown part, not important.
JUMP: The text says "The recipe is a tree that converges on final assembly (Figure C.1)". I flipped to Figure C.1: it is NOT a tree. It is a straight chain of five boxes (Input makers -> Part maker -> Ready day -> Lane and mode -> Robot plant) with orange course-model labels. I expected a picture of branches joining. Also "Ready day" sits in the chain as if it were a place between maker and lane, which confused me. The paragraph itself is clear and well written; the figure reference misled me.
CHECK: "The recipe is a tree" - in Table 1 "recipe" seemed to be input quantities per unit; now recipe = the whole tree. Compatible but shifted. Figure says "ocean", text said "sea".
EXPECT: Equation (1), the MTZ-like ready-day constraint.

### Piece 12 — From the travelling-salesman model we borrow one device, not the tour:
GOT: The MTZ row from TSP is reused with "+1" replaced by transit days plus making days, so each part's ready day is at least its slowest input's ready day plus transit plus making time; robot ready day <= deadline.
STUCK: "planning horizon" H - guess: the largest day considered. "making days" m_j - is this the "lead time" of earlier pieces? Probably, but a new name. "$t_i$ that of an input sent to its maker on lane $a$" - compressed; I reread to see that lane a carries input i to the maker of part j (the link between a and (i,j) is only implied).
JUMP: Good, clear piece; the side-by-side with the tour row helped a lot. One small gap: t is indexed by part j, but a part could be made by different makers at different places; does t belong to the part or the maker? I assume the chosen maker.
CHECK: "making days" vs "lead times" vs "supplier delays". "device" = trick, fine.
EXPECT: Rest of Model 1 (objective, flow), or results of Model 1.

### Piece 13 — **Beyond the course.** The US-content rule is a linear share constrain
GOT: The US-content rule is a linear 65% share constraint that never binds because in-plant modules count as domestic; they solve to zero gap and then pick the earliest plan among equal-cost plans.
STUCK: "dearer" - guess: more expensive (unusual word for me). "optimality gap" - I know it roughly from Gurobi output; not explained. "in any case solved" - "case" not yet defined (which cases?).
JUMP: Surprise without explanation: a plan only $39 worse but 53 days later - shows cost is almost flat in time; good to know but why Model 1 does not care about time (only a deadline) I had to fill in myself. Also: if the rule never binds, a large part of the earlier motivation (piece 7's "new US rule") loses force; fine but a bit deflating. "share constraint on the robot's modules" - a ratio is not linear until multiplied out; not shown.
CHECK: Piece 7 says "65% of its value is domestic", here "domestic value ... of the total" - same. OK.
EXPECT: Results of Model 1 or start of Section 4 (Model 2).

### Piece 14 — ## 4 Model 2: a two-stage stochastic MILP
GOT: Model 2 fixes the whole plan on day 0, then in each random scenario can only expedite or pay per day late; objective = plan cost averaged over tariff states + average expediting and late cost over scenarios. This finally explains "two-stage" for me.
STUCK: "the six tariff states" - "the" as if I knew them; never introduced (what are they? six possible tariff levels?). "promise customs entry before a scheduled duty increase: a kept promise avoids the new duty, and a broken one pays it" - reread three times; who is promised, and what is "customs entry"? Guess: plan to get goods into the US before the tariff goes up. "duty" = tariff? "expediting" - explained in brackets, OK. In Figure 1: "recourse", "ψ", "ceiling C", "3 levers" are not explained in text yet ("levers" = the three expediting ways, I guess; "ceiling C" unknown - ceiling on what?).
JUMP: "averaged exactly over the six tariff states" vs "averaged over the sampled scenarios" - why two kinds of averaging? Left open. Figure shows "Scenario 100" but abstract said 5,000 scenarios - I guess 100 for solving, 5,000 for testing, but not said yet.
CHECK: "duty" / "tariff"; "100" vs "5,000" scenarios; "ocean"/"sea". "supplier delays" in caption.
EXPECT: Explanation of scenarios, late cost ψ and ceiling C.

### Piece 15 — **A deadline priced, not imposed.** In some scenarios no plan meets th
GOT: Lateness is charged, not forbidden: each scenario pays min(ψ·N·days late, C), with ψ = $279 per humanoid-day and ceiling C = 15% of sale value; the ceiling needs a binary per scenario. This answers my ψ and C question from piece 14.
STUCK: "first-stage problem" - not defined; I guess the day-0 part. "non-convex" - I can see min(linear, constant) is concave so an LP minimizing cannot represent it; OK but had to think. "derived from rental rates" - rental of what? robot rental per day, I guess. "sale value" - first time I learn the robots are sold at a price ($100k each, by my arithmetic); never stated.
JUMP: "the point at which typical contracts let the buyer cancel" - "the buyer" everywhere before means the robot maker itself; here it must be the robot maker's CUSTOMER. I reread to be sure. Also who receives the late payment is not said (the customer, I assume). If the order is cancelled at C, does the maker also lose the sale? Left open.
CHECK: "buyer" = robot maker (pieces 5-7) vs "buyer" = customer (here). Title "priced" echoes abstract "Priced on" in a different sense.
EXPECT: What is sampled (distributions) and how it is solved (SAA, Benders).

> LOOKUP while on piece 16: figure e.2

### Piece 16 — **What is uncertain.** The scenarios represent the real conditions tha
GOT: Each scenario draws a tariff state (one of six, with probabilities), transit days, supplier delays and expediting prices; real voyages take 32-46 days while Model 1 uses the schedule's fast end. This answers "the six tariff states" from piece 14 (but one piece late).
STUCK: "quiet", "base case", "escalation" - names OK; only three of six named. "dated duty changes" - guess: tariff changes on given dates. "correlated across related lanes" - fine. "24 possible disruption events" / "22 possible supplier events" - what is an event? examples missing (piece 8 gave "cancelled sailings"). I flipped to Figure E.2: clear and convincing (Model 1 plans on 33.5 days = P21), but "its bad case 47.5 (P93)" is unexplained - Model 1 is deterministic, how does it have a bad case?
JUMP: "Its inputs vary" - "Its" = Model 1's; reread once. Expediting prices are listed as uncertain although piece 14 presented expediting as a reaction; small jump.
CHECK: Figure E.2 "79% of voyages take longer" fits P21. "supplier delays" vs "lead times" still two names.
EXPECT: How scenarios are sampled and the solution method (SAA, Benders).

### Piece 17 — [You turn to page 3 in the middle of that paragraph's list. This table
GOT: The main results table: for ten robots of each type, the two plans (number of makers, countries, modes), Model 1's nominal cost and ready day, and both plans' expected cost and lateness on 5,000 scenarios.
STUCK: Nothing undefined in words, but the table came before any text sent me to it, and before I know how Model 2 is solved or what "5,000 sampled scenarios" are versus Figure 1's 100. Deadlines and budgets appear here for the first time (never given in Section 2).
JUMP: Three numbers surprised me with no text yet to explain: (1) Model 2's humanoid plan is late in "100%" of scenarios yet is the better plan - I thought Model 2 was the careful one. (2) Model 2's expected cost "$772,404" is LOWER than Model 1's own nominal optimum "$778,482" - how can a plan under uncertainty with late fees beat the deterministic minimum? I guess because Model 2 does not have to meet the deadline, so the comparison is not like for like. (3) Model 1's expected cost "$877,268" is above the budget "$800,000". Also: humanoid has 41 parts but only 9 outside makers - so most parts are made in-plant or one maker makes many parts?
CHECK: I checked the arithmetic: maker counts sum correctly, +13.6%, +0.7%, +5.3% match the costs, and 85.9% ~ the box's "86%". "one maker for each part" (piece 7) vs 9 makers for 41 parts - not a contradiction but unexplained.
EXPECT: Back to Section 4: sampling and Benders; results text later.

> LOOKUP while on piece 18: glossary benders

> LOOKUP while on piece 18: glossary saa

> LOOKUP while on piece 18: glossary project crashing

### Piece 18 — **Solution method.** We chose sample average approximation (SAA) with 
GOT: Model 2 is solved on a 100-scenario sample with Benders cuts from each scenario's LP dual inside one branch-and-bound tree, then the plan is evaluated on 5,000 new scenarios; extra samples check the answer is within 1% of the true optimum. This answers my 100-vs-5,000 question from piece 14.
STUCK: "branch-and-Benders-cut", "exact Benders cut", "project-crashing LP" - all new to me. I flipped to the glossary: Benders, SAA and Project crashing are all there and the entries helped (the Benders entry "add a cut ... whenever the plan underestimates that scenario's cost" gave me the idea). Still: "cut" itself assumes I know cutting planes; and "plan underestimates" is loose. "ten further samples bound the distance to the true optimum" - how? I accept it. "true optimum" - of the problem with all possible scenarios, I guess.
JUMP: Dense: three unknown methods in three sentences. For a reader from my course, one plain sentence on WHY decomposition is needed (100 scenarios x LP too big for one MILP?) is missing. "priced" = evaluated, now I am used to it.
CHECK: "Appendix D states the model in full" (piece 14) and "Appendix D compares the alternatives" - both D, fine.
EXPECT: Section 5 Results explaining Table 2.

> LOOKUP while on piece 19: glossary evpi

### Piece 19 — **How plans are compared.** Every plan is priced on the same 5,000 fre
GOT: All plans are evaluated on the same 5,000 scenarios; Model 1's plan is a benchmark but differs from Model 2 in more ways than uncertainty (schedule times, hard deadline, budget at today's duties); Model 2 should win by construction, so what matters is by how much.
STUCK: "Perfect foresight gives the expected value of perfect information (EVPI)." - one compressed sentence, no verb I could hold on to; I flipped to the glossary: entry "WS, EVPI: Expected cost with perfect foresight of each scenario; what that foresight would save." Better, but "WS" is not spelled out, and the body sentence still does not say what is computed (I guess: solve each scenario knowing it in advance, average, subtract from Model 2's cost). "the generator" - guess: the random program that makes scenarios. "one benchmark" - so are there other benchmarks? Only EVPI is named.
JUMP: This piece partly answers my piece-17 worries (hard deadline explains why Model 2 can be cheaper than Model 1's nominal optimum; budget only at today's duties explains $877k > $800k). Honest paragraph; I would have liked it BEFORE Table 2.
CHECK: none.
EXPECT: Section 5 Results.

### Piece 20 — ## 5 Data
GOT: The 6,023 inputs are labelled sourced (40%), derived (18%) or simulated best guess (42%), because many values (setup charges, capacities, delay spread) are private and had to be estimated openly.
STUCK: Heading "Why three labels." - I did not know of any labels before; understood after reading. "freight indices" - guess: published average shipping prices. "consigned-assembly terms" - OK from piece 7. "tier-3 part" - tier as tree level again. "fixture costs" - unknown word, not important.
JUMP: Clear and well argued; the examples for each label help. I did not flip to Figure E.1; the percentages are in the text. This finally explains "42% ... simulated best guesses" from the abstract and box.
CHECK: 40+18+42 = 100, OK. "simulated best guess" here vs "estimates" in abstract - same. Order: Data comes after both models and after Table 2 floated in; I would expect data before results, which it is, so fine.
EXPECT: More on data (which values matter most), then Results.

### Piece 21 — **A limitation.** Best guesses account for 31% of the humanoid plan's 
GOT: Best guesses make up 31% / 50% / 75% of the three plans' cost, and four key Model 2 inputs (ψ basis, sale prices, expediting price rise, tariff probabilities) are pure judgment, so results show model behaviour, not real prices.
STUCK: "anchored on sourced 2026 figures" - "anchored" = based on, guess. "the rental basis of ψ" - still not clear what is rented (asked in piece 15). "humanoid plan's cost" - which plan, Model 1's or Model 2's? Not said.
JUMP: Follows well from the labels. Open question: with 75% of the AMR cost guessed, how much should I trust the AMR's +5.3%? The piece says "not what suppliers would charge" which is honest. I expected a sensitivity test to be promised here.
CHECK: none.
EXPECT: Section 6 Results: text about Table 2.

### Piece 22 — ## 6 Results
GOT: One order of ten robots per robot type; the deadline is halfway between the earliest possible ready day and the cheapest plan's ready day; budgets are round numbers above the cheapest cost; SAA gaps under 0.24%.
STUCK: "SAA gaps" - I connect it to piece 18's "distance to the true optimum, targeted below 1%", but the name "SAA gap" is new. "earliest possible ready day" and "the cheapest plan" - computed by Model 1 under nominal conditions, I assume; not said.
JUMP: Finally explains deadlines and budgets that Table 2 showed two pages ago. Follows fine. The deadline choice "halfway" is arbitrary and is exactly where Model 1 goes wrong later (I guess), so one sentence on why halfway would help.
CHECK: 144 / 78 / 100 and $800,000 / $250,000 match Table 2. "36% extra cost of the fastest humanoid plan over the cheapest" (box) - probably connects to "earliest ... cheapest" here; not yet shown.
EXPECT: 6.2: Model 1's plans, maybe a map of the route.

### Piece 23 — ### 6.2 The optimal plans
GOT: A one-sentence pointer: Table 2 has the plans and costs, Figure 2 maps the two humanoid plans.
STUCK: none.
JUMP: None; this is the first time the text refers to Table 2, which I saw six pieces ago (piece 17). I still remember it, but I would flip back now.
CHECK: none.
EXPECT: Figure 2, a map, then text explaining why the plans differ.

### Piece 24 — [You turn to page 4. This figure spans the top of the page.]
GOT: A map of the two humanoid plans: Model 2 swaps four makers (linear actuators, rotary actuators, battery, head camera) for makers in China and sends all imports by air, while Model 1 uses Germany, Vietnam and one sea shipment.
STUCK: none in words. On the map: the Ningbo dot looks black (the "both" colour?) although Ningbo is a "Model 2 only" maker, while Nanchang's dot is blue - I was unsure what dot colour means. Overlapping arcs from Shenzhen/Taipei are hard to count.
JUMP: Easy to read; the inset table of changed parts is the most useful part. First time I see real part and company names. Raises the key question: why does the uncertainty model move TO China and TO air? I expect the next text to answer. The plant "builds arms, legs, torso, head" answers my piece-17 question about 41 parts vs 9 makers (partly).
CHECK: Consistent with Table 2: China 4 -> 6 (Germany and Vietnam replaced, two China-to-China swaps), sea 1 -> 0, air 6 -> 7, truck 2 (Florida, San Francisco). "sea, 33.5 days" matches Figure E.2. Caption "all with makers in China" - reread once ("replaces ... all with" is awkward).
EXPECT: Text explaining why Model 2's plan differs and why it is cheaper.

### Piece 25 — **Humanoid.** Model 1 buys from nine outside makers: four in China, on
GOT: Restates the humanoid plans in words: Model 1 uses nine makers with rotary actuators by sea and is ready on day 142.5 at $778,482; Model 2 keeps five makers, replaces four with Chinese ones, flies everything.
STUCK: "one force-sensor grade" - "grade" = type/quality level, guess. "the other imports fly" - fine.
JUMP: Understood on first read, but it mostly repeats Table 2 and Figure 2; still no WHY. The last sentence ("No humanoid plan can avoid China") is a new side fact, not connected to the two questions.
CHECK: All numbers match Table 2 and Figure 2 (9 makers, 4 China, 142.5, $778,482, 33.5 days). "1.5 days inside the deadline" = 144 - 142.5, OK.
EXPECT: Cobot and AMR plans in the same style, then the cost comparison.

### Piece 26 — **Cobot and AMR.** The cobot plans are nearly identical: Model 2 moves
GOT: Cobot plans differ by one move of ten circuit boards from Thailand to a Chinese maker; for the AMR, Model 2 buys all boards turnkey from one Thai maker instead of two consigned board makers fed by Chinese chip makers, removing three Chinese makers.
STUCK: "which keeps the other boards" - reread: PCBCart still makes the other boards. "power semiconductors" - a part, fine. "turnkey"/"consigned" - had to recall piece 7 (19 pieces ago); here is the first time the distinction matters.
JUMP: "removing three Chinese makers" - I tried to count: two consigned board makers + two Chinese input makers; which three go? I could not reconstruct it (maybe one board maker is itself Chinese). Still no reason given for any change; I am collecting "what" without "why" for three pieces now.
CHECK: Matches Table 2: cobot makers 7 -> 8, China 2 -> 3; AMR makers 12 -> 9, China 8 -> 5. Interesting: for the humanoid Model 2 moves INTO China, for the AMR OUT of China - no comment on this yet.
EXPECT: 6.3: costs under scenarios and the explanation.

### Piece 27 — **Cost on the same scenarios.** Priced on the same 5,000 scenarios, Mo
GOT: Model 1's humanoid plan pays for on-time makers but is late in 86% of scenarios and its cost rises to $914,236 under escalation (over budget in four of six states); Model 2's plan is cheaper in every tariff state but always late (25 days), because no plan within budget in all states can be on time, so it accepts capped late cost.
STUCK: "sea leg" - leg = part of the journey, guess. "before any delay" - reread: cost of plan only, without late/expediting cost. "tariff state ... escalation" recalled from piece 16.
JUMP: This is the heart of the paper and it is packed into one paragraph; I read it twice. (a) The sentence "No plan that fits the budget in every state is on time even under nominal conditions" is the real explanation of the 100%-late puzzle from piece 17, but it comes last and is easy to miss. So Model 2 wins partly because it is ALLOWED to be late and Model 1 is not - is 13.6% then the "value of modelling uncertainty" or the value of dropping the hard deadline? (b) Sea voyage 33.5 vs median 37 is only 3.5 days; it does not explain 34 days late on average - what causes the rest (supplier delays?) is not said. (c) Why Model 2 picks MORE Chinese makers yet is cheaper under escalation is not explained. (d) Why fly everything if it is late anyway?
CHECK: "accepts a late cost capped at C" - but 25 days x $279 x 10 = about $70k, below C = $150,000, so the cap is mostly not reached? Numbers 13.6/0.7/5.3, 86%, 34, 25 match Table 2.
EXPECT: The same explanation for cobot and AMR, then EVPI / speed-cost trade-off (the 36%).

> LOOKUP while on piece 28: figure f.1

### Piece 28 — ### 6.3 Further findings
GOT: In Model 1, without a budget the cheapest humanoid plan costs $640,732 (ready day 200); the 144-day deadline adds 21.5% and the fastest plan (day 87.5) adds 36%; cobot and AMR only 5% and 15%. This explains the box's "36%" from piece 3.
STUCK: none. "With no budget" - reread: means budget constraint removed, not "having no money".
JUMP: Clear. I flipped to Figure F.1: a clean step curve, easy to read, and it confirms the deadlines are halfway (humanoid 87.5..200 -> 144; cobot ~52..104 -> 78; AMR ~57..142 -> 100). I think this finding should come BEFORE piece 27: knowing that the 144-day deadline costs Model 1 21.5% makes the Model 1 vs Model 2 story (paying for speed that is not delivered) much easier. The heading "Further findings" starts a numbered list right after an un-numbered main finding; fine.
CHECK: $640,732 x 1.215 = $778,48x matches "$778,482". OK.
EXPECT: Finding 2: probably EVPI, or duality (value of one more robot), or Phase I.

> LOOKUP while on piece 29: figure g.1

### Piece 29 — 2. **The price of a late day decides how much speed to buy.** Varying 
GOT: Changing the late price ψ for the humanoid gives three regimes: under $100 the cheapest plan (88 days late); from $100, $51,000 more buys speed (26 days late); from $730 every scenario pays the ceiling anyway, so the cheapest plan comes back.
STUCK: "(Figure G.1, in sample)" - "in sample" is jargon; I guess: measured on the 100 solving scenarios, not the 5,000. "$51,000 more up front" - "up front" idiom; guess: in the day-0 plan cost. "paying the ceiling is cheaper than speed" - compressed, reread; understood with the figure.
JUMP: I flipped to Figure G.1 and it helped a lot; this is a nice result. But: text says in the third regime "the cheapest plan returns", while the figure shows about 99 days late there, not 88 as in the first regime. Same plan, different lateness? (Maybe no expediting once the ceiling is paid - not said.) The shaded "Buys speed" band ends near $450 but the text says the switch is "from $730". Caption says "above the ceiling, lateness is cheaper again" - the ceiling is C in dollars, the axis is ψ; "above the ceiling" confused me.
CHECK: "base case $279" in the figure - "base case" was the name of a tariff state in piece 16; two uses. 26 days (in sample) vs Table 2's 25.0 (5,000 scenarios) - consistent given "in sample".
EXPECT: Finding 3: EVPI or the value of information; maybe order of 100.

### Piece 30 — 3. **Some lateness cannot be bought off.** However high $\psi$ is set,
GOT: Even with a very high late price, about 14% of AMR and 35% of cobot scenarios remain late because makers are fixed before the scenario is known; knowing the scenario in advance would save only 1.8-2.9% (EVPI).
STUCK: "cannot be bought off" - idiom; guess: cannot be removed by paying. "EVPI" - recalled from piece 19 and glossary; here it is finally a number, but 1.8-2.9% of what and for which robots (three robots, a range of two numbers)?
JUMP: The two sentences seem to pull in opposite directions: lateness stays "mostly because makers are chosen before the scenario is known", yet perfect foresight "would save only" 1.8-2.9%. If not knowing the scenario is the cause, I expected foresight to be worth a lot. I had to fill in: lateness is frequent but cheap. Also "however high ψ" - but piece 29 said that at high ψ the ceiling makes the model give up on speed; is the ceiling removed here? And the humanoid is not mentioned (100% late).
CHECK: AMR "14 of 100" fits Table 2 "14.1%". Cobot "35 of 100" vs Table 2 Model 2 "50.5%" late - different conditions (high ψ vs base ψ), but it made me stop.
EXPECT: Finding 4, maybe order of 100 robots or duality / Phase I results promised in Table 1.

### Piece 31 — ## 7 Limitations
GOT: Three limitations: many inputs are guesses and only ψ and C were varied; no backup supplier is possible; some SAA gaps exceed the 1% target or are not proven.
STUCK: "when a delay reaches its cap" - a cap on delays was never mentioned in the main text (only the ceiling C on late COST); what is capped? "The premium for buying elsewhere ... is not charged" - reread twice; guess: in reality you would buy from another supplier at extra cost, the model ignores this. "2.8% at the 95% upper end" - guess: upper confidence bound. "the humanoid and AMR gaps are comparisons rather than proofs" - I do not understand: which gaps, compared with what? "Two supplementary cobot runs" - never mentioned before.
JUMP: Results ended sooner than I expected: Table 1 promised LP duality ("value of one more robot") and Phase I ("why a request is infeasible") but no result of either appeared in Section 6. The order of 100 is only a limitation here; its result is not in the body. "Only ψ and C were varied" - C variation was not shown in the body (only ψ).
CHECK: "second supplier" vs "maker" - supplier is back. "No backup sourcing ... so some scenarios stay late at any price" vs piece 30's reason "makers are chosen before the scenario is known" - two slightly different reasons for the same fact.
EXPECT: Conclusion.

### Piece 32 — ## 8 Conclusion
GOT: Conclusion: Model 1 finds the cheapest nominal plan and shows speed is expensive (up to 36%); on the scenarios its plans cost 0.7-13.6% more than Model 2's, most where it buys speed that does not arrive; numbers illustrate the method, not real costs.
STUCK: none now; "pays for speed that the scenarios do not deliver" is clear after Section 6 (it was not in the abstract).
JUMP: Follows. But it is almost a copy of the abstract and does not answer the second research question in plain words ("How does that plan change?" - e.g. Model 2 gives up the deadline, moves to cheaper makers, accepts capped lateness). The key insight I took from piece 27 (the budget-in-every-state rule forces the humanoid plan to be late) is missing. No advice for the robot maker and no future work.
CHECK: Numbers match abstract and Table 2. "describe the method" vs abstract "illustrate the method" - same.
EXPECT: References, then appendices (glossary, factors left out, full Model 1).

### Piece 33 — [END OF THE MAIN BODY — a pause before the references and the appendix
Q1. A robot maker in the San Francisco Bay Area decides, for an order of N robots, which outside maker supplies each part, how many units at which price level, and by which lane and mode each shipment travels, to minimize total landed cost (Model 2: expected landed cost plus expediting and late cost).

Q2. A plan is the set of day-0 choices: one maker for each part (turnkey or consigned), the quantity and its price tier (pilot or volume), and a lane and transport mode for every shipment; in Model 2 also the promises to enter customs before a duty increase.

Q3. Because parts are made in parallel by different makers and joined in an assembly tree; a maker waits only for its slowest input, so the ready day is the longest chain of making + transit through the tree (critical path), not the sum.

Q4. It meets the deadline (day 142.5 vs 144) only under nominal conditions: today's tariffs, scheduled transit days and quoted lead times. The schedule is the fast end of real voyages (33.5 days is about the 21st percentile; median 37), and suppliers are delayed too, so with only 1.5 days of slack the sampled scenarios make it late 86% of the time, 34 days on average.

Q5. Better by expected total cost on the same 5,000 scenarios ($772,404 vs $877,268, i.e. Model 1's is 13.6% dearer). Model 2 chooses cheaper makers (more in China), stays inside the budget in every tariff state, and accepts a late cost per day (capped at C) instead of paying for speed that does not arrive; it is also late fewer days on average (25 vs 34). The paper says no plan that fits the budget in every tariff state can be on time anyway.

Q6. 13.6%: extra expected cost of Model 1's humanoid plan over Model 2's on the 5,000 scenarios. 36%: extra cost of the fastest possible humanoid plan (day 87.5) over the cheapest one (day 200) in Model 1. 42%: share of the 6,023 input values that are simulated best guesses. $150,000: the ceiling C on late cost for ten humanoids, 15% of the order's sale value, where the customer could cancel.

Q7. Not fully, and the paper says so: Model 1 differs from Model 2 "in more than uncertainty" - it plans on scheduled transit days, treats the deadline as hard, and checks the budget only at today's duties. Also the scenarios come from the same generator Model 2 optimizes over, so Model 2 is expected to win; "the result is the size of the gap". The paper did not tell me how much of the gap comes from each difference.

Q8. That a plan made for nominal conditions is fragile: it pays for speed it does not get, and a stochastic model that prices lateness finds cheaper plans (0.7-13.6%), while the numbers only illustrate the method. I believe the direction, not the size. What most weakens my trust: the 13.6% mixes the effect of uncertainty with the effect of a hard deadline versus a priced one (and the 42% guessed inputs, including ψ, C and tariff probabilities, which are exactly the numbers that drive the result).

Q9. (1) "lead time" exactly (versus making days / supplier delay) - not in the glossary; (2) "customs entry promise" before a duty increase; (3) "Benders cut" - I can repeat the glossary but not explain it; (4) "SAA gap ... comparisons rather than proofs"; (5) "a delay reaches its cap" / "duty-free spares to unused makers" from Table 1.

Q10. Piece 27 ("Cost on the same scenarios"). It carries the whole argument in one paragraph: 86% late, tariff states, over budget in four of six states, Model 2 cheaper in every state but always late, and the last sentence "No plan that fits the budget in every state is on time even under nominal conditions" which is the real reason. I had met the surprising Table 2 numbers ten pieces earlier with no explanation, and here I had to combine the budget rule from piece 14, the ceiling from piece 15 and the tariff states from piece 16 at once. Second place: Table 2 arriving (piece 17) in the middle of Section 4 before the method and the comparison rules.

### Piece 34 — [Page 5 begins the back matter]
GOT: Thirteen references: industry/web sources for costs, tariffs, freight and supplier data, three contract sources for late charges, and two for the stochastic-programming method.
STUCK: none. "liquidated damages" in [11] - I think this is the legal name for the per-day late charge; the body never used this word.
JUMP: For a student who has not studied stochastic programming, there is no textbook reference for SAA or Benders - [12] is a conference talk and [13] a survey, neither easy to obtain or start from. No reference for the course itself or for MTZ. [3] is a US import rule cited from a web guide by a "Communications Commission" - looks odd to me, I cannot judge.
CHECK: The body cited [1]-[13]; I recall seeing [1,2], [3], [4,5,6], [7], [8], [9,10,11], [12,13] - all used.
EXPECT: Appendix A glossary.

### Piece 35 — ## Appendix A: Glossary
GOT: The glossary: 17 short entries for MILP, landed cost, turnkey/consigned, scenario, tariff state, stages, recourse, EF, Benders, SAA, ψ and C, WS/EVPI, robust Γ, percentiles, MTZ, Section 301/232, project crashing.
STUCK: "WS" - never spelled out (I do not know what the letters stand for). "Robust (Γ)", "Extensive form (EF)" and "Section 301, 232" were not used in the main body at all, so I do not know yet why they are here (later appendices, I guess). "hit their bad case" - "bad case" appeared in Figure E.2 without definition and is still not defined here.
JUMP: Entries are plain and helped (stages, recourse, tariff state are better here than in the body; "First / second stage" would have saved me effort in pieces 14-15). Missing words I needed: lead time, lane, tier (two meanings), expedite, customs entry, nominal, in sample, SAA gap, optimality gap, critical path. Order is neither alphabetical nor clearly by first use, so finding a word needs scanning.
CHECK: Landed cost entry lists "fees, insurance" - piece 7 says "customs fees", Table 1 "broker fees". "a delay for every supplier" - supplier, while turnkey entry says "maker".
EXPECT: Appendix B: the 13 factors left out.

### Piece 36 — ## Appendix B: Factor screening
GOT: Of 22 candidate factors, 3 were required, Model 1 added 2, Model 2 added 4, nine are left for future work and four excluded, with a test that a factor enters only if it can change a choice or feasibility.
STUCK: "duty drawback", "trade zones", "transfer pricing" - trade/tax jargon, unknown to me; not explained, but they are only names of excluded things. "Section 232 or 301" - glossary just told me. "led by" - guess: the most important of them are.
JUMP: Understood on first reading. This clears up piece 8's confusing "Both models include ... Model 1 adds ... Model 2 further adds": 3 required, +2 in Model 1, +4 in Model 2. The same clear counting could be in the body.
CHECK: 3 + 2 + 4 + 9 + 4 = 22; 9 + 4 = 13 matches piece 8's "13 candidates left out". OK.
EXPECT: Appendix C: full statement of Model 1 (sets, variables, objective, constraints).

### Piece 37 — ## Appendix C: Model 1: full formulation
GOT: Setup for the full Model 1: a "choice" i is a maker's site plus turnkey/consigned path (the plant's own steps are consigned choices); an "option" a = (i, j, m) ships choice i's part to consigned choice j by mode m.
STUCK: "choice" and "option" - two new technical words whose everyday meanings are the same; I must hold them apart by force (choice = node, option = arc). "buying path" - guess: turnkey or consigned. "all orders" - orders to makers, not the order of N robots; reread.
JUMP: The body spoke of "makers" and "lanes"; in eq. (1) i and j were parts ("t_j is the day part j is ready") and a was a "lane". Now i and j are choices and a is an "option". I had to re-map everything. This does answer my piece-12 question (ready day belongs to a maker choice, not only a part).
CHECK: "sea, air, truck or rail" - the body said "157 transport lanes by sea, air or truck" (piece 6); rail is new. "lane" (body) vs "option" (appendix). "the buyer sends the inputs" - buyer = robot maker again, consistent with glossary.
EXPECT: Sets and parameters table, then variables.

### Piece 38 — TABLE C.1. Sets of Model 1
GOT: The sets of Model 1: choices K (turnkey/consigned), the part each choice makes and its inputs, price tiers per choice, options A with in/out/import/border subsets, and customs entries E.
STUCK: "Customs entries k (one supplier site, one mode, into the plant)" - "customs entry" was a puzzle in piece 14 and is still not defined; guess: one import paperwork event that groups several options. "A^imp: imports into the US" vs "A^x: options that cross a border" - why two sets? (some borders are not the US one, I guess.) The letter C/𝒞 now means three things: 𝒞(p) inputs of part p, superscript C = consigned, and C = late-cost ceiling in the body. Superscript T = turnkey next to 𝒯_i = tiers.
JUMP: Readable as a table. r as "final assembly" is a choice, fine.
CHECK: "supplier site" - supplier / maker / site again. "recipe" consistent with Table 1.
EXPECT: Parameters table, then decision variables.

### Piece 39 — TABLE C.2. Parameters of Model 1
GOT: Parameters of Model 1: order size, deadline, budget, recipe coefficients, tier limits, capacity, unit and setup costs, shipping cost, times (turnkey quote, make time, transit), customs value and duty rates, entry fees, US-content flag and floor, horizon and big-M.
STUCK: "Turnkey quote Q_i" - quote of what? price or days? It is grouped with times, so I guess quoted lead time in days - finally the "lead time", but not called so. "drayage" - unknown word. "customs bond", "processing fee", "broker" - customs jargon, guessable as fees. "stencils" - unknown, unimportant. "each with a minimum $\underline F$" - one symbol for two different minimums?
JUMP: none in logic; it is a list.
CHECK: Symbol clashes: m is the mode in a = (i, j, m) (piece 37) and m_j is the make time here; u_i is "1 if US-made" here but was the tour position in eq. (1); "make time" here vs "making days" (piece 12) vs "lead times" (body). "tier" here = price tier. H "Horizon" vs "planning horizon" fine.
EXPECT: Decision variables, then objective and constraints.

### Piece 40 — **Decision variables.** $q_i\ge0$: units bought from choice $i$, of wh
GOT: Decision variables: units q_i (and per tier q_it), tier binary σ_it, choice-used binary z_i, shipped units x_a, option-used binary y_a, ready day t_i, entry-used binary δ_k, and fee/bond amounts per entry.
STUCK: "mpf" superscript - not spelled out (guess: "m... processing fee"). t is both a tier index (q_it, σ_it) and the ready-day variable t_i. x_a here is continuous units shipped, while in eq. (1) x_ij was the binary tour arc (that was the TSP side, OK).
JUMP: Clear and standard; matches Table 1 (one binary per tier, big-M link between x and y).
CHECK: t index vs t_i variable; otherwise consistent with eq. (1) (y_a, t_j).
EXPECT: Objective function.

### Piece 41 — **Objective: total landed cost.** 
GOT: The objective is making cost by tier + setups + per-unit shipping cost + per-entry customs charges, and the per-unit shipping cost λ_a is freight by weight + duty and harbor fee on imports + insurance across borders + 15%-a-year capital cost for days in transit.
STUCK: "$\eta$" is not named in the "where" list (I infer: harbor fee rate). "$o(i)$" not defined (I infer: country of choice i). "carrying rate" - guess: interest rate on value in transit; this finally explains "cost of capital in transit" from piece 7. The indicator symbol 1[...] is fine.
JUMP: Good: the underbraces naming each term make the objective easy to read. The last sentence ("Every term is linear or a fixed charge on a binary variable, so the model is a MILP") is a nice check for a course reader. One thought: duty is on customs value V̂_i per unit - fine.
CHECK: Landed-cost list in piece 7 (parts, setup, freight, tariffs, customs fees, insurance, capital) matches these terms; "harbor fee" is new but small. "duty" / "tariff" both used.
EXPECT: Constraints: flow/recipe, tiers, linking, timing, budget, US content.

### Piece 42 — **Flow and recipe**  (minimum-cost flow, product–resource recipes).
GOT: Flow and recipe constraints: the plant builds exactly N robots, every unit bought is shipped onward, and each consigned maker receives at least the recipe amount of each input; extras are spares bought only when a price break makes more units cheaper.
STUCK: "product-resource recipes" - the course model name, OK. "price break" - guess: the quantity where the volume price starts. "shipped on" in "(C2)" - "on" = onward; I first read "shipped on (C2)".
JUMP: Clear; the one-line words after the equations are exactly what I need. This finally explains Table 1's "inputs >= recipe, so spares may ship" (piece 10). Turnkey makers have no input rows - follows from the definition.
CHECK: Label clash: constraints are tagged "(C1)", "(C2)", "(C3)" while the equations just above were "(equation C.1)" and "(C.2)". "eq. (C.2)" in Table C.2 means the λ formula, but "(C2)" here is a flow row - easy to confuse.
EXPECT: Price tiers and linking constraints.

### Piece 43 — **Linking and logic**  (big-M linking, binary logic).
GOT: Linking and logic rows: flow only on a used option, an option only between two used choices, purchases only from a used choice (with a small minimum), a site is turnkey or consigned but not both, and each input comes from one supplier by one mode.
STUCK: "a token amount $\underline q_i$" - "token" = small symbolic amount, guess; $\underline q_i$ is not in the parameter table C.2 (the minimum order there is L_i1). Is the token amount the same as the minimum order? Unclear.
JUMP: Standard and clear. I think (C5b) "y_a <= z_j" is Table 1's "a second link stops duty-free spares to unused makers" (piece 10), but the text here does not say "duty-free" or why such spares would otherwise be shipped; the puzzle from Table 1 is only half solved. The big-M here is simply the capacity Ū_i - good.
CHECK: "(C5, C5b)" and "(C6b, C6)" - odd numbering with letters. "one supplier" - supplier/maker again. "(s,T)" uses T for turnkey; fine.
EXPECT: Price tiers / fixed charges, then timing rows.

### Piece 44 — **Timing**  (precedence constraints, switched by big-M).
GOT: Timing rows: a turnkey part is ready at its quoted day, a consigned part is ready after its slowest input arrives plus its own make time (big-M switched), and the robot's ready day must be at most D; again the tree/critical-path explanation.
STUCK: "ready on its quote" - confirms Q_i is a number of days (my guess in piece 39). "no row (C11) is needed" - there is no (C11) anywhere; the numbering jumps from C10 to C12 and the text mentions a row that does not exist. I do not know what C11 would have been.
JUMP: "Steps in the buyer's own plant ... are not allowed to overlap in time" - a new rule with no constraint shown; how is it modelled (which row)? It also seems to go against "made at the same time" for the plant's own modules; left open. The rest repeats pieces 11-12 almost word for word (fine for an appendix, and it is clear).
CHECK: Consistent with eq. (1) (now "option" instead of "lane"). "make time" (here) vs "making days" (piece 12). In C9, t_i >= Q_i z_i for turnkey; good.
EXPECT: Price tiers, customs fees, budget and US-content rows.

### Piece 45 — **Budget and import fees**  (knapsack row, fixed charges).
GOT: Budget row Z <= B; an import switches on its customs entry, which pays fixed charges once; the processing fee and bond are max(rate x value, minimum), written as two lower bounds each.
STUCK: "exact because the cost is minimized" - compressed but I know the trick (max as two >= rows under minimization). "opens its customs entry" - now I understand a customs entry as a fixed-charge event per supplier site and mode. "bond" computed on value plus duty - customs detail, fine.
JUMP: "Z <= B" is called a "knapsack row", but Z is the objective being minimized: the row can never change the optimal plan, it can only make the model infeasible. So in Model 1 the budget does nothing unless it is too small? The paper does not comment. (In Model 2 "budget in every tariff state" is where it bites, I think.) Calling this a knapsack is a stretch for me.
CHECK: $\underline F^{mpf}$, $\underline F^{bond}$ here vs single "$\underline F$" in Table C.2. "mpf" still not spelled out.
EXPECT: Price tiers and US-content row, then maybe duality / Phase I use.

### Piece 46 — **US content**  (humanoid and AMR only).
GOT: The US-content row: among the choices that feed final assembly, US-made value must be at least 65% of total value; applies to humanoid and AMR only, and never binds because the plant builds the modules.
STUCK: "$\mathcal{L}$" and "$V_{it}$" are new symbols not in Tables C.1/C.2 (defined here in the text, fine). $V_{it}$ (value per unit by tier) vs $\hat V_i$ (customs value per unit) - two "values"; is V_it the price κ_it? Not said.
JUMP: Clear. Answers my piece-7 question: the cobot is exempt. And shows the linear form of the share (my piece-13 remark). Since it is checked only on modules built in the plant, it is trivially satisfied - so the rule plays no role in any result; the body gives it a lot of space (pieces 2, 5, 7, 8, 13) for that.
CHECK: Matches piece 13 ("did not bind in any case solved").
EXPECT: Price tier rows, which I have not seen yet.

### Piece 47 — **Price tiers**  (fixed charges and tiered prices).
GOT: Price-tier rows: quantity is split over tiers, a tier's quantity lies between its start and end when its binary is on, and exactly one tier is on for a used choice, so all units pay that tier's price and orders below the minimum are impossible.
STUCK: "all-units discount" - guess from the sentence: the lower price applies to every unit, not only those above the break. Fine.
JUMP: Clear, standard. Now I see (C19) with L_i1 = minimum order already forces q_i >= minimum when z_i = 1, so what is the extra "token amount" row (C6b) for? Left open. I would have put tiers before budget (they define q_it used in the objective), but not a problem.
CHECK: none.
EXPECT: How duality and Phase I are applied; or Appendix D (Model 2 in full).

### Piece 48 — **Ties.** Among plans of equal cost, the model takes the one with the 
GOT: Tie-breaking: minimize cost, then minimize the robot's ready day with cost fixed at its optimum, then minimize cost again with the ready day fixed.
STUCK: none.
JUMP: Clear. Small open question: why a third solve (minimize Z again with t_r held), if Z is already at its optimum? Piece 13 spoke of "a second solve"; here there are three steps.
CHECK: Piece 13: "a second solve then selects the earliest-ready plan" vs here three minimizations.
EXPECT: Figure C.1 (already seen) and then Appendix D.

### Piece 49 — FIGURE C.1. Caption: **Model 1 is assembled from course models, one pe
GOT: Figure C.1 again (I flipped to it at piece 11): a chain Input makers -> Part maker -> Ready day -> Lane and mode -> Robot plant with the course model and lecture for each step.
STUCK: none.
JUMP: As a summary of "which course model does what" it works well and I like it here at the end of Appendix C. But the body cited it twice with different promises: piece 9 "Figure C.1 traces one part through them" (roughly true) and piece 11 "The recipe is a tree that converges on final assembly (Figure C.1)" (not true: there is no tree in it). "Ready day" as a box between "Part maker" and "Lane and mode" still reads like a physical stop.
CHECK: Figure says "Deadline · L20, budget · L8" and "Price tiers + setups · L10", consistent with Table 1. "ocean" vs "sea".
EXPECT: Appendix D: Model 2 in full, and the comparison of solution methods.

### Piece 50 — ## Appendix D: Model 2: full formulation
GOT: Model 2 setup: 100 sampled scenarios, each with one of six tariff states with probability P_ξ, scenario weight = state probability divided by number of scenarios in that state; a scenario fixes transit days, turnkey quotes (quote + supplier delay) and what expediting can buy and its price.
STUCK: "$|\Omega_{\xi(\omega)}|$" - not defined; I infer: number of sampled scenarios with the same tariff state as ω. "$p_\omega$" - p was the part index (p(i), 𝒞(p)) in Appendix C; now a weight. "S = 100 for the plan" - "for the plan" = for solving, guess.
JUMP: "the quote plus that scenario's supplier delay" is the first clear statement that supplier delay = extra days on the turnkey quote; this settles my lead time / supplier delay question from pieces 2-16. Do consigned make times m_j also vary? Not said. Why weights p_ω instead of 1/S? I think it connects to piece 14's "averaged exactly over the six tariff states", but the reason is not given.
CHECK: 100 scenarios consistent with Figure 1 and piece 18.
EXPECT: Tables of Model 2 symbols, first-stage and second-stage variables.

### Piece 51 — **First-stage variables**  (decided on day 0, before the scenario is k
GOT: First-stage variables = Model 1's variables without ready days, plus a promise binary per entry and new duty, the customs value exposed to each new duty, the bond per tariff state, and a binary per scenario saying it pays the ceiling.
STUCK: "promises to clear" - "clear" = pass customs, guess. "new duty n" - n indexes scheduled duty increases, guess; not introduced. "exposed to" - guess: value that will pay the new duty. "$z^c_\omega$" superscript c next to $c^{bond}$ and C.
JUMP: The heading says "decided on day 0, before the scenario is known", but $z^{\mathrm{c}}_\omega$ has a scenario index ω and says whether THAT scenario pays the ceiling. How can it be decided before the scenario is known? Piece 15 said the binary is put "in the first-stage problem" so that each scenario stays an LP - so it is first-stage only in the solving sense, not in the timing sense. The heading misled me; I reread piece 15 in my head. Same doubt for $c^{bond}_{k\xi}$ (depends on tariff state).
CHECK: "decided on day 0, before the scenario is known" vs a variable indexed by ω.
EXPECT: Second-stage variables and the objective.

### Piece 52 — **Second-stage variables**  (one copy per scenario): $t_{i\omega}$, re
GOT: Second-stage variables per scenario: ready days, days bought back on each option by each expediting segment, days late, and days by which an entry misses its duty promise.
STUCK: "expediting segment s" - "segment" not defined; guess: the three ways of expediting from piece 14 ("faster port handling, a premium service or a faster mode"), which Figure 1 called "3 levers". So one thing has three names: ways / levers / segments. The index s was a "site" in (C7) and S is the number of scenarios. Superscript "p" = promise, guess.
JUMP: Follows from piece 51. Expediting is only on options (transit), not on a maker's making days - so supplier delays cannot be bought back? I infer yes; this may be why "some lateness cannot be bought off" (piece 30). Not said here.
CHECK: "levers" (Figure 1) vs "segment" (here).
EXPECT: Model 2 objective and constraints.

### Piece 53 — **Objective: expected cost.** 
GOT: Model 2 minimizes the probability-weighted plan cost over tariff states (Model 1's cost + state bond + new duties on exposed value) plus the weighted scenario cost: the ceiling C if the scenario's binary is on, plus an LP value 𝒬_ω of expediting, late days and missed promises.
STUCK: "(0 if the state does not hold it)" - "hold" = contain; reread. "$\mathcal{Q}_\omega$" (scenario LP value) next to "$Q_{i\omega}$" (turnkey quote) - same letter. "$\psi^{\mathrm p}$ ... set so high that the plan only promises what it can keep" - understood, a penalty.
JUMP: The underbraces again make the objective readable; this is the clearest statement of Model 2 so far and it explains "averaged exactly over the six tariff states" (first sum uses P_ξ exactly; second uses samples). How $z^c_\omega$ switches off $\psi N \ell_\omega$ is promised but not yet shown (a constraint must come).
CHECK: Piece 14 said "a kept promise avoids the new duty, and a broken one pays it". Here a missed promise pays ψ^p per day, "set so high" that promises are never broken, and the duty is paid on $V^{new}_{kn}$ decided in the first stage. So a "broken promise" never pays the duty in a scenario; the body sentence does not match the formulation as I read it.
EXPECT: Second-stage constraints (timing with expediting, lateness, ceiling).

### Piece 54 — **First-stage constraints.** Model 1's (C1)–(C8), (C14), (C15), (C17) 
GOT: First-stage constraints: most of Model 1's rows unchanged, timing moved to the second stage, budget and bond required in every tariff state, and new rows saying only a used entry can promise and an entry's full value pays the new duty unless it promised to clear before it.
STUCK: none new; "(C13')" primes fine. $\bar V_k$ as a big-M, explained.
JUMP: Clear, each row gets one plain sentence. (C13') "The plan fits the budget whichever tariff state comes" is the constraint that, by piece 27, forces the humanoid plan to be late - worth pointing out here or there. The whole promise mechanism (w, V^new, ℓ^p, ψ^p) takes many rows; the body never showed any result about promises, so I do not know whether it matters.
CHECK: Consistent with piece 53. This confirms my reading: a promise that would be broken is prevented by the penalty, not charged the duty - against piece 14's "a broken one pays it".
EXPECT: Second-stage constraints.

### Piece 55 — **Second-stage constraints,**  in each scenario $\omega$, with tariff 
GOT: Second-stage rows: Model 1's timing with scenario quotes and transit days minus expedited days; expediting limits per segment; days late = days past deadline unless the ceiling binary switches the row off; promised entries must arrive before the duty date; expediting spend must fit in the remaining budget.
STUCK: "$T^{\mathrm{eff}}_{n\xi}$" - guess: effective date of duty n in state ξ (explained after as "starts, on day"). "rush customs filing", "destination measures" - customs jargon, guessable. "the duty it promised to beat" - "beat" = arrive before, idiom.
JUMP: Long but orderly; I read the paragraph twice because six rows are explained in one block. Good: this finally says what the three expediting "segments" are and that a mode switch only helps for delays "known before departure". Also (S4) explains my Figure G.1 puzzle from piece 29: if a scenario pays the ceiling, ℓ is free, so nothing is expedited and the real lateness is longer (99 vs 88 days) - I worked this out myself, the paper does not say it. Open: late cost is not in the budget row (S6), only expediting - why? And M_a in (S2) uses nominal or scenario τ?
CHECK: Segments here: "rush customs filing ..., a premium service on the same mode, and a switch to the fastest mode" vs piece 14: "faster port handling, a premium service or a faster mode" - same three, slightly different words.
EXPECT: Solution method details: extensive form vs Benders, comparison of alternatives (robust Γ?).

### Piece 56 — **Why this structure.** With the plan fixed, each scenario's problem i
GOT: The structure is chosen so that each scenario with the plan fixed is an LP (a project-crashing problem) whose dual gives a Benders cut, the ceiling switch sits in the first stage to keep it an LP, and every scenario is always feasible so only "optimality cuts" are needed.
STUCK: "optimality cuts" - new; implies there is another kind (feasibility cuts?) that I do not know. "exact Benders cut" - still only the glossary idea. "sits in the first stage" - confirms my reading in piece 51 (a modelling place, not a timing).
JUMP: The feasibility argument is clear and I can follow it with LP knowledge ("with no expediting ... every row holds"). This is a good paragraph for me. It repeats piece 15/18 in part.
CHECK: none.
EXPECT: The comparison of alternative methods promised in piece 18.

### Piece 57 — **Solution accuracy.** SAA bounds the plan's distance from the optimum
GOT: The SAA accuracy check: lower bound = average optimum of 10 samples of 100 scenarios, upper bound = average cost of the best plan on 5,000 fresh scenarios; the best plan is picked on one fresh set and priced on another.
STUCK: Why the average of sample optima is a LOWER bound on the true optimum is not explained; for someone without stochastic programming it is not obvious (I accept it). "its proven bound when the solve was stopped early" - guess: branch-and-bound lower bound. "$\hat x$" = whole plan, while x_a was units shipped.
JUMP: Finally the "SAA gap" of pieces 22 and 31 is defined (UB - LB, I assume; the word "gap" is not written here). Good to have, late.
CHECK: Symbol reuse: M was big-M (M_a) and is now the number of samples; m was mode, then make time m_j, now the sample index. Piece 18 said "solved on a sample of 100 scenarios ...; ten further samples bound the distance" - here it reads as M = 10 samples in total with the plan being the best of the M plans; "ten further" vs "best of the ten" is not the same story.
EXPECT: The comparison of alternatives (EF, robust Γ).

### Piece 58 — TABLE D.1. How Model 2 differs from Model 1
GOT: A side-by-side table of Model 1 and Model 2: view of the future, deadline (hard vs priced), budget (today's duties vs every state), per-scenario decisions, size and solve time.
STUCK: "Benders master" - "master" not defined (guess: the first-stage problem with cuts). "extensive form" is in the glossary. "SAA checks" - the bounds of piece 57.
JUMP: Understood at once. This table is the best summary of the difference between the two models in the whole paper, and I needed it in the main body, before Table 2: the three rows Future / Deadline / Budget are exactly what explains the surprising results (100% late but cheaper; $877k over budget). It is hidden in Appendix D.
CHECK: Agrees with piece 19 ("scheduled transit days, treats the deadline as hard and checks the budget at today's duties only"). The piece-18 claim "Appendix D compares the alternatives" - I have not yet seen alternatives compared (maybe next).
EXPECT: Table of solution-method alternatives.

### Piece 59 — TABLE D.2. Algorithm families considered for Model 2: 14 in all, group
GOT: Six families of algorithms considered for Model 2 with a one-line verdict each: extensive form kept as a check, SAA + branch-and-Benders-cut chosen, others (progressive hedging, robust, chance constraints, metaheuristics/LLM) rejected.
STUCK: "Progressive hedging", "Chance constraints, distributionally robust", "Metaheuristics" - names I do not know, and the one-line verdicts do not teach them (acceptable in an appendix table). "allowing one slip puts every lane at its worst" - could not decode; "slip" = one delay? Why would one slip put EVERY lane at worst? "43% formulation accuracy" - of what? "Benders cuts grow numerically too large" - guess: big coefficients cause numerical trouble.
JUMP: "Extensive form ... (the course method)" - so the course did teach a way to write all scenarios in one MILP; then why does the body say I need methods beyond the course? The table says the extensive form was actually "used" for the cobot and the humanoid order of 100 - the body (pieces 2, 18) says Model 2 "is solved by sample average approximation with Benders decomposition" without this exception.
CHECK: "14 in all, grouped" - six rows; fine. Body: solved with Benders vs here: extensive form used for cobot and humanoid 100.
EXPECT: Appendix E: data details, Figure E.1 and E.2, delay caps and the premium mentioned in piece 31.

### Piece 60 — An earlier version of the late cost rose each day: day $k$ cost $\psi\
GOT: An earlier late-cost rule grew by a factor 1.65 each day and gave an absurd humanoid cost of $191.1M and SAA gaps of 33-56%, so it was replaced by the linear cost with a ceiling.
STUCK: "$191.1M ± $10.8M" - M = million here (M is also big-M and number of samples). "day k" - k was the customs entry index.
JUMP: This paragraph comes after Table D.2 with no heading and no link to it; I did not know why I am being told about a discarded version. It is a note about the project's history, not about the model. If kept, it needs one sentence of purpose ("why the late cost is linear") and belongs next to eq. (2) or eq. (D.3).
CHECK: none.
EXPECT: Appendix E on data.

### Piece 61 — ## Appendix E: Data
GOT: The data were compiled by an AI research assistant (Claude) from 1,038 sources, each recorded with its value; disagreements are resolved by the better-documented value and scripts flag outliers and inconsistent tables.
STUCK: "flag outlying prices" - flag = mark; "outlying" = outliers. Fine.
JUMP: Understood. New and important fact that the main body's Data section (pieces 20-21) did not mention: an AI assembled the data. As a reader judging trust, I would want this in Section 5, not only here. Who checked the AI's values? Not said.
CHECK: "1,038 sources" vs "6,023 input values" - compatible.
EXPECT: Figure E.1 (labels) and E.2, delay distributions.

### Piece 62 — FIGURE E.1. Caption: **Tariffs and prices are mostly sourced; best gue
GOT: A stacked bar chart of the three labels for eleven kinds of inputs: tariff rates and unit prices are mostly sourced, while setup charges (97%), own-plant hours (100%), capacity (83%) and consigned make terms (81%) are mostly best guesses.
STUCK: "Own-plant hours" and "Consigned make terms" - not mentioned in the body as inputs (guess: hours of work in the buyer's plant; price/time of consigned assembly). "Supplier lead times" - the word again, never defined.
JUMP: Easy to read, ordered from least to most guessed. In the image the percent column at the right edge looks cut off (the "%" signs touch/clip the border). A surprise the caption does not mention: "Recipe quantities" are 63% best guess - so even what goes into the robot is mostly guessed - and "Lane times" 41%, "Supplier lead times" 54%, which are the inputs behind the lateness results.
CHECK: 42% overall matches. "eleven kinds shown hold 3,272 of the 6,023 values" - so the 42% bar is over all values but the eleven rows cover only about half; fine as the caption says.
EXPECT: Table E.1 with the remaining kinds of values.

### Piece 63 — TABLE E.1. Input values by kind and label
GOT: The counts behind Figure E.1: for each kind of input, how many values are sourced, derived and simulated, plus "Other fields" (2,751 values) and totals 2,434 / 1,069 / 2,520.
STUCK: "quote terms" in the note - guess: conditions of a price offer. Column "Simulated" vs "% guess" - same label under two short names.
JUMP: Clear. I checked sums: columns add to 2,434, 1,069 and 2,520, total 6,023, eleven kinds = 3,272, 2,520/6,023 = 42% - all correct. "Other fields" is almost half of all values and are things like locations and weights; so the headline "42% of inputs are guesses" counts many values that are not really model numbers. Not a reading problem, a thought.
CHECK: Agrees with Figure E.1 and piece 20 (40% / 18% / 42%). Label naming: "Simulated best guess" (piece 20) / "Simulated" / "% guess" / "estimates" (abstract).
EXPECT: Scenario data: distributions of delays, events, delay caps, Figure E.2.

### Piece 64 — TABLE E.2. Tariff states: extra duty points over today's, with start d
GOT: The six tariff states W0-W5 with probabilities (8, 16, 46, 15, 8, 7%) and the extra duty in percentage points on Chinese motion parts and chips, with start days.
STUCK: "duty points" - guess: percentage points added to the duty rate. "China motion parts" - guess: actuators and motors. "truce lapses" - guess: a trade pause ends; "lapses" unknown word. "robotics 232" - Section 232 from the glossary. "W0...W5" - the letter W; the formulation used ξ for states. In W4 "+27.5" and "+90" have no start day - from day 0?
JUMP: Finally the six states that pieces 14 and 16 spoke about. Readable. But W0 "quiet" and W1 "China deal" have identical rows (0 and 0) - why are they two states? Something must differ that the table does not show. The base case itself already contains increases ("+7.5 from day 112"), so "base" is not "today's duties" - good to know for piece 27 ("$778,482 at today's duties" must be W0/W1?).
CHECK: Probabilities sum to 100%. Piece 16: "quiet (probability 8%) through a base case (46%) to escalation (7%)" - matches. Humanoid deadline is day 144, duty starts day 112: explains why promising entry before a duty date matters.
EXPECT: Transit and supplier delay data.

### Piece 65 — The Section 301 rates and their day 112 are sourced; the other rates, 
GOT: In the tariff-state table only the Section 301 rates and their start day 112 are sourced; all other rates, days and the probabilities are best guesses.
STUCK: Which rows/numbers of Table E.2 are "Section 301 rates"? The table does not mark them; I guess the "+7.5" and "+10 from day 112" of the base state.
JUMP: Follows. Honest and short.
CHECK: Consistent with piece 21 ("tariff-state probabilities" rest on judgment).
EXPECT: Transit-time and supplier-delay distributions; Figure E.2.

### Piece 66 — FIGURE E.2. Caption: **Model 1 plans on a fast crossing: 79% of China–
GOT: Figure E.2 again (I flipped to it at piece 16): the China-US sea voyage distribution (P10 32, median 37, P90 46, P99 56.5) with Model 1's planning value of 33.5 days at P21.
STUCK: "its bad case 47.5 (P93)" on the figure is still unexplained - the glossary's "Robust (Γ)" entry mentions "bad case" for lanes, so I guess every lane has a defined bad-case value, but the text has not said so. "crossing" = voyage.
JUMP: A strong, simple figure with the message in the caption title; it is the best single piece of evidence for "Model 1 pays for speed that does not arrive", and I think it deserves to be in the main body near piece 27. But only one of the humanoid's nine makers ships by sea, so this figure alone does not explain 86% late / 34 days.
CHECK: "79% ... take longer" = 100 - P21, OK. 33.5 days matches Figure 2 and piece 25.
EXPECT: Delay caps and the "premium for buying elsewhere" from piece 31.

### Piece 67 — **Delay caps.** Each supplier's delay is capped at 1.5 times its quote
GOT: Sampled delays are capped (supplier delay at 1.5x quoted lead time within floors/maxima by part family; lane delay at median + 60 days sea or + 14 air); a part hitting its cap is assumed bought elsewhere at a 5-100% premium that the model does not charge, about $344-$2,122 per order (0.2-0.7%).
STUCK: "within a floor and a maximum by part family" - reread: the cap itself has a lower and an upper limit that depend on the type of part. "part family" - guess: category such as electronics. "never below its P99" - the cap is at least the 99th percentile.
JUMP: This explains piece 31's "when a delay reaches its cap" - which I could not understand there because caps are only introduced here, 36 pieces later. Why caps are needed at all (to avoid absurd sampled delays?) is not said. "bought elsewhere" - but piece 31 says "No backup sourcing"; the logic is: the model has no backup, the cap pretends one exists for free. That took me a moment.
CHECK: I checked: $2,122 / $772,404 = 0.27%, $1,235 / $179,818 = 0.69%, $344 / $160,847 = 0.21% - matches "0.2-0.7%". "quoted lead time" here = "turnkey quote Q_i" in Appendix C.
EXPECT: Appendix F: Model 1 results (Figure F.1, duality, Phase I).

### Piece 68 — ## Appendix F: Model 1 results (orders of 10)
GOT: Figure F.1 again (seen at piece 28): step curves of extra cost versus deadline for the three robots, with the humanoid's fastest plan +36%, AMR +15%, cobot +5%.
STUCK: none.
JUMP: Clear on first look; caption states the message. The y-axis has no title (it is "extra cost over the cheapest plan", given only in the caption). The deadlines actually used (144, 78, 100) are not marked on the curves; a mark would let me see the "+21.5%" point directly. This figure would help in the main body before the Model 1 vs Model 2 comparison.
CHECK: Humanoid step from about 22% at day ~143 fits "+21.5% at 144 days"; fastest at about day 87.5 fits piece 28.
EXPECT: Table of Model 1 results: duality (value of one more robot), Phase I.

### Piece 69 — TABLE F.1. Model 1 plans for orders of 10 robots
GOT: Model 1 numbers per robot: cheapest plan and its ready day, fastest plan and its ready day, the plan under the chosen deadline, and by how much a 30-day deadline or an 80% budget would be missed.
STUCK: "Tight deadline" - a new name for the deadline of Section 6.1 (the "halfway" deadline). "30-day deadline: days short" and "Budget at 80%: short by" - no text explains these two rows; I guess they are the Phase I results from Table 1 ("Why a request is infeasible"): how far an impossible request is from feasible. "Budget at 80%" of what? By arithmetic it is 80% of the cheapest plan's cost (20% x $640,732 = $128,147).
JUMP: The table stands without any sentence around it. The last two rows need one line saying they come from Phase I and what "short" means.
CHECK: I checked: fastest/cheapest = +36%, +5%, +15% (matches piece 28); deadlines are the midpoints (143.75, 78, 99.5); days short = fastest ready day - 30. All consistent with Table 2 ($778,482, 142.5, etc.).
EXPECT: The duality result (value of one more robot), then Appendix G with Model 2 details.

### Piece 70 — The 30-day row is an infeasible request: Phase I reports by how many d
GOT: Explains the two odd rows of Table F.1 (Phase I measures how far a 30-day deadline is out of reach; budget at 80% of the cheapest plan's cost) and gives the cost per robot for order sizes 1 to 10,000 for all three robots.
STUCK: none.
JUMP: This answers my questions on Table F.1, but after the table instead of before or in its note. The second half (cost per robot by order size) is a new and interesting result squeezed into one sentence of fifteen numbers separated by slashes; I had to read it slowly; a small table would be easier. It is presumably cheapest-plan cost (no deadline), not said. The big drop from 1 to 10 robots (setup charges and pilot prices, I guess) is not commented on.
CHECK: $64,073 x 10 = $640,730 matches the cheapest humanoid plan; cobot $16,892 and AMR $14,977 match too. Intro said a humanoid costs "about $46k to build from Chinese parts" - here $43,181 at 100 robots, roughly consistent. Still missing: Table 1's "LP duality: value of one more robot" - no number so far.
EXPECT: Duality result, or Appendix G.

### Piece 71 — ## Appendix G: Model 2 results
GOT: Model 2 results table for four cases (three orders of ten and a humanoid order of 100): Model 2 plan cost with confidence half-width and lateness, Model 1 plan cost and its share above, perfect-foresight cost (WS) and EVPI, robust plans for Γ = 0 and 1, and the solver used.
STUCK: "WS" - still not spelled out. "95% half-width" - guess: half of the confidence interval. "Robust, Γ = 0 / Γ = 1", "none in budget", "none on time", "—" - the robust baseline was never described in the text (only a glossary line and a verdict in Table D.2); I cannot interpret these two rows. "EF, S = 50".
JUMP: The table has no text before it. The fourth column (100 humanoids, deadline 270) is new: why 270 days? The EVPI row does not follow from the rows above it: $772,404 - $759,269 = $13,135, but EVPI says "$22,455" (AMR: $1,837 vs "$2,870"; 100 humanoids: $212,323 vs "$174,254"). I guess EVPI is computed in sample against an in-sample Model 2 cost that is not shown, but the table does not say so and I stopped for a long time here.
CHECK: Top rows match Table 2. "EVPI ... as a share 2.9% / 2.8% / 1.8%" matches piece 30's "1.8-2.9%" (the 3.4% for the order of 100 is outside that range). "Solved by: EF" for the cobot vs the body's "solved by sample average approximation with Benders decomposition". AMR "Robust, Γ = 0" $169,308 equals the Model 1 plan exactly; cobot $181,151 vs Model 1 $181,125 - almost but not the same; unexplained.
EXPECT: Text explaining these rows, then Figure G.1 and sensitivity to C.

### Piece 72 — In Table G.1, EF = extensive form; the 95% half-widths of the Model 1 
GOT: Notes to Table G.1: EF means extensive form; half-widths of Model 1's costs; details of the 100-humanoid run; SAA lower/upper bounds and gaps per case; EVPI is in sample so it is not a difference of table rows; robust rows are a comparison model with a hard deadline under at most Γ bad cases.
STUCK: "the upper bound falls below the lower bound by sampling noise, so the upper end of the gap is what certifies the plan" - reread three times; an upper bound below a lower bound sounds like an error to someone new to SAA; "upper end of the gap" = upper confidence limit of (UB - LB), guess. "point gap" - guess: the gap without confidence margin. "1% solver gap" vs "SAA gap" - two gaps. "at their bad case" - bad case finally half-explained (some fixed pessimistic value per lane/supplier; cf. Figure E.2 "47.5 (P93)").
JUMP: One paragraph of about 200 words holds five separate footnotes (EF, half-widths, order of 100, SAA bounds with twelve numbers in a row, EVPI, robust). It answers my EVPI and robust questions from piece 71, but only after I had already struggled with the table; and the SAA bounds are a table written as prose. "The upper bound prices the best of the ten sample plans ... differs slightly from the Model 2 row ..., which prices the plan of the main sample" - so the plan reported in Table 2 is NOT the "best of the M plans" x̂ of piece 57? I am not sure which plan is "the" Model 2 plan.
CHECK: Gaps 0.17 / 0.24 / 0.01% agree with piece 22 "at most 0.24%"; "2.8% (point gap 1.8%)" agrees with piece 31. Piece 57 "x̂ is the best of the M plans" vs here "the plan of the main sample".
EXPECT: Figure G.1 and the ψ / C sensitivity.

### Piece 73 — FIGURE G.1. Caption: **A higher late cost first buys speed; above the 
GOT: Figure G.1 again (seen at piece 29): mean days late versus late cost per robot-day for the humanoid, in three regimes (cheapest plan 88 days, buys speed 26 days, ceiling caps about 99 days).
STUCK: "above the ceiling" in the caption - the ceiling is a dollar amount C, the axis is ψ; means "once ψ is so high that every scenario reaches the ceiling". The x-axis ends at $3,000 while the caption speaks of "$750,000 per robot-day".
JUMP: Same remarks as at piece 29: the third regime is "the cheapest plan again" yet shows about 99 days late versus 88 in the first regime, and the paper does not say why (from (S4) I think: no expediting once the ceiling is paid). The shaded band's right edge (about $450) does not sit at the stated $730 switch.
CHECK: "base case $279" (here ψ's default) vs "W2 base" (tariff state, Table E.2).
EXPECT: Sensitivity to C; more Model 2 detail.

### Piece 74 — Across the same sweep the cobot and AMR plans change their up-front co
GOT: In the ψ sweep, cobot and AMR plans barely change (at most 1.2% up-front cost); two cobot runs hit the time limit; some fresh scenarios broke duty promises, so SAA gaps for humanoid and AMR are comparisons not proofs; of the always-late scenarios only 5 (AMR) and 10 (cobot) contain a delay no in-budget plan can avoid.
STUCK: "returned the plan of their proven neighbours" - guess: the same plan as the runs at nearby ψ values that were solved to optimality; "proven neighbours" is hard English. "broke duty promises that the sample problems treat as binding" - reread twice; now I see: on the 100 scenarios promises are forced to hold (ψ^p), on the 5,000 some fail and then pay the duty - this reconciles piece 14's "a broken one pays it" with the formulation. "sweep" = the range of ψ values tried.
JUMP: This explains piece 31's "comparisons rather than proofs" and "Two supplementary cobot runs", but 43 pieces later. Why a broken promise makes the gap "not a proof" I can only half follow (the evaluated cost is not the same function as the optimized one). Last sentence: "only 5 and 10 hold a delay that no plan within budget avoids" - so the other 9 and 25 could be avoided by another plan; this sharpens piece 30's "mostly because makers are chosen before the scenario is known".
CHECK: 14 of 100 and 35 of 100 match piece 30. "up-front cost" = plan cost (Z), another name ("plan's own cost", "cost before any delay").
EXPECT: Sensitivity to C, or the end.

### Piece 75 — TABLE G.2. The late-cost ceiling: expected cost on fresh scenarios and
GOT: Sensitivity to the ceiling C: with a low ceiling (5-10% of sale value) the humanoid plan gives up on speed (98.8 days late, cheaper), at 15% and above it buys speed (25 days late); cobot and AMR hardly change; a last row uses the rising late cost with a 15% ceiling.
STUCK: "15%, rising 65%/day" - guess: the discarded rule of piece 60 (ψ·1.65^(k-1)) with the 15% ceiling; no text explains this row. "% of value" = of the order's sale value. "(base)" - base used a third way (tariff state W2, ψ = $279, now C = 15%).
JUMP: The table is readable and gives the C variation that piece 31 mentioned ("Only ψ and C were varied") but the body never showed. No sentence accompanies it. An important message is hidden here: the humanoid's result switches between two very different plans (98.8 vs 25 days late) when C moves from 10% to 15%, and C is one of the four inputs that "rest on judgment alone" (piece 21). So the headline humanoid plan depends on a guess; the body should say this.
CHECK: Humanoid costs at 5%, 10% and the rising row differ by exactly $50,000 steps ($706,876, $756,876, $806,876) = same plan + ceiling of $50k/$100k/$150k; consistent with "every scenario at the ceiling". 98.8 days matches Figure G.1's third regime. 15% row matches Table 2.
EXPECT: Closing remarks, perhaps acknowledgements or code/data statement.

### Piece 76 — ## Appendix H: Faults found by questioning results
GOT: A list of eight errors found by distrusting surprising results and how each was fixed (spares to unused makers, solver gap, exploding late penalty, Benders numerics, SAA bound priced on the same scenarios, tiny flows charged setups, a 0.999999 binary, non-optimal samples in the lower bound).
STUCK: "the winner's curse" - idiom/term I do not know; the words before it explain enough. "Flows left at solver tolerance under closed makers" - reread twice; guess: tiny numerical flows (like 1e-6) on makers that are not used were counted as using them. "cuts grew past about 10^9 in scale" - coefficient size, guess. "loosened a timeline row" - made a big-M row inactive, guess. "Spares shipped duty-free to unused makers" - same phrase as Table 1; I still do not see why they were duty-free.
JUMP: Interesting as a lab notebook and it builds some trust (they checked), but it is about how the work was done, not about the problem; several bullets repeat things already told (piece 13: $39 / 53 days; piece 60: 65% a day; piece 72: proven bound). For an outside reader it is the least needed part; a reader of the course may like it. The first sentence echoes nothing in the main body - the body never points to Appendix H.
CHECK: "two-sided link between lanes and makers" = (C5, C5b), where they are called options and choices. "$1M order" confirms my arithmetic (ten humanoids sold at $100k each), never stated in the body. "hundreds of millions" vs piece 60 "$191.1M" OK.
EXPECT: Appendix on code/data availability or the end.

### Piece 77 — ## Appendix I: Decisions that shaped the model
GOT: An appendix saying 68 modelling decisions are logged with reasons in a project decision log, and Table I.1 will list the most important ones.
STUCK: "the project's decision log" - a document I cannot see; no reference or location is given.
JUMP: Follows as an appendix opening. As an outside reader I do not know what a "decision" is here (a modelling choice by the authors, not a decision variable); the word "decision" has meant the buyer's decisions all through the paper.
CHECK: "decisions" (authors' modelling choices) vs "decisions" (the buyer's plan choices, piece 7 heading "Decisions, objective and constraints").
EXPECT: Table I.1.

### Piece 78 — TABLE I.1. Decisions that shaped the models most
GOT: Ten modelling decisions with one line each: one buyer, two models, turnkey or consigned, labels on values, US content at module level, SAA with Benders, fixed make times, linear late cost with ceiling, delay caps, and how the order of 100 was solved.
STUCK: "stays as built" - guess: Model 1 was not changed after Model 2 was made. "the advanced model" - a fourth name for Model 2 (stochastic model, two-stage stochastic MILP, Model 2, advanced model). "compounding penalty" - the 65%-a-day rule, third name for it ("rose each day", "grew 65% a day", "compounding").
JUMP: Easy to read. Mostly repeats facts already given, so it works as a recap. One row is new and useful: "Make times fixed: Only transit days, supplier delays and tariffs vary" - answers my piece-50 question about m_j, but expediting prices and disruption events (piece 16) are missing from this list.
CHECK: "Only transit days, supplier delays and tariffs vary between scenarios" vs piece 16, which also lists "expediting prices, 20-50% higher in disrupted scenarios" and disruption events. "the extensive form is kept as the check" vs Table D.2/G.1 where EF is also the actual solver for the cobot.
EXPECT: Last piece: acknowledgements, code availability or statement on AI use.

### Piece 79 — ## Appendix J: Code
GOT: The code (Python, Gurobi 13) will be published on GitHub; folders pass1 and pass2 hold Models 1 and 2 with samplers, solvers, baselines, sweeps and 406 tests; runs write results to a results folder; the paper is typeset from a LaTeX file.
STUCK: "pass1 / pass2" - explained as working names for Models 1 and 2, fine. "the baselines, the sweeps" - baselines = Model 1 plan, foresight, robust (from Table G.1); sweeps = ψ and C variation.
JUMP: Understood on first reading. "will be published" - no link, so I cannot check anything today. Still never found in the whole paper: the Table 1 row "LP duality: value of one more robot" has no result anywhere (body or appendix).
CHECK: "the baselines" (plural) fits piece 19's "one benchmark" and Table G.1's "baselines" - benchmark/baseline two words.
EXPECT: End of paper; the overall report.


# OVERALL REPORT
OVERALL REPORT - reader A (master's student, optimization course done, no stochastic programming, no supply-chain knowledge, English as second language)

Reading conditions: 79 pieces read in order. Flips made, as a reader would: glossary (lead time - no entry; two-stage - no entry; landed cost; Benders; SAA; project crashing; EVPI), Figure C.1 (at piece 11), Figure E.2 (piece 16), Figure F.1 (piece 28), Figure G.1 (piece 29).

1. THE TEN MOMENTS THAT HURT MY READING MOST (ranked)

1) Piece 17 - Table 2 lands in the middle of Section 4 ("The text has not referred to it so far"; first reference is piece 23, six pieces later). I met the main results before the solution method (piece 18), before the comparison rules (piece 19) and before the deadlines and budgets were explained (piece 22). Three numbers looked wrong with nothing to explain them: Model 2's humanoid plan late in "100%" of scenarios yet the better plan; Model 2's expected cost "$772,404" below Model 1's own nominal optimum "$778,482"; Model 1's expected cost "$877,268" above the budget "$800,000". Fix: place Table 2 in Section 6.2 where it is cited, and before it show the three rows of Table D.1 (Future / Deadline / Budget), which explain all three surprises at once.

2) Piece 27 - "Cost on the same scenarios". The whole argument is in one paragraph, and the real reason is its last sentence: "No plan that fits the budget in every state is on time even under nominal conditions, so Model 2 spends less and accepts a late cost capped at C". I needed to combine the budget-in-every-state rule (piece 14), the ceiling (piece 15) and the tariff states (piece 16) at once. Left open: "Its sea leg alone is planned at 33.5 days against a median voyage of 37" is 3.5 days and does not explain 34 days late on average; why Model 2 uses MORE Chinese makers yet is cheaper under escalation; why fly everything if late anyway; "capped at C" although 25 days x $279 x 10 is about $70k, below C = $150,000. Biggest doubt: is 13.6% the value of modelling uncertainty, or the value of a priced deadline versus a hard one? Fix: lead with the reason, split into two or three paragraphs, say what causes the 34 days, and separate how much of the gap comes from each of the three differences listed in piece 19.

3) Piece 14 - "For each import it also decides whether to promise customs entry before a scheduled duty increase: a kept promise avoids the new duty, and a broken one pays it." Read three times; "customs entry" is never defined and I did not know who is promised what. Same piece: "the six tariff states" with "the" before they exist (defined in piece 16; table only at piece 64), and "averaged exactly over the six tariff states" versus "averaged over the sampled scenarios" with no reason. Later the formulation (pieces 53-54) says missed promises are priced "so high that the plan only promises what it can keep", which seemed to contradict "a broken one pays it"; it is reconciled only at piece 74 (promises break on the fresh scenarios). Fix: one plain sentence ("the plan may schedule a shipment to pass US customs before the date a tariff goes up"), introduce the six states one paragraph earlier, and no result in the body uses promises, so the mechanism could shrink to one clause.

4) Piece 18 - "branch-and-Benders-cut", "each scenario is a project-crashing LP", "its dual gives an exact Benders cut", "ten further samples bound the distance to the true optimum": three methods I never studied in three sentences. The glossary entries helped (the Benders one especially), but nothing says WHY a decomposition is needed or how samples "bound" anything. Fix: one sentence of motivation (all scenarios in one MILP is the extensive form, about 152,000 variables; Benders solves the plan alone and asks each scenario's LP for a correction), then the jargon.

5) Piece 31 - Limitations use things the body never introduced: "when a delay reaches its cap" (delay caps appear only at piece 67), "the humanoid and AMR gaps are comparisons rather than proofs" (explained at piece 74), "Two supplementary cobot runs" (piece 74), "SAA gap" (defined, without the word, at piece 57). I could not understand the second and third bullets when I read them. Fix: say in the body that sampled delays are capped and what that assumes, or reword the bullets so they do not rely on appendix terms.

6) Piece 10 - Table 1, "a second link stops duty-free spares to unused makers" and "inputs >= recipe, so spares may ship", plus "recipe (L3)" and "Read with binaries fixed". I could not decode the "duty-free spares" phrase at all; (C5b) at piece 43 gives the row but never says why spares were duty-free, and Appendix H repeats the same phrase. Also the "LP duality: value of one more robot" row promises a result that never appears anywhere in the paper; the Phase I result appears only as two unlabelled rows of Table F.1 (pieces 69-70). Fix: write the adaptation cells as full plain phrases, and either report the duality number or remove the row.

7) Pieces 71-72 - Table G.1 then its notes. The EVPI row does not equal the difference of the rows above it ($772,404 - $759,269 = $13,135, printed "$22,455"); "Robust, Gamma = 0 / 1", "none in budget", "none on time" had never been described; "WS" is never spelled out. The explanation comes after, in one 200-word paragraph that carries six footnotes and twelve SAA numbers in a row, including "the upper bound falls below the lower bound by sampling noise, so the upper end of the gap is what certifies the plan". Fix: mark the EVPI rows "in sample" in the table with the in-sample Model 2 cost shown; put the SAA bounds in a small table; describe the robust model in one sentence before the table.

8) Piece 15 - "the point at which typical contracts let the buyer cancel". Everywhere else "the buyer" is the robot maker; here it is the robot maker's customer. Also "15% of the order's sale value ($150,000 for ten humanoids)": the robots' sale price ($100k each) is never stated ("$1M order" appears only in Appendix H), and "derived from rental rates" does not say what is rented. Fix: say "the customer", state the sale price once, and say "the daily rental price of such a robot".

9) Piece 11 with Figure C.1 - "The recipe is a tree that converges on final assembly (Figure C.1)". I flipped: Figure C.1 is a straight chain of five boxes with course-model labels, no tree; and "Ready day" sits in the chain like a physical stop. The paragraph itself is very clear, the reference misled me. Fix: cite Figure C.1 only for "which course model does what" (piece 9), or add a small real tree (motors and actuators -> arm; arms, legs, torso, head -> robot).

10) Pieces 2-16 - "lead time" is used six times ("transit and lead times", "quoted lead times", "supplier lead times") and never defined; the glossary has no entry. It competes with "making days" (piece 12), "make time" (C.2), "turnkey quote" (C.2) and "supplier delays" (pieces 8, 16). It became clear only at piece 50: "the quote plus that scenario's supplier delay". With it, piece 8: "Both models include ... Model 1 adds volume discounts and minimum orders; Model 2 further adds ..." - I could not tell whether Model 2 also has what Model 1 "adds" (Appendix B's counting 3 + 2 + 4 is clear). Fix: define lead time at first use ("days from order to part ready, as quoted by the supplier") and use one word; say "Model 2 is Model 1 plus ...".

Near misses: Figure G.1 (pieces 29, 73) - the third regime is "the cheapest plan again" yet shows about 99 days late against 88 in the first regime, never explained (I deduced from (S4) that nothing is expedited once the ceiling is paid); the shaded band ends near $450 while the text says "from $730". Piece 30 - lateness stays "mostly because makers are chosen before the scenario is known", yet foresight "would save only 1.8-2.9%": the two sentences pull against each other. Piece 19 - "Perfect foresight gives the expected value of perfect information (EVPI)." Piece 37 - "choice" and "option" replace "maker" and "lane", and i, j change from parts to choices. Piece 44 - "no row (C11) is needed" (no such row exists) and "not allowed to overlap in time" with no constraint shown. Piece 51 - a variable indexed by scenario under the heading "decided on day 0, before the scenario is known". Piece 60 - a paragraph about a discarded version with no heading or purpose.

2. ORDER

- Table 2 (piece 17) came before the method, the comparison rules, the data and the experimental setup; it is first cited at piece 23.
- Table D.1 "How Model 2 differs from Model 1" (piece 58) is the best summary in the paper and is in the appendix. I needed it in the body before any result. Piece 19 says the same in one sentence, but after Table 2.
- Finding 1 of 6.3 (piece 28: the 144-day deadline adds 21.5%, the fastest plan 36%) and Figure F.1 should come before piece 27; "Model 1 pays for speed" is much easier once I know what speed costs.
- Deadlines and budgets appear in Table 2 (piece 17) and are explained in 6.1 (piece 22). Section 2 names "a deadline" and "a budget" without values.
- The six tariff states are used in piece 14, described in piece 16, and tabulated only in Table E.2 (piece 64).
- Figure E.2 (pieces 16, 66) is the strongest single piece of evidence and sits in the appendix.
- The "36%" in the Key results box (piece 3) has no preparation in the abstract; it is explained at piece 28.
- Data (Section 5) comes after both models; acceptable, but the fact that an AI assistant compiled the data (piece 61) is only in Appendix E; I expected it in Section 5.
- Delay caps (piece 67) and the broken-promise and time-limit notes (piece 74) are needed for the Limitations (piece 31).
- The C sensitivity (Table G.2, piece 75) shows the humanoid plan flips between 98.8 and 25 days late when C moves from 10% to 15%; C "rests on judgment alone" (piece 21). The body mentions only "Only psi and C were varied".
- The explanations of Table F.1 (piece 70) and Table G.1 (piece 72) come after the tables.
- The cobot and the humanoid order of 100 were solved by the extensive form (pieces 59, 71), while the abstract and piece 18 say Model 2 "is solved by sample average approximation with Benders decomposition".
- Results 6.2 (pieces 25-26) tell WHAT changed for three paragraphs before any WHY.
- Never arrived: the duality result ("Value of one more robot", Table 1); a reason why the buyer needs US-made status; why the humanoid moves into China while the AMR moves out.

3. TERMS

More than one name for one thing:
- supplier / maker / outside maker / (candidate) production site / supplier site / choice (pieces 2, 5, 6, 7, 10, 37, 38, 43). "Robot maker" is the buyer, "maker" is a supplier (piece 5).
- buyer = the robot maker (pieces 5-7, glossary) but = the customer in piece 15.
- lane (body, eq. 1) / option (Appendix C) / "lane and mode"; sea / ocean (piece 6 vs Figures C.1, 1).
- lead time / quoted lead time / making days (12) / make time (39, 44) / turnkey quote (39) / supplier delay (8, 16, 50).
- tariff / duty / "new duties"; tariff state / "W0-W5" (64) / xi (50).
- US-content rule (2, 8) / US trade rules (5) / "a new US rule" (7).
- estimates (abstract) / simulated best guesses (3, 20) / "Simulated" and "% guess" (63).
- priced / evaluated ("Priced on", "priced on fresh scenarios"; "A deadline priced" in another sense).
- expediting ways (14) / "3 levers" (Figure 1) / "segments" (52, 55).
- plan's own cost (14) / cost "before any delay" (27) / up-front cost (29, 74) / Z_xi.
- late cost / late penalty / "liquidated damages" (ref 11); the discarded rule: "rose each day" (60), "rising 65%/day" (75), "grew 65% a day" (76), "compounding penalty" (78).
- Model 2 / stochastic model / two-stage stochastic MILP / "the advanced model" (78); first-stage problem (15) / Benders master (58).
- benchmark (19) / baselines (71, 79); Model 1's deadline / "Tight deadline" (69).
- SAA gap (22, 31) / "distance to the true optimum" (18) / "gap at the 95% upper end", "point gap" (72), versus optimality gap / solver gap (13, 72).
- customs fees (7) / broker fees (10) / fees (glossary) / processing fee, bond, harbor fee (39, 41).

One word with two meanings:
- "tier": level of the part tree (6, 20) and price tier (7, 10, 47), sometimes in the same table (Table 1).
- "base": tariff state W2 (16, 64), psi = $279 (Figure G.1), C = 15% (Table G.2), Z^base (53).
- "decisions": the buyer's (7) and the authors' modelling decisions (77-78). "candidate": sites (6) and factors (8).
- "(C1), (C2)" constraint tags versus "(C.1), (C.2)" equation numbers (41-42).
- Symbols: C (ceiling, consigned superscript, script-C(p) inputs); M (big-M, number of samples, million); m (mode, make time m_j, sample index); t (tier index, ready day); u_i (tour position in eq. 1, US-made flag in C.2); p (part, weight p_omega); k (customs entry, day in piece 60); s / S (site, segment, sample size); Q_i (quote) and script-Q_omega (scenario LP value); x (units shipped, x-hat the plan, x_ij tour arc).

Used before defined, or never defined:
- lead time (2, 4, 5, 9; never; not in glossary). Landed cost (2; glossary only, list in 7). US-content rule (2; piece 7). Two-stage (2, 5; shown in 14; glossary entry is under "First / second stage").
- "sourcing" (title), "nominal" (defined at once in 9 - good), "recipe" (10; never formally), "ready day" (10; piece 11), "spares", "duty-free spares" (10; 42 and never).
- "the six tariff states" (14; 16; 64). "customs entry" (14; never, only its role in 38, 45). "recourse", psi, "ceiling C", "levers" (Figure 1 in 14; 15 and glossary). "first-stage problem" (15; glossary).
- "sale value" (15; never), "rental rates" (15; never), "disruption events" / "supplier events" (16; one example in 8).
- "its bad case 47.5 (P93)" (Figure E.2; half-explained in 72). "project-crashing", "branch-and-Benders-cut", "cut", "true optimum" (18). EVPI (19; glossary), "WS" (glossary, 71; never spelled out), "the generator" (19).
- "in sample" (29; never), "SAA gap" (22; 57 without the word), "delay ... cap" (31; 67), "comparisons rather than proofs" (31; 74), "optimality cuts" (56), "Benders master" (58), "Robust (Gamma)" (glossary, 71; 72), "extensive form" used as a solver (59, 71).
- eta and o(i) in eq. (C.2), underlined q_i in (C6b), |Omega_xi| in piece 50, "mpf", "duty points", "motion parts", "part family", "the winner's curse", "row (C11)".
- Glossary lacks: lead time, lane, tier, expedite, customs entry, nominal, in sample, SAA gap, critical path, bad case; it holds three entries the body never uses (extensive form, Robust Gamma, Section 301/232).

4. WHAT READ WELL AND SHOULD BE LEFT ALONE

- Piece 4 (introduction) and piece 5 (one buyer, two questions): short and plain.
- Pieces 11-12: "an assembly tree, not a tour", "a part waits for its slowest input", and equation (1) with the tour row and the ready-day row side by side. The best part of the paper for a course reader.
- Piece 15's equation min(psi N l, C) with the contract evidence ("Of 14 real supply contracts we reviewed, 13 charge a flat rate").
- Piece 19's honesty about the comparison ("it differs from Model 2's in more than uncertainty"; "Model 2 is expected to do best; the result is the size of the gap"), and pieces 20-21 on the three data labels with a concrete example for each.
- Figure 1 (two stages), Figure 2 with its inset table of the four changed parts, Figure E.2, Figure F.1, Figure E.1, and the idea of Figure G.1. Captions that state the message in bold worked every time.
- Table 2's layout (the plan, then Model 1's own estimate, then both on the same scenarios) and its note; the numbers were consistent wherever I checked them (maker counts, percentages, Table E.1 sums, Table F.1 midpoints, the 0.2-0.7% premium).
- Appendix B's counting of factors; Appendix C and D's pattern of equations followed by one plain sentence per row, and the under-braced objectives (C.1, D.1, D.3); piece 56 on why every scenario is a feasible LP; Table D.1.
- The glossary entries that exist are plain and useful (Benders, SAA, recourse, tariff state, MTZ rows).

5. THE PAPER'S ARGUMENT IN FIVE SENTENCES

A Bay Area robot maker must choose, for an order of ten robots, a supplier, quantity, price level and shipping mode for every part, and the paper builds this choice as Model 1, a deterministic MILP made from course models (flow, binaries, big-M, fixed charges, MTZ-style timing along an assembly tree) that minimizes landed cost under a hard deadline and a budget at today's tariffs, scheduled transit days and quoted lead times. Model 1 shows that speed is expensive: for the humanoid the chosen 144-day deadline costs 21.5% more than the cheapest plan and the fastest plan 36% more. Model 2 keeps the same network but fixes the plan on day 0, samples tariff states, transit times and supplier delays, lets each scenario only expedite or pay a per-day late cost up to a ceiling, requires the budget in every tariff state, and is solved by sample average approximation with Benders cuts. Evaluated on the same 5,000 scenarios, Model 1's plans cost 0.7-13.6% more than Model 2's, most for the humanoid, because its plan pays for on-time suppliers and a schedule that reality rarely delivers (late in 86% of scenarios), while Model 2 buys cheaper and accepts a capped late cost. Because 42% of the inputs, including the late price, the ceiling and the tariff probabilities, are best guesses and the two models differ in more than uncertainty, the numbers show how the method behaves, not what a real order would cost.
