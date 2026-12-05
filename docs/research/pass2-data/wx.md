# Track wx: expediting and the cost of lateness

**Date:** 3 Dec 2026 (day 0). **Files:** `data/network/staging/pass2_worlds/expedite_wx.csv` (107 rows), `lateness_wx.csv` (50 rows), `sources_wx.csv` (WX-1 to WX-44), `blocked_wx.csv` (6). Labels follow D-031. About 31 searches and page reads, no downloads, no browser.

## What was asked

- **(A)** What it costs to buy back transit days on a lane, and how many days can be bought: premium services on each mode, what is realistic as a late switch, and whether the formulation's straight-line price (§2) matches real switch costs.
- **(B)** Anchors for ψ, the cost of one day late: contract liquidated damages (LDs), and the buyer's own cost of a robot-day. Then a low, middle and high ψ per robot per day, and for orders of 10 and 100.

## What was found (with dates)

**Premium ocean, Asia to the US West Coast**
- **Matson CLX/MAX:** Shanghai to Long Beach in 10–11 days port to port, 93% on time (WX-2, 20 May 2026, day −197).
  - FCL only in practice. Book 3–4 weeks ahead in peak.
  - Q3 2026 call (5 Nov 2026, day −28): ships full through Q4; in peak Matson is "multiple times oversubscribed"; second-tier carriers (ZIM, Heda, CMA) are priced between generic ocean and Matson (WX-3).
  - **No per-FEU price is published.** Anchors: "often double" standard ocean (WX-5, Jul 2026); premium-space surcharges of $1,000–3,000/FEU (WX-6, about 2024).
- **ZIM ZEX, ZX2 and ZX3:** ZX3 starts in Dec 2026 (days 0–28). It gives 7 weekly premium sailings from China and Vietnam to the US West Coast (WX-7, WX-8).
  - Express cuts transit by 3–7 days against standard service.
  - Matson's rates run about 15% above ZIM's (WX-2, citing FBX for Apr 2026).
- **Guaranteed or priority loading (Maersk, CMA CGM):** no product price found. Only the WX-6 surcharge range.

**Air**
- **Express (integrators):** 20–40% above standard air freight (WX-9, 2026). FedEx's heavyweight product has a 68 kg minimum per package (WX-43).
- **Next-flight-out:** 200–400% above standard air, delivered within 24 h (WX-10, undated, parcel-oriented).
- **Standard air:** minimum about 45 kg, dimensional divisor 6000 (WX-11, 18 Sep 2026, day −76).
- **Widebody charter (777F/747F):** a typical intercontinental mission costs $220k–700k (WX-12). Another source gives $30k–55k per flight hour (WX-13); about 10–12 block hours across the Pacific puts a flight at roughly $300k–660k. An older Hong Kong–LAX charter cost over $800k (WX-14).

**Sea-air**
- About 0.6× the direct air rate: "up to 40%" savings (DSV, WX-16), or 30–50% (WX-15).
- China–Dubai via Singapore takes 12–18 days at $1.80–2.50/kg (WX-15).
- **Caution:** Dubai (Jebel Ali) is inside the Strait of Hormuz, and lanes.csv records a Hormuz fuel shock since 28 Feb 2026. Singapore or Colombo routings are safer (not researched).

**Trucking**
- **Team drivers:** about +$0.50/mile plus a $500 flat fee (WX-18, 2026). Dedicated expedite carriers charge 30–100% more ($3.50–5.00+/mile, WX-17).
- **Base dry van, Oct 2026:** $2.45/mile contract, $2.22 spot (WX-19).
- **Days:** a team covers about 1,000 miles a day against 500 for a solo driver (lanes.md).

**Mexico crossing**
- CBP snapshot, 2 Dec 2026 (lanes.csv): FAST lane 5 minutes, standard lane 60 minutes. FAST saves hours; days are saved only by pre-filing customs and running a through-trailer.
- CPKC MMX rail runs Monterrey to Chicago on day 4 and is "truck-competitive" (WX-22, 2023). No direct rail from Mexico to the Bay Area.

**Customs**
- **CBP sells no priority clearance.** A clean, pre-filed air entry clears in under 24 h (WX-23). Broker fees run $100–250 per entry.

**Liquidated damages**
- **Sample supply clauses** (WX-24):
  - 0.5% of order value per week, capped at 10%;
  - 0.5% per week, capped at 5% of the delayed goods;
  - 1% per week, capped at 15%;
  - 0.1% per day.
- **Equipment purchase pass-through:** 0.5% of the delayed equipment's PO price (Fluence, WX-25).
- **Battery-storage projects:** delay sub-caps of 10–15% (WX-28, 2026).
- **Liability cap:** LDs count inside the overall liability cap unless carved out (Triple Point v PTT, UKSC 2021, WX-27).
- **No clause specific to robots or integrators was found.** A robot maker's terms (Kawasaki, WX-44) are a PDF and were not opened.

**Buyer's cost of a robot-day**
- **Agility Digit RaaS:** $8,500 per robot-month plus a deployment fee of about $25k.
  - Source: an investor-deck assumption (SEC exhibit dated 6 Oct 2026, day −58), repeated by ForkLog on 11 Nov 2026 (WX-29, WX-30). That works out to $16.35/h over 2×10 h shifts, 6 days a week.
  - The S-1 says pricing sits at a discount to fully burdened labor (WX-31). Digit 5 is generally available only by the end of 2027.
- **Humanoid rentals in China:** about 3,000 CNY ($428) per day (Shanghai platform, WX-39); China Daily, May 2026, reports rates down from 30,000 (WX-38). AgiBot rents from €899/day (WX-29). These are event rentals with an operator.
- **Cobots:**
  - lease: $1,200–2,500 per month (WX-34, WX-35);
  - RaaS: Formic $8–15/h (WX-32, WX-33), or $2,816–5,280 per month at 16 h × 22 days (WX-34).
- **AMRs:** Locus charges about $2,000 per robot-month all-in (a Sacra estimate, WX-36). A DHL case works out to $661 per robot-month (WX-37).
- **Labor:** the BLS manufacturing production wage was $30.43/h in Oct 2026, preliminary (WX-40).
- **Line downtime** (Siemens 2024, PDF not opened, WX-41): automotive about $2.3M per plant-hour, FMCG about $36k per plant-hour.

## Values chosen and why

### (A) `expedite_wx.csv`

**1. Base rule rows (76).** One row per slower mode on each of the 72 pairs with more than one mode, moving to the fastest mode as in §2.
- Days = the difference in typical days; price = the difference in $/kg, both from lanes.csv. Labelled derived.
- **Minimum charges:**
  - air: 45 kg × the air rate;
  - truck: the LTL minimum of about $225 (simulated).
- **Flags:**
  - **Negative price:** on US→MX, CN→SEA and SEA→CN, air is slower *and* dearer than truck, so the formula gives a negative price. Floored at 0 here. The code should floor χ at 0 or drop the option.
  - **CN→SEA ocean→truck ($0.011/kg for 12 days) is partly an artifact:** the truck lane ends in Hanoi, the ocean lane in Ho Chi Minh City.

**2. Premiums on the fastest mode** (the formulation now has none):
- **air express:** +30% of the air rate (sourced range 20–40%). Saves 2–2.5 days (simulated).
- **next-flight-out:** +300% of the air rate (sourced range 200–400%). Saves 2.5–4 days. Small consignments only; no lithium batteries.
- **Asia→US widebody charter:** $460k per flight (midpoint of $220k–700k). Saves about 3 days (simulated). Only $4–5/kg if the aircraft is full.
- **Team trucking:** $0.50/mile + $500.
  - Saves 2 days on US→US and 1 day on US→MX, MX→MX, CN→CN, CN↔SEA and SEA→SEA. Saves 0 on the 1-day lanes.
  - On MX→US, team driving plus a pre-cleared FAST crossing saves 3 days (simulated).

**3. Premium ocean:**
- **Matson on CN→US:** +$4,000/FEU (simulated, between $1,000 and $7,500). Saves 13 days against the Oakland lane (derived). Part of that saving is the switch from Oakland to Long Beach.
- **Second tier on CN→US and SEA→US:** +$2,500/FEU, derived as Matson ÷ 1.15. Saves 5 days.
- **Priority loading on all ocean lanes:** +$500/FEU (simulated). Saves 0 typical days. It only removes about 7-day rollovers, so it is a first-stage choice.

**4. Sea-air Asia→EU:** 0.6 × the air rate minus the ocean rate = $2.89/kg. Door-to-door about 20 days, so it saves 25.5–44.5 days.

**5. Destination levers that still work once the box is at sea:**
- pre-pull or priority drayage: $250/FEU, saves 1 day;
- broker pre-filing or rush: $150 per entry, saves 0.5 day.
Both simulated.

### Q2: what is realistic as a late switch

- **Ocean→air, ocean→premium ocean, ocean→sea-air:** only before the container gates in at origin (cut-off 2–4 days before sailing, simulated). A late supplier is the textbook case: ship by air instead.
- **A container already at sea cannot be switched.** Only destination levers remain, worth about 1–3 days.
- **Rail→truck:** before loading at the ramp; after that, only a transload at Laredo.
- **Notice:**
  - team trucks, express and next-flight-out: same day to next day;
  - scheduled air: 1–3 days, tight before Lunar New Year on 6 Feb 2027 (day 65);
  - charter: 2–5 days;
  - Matson: 3–4 weeks in peak, and may be sold out.

**Consequence for the model.** The §2 rule lets a world's *in-transit* ocean delay be bought back by switching to air. That is only right for delay that is known before sailing: port closures, strikes, a late supplier. Delay that arises at sea (vessel lateness, port queues) can only be cut by about 1–3 days.

**Proposal (for the coordinator):**
- split each ocean world's extra days into a part known before sailing and an at-sea part (50/50 as a simulated default);
- let the at-sea part be bought back only up to the destination levers (about 1–2 days).

### Q3: is the straight line right?

The straight line is right only on lanes where air is the sole faster option. There it **under-prices** small buy-backs. Example: on CN→US, buying 5 of 28 days costs the full $10.00/kg in reality, against $1.79/kg on the line.

Where premium ocean or sea-air exists, the real cost is a staircase, and its convex hull is much cheaper for the first days:

| Lane | Straight line ($/kg per day) | Real options | Convex hull |
|---|---|---|---|
| CN→US | 0.357 over 28 days | second tier: 5 days for $0.25/kg; Matson: 13 days for $0.40/kg; air: 28 days for $10.00/kg | 0.031 for the first 13 days, then 0.640 |
| SEA→US | 0.230 over 33.5 days | second tier: 5 days | 0.05 for the first 5 days, then 0.261 |
| CN→EU | 0.106 | sea-air: 33 days | 0.088, then 0.149: close to linear |
| MX→US | — | rail→truck: 0.028; then team + FAST: 0.055 | already convex |

On CN→US the line over-prices a 13-day buy-back about 12-fold ($4.64 against $0.40/kg), and under-prices 20 days ($7.15 against $10.00).

**Proposal:** model expediting on these lanes as two segments, each with its own bound and price, in rising price order. The cost stays convex and LP-friendly, so Benders cuts remain valid.

**Two cautions:**
- **Per-FEU premiums are lumpy.** For a need under one FEU, Matson's $4,000 minimum works out to $8/kg on 500 kg, close to air. Small needs therefore get air or nothing.
- **Bulky parts by air pay on volume weight** (cm³/6000), so their real $/kg is higher.

### (B) `lateness_wx.csv`: ψ per robot per calendar day

| Robot | Low (contract LD) | Middle (rental value) | High (labor substitution) |
|---|---|---|---|
| HUM | $45.8 | $279 | $730 |
| COB | $12.1 | $97 | $493 |
| AMR | $10.7 | $66 | $365 |

How each level is built:
- **Low:** 0.5% per week on the pass-1 build cost per robot (WX-42). The build cost is a floor for the contract value. Labelled derived.
- **Middle:**
  - HUM: Digit RaaS × 12/365. Cross-check: 1% per week on a $200k Digit gives $286.
  - COB: the mean of the lease and RaaS midpoints.
  - AMR: Locus at about $2,000 per month.
  - Labelled derived.
- **High:** $30.43 × 1.4 (labor burden, simulated) × the robot's duty hours.
  - HUM: 120 h a week;
  - COB: 16 h × 22 days a month;
  - AMR: half a worker over 120 h a week.
  - Labelled simulated: an upper bound.

**Whole order** (ψ per day):

| Robot | N = 10: low / middle / high | N = 100: low / middle / high |
|---|---|---|
| HUM | $458 / $2,795 / $7,303 | $3,497 / $27,945 / $73,032 |
| COB | $121 / $970 / $4,930 | $907 / $9,695 / $49,302 |
| AMR | $107 / $658 / $3,652 | $1,070 / $6,575 / $36,516 |

**Caps.** A cap is reached after 70 days at 0.5%/week with a 5% cap, and after 140 days with a 10% cap. In A-010 no world was more than 25.5 days late, so the cap rarely binds and a linear ψ is fine. If lateness can exceed about 70 days, ψ should be capped or made piecewise.

**Tail.** If the order gates a line launch, ψ is set by the line, not the robots: tens of thousands of dollars per plant-hour or more (WX-41). Treat that as a separate scenario, not part of the sweep.

**Check against A-010 (rough).** Assume the late worlds are 25.5 days late.
- For HUM N = 100, the never-late plan costs $12,497 more than pass-1, whose expected lateness is about 4.25 days. It wins once ψ for the order exceeds about $2,900/day, roughly $29 per robot.
- Against the cheaper T10 plan (late in 3 of 6 worlds) the break-even is about $12,000/day.

The low anchor sits near the first break-even; the middle and high anchors are well past both. So at a realistic ψ the model buys on-time delivery. The sweep needs fine steps between $0 and about $15,000/day per order to show the trade-off.

## How things move together

- **Expediting prices rise in the same worlds as delays.**
  - Air rates jump when ocean is disrupted (shippers switch modes). Peak season adds 20–40% (search results).
  - Premium-ocean premiums widen in tight markets (WX-4, WX-6).
  - Matson sells out in peak (WX-3).
  - χ is held fixed across worlds, yet χ·e multiplies two positively correlated quantities, so the average expediting cost is biased low.
  - Suggestion (simulated): scale χ by 1.2–1.5 in worlds where an origin's ocean lanes run past their bad case.
- **Charter and next-flight-out capacity shrink in the same disruptions** and before Lunar New Year (day 65).
- **ψ does not move with the worlds.** It is a contract term or a property of the buyer.

## Open issues and confidence

- **Prices not found** (blocked or not published):
  - premium-ocean prices (Matson, ZIM, priority loading);
  - robot-specific LD clauses;
  - FedEx and DHL heavyweight rates;
  - the Siemens PDF (see `blocked_wx.csv`).
- **The Digit $8,500 is a planning assumption** in an investor deck, not a rate card.
- **The labor burden (1.4) and the AMR's half-worker share are simulated.**
- **Matson's 13-day saving includes a port change** (Oakland→Long Beach) that the model's gateways do not have. The code should treat it as a separate option, or cap it.
- **Sea-air via Dubai is exposed to Hormuz.** Its 20-day door-to-door time is simulated.
- **Non-US team trucking uses the US price as a proxy.**
- **Not covered:**
  - intra-Asia express ocean (e.g. Shanghai–Japan fast services);
  - EU→US charter;
  - LTL versus full-truckload for small needs.
- **Confidence:**
  - base rule rows: as good as lanes.csv (derived);
  - premium prices: low;
  - HUM middle ψ: medium;
  - other ψ anchors: low to medium.
  - The formulation-level findings (in-transit delay cannot be bought back; the convex two-segment price) are high confidence in direction.
