# Pass-2 reality check, track wr: how late can a supplier really be?

**Date:** 4 Dec 2026. **Asked by:** A-014's open call ("the quote slip needs a bound or a recourse"). **Builds on:** `docs/research/pass2-data/wq.md` (WQ-1 to WQ-34) and `data/network/inputs/worlds/quote_delay.csv`. **Done:** about 50 searches and page reads (over the 20–35 aimed for, because most benchmark pages hold no days-late figure). No sign-ins, no downloads, no PDFs opened, no browser. Sources WR-1 to WR-41 below. WQ sources are cited as WQ-n and not repeated.

## Summary

- **Why the simulator gives 760–1,250 days.** Every row of `quote_delay.csv` fits a lognormal through P50 and P90, with sigma 0.83 to 1.09. Past P90 the tail grows fast: P99.9 is 5–6 times P90 and P99.99 about 10 times P90.
  - For the electronics and silicon rows held at 35 / 120 days, P99 is 328 days, P99.9 683 and P99.99 1,250.
  - A run makes thousands of late draws, so its largest draws sit at P99.9 to P99.99. That is exactly the 760–1,250 days seen in A-014.
  - Nothing in the real world matches that tail. The longest slip of an accepted order found, in the worst chip shortage in decades, is about 10–12 months past the promised date.
- **No public source gives a measured days-late distribution** for purchased industrial parts. SourceDay, APQC and ISM publish on-time shares and lead times, not days late (WR-29). The fitting literature finds lead times skewed to the right (gamma, lognormal) but does not test the far tail (WR-32 to WR-34). The tail is therefore set by what buyers and contracts do, not by a fitted shape.
- **In practice the tail is bounded, for three reasons:**
  1. **Contracts:** sample purchase terms let the buyer cancel without liability once a delay passes about 30 days. Under UCC 2-616 a contract lapses if the buyer has not agreed to a delay within 30 days of being told of it (WR-27, WR-28).
  2. **Re-sourcing:** a standard part is re-bought elsewhere within about one quote length.
  3. **Common shocks are different:** only a shock that hits every supplier at once (shortage, export licences) makes a buyer wait for months, and the simulator already models those as events.
- **Worst real slips of accepted orders:**
  - **Chips, 2021–22:**
    - An NXP MCU order placed in May 2021 was re-promised for Feb 2023 (92-week lead time), about 9 months past a 52-week promise (WR-5).
    - A Pololu chip order from late 2020 was promised for end-2021 or Q1 2022 and still had no ship date in Oct 2022: about 10 months past the promise and roughly 2 years outstanding (WR-4).
    - Microchip's past-due orders equalled half a quarter's sales (WR-6). By Little's law that is about 45 days late averaged over all shipments, or about 65 days for each late one. The table's electronics rows (mean 56 days, given late) already sit at that crisis level.
  - **Motion, 2021–22:** Hiwin ball screws and guides stretched to 5.5–6 months, with large guideways booked to May 2022 (WR-12). Rockwell servo drives were quoted at 235 days (WR-11), and motion suppliers warned of 6–12 months (WR-40). In each case existing orders slipped about 3–4 months.
  - **Rare-earth magnets, 2025:**
    - Only about a quarter of licence applications had been approved two months in (WR-15, WR-16), and approvals eased from July (WR-17).
    - Licences took 60–120+ days (WQ-9, WQ-10), plus about 45 days by sea after approval (WR-18).
    - Effects ran from minor delays to month-long halts of single models.
  - **Nexperia, 2025:**
    - Chinese exports were stopped from 4 Oct until early November 2025 (WR-19, WR-23).
    - Some parts later showed 36–40-week lead times (WR-20).
    - The discretes have JEDEC/AEC-Q101 equivalents, so buyers switched (WR-21).
  - **Memory, 2026:** the slip shows up as short or partial fills and higher prices, not as open-ended waits (WR-24 to WR-26).
- **What the delay is worth as a multiple of the quote:**
  - Orders placed at normal quotes (8–16 weeks) during a crunch ended up 1–3 quote lengths late.
  - Orders placed at already-stretched quotes (52 weeks) slipped about 0.75–1 more quote length.
  - So a multiple of the quote works for short quotes, and a fixed number of days works for long ones. The recommendation uses both.
- **What buyers pay to get out:**
  - **Chips, 2021–22:**
    - MCUs bought outside franchise channels cost 10–20 times pre-pandemic prices (WR-1).
    - Pololu paid about 8 times the old price on small catalogue lots (WR-3).
    - One car brake chip cost about 500 times its price (WR-9).
  - **Nexperia, 2025–26:** exposed discretes were quoted 5–20% higher (WR-19, WR-22).
  - **Redesign:** in 2022, 55% of engineers were redesigning boards (WR-1), and about half reported production 3–6 months behind (WR-2, search result).
  - **Mechanical parts:** quick-turn CNC delivers in 1–5 days (WR-36), but no published expedite premium was found.
- **Recommendation:** clip each baseline slip at a per-family cap. Treat a clipped draw as "the buyer re-sourced at the cap and paid a premium". Cap baseline plus event delay at a second, higher event cap. The caps, in days beyond the quote, are in the table below:

  | Family | Ordinary cap | Event cap |
  |---|---|---|
  | electronics, silicon | 180 | 365 |
  | power, sensing, motion | 150 | 270 |
  | battery | 120 | 180 |
  | metals | 90 | 120 (180 for MAGNET and REO) |
  | structure | 60 | 120 |

  With short quotes the caps are lower: 1.5 times the quote (ordinary) and 2 times the quote (events), with floors. Formulas are below.
  - Only 1–7% of late draws reach the ordinary cap. The table's P50 and P90 survive almost unchanged: the mean late days fall by 0–12%.

## 1. Days late, given late: what the evidence says about the shape

| Question | Finding | Source | Confidence |
|---|---|---|---|
| Published median / P90 / max days late for industrial POs | **None found.** The SourceDay index page gives on-time 66.5% and supplier-initiated changes 10.9% (Q3 2026), but no days-late figure; its median days late is defined in its glossary but not published on the page. APQC and ISM give on-time shares and lead times only. | WR-29, WQ-12 to WQ-14 | high (that it is absent) |
| Supplier date moves that buyers accept without review | SourceDay's guidance auto-accepts move-outs under 7 days. ERP systems (JD Edwards) need buyer approval once a supplier moves a date past a set tolerance. | WR-29, WR-30 | medium |
| Fitted shapes in the literature | Lead times are skewed to the right. Gamma is the most common best fit for lead-time demand (WR-33), and a lognormal is proposed for engineer-to-order lead times, with truncated normal and gamma as alternatives (WR-34). None of these papers tests the tail beyond P90 on purchase-order lateness. | WR-33, WR-34 | medium |
| Is the tail heavy or bounded? | The one extreme-value study found (road-freight delays, not supplier POs) prefers a fit with a **finite upper end** (penalised GEV shape −0.18). Its plain maximum-likelihood fit could not tell bounded from unbounded. | WR-32 | low (other domain) |
| Typical size of a late chip order in a crisis (indirect) | Microchip, quarter to June 2021: past-due orders equalled about 50% of the quarter's sales, and every product had a lead time over 52 weeks. By Little's law: about 45 days late averaged over all shipments, about 65 days for each late one if about 70% were late. | WR-6 | low–medium (reasoned from a sourced ratio) |
| How often long disruptions occur | Disruptions of 1–2 months come about every 3.7 years on average, and those over 2 months about every 5 years. | WR-31 | medium |

**Reading:**
- The body of the distribution (most late orders a few days to a few weeks late, a minority a few months) is consistent with the right-skewed shapes in the literature.
- The far tail is not a property of the supplier alone. It is cut off by buyer action and contracts in ordinary times, and by the length of the shock during common shocks.
- The lognormal is fine for the body. It needs a hard upper end.

## 2. The worst real slips of accepted orders

| Case | Original quote / promise | Worst slip beyond the promise found | As a multiple of the quote | Source | Confidence |
|---|---|---|---|---|---|
| NXP MCU, ordered May 2021 | 52 weeks implied (reader asks whether NXP was "claiming only 52 weeks") | Re-promised for Feb 2023 (92-week lead time), about 280 days past a 52-week promise; the buyer doubted even that date | about 0.75× the quote; the total wait was about 1.8× | WR-5 (reader comment, 3 Feb 2022) | low–medium (anecdote) |
| Pololu key chip, ordered late 2020 | Promised for end-2021 or Q1 2022 | Partly shipped Mar 2021, then nothing by 15 Oct 2022 and no ship date: at least 200–300 days past the promise and still open | at least 0.6–0.9× a 12-month quote | WR-4 | medium (first-hand company blog) |
| Pololu recurring part | Not stated | Oldest open order over 14 months old, next ship date Feb 2023 | not known | WR-4 | medium |
| Catalogue MCUs, early 2021 | Normally weeks | DigiKey's target availability for an STM32 was about 11 months out, and there was no stock anywhere | about 3–4× a normal 12–16-week quote | WR-8 | medium |
| MCU, PMIC, MOSFET and passive quotes, March 2021 | Normally about 8–16 weeks | Quotes of 26–52 weeks (MCU), 22–50 (MOSFET), up to 52 (passives) | about 2–4× | WR-5 | medium |
| Server chips, 2021 | — | Lead times of 52–70 weeks; one contract manufacturer could not fill 20–30% of orders | — | WR-39 | low (search result) |
| Hiwin ball screws and guideways, 2021 | Normally about 8 weeks (Claude's background, not sourced) | Lead times of 5.5–6 months; large guideways booked to ship until May 2022 | about 2–3× | WR-12 | low–medium (DigiTimes via search results) |
| Rockwell servo drives, Sep 2022 | Normally weeks | Kinetix 5700 drives quoted at 235 days, Kinetix 5500 at 188, MP servo motors at 58 | — | WR-11 | medium (search result of the vendor list) |
| PLCs and automation platforms, 2022–23 | 90 days before the pandemic | 6–15 months; many parts not due until H2 2023 | about 2–5× | WR-10 | medium |
| Rare-earth magnets, Apr–Jul 2025 | Magnet-bearing motor quotes of about 8 weeks (WQ) | Licences took 60–120+ days (target about 45 working days), only about a quarter approved by early June, easing from July, plus about 45 days by sea to Europe after approval | about 1–3× | WQ-9 to WQ-11, WR-15 to WR-18 | medium |
| Nexperia discretes, Oct–Nov 2025 | Normally about 8–12 weeks (Claude's background) | Exports from China stopped 4 Oct and resumed in early November (about 5–6 weeks). Some parts later quoted at 36–40 weeks. Honda cut about 110,000 cars. Tier 1s with a second source switched. | about 0.5–1× for buyers who switched | WR-19 to WR-23 | medium |
| DRAM, 2026 | DRAM 26–52 weeks on allocation (WQ-15) | Suppliers cut shipments to PC makers in 2Q26, and buyers with low fill rates paid more elsewhere. By 4Q26 agreed volumes were being met. 2027 capacity is sold out. | Shows as partial fills and price, not open-ended waits | WR-24 to WR-26, WQ-16 | medium |

**Reading:**
- **Silicon and electronics:** the worst documented slip of an accepted order is about 9–12 months past the promise, during a once-in-decades shortage. Total waits ran to about 2 years.
- **Mechanical, motion, magnet and discrete-chip events:** slips of about 2–4 months.
- **Structure and commodity metals:** no case of a multi-month slip was found. The 2025–26 aluminium extrusion lead time is 4–7 weeks (WR-38). Long waits appear only for special aerospace alloys and forgings (70–80 weeks, WR-37), which are not in our parts.

## 3. When buyers act, and what it costs

**When:**
- **Day 0–7 late:** move-outs under about a week are often accepted automatically. Larger moves need the buyer's approval (WR-29, WR-30).
- **About day 30 late:** typical purchase terms let the buyer cancel without liability once a delay passes 30 days, or if the supplier gives no assurance within 10 days. Some forms use 15 days.
  - Force majeure clauses commonly let the buyer end the order after 30 consecutive days (WR-27).
  - Under UCC 2-616, the buyer may end the contract or accept an allocation, and the contract lapses for the delayed deliveries if the buyer has not agreed within 30 days (WR-28).
  - So 30 days is a widely written decision point.
- **During industry-wide shortages buyers do not cancel.** No alternative exists, and suppliers ration supply to customers with firm backlog.
  - Microchip's 2021 priority program required 12 months of non-cancellable backlog (WR-7).
  - Suppliers asked for long non-cancellable orders, and parts outside a priority program were pushed out (WR-41).
  - This is why event slips run long while ordinary slips do not.

**How long it takes to get the part elsewhere, and the price:**

| Route | Time | Price premium | Source | Confidence |
|---|---|---|---|---|
| Broker or independent distributor (chips) | 1–3 weeks plus about 1 week of authenticity testing. 42% of engineers were testing chips by X-ray or third parties in 2022. | 2021–22: MCUs at 10–20× pre-pandemic prices; small catalogue lots about 8×; outlier about 500× (a $1 car brake chip). 2025–26: 5–20%, some automotive parts over 20%; an unverified 180–240% for grey-market PMICs. | WR-1, WR-3, WR-9, WR-19, WR-22 | time: low (reasoned); premiums: medium |
| Memory outside your allocation (2026) | Weeks | Contract prices +58–63% q/q forecast for 2Q26 and +10–15% for 4Q26. Buyers short of allocation paid more at module makers. Quote validity fell to as little as 7 days. | WR-24, WR-26 | medium |
| Qualified equivalent (same-spec discretes, passives) | Weeks. Nexperia discretes are interchangeable across JEDEC/AEC-Q101 makers. | Small (5–20%) | WR-21, WR-35 | medium |
| New second source for an active part | Standard qualification 6–10 weeks. One vendor claims 9–18 months for industrial or automotive MCUs. A new wafer source for automotive chips takes 6–12 months. | Engineering cost | WR-35, WR-21 | low |
| Redesign | 2022 survey: 55% redesigning boards, 81% changing product performance, about half with production 3–6 months behind | Engineering cost plus lost sales | WR-1, WR-2 | medium |
| Quick-turn CNC (structure, brackets) | Protolabs standard 3 days, expedite same day to 2 days. Xometry expedite 3–4 business days, Rush from 1 day. | No published percentage. A shop source gives overtime and expedite as 5–8% of margin, which is not a price. | WR-36 | time: high; premium: none found |
| Castings, forgings, special alloys | Months: titanium about 9 months, one steel alloy 70–80 weeks (aerospace) | Rush fees exist; no percentage | WR-37 | medium (aerospace only) |
| Battery cells | 2021–22: e-bike pack makers on allocation, waiting several months; some tier-2 cell makers had lead times over 1 year. 2024–26: Chinese oversupply (WQ). | Not found | WR-39, WR-40 | low |

## 4. Recommendation

### Rule

For each late draw $L$ (days beyond the quoted ready day) at a site with quote length $Q$ days:

- **Ordinary cap:** $C^{ord}_f(Q) = \min\big(A^{ord}_f,\ \max(F^{ord}_f,\ 1.5\,Q)\big)$. Draw $L$ from the row's lognormal as now.
  - If $L > C^{ord}_f$, set $L = C^{ord}_f$ and mark the order **re-sourced**.
  - A re-sourced order pays the family's premium (table below) on its unit price.
  - Clipping, not re-drawing, is deliberate. The 1–7% of draws that land on the cap stand for "the buyer gave up and bought elsewhere at a premium".
- **Event cap:** apply $C^{ev}_f(Q) = \min\big(A^{ev}_f,\ \max(F^{ev}_f,\ 2\,Q)\big)$ to baseline plus the largest event delay (the wq combining rule).
  - Also apply it to any single event's triangular high, e.g. WQ-E11 (high 180) for a structure maker. This keeps the WQ events but stops their sums running past what any real event did.

**Why these multiples and floors:**
- **1.5 × Q** comes from a re-sourcing argument: about 30 days to the contractual decision point, plus a fresh order elsewhere at about one quote length.
- **2 × Q** comes from the observed event slips of 1–3 quote lengths for orders placed at normal quotes.
- **The floors** keep a short-quote part from being capped at a few days: 30–45 days ordinary (the contract decision point plus a short re-buy) and 60–90 days for events.

### Caps and what happens at them

| Family (part types) | Ordinary cap $A^{ord}$ (floor) | Event cap $A^{ev}$ (floor) | At the cap: what the buyer does | Extra time after the cap | Premium on the part | Confidence and basis |
|---|---|---|---|---|---|---|
| **electronics** (PCBA, DRIVER, COMPUTE, SOC) | **180 d** (45) | **365 d** (90) | Buys the short chips from a broker or independent distributor and has the board built; in a long event, redesigns around available chips | Already inside the cap. If re-sourcing is modelled explicitly: broker +14–30 d; redesign 90–180 d | Board +30–100% ordinary; +100–300% in a 2021-type crunch (chip unit prices 2–20×, rare 500× outliers) | Event cap **medium, sourced** (WR-4, WR-5, WR-6, WR-8). Ordinary cap **low–medium, reasoned**. Premium **medium** for chips (WR-1, WR-3, WR-9), **low** at board level (reasoned from chip content). |
| **silicon** (CHIP, IMG-SENSOR, POWER-SEMI, SI) | **180 d** (45) | **365 d** (90) | Same-spec equivalent from another maker, or a broker; for a single-source chip, wait or redesign | +7–21 d (equivalent or broker); requalifying a different active part takes 6–10 weeks, or months for an industrial MCU | +5–20% in a moderate squeeze (2025–26); 2–20× in a 2021-type crunch | Event cap **medium, sourced**. Ordinary cap **low–medium, reasoned**. Premiums **medium** (WR-1, WR-19, WR-22). |
| **power** (BATT-PACK, BMS) | **150 d** (45) | **270 d** (60) | BMS: as electronics. Pack: a second pack maker using Chinese cells from stock | +42–84 d (new pack maker, transport test and integration: Claude's estimate) | +15–40% (reasoned) | **Low–medium.** The event cap rests on discrete and driver slips of 2–8 months (WR-11, WR-20). Premium **low, reasoned.** |
| **sensing** (CAMERA, ENCODER, FT-SENS, IMU, LIDAR, TORQUE-SENS) | **150 d** (45) | **270 d** (60) | An alternate sensor model, with integration and firmware work | +28–84 d | +10–30% | **Low.** Reasoned from the chip and magnet content (electronics and magnet evidence). Premium **reasoned.** |
| **motion** (motors, actuators, reducers, screws, bearings, hands) | **150 d** (45) | **270 d** (60) | An alternate reducer, screw or actuator maker (CN or JP), with fit and life tests; in a magnet event, a non-Chinese magnet or redesign | +28–84 d | +10–30% (reasoned) | Event cap **medium, sourced** (Hiwin 5.5–6 months, servo drives 235 d, suppliers warning 6–12 months, magnet licences 60–165 d: WR-10 to WR-12, WR-40, WQ-9). Ordinary cap **low–medium.** Premium **low.** |
| **battery** (cells, cathode, graphite, lithium, nickel-cobalt) | **120 d** (30) | **180 d** (60) | Chinese cells from stock (oversupply); non-Chinese NMC needs pack requalification | +28–56 d | +5–20% | **Low.** The 2021–22 cell squeeze lasted months (WR-39, WR-40). Licence-type controls (45 working days plus sea transit) bound the event cap. No turnkey site uses these rows. |
| **metals** (Al, Cu, steel, gear steel, MAGNET, REO) | **90 d** (30) | **120 d** commodity; **180 d** MAGNET and REO (60) | Commodity: service-centre or distributor stock. Magnets: a non-Chinese maker. | Commodity +7–14 d; magnets 2–4 months | Commodity +5–15%; magnets +20–50% (both reasoned) | Commodity **low, reasoned** (extrusions at 4–7 weeks, WR-38). Magnets **medium** (licences 60–120+ d plus about 45 d by sea: WQ-9, WR-18). No turnkey site uses these rows. |
| **structure** (FRAME, STRUCT, CABLE, HARNESS) | **60 d** (30) | **120 d** (60) | Another machine shop, quick-turn CNC, or another harness shop | +7–21 d (CNC delivers in 1–5 d, plus first-article checks); harnesses +14–28 d | +25–100% (reasoned; no published figure) | Cap **medium**: many makers, and re-sourcing is fast (WR-36). Premium **low.** A harness held up by a scarce connector can behave like electronics. |

**Lowest and highest caps, for reference:**
- A 6-week structure quote gets an ordinary cap of 60 days and an event cap of 84.
- A 24-week PCBA quote gets 180 and 336.
- A 54.5-week EU pack quote gets 150 and 270.

The full per-row table follows.

### Effect on each row of `quote_delay.csv`

$Q$ is the quote length behind each row (from its note). "% late > cap" is the share of late draws that the clip would turn into re-sourced orders.

| Row | Q (d) | P50 / P90 | Ordinary cap | Event cap | % late > ordinary cap | % late > event cap (baseline alone) |
|---|---|---|---|---|---|---|
| CN electronics | 168 | 35 / 120 | 180 | 336 | 4.4 | 0.9 |
| EU electronics | 156 | 35 / 120 | 180 | 312 | 4.4 | 1.1 |
| SEA, ROW, MX electronics | 156–228 | 35 / 120 | 180 | 312–365 | 4.4 | 0.7–1.1 |
| TW, US electronics | 70 | 18 / 63 | 105 | 140 | 3.6 | 1.8 |
| JP electronics | 35 | 7 / 25 | 52 | 90 | 2.1 | 0.5 |
| CN silicon | 84 | 21 / 84 | 126 | 168 | 4.9 | 2.7 |
| SEA silicon | 91 | 27 / 109 | 136 | 182 | **6.8** | 4.0 |
| EU, JP, KR, TW, US silicon | 175–186 | 35 / 120 | 180 | 350–365 | 4.4 | 0.7–0.8 |
| EU power | 382 | 35 / 120 | 150 | 270 | **6.5** | 1.7 |
| TW motion | 182 | 35 / 120 | 150 | 270 | **6.5** | 1.7 |
| EU, JP, SEA motion and sensing | 105–168 | 21–27 / 63–81 | 150 | 210–270 | 1.1–2.6 | 0.2–0.7 |
| CN, US, KR, MX motion, power, sensing | 42–126 | 8–25 / 25–76 | 63–150 | 84–252 | 0.9–2.0 | 0.3–0.7 |
| Structure, all regions | 42–84 | 6–10 / 21–34 | 60 | 84–120 | 0.9–3.0 | 0.3–0.5 |
| Battery, metals (no turnkey site) | 28–136 | 5–25 / 17–82 | 42–120 | 60–180 | 0.8–4.5 | 0.2–1.7 |

- **Mean late days before and after the clip:**

  | Row | Mean before (days) | Mean after (days) | Cap |
  |---|---|---|---|
  | Electronics at 35 / 120 | 55.6 | 50.8 | 180 |
  | CN silicon | 37.7 | 33.2 | 126 |
  | CN motion | 16.2 | 15.8 | 84 |
  | CN structure | 9.7 | 9.4 | 60 |
  | EU power, TW motion | 55.6 | 49.2 | 150 |

- **The largest possible draw** falls from about 1,250 days to the cap: 180 baseline or 365 with events for chips, and 60 or 120 for structure.
- **For A-014's big-M:** the largest slip any plan can see becomes the event cap, at most 365 days, and 180 for a baseline-only draw. That is about 3.4 times smaller than the 1,250 days the uncapped tail allowed.

### Are the P50 and P90 values in `quote_delay.csv` realistic?

- **On-time shares** (0.52–0.86; 0.69 averaged over turnkey sites): **realistic**, close to SourceDay's 66.5% (WQ-12). No change.
- **Electronics and silicon at 35 / 120 (long quotes):**
  - The mean given late (56 days) equals the crisis-level estimate from Microchip's 2021 past-due ratio (about 45–65 days, WR-6).
  - So these rows already describe a 2021-type market. They also overlap event WQ-E05 (memory squeeze, 14/42/120), which risks counting the memory shortage twice.
  - **Suggested:** keep P50 at 35 if the baseline is meant to include today's allocation market, but lower P90 to about 90 (about 0.6 × Q instead of 0.9–1.0 × Q). Or keep 120 and drop E05's high to about 90. Confidence **low** (no measured days-late data exists).
- **SEA silicon (27 / 109), EU power (35 / 120), TW motion (35 / 120):** these P90s look like event-level slips (Hiwin 2021, discrete shortages) in a "no named event" baseline. About 6.5–7% of their late draws would hit the ordinary cap. **Suggested:** P90 of about 90. Confidence **low**.
- **Motion, power, sensing elsewhere** (P50 8–27, P90 25–86): **plausible.** Slips of 1–3 months are what 2021–22 automation parts showed at the bad end (WR-10 to WR-12).
- **Structure** (P50 6–10, P90 21–34): **plausible**, given many makers and fast re-sourcing (WR-36).
- **Battery** outside China (P90 42–82): **high** for a market in cell oversupply, but these rows enter no quote (no turnkey site), so no change is needed now.
- **The lognormal body itself** is consistent with the right-skewed shapes in the literature (WR-33, WR-34). The fault was only the unbounded tail.
- **Events (wq):** the triangular highs (90–120 days for most, 180 for WQ-E11, 270–365 for a Taiwan quarantine) sit within the event caps. Two exceptions:
  - WQ-E11 (single-site failure, high 180) is too long for structure and commodity metals, where another shop or stockist can supply within weeks. Cap it at 120.
  - WQ-E08b (Taiwan quarantine, TW makers 60/180/365) is the only event that should reach 365.

### Modelling note (for the formulation owner; not a decision)

- The clip-plus-premium rule is the smallest change: no new decision variables, and the premium is a scenario cost.
- The fuller alternative (A-014 option 2) is a second-stage re-sourcing choice: at day $Q + 30$, pay the premium and receive the part after the re-source time in the table.
- That would let the optimiser decide when to give up on a supplier. It needs a formulation change and is left to the user's decision.

## 5. Gaps and what was not found

- **No measured days-late distribution** for purchased industrial parts: SourceDay's median days late is only in its PDF reports (not opened, no-download rule). The FCA thesis and the Steinberg & Burggräf machinery paper (German low-volume machinery, regression of days late) were not reached in readable form.
- **No published broker premium dataset**, and **no expedite premium** for machined parts, motors or cells. The premiums for those families are Claude's estimates.
- **No Harmonic Drive or Nabtesco reducer lead time** in weeks for 2021–22 or 2026. Only capacity statements were found (WR-13, WR-14). McKinsey's 26 weeks (WQ-21) is the only figure.
- **Several key facts are search results only:**
  - Avnet's 3–6-month figure (WR-2), DigiTimes on Hiwin (WR-12), Rockwell's list (WR-11).
  - The rare-earth approval shares (WR-15, WR-16), the TrendForce Nexperia price rise (WR-22) and the qualification times (WR-35).
  - These are marked low or medium above.

## Sources

| # | Title | Publisher | Date | URL | Fact taken |
|---|---|---|---|---|---|
| WR-1 | Chip shortage report (Avnet survey of 530 engineers) | The Register | 25 Mar 2022 | https://www.theregister.com/2022/03/25/chip_shortage_report | 93% saw delays; MCU lead times up to 50 weeks; one STM32 at 65 weeks on Mouser; MCU prices more than 10 and even 20 times pre-pandemic; 55% redesigning boards; 81% changing product performance; 42% testing chips by X-ray or third parties. |
| WR-2 | Can you design your way out of a chip shortage? | Avnet | 2022 (search result only; page returned HTTP 400) | https://www.avnet.com/americas/resources/article/can-you-design-your-way-out-of-a-chip-shortage | About 49% of respondents had production schedules 3–6 months behind; alternate parts add testing and approval time. |
| WR-3 | November 2021 operations update: supply chain disruptions, price increases, and component rationing | Pololu | 12 Nov 2021 | https://www.pololu.com/blog/915 | Parts on order for over a year; new-order ship dates well into 2023; a 12-cent part now 25 cents in volume and about $1 in small lots (2× to about 8×); no brokers used yet. |
| WR-4 | October 2022: still waiting for parts… | Pololu | 15 Oct 2022 | https://www.pololu.com/blog/931/october-2022-still-waiting-for-parts | A key chip ordered late 2020, partly shipped Mar 2021, promised for end-2021 or Q1 2022, still unshipped with no date; another order over 14 months old with the next ship date Feb 2023; new-order lead times often over a year; nearly 3 years for parts ordered in early 2022. |
| WR-5 | Semiconductors lead time in March 2021 (and reader comments) | CNX Software | 28 Mar 2021; comment 3 Feb 2022 | https://www.cnx-software.com/2021/03/28/semiconductors-lead-time-in-march-2021/ | Lead times in Mar 2021: MCU and PMIC 26–52 weeks, MOSFETs 22–50, passives up to 52, analog 16–52. Reader: NXP MCUs ordered May 2021 now at a 92-week lead time and promised for Feb 2023. |
| WR-6 | Global chip shortages cast a long shadow with no end in sight | DigiKey | 23 Nov 2021 | https://www.digikey.com/en/blog/global-chip-shortages-cast-a-long-shadow | Microchip backlog 4 times normal; past-due sales equal to 50% of $1.5 bn quarterly sales (quarter to 30 Jun 2021); every product over 52 weeks lead time; 12–15-month lead times not uncommon. |
| WR-7 | A message from our leadership regarding capacity and supply; Microchip 10-K FY2023/FY2024 | Microchip Technology / SEC | Feb 2021; 2023–24 (search results only) | https://www.microchip.com/content/dam/mchp/documents/announcements/A-Message-From-Our-Leadership-Regarding-Capacity-and-Supply-Feb-2021.pdf | Priority supply only for 12 months of non-cancellable, non-reschedulable backlog; push-outs still accommodated for some customers; program cut to 6 months in Aug 2023 and closed to new orders in Feb 2024. |
| WR-8 | Chip manufacturer TSMC warns shortages could continue through 2022 (forum thread) | ST Community | Apr 2021 | https://community.st.com/stm32-mcus-products-25/chip-manufacturer-tsmc-warns-shortages-could-continue-through-2022-41043 | DigiKey's target availability for an STM32F7 was about 11 months out; no stock of compatible parts anywhere; firm orders pushing delivery dates out. |
| WR-9 | Desperate carmakers turn to the semiconductor black market | Fortune (Bloomberg reporting) | 19 Oct 2022 | https://fortune.com/2022/10/19/desperate-carmakers-semiconductor-black-market-us-crackdown-selling-chips-china-induces-panic | Li Auto reportedly paid over $500 to a broker for a brake chip that cost about $1 before the pandemic; China fined three brokers 2.5 m yuan for markups. |
| WR-10 | The component shortage lives on | Control Design | 19 Jan 2023 | https://controldesign.com/21545764 | PLC lead times 6–15 months against 90 days before the pandemic; popular platforms 6+ months; many parts not due until H2 2023; quoted parts became unavailable after the sale, forcing re-engineering. |
| WR-11 | Supply chain lead times (product list) | Rockwell Automation | 14 Sep 2022 (search result only) | https://rockwellautomation.com/en-fi/company/about-us/legal-notices/supply-chain-lead-times.html | Kinetix 5700 servo drives 235 days, Kinetix 5500 188, MP-Series servo motors 58. |
| WR-12 | Hiwin ball screw and guideway lead times (two reports) | DigiTimes | 10 Aug 2021; 16 Dec 2021 (search results only) | https://apps.digitimes.com/news/a20210810PR200.html ; https://apps.digitimes.com/news/a20211216PR202.html | Ball screws and guideways at 5.5–6 months; large guideways booked to ship until May 2022, small and medium to Feb–Mar 2022. |
| WR-13 | Capacity update | Harmonic Drive LLC | 13 Oct 2021 | https://www.harmonicdrive.net/about-us/capacity-update | Japanese strain-wave gear output to rise from 150,000 to 220,000 units a month by Aug 2022 to improve delivery times; no lead-time figure. |
| WR-14 | Global robot growth causing shortages of critical components | The Robot Report | 1 Oct 2017 | https://www.therobotreport.com/global-robot-growth-causing-shortages-critical-components/ | Harmonic Drive extended delivery times as orders doubled quarter on quarter; rivals added capacity; no weeks given. |
| WR-15 | Rare-earth supply chains bottleneck (press release) | Wood Mackenzie | 2025 (search result only) | https://www.woodmac.com/es/press-releases/rare-earth-supply-chains-bottleneck/ | Chinese magnet exports fell 51% in Apr 2025 against March; about 25% of licence applications approved; effects from minor delays to month-long halts of specific models (BMW, Suzuki, Ford). |
| WR-16 | China chokes rare earth exports; auto giants feel the squeeze | Malay Mail (Reuters) | 6 Jun 2025 (search result only) | https://www.malaymail.com/amp/news/money/2025/06/06/china-chokes-rare-earth-exports-auto-giants-feel-the-squeeze/179461 | CLEPA: about a quarter of hundreds of applications approved since early April. |
| WR-17 | EV motor supply chains shift away from rare earth reliance: IDTechEx | Autocar Pro | 2025 (search result only) | https://www.autocarpro.in/news/ev-motor-supply-chains-shift-away-from-rare-earth-reliance-idtechex-129877 | Licence approvals began easing from July 2025; Maruti Suzuki, Ford, Bajaj and others delayed or cut output. |
| WR-18 | Carmakers rush to beat China's rare earth export curbs | TimesLive (Reuters) | 21 Oct 2025 (search result only) | https://www.timeslive.co.za/motoring/2025-10-21-carmakers-rush-to-beat-chinas-rare-earth-export-curbs/ | After approval, sea transit to Europe takes about 45 days. |
| WR-19 | Netherlands vs. China: how the Nexperia standoff is repricing power discretes | Altium | 15 Jun 2026 | https://resources.altium.com/p/netherlands-vs-china-nexperia-power-discretes | Exposed discretes quoted 5–15% higher, some automotive parts over 20%; timeline: Dutch action 30 Sep 2025, China's export ban 4 Oct 2025. |
| WR-20 | Nexperia lead times under pressure: alternate sources engineers can plug in today | Altium | 19 Mar 2026 | https://resources.altium.com/p/nexperia-lead-times-under-pressure-alternate-sources | One Nexperia part at 36–40 weeks; 40-week delays on single-sourced SOT-23 diodes; Honda projected a 110,000-unit cut. |
| WR-21 | Is the automotive industry facing another chip crisis? | S&P Global Mobility (AutoTechInsight) | Oct 2025 (search result only) | https://autotechinsight.spglobal.com/news/5284705/is-the-automotive-industry-facing-another-chip-crisis-nexperias-control-shift-raises-questions | Nexperia discretes interchangeable across JEDEC/AEC-Q101 suppliers; Tier 1s activated second sources; some stock ran out within weeks; requalifying a new wafer source takes 6–12 months. |
| WR-22 | Nexperia export ban reportedly drives 5–20% auto chip price hikes in Q4 (citing Economic Daily News) | TrendForce News | Nov 2025 (search result only; exact article URL not confirmed) | https://www.trendforce.com/news/?p=47135 | Auto chip prices up 5–20% in Q4 2025. |
| WR-23 | Nexperia urges China unit to restore chip flow amid fears of supply squeeze | Dow Jones via Morningstar | 28 Nov 2025 (search result only) | https://www.morningstar.com/news/dow-jones/202511282785/nexperia-urges-china-unit-to-restore-chip-flow-amid-fears-of-supply-squeeze-update | Nexperia chips began leaving China again in early November 2025. |
| WR-24 | TrendForce memory price outlooks for 2Q26 and 4Q26 | iConnect007 (TrendForce releases) | 2026 (search results only) | https://iconnect007.com/article/151792/ai-server-demand-drives-4q26-memory-price-increases-consumer-pressure-persists/151789/design | 2Q26: suppliers cut shipments to PC makers and module makers, buyers with low allocation fill paid more, conventional DRAM contract +58–63% q/q. 4Q26: +10–15% q/q; agreed volumes to PC makers met each quarter of 2026. |
| WR-25 | Memory makers seal 2027 deals, no room for new buyers | TechPowerUp | 4 Aug 2026 (search result only) | https://www.techpowerup.com/351344/memory-makers-seal-2027-deals-no-room-for-new-buyers | Samsung, SK hynix and Micron sold out their 2027 capacity. |
| WR-26 | Memory is breaking product plans | Avnet | 2026 (search result only; page 403) | https://www.avnet.com/americas/resources/article/memory-is-breaking-product-plans/ | Memory allocated by commitment; buyers supplied now ordered months ago; quote validity cut from 30–90 days to as little as 7. |
| WR-27 | Sample clauses: excuse from performance; force majeure | Law Insider | undated (search results) | https://www.lawinsider.com/clause/excuse-from-performance ; https://lawinsider.com/clause/force-majuere | Buyer may cancel without liability if a delay runs past 30 days or no assurance is given within 10 days; a force majeure lasting more than 30 consecutive days lets the buyer terminate; some forms use 15 days. |
| WR-28 | UCC § 2-616: Procedure on notice claiming excuse | Cornell Law School LII | current text | https://www.law.cornell.edu/ucc/2/2-616 | On notice of a material or indefinite delay the buyer may end the contract or accept the allocation; if the buyer has not agreed within a reasonable time of at most 30 days, the contract lapses for the delayed deliveries. |
| WR-29 | Supplier Reliability Index; SourceDay help-centre articles | SourceDay | page re-read 4 Dec 2026; help articles undated (search results) | https://sourceday.com/supplier-reliability-index/ ; https://support.sourceday.com/hc/en-us/articles/360041748272 | No days-late figure on the page (Q3 2026: on-time 66.5%, supplier changes 10.9%); median days late is defined but not published; guidance to auto-accept move-outs under 7 days (help-centre article not confirmed). |
| WR-30 | Setting up date tolerances for purchase order acknowledgement change approvals | Oracle (JD Edwards 9.2 docs) | current | https://docs.oracle.com/en/applications/jd-edwards/supply-management/9.2/eoasr/setting-up-date-tolerances-for-purchase-order-acknowledgement.html | A supplier date change beyond a set number of days needs buyer approval. |
| WR-31 | Risk, resilience, and rebalancing in global value chains | McKinsey Global Institute (and Fortune piece by its authors) | Aug 2020; Nov 2020 | https://www.mckinsey.com/capabilities/operations/our-insights/risk-resilience-and-rebalancing-in-global-value-chains | Disruptions of 1–2 months about every 3.7 years; over 2 months about every 5 years. |
| WR-32 | Extreme value theory in application to delivery delays (Fałdziński, Osińska, Zalewski), Entropy 23(7):788 | MDPI / PMC | 22 Jun 2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8304894 | GEV fit to road-freight delays (1.35% of 3,770 deliveries late, max 42 h); penalised fit shape −0.18 (bounded, Weibull class); plain fit not significantly different from zero. |
| WR-33 | Namit & Chen (1999), lead-time demand distributions | Emerald, Int. J. Physical Distribution & Logistics Mgmt | 1999 (search result only) | https://emerald.com/insight/content/doi/10.1108/09600039910264713/full/html | Gamma the most common best fit; normal approximations poor because the true shape is right-skewed. |
| WR-34 | Lognormal lead-time model for engineer-to-order supply chains, Logistics 9(3):82 | MDPI | 2025 (search result only; page 403) | https://www.mdpi.com/2305-6290/9/3/82 | Proposes lognormal for asymmetric lead times; notes truncated normal and gamma (Strijbosch & Moors; Tyworth) as earlier choices. |
| WR-35 | Alternate electronic components are key to avoiding disruption; Semiconductor second-source qualification timeline 2026 | Sourceability; SupplyICs (vendor pages) | 2025–26 (search results only; which page holds which figure not confirmed) | https://sourceability.com/post/alternate-electronic-components-are-key-to-avoiding-disruption ; https://supplyics-web.pages.dev/insights/quality-assurance/semiconductor-second-source-qualification-timeline-2026/ | Standard qualification 6–10 weeks; passives swapped in weeks; industrial or automotive MCUs 9–18 months. |
| WR-36 | Lead times (help centre); Understanding Xometry's lead time options | Protolabs; Xometry | current (search results) | https://www.protolabs.com/help-center/lead-times/ ; https://www.xometry.com/resources/blog/lead-time-options/ | Protolabs CNC standard 3 days, expedite same day to 2 days, economy 7–18 days; Xometry expedite 3–4 business days, Rush from 1 day; no published surcharge. |
| WR-37 | Fixing aerospace's supply chain for casting and forging | BCG | 2024 | https://www.bcg.com/publications/2024/fixing-aerospaces-supply-chain-for-casting-and-forging | Titanium about 9 months; one steel alloy 70–80 weeks; rush fees and premiums used, no percentage. |
| WR-38 | AMU survey: lead times (series) | Aluminum Market Update (CRU) | Nov 2025 – Aug 2026 (search results only) | https://www.aluminummarketupdate.crugroup.com/global-trade/amu-survey-lead-times-split-by-product-group/ | Extrusion lead times about 4 weeks (Nov 2025), 7.3 (Dec 2025), 6–7 (spring 2026), 3.5–5 (summer 2026). |
| WR-39 | E-bike battery market tightens as cell suppliers face increasing demand; Server chip shortage worsens (DigiTimes via Tom's Hardware) | Bicycle Retailer; Tom's Hardware | 4 Oct 2021; 2021 (search results only) | https://www.bicycleretailer.com/industry-news/2021/10/04/e-bike-battery-market-tightens-cell-suppliers-under-increasing-demand ; https://www.tomshardware.com/news/report-server-chip-shortage-worsens-as-intel-amd-in-tight-supply | E-bike pack makers put on cell allocation from early 2021, tight to at least H2 2022. Server chips at 52–70 weeks; one contract manufacturer unable to fill 20–30% of orders. |
| WR-40 | Global supply chain disruptions loom large over automation market; Upstream material and cell price hikes weigh on supply chain | A3 (automate.org); InfoLink | Mar 2022; 2021–22 (search results only) | https://www.automate.org/industry-insights/global-supply-chain-disruptions-loom-large-over-automation-market/anc ; https://infolink-group.com/energy-article/Upstream-material-and-cell-price-hikes-weigh-on-supply-chain | Motion-control suppliers told customers to plan for 6–12 months in some cases; IGBTs for servo drives short. Some tier-2 cell makers faced lead times over a year. |
| WR-41 | Commodity archive: semiconductors (Q1 and Q3 2022) | Jabil | 2022 (search results only; page needs a login) | https://stg-gpi.jabil.com/commodity-archive/q32022/semiconductors.html | Suppliers asked for long non-cancellable orders; onsemi pushed customers to place orders into 1H 2023; ST parts outside its priority program pushed out; Lattice 35–52 weeks; Xilinx +20% in Q4 2021. |

WQ sources used: WQ-9 to WQ-11 (magnet licence times), WQ-12 to WQ-16 (SourceDay, APQC, ISM, lead times, memory outlook), WQ-21 (reducers and screws).
