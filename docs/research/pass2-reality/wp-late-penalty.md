# Track wp: what a late day should really cost (shape, rate and ceiling of the late penalty)

**Date:** 4 Dec 2026 (day 1). **Builds on:** `docs/research/pass2-data/wx.md` (WX-1 to WX-44) and `data/network/inputs/worlds/lateness.csv`; those findings are not repeated. About 30 searches and 20 page reads (some pages failed: see "Pages that did not load"). No downloads, no sign-ins, no browser. Labels: **sourced** (a source states it), **derived** (arithmetic on sourced numbers), **reasoned guess** (no source; argued).

## Summary

- **No real contract or court supports an exponential late charge.** Supply and equipment clauses charge a **flat rate per day or per week** of delay. The usual rate is **0.5–1% of the price of the late goods per week**, and the total is **capped at 5–15%** of that price (WP-1 to WP-7, WP-14, WP-16 to WP-18).
  - Some clauses add a grace period first: none, 2 weeks, 30 days, or 4 weeks (WP-5, WP-6, WP-19).
  - The only rising clause found is stepped, and the steps are mild: an aircraft contract paid $6,500/$7,500/$8,500 a day over three 30-day bands, with a total cap of $675k on a $44M aircraft (1.5%) (WP-9).
  - US federal rules allow more than one rate only when the probable damage changes over time (WP-10).
- **The law blocks charges that grow much faster than the loss.**
  - Common law strikes them as penalties: UCC §2-718, Restatement §356, Cavendish v Makdessi.
  - Civil law cuts them back to a fair amount: BGB §343, Code civil art. 1231-5, PRC Civil Code art. 585, where an agreed sum more than 30% above the loss is presumed excessive.
  - German courts strike standard-term penalties with a cap above 5% of the order sum (WP-20 to WP-28).
  - Under the current rule (ψ·1.65^(k−1), up to $10M a day), the uncapped multiplier reaches 2 million by day 30. For a HUM N=10 order the $10M-a-day cap binds from about day 18, so one day can cost 10× the whole order. No court would enforce that.
- **The buyer's real loss grows about linearly per day.** A day's loss is bounded by what it costs to rent or cover a substitute robot (WP-11, WP-12, WP-13, WP-31; ψ_mid in wx). It can jump once, if a hard date is missed: a peak-season freeze or a line launch (WP-29, WP-30). Once the cap is reached, contracts let the buyer terminate after a final notice. The buyer then buys or rents elsewhere (cover), and total compensation is capped at around 15% (Orgalime) to 20% (a buyer's amended version) of the price (WP-1, WP-12, WP-31).
- **Recommendation:**
  - **Rate:** a **linear** charge of **ψ_mid per late robot per calendar day**: HUM $279.45, COB $96.95, AMR $65.75. No grace period.
  - **Cap:** **10% of the sale value of the late robots**. That is reached after 36 days (HUM), 41 days (COB) or 53 days (AMR).
  - **Hard ceiling, including termination and cover:** 15% of order value.
  - **Order of 10 robots:** about **$1.0M HUM, $400k COB, $350k AMR**. The LD cap is then **$100k / $40k / $35k** and the hard ceiling **$150k / $60k / $52.5k**.
  - **Example:** HUM N=10, 25 days late now costs **$69.9k**, not ~$100M+.

## 1. Clause examples

Rates are a share of the price of the late goods unless noted. "Week" means each commenced or full week as the clause says.

| # | Source (type) | Rate | Step / escalation | Cap (total) | Grace | After the cap |
|---|---|---|---|---|---|---|
| 1 | Orgalime S2012, general conditions for mechanical, electrical and electronic products (European industry standard) | 0.5% per commenced week | flat | 7.5% | none | Buyer may terminate after a final notice period of at least 1 week. Total compensation including LDs is capped at 15%. LDs are the sole remedy for delay. (WP-1, WP-2) |
| 2 | Jotun addendum to Orgalime S2012 (buyer's amendments) | 1% per commenced week | flat | 10% | none | Termination; total including LDs capped at 20% (WP-1) |
| 3 | NL 09 / NL 17 Nordic general conditions | 1% per commenced week | flat | 10% of the delayed part | none | Claim within 6 months; termination clause (WP-2, WP-3) |
| 4 | ABB Switzerland, machinery and spare parts (2024) | ≤0.5% per full week | flat | 5% of the delayed part | none | Only if the delay is ABB's fault and the buyer proves a loss (WP-4) |
| 5 | ABB, machinery and spare parts (2025) | 0.5% per full week | flat | 5% | **first 2 weeks free** | (WP-5) |
| 6 | ABB E-mobility, direct customers (2026 version) | 0.5% per full week | flat | 5% | **30 days** | LDs are the sole remedy (WP-6) |
| 7 | Kollmorgen Europe (ZVEI-style German terms, 2017); same pattern at Fronius, Kärcher, Bosch PT | 0.5% per completed week, on the undelivered part | flat | 5% | none | Only if the buyer proves a loss (WP-7) |
| 8 | Standard Bots (US cobot maker), purchase terms | **none**: ship dates are estimates | — | total liability ≤ the lesser of the amount paid or $20k | — | No damages or penalty for delay (WP-8). Kawasaki and Robotunits standard terms also disclaim or limit delay damages (WP-8, WX-44). |
| 9 | Bombardier aircraft purchase (Gesner v Bombardier, 2010) | $6,500/day for days 1–30, $7,500 for 31–60, $8,500 for 61–90 | **stepped**, +15% then +13% a band | $675k = 1.5% of the $44M price | none stated | No termination during the 90-day LD period. After it, termination by notice with a 10-day cure; no LDs are owed if the buyer terminates (WP-9) |
| 10 | US FAR 52.211-11 / 11.501 (federal supplies) | $X per calendar day, set by the contracting officer | one rate; more than one allowed if probable damage changes | optional: a maximum amount or period at the maximum probable damage | — | After a default termination, LDs run until the government can reasonably get substitute supplies, plus the excess cost of buying them again (WP-10, WP-11, WP-12) |
| 11 | Boeing supplier clause H514 | per calendar day (set in the order) | flat | — | — | LDs stop once the buyer can reasonably obtain substitute goods (WP-13) |
| 12 | FIDIC 2017 Sub-Clause 8.8 (EPC / plant) | per day, set in the Contract Data | flat | maximum set in the Contract Data | — | LDs are the employer's sole remedy for delay short of termination (WP-14, WP-15) |
| 13 | Market practice for EPC and BESS caps | per day or per week | flat | 10–15% (BESS); 10% usual (BCLP; Gulf states) | — | Termination once the cap is reached is common (WP-16, WP-17, WP-36) |
| 14 | Supply clauses (Law Insider samples) | 0.5% per week | flat | 20% of the PO price of the delayed delivery; another 10% | — | (WP-18; see also WX-24: 0.5%/10%, 0.5%/5%, 1%/15%, 0.1% per day) |
| 15 | UK construction (Eco World–Ballymore v Dobler, 2021) | weekly | flat; one commentary reports nil for the first 4 weeks (not verified) | 7% aggregate | 4 weeks? | Clause upheld: not extravagant (WP-19) |
| 16 | Automotive production parts, line-down chargebacks | actual cost: one old figure is $41,978 per line-minute (2002); later estimates $10k–100k+ per hour | follows the loss | often uncapped | — | Recovery of real costs, not an LD. For production parts that stop a running line, not for new equipment arriving late (WP-29) |

**Pattern.** Of the 14 examples with a contractual rate, 13 are flat. The one exception (#9) rises in bands by about 15%, not by 65% a day. Caps on delay damages sit at 1.5–20% of the price, mostly 5–10%. A final ceiling of 15–20% covers termination as well. Robot makers' own standard terms usually pay nothing for delay. LDs appear in negotiated fleet, integrator or project contracts.

## 2. The law on escalating penalties

- **US (UCC §2-718; Restatement (Second) of Contracts §356).** LDs are valid only at an amount reasonable in light of the anticipated or actual harm. A term fixing "unreasonably large" damages is void as a penalty (WP-20, WP-21). The rest of the contract stands, and the buyer recovers its proven loss instead. FAR 11.501 says LDs are not punitive. The rate must be a reasonable forecast of compensation, and more than one rate is allowed only where the probable damage changes (WP-10). A practitioner note says stepped per-day rates have been recognised, but a higher later band can be attacked if it is out of line with the earlier one (search results, ASBCA Pete Vicari, not opened).
- **England (Cavendish v Makdessi [2015] UKSC 67).** A clause is a penalty if the detriment it imposes is **out of all proportion** to the innocent party's legitimate interest. For a plain damages clause that interest rarely goes beyond compensation (WP-22, WP-15). Courts are slow to strike commercial LDs: Dobler's 7% cap was upheld (WP-19). A charge that doubles roughly every 1.4 days is the textbook case of a disproportionate one.
- **France (Code civil art. 1231-5).** The judge may, even on their own initiative, **moderate** a manifestly excessive penalty (or raise a derisory one), and any contrary term is void (WP-23).
- **Germany.**
  - **BGB §343:** a court may cut a disproportionately high penalty to an appropriate amount (WP-24).
  - **HGB §348:** a merchant's penalty cannot be cut under §343 (WP-25).
  - **Standard terms:** B2B standard terms are still controlled under §307. The BGH holds that a cap above **5% of the order sum** is unfair, and that 0.5% per working day is too high even with a 5% cap (VII ZR 210/01, 2003; reaffirmed 2024) (WP-26).
  - **§309 No. 6** bans standard-term penalties on the customer (for non-acceptance, late payment or withdrawal). It applies directly only to consumer contracts (in B2B only as a guide under §307), and it does not cover a supplier's late delivery (from general knowledge of the code; not opened here).
- **China (Civil Code art. 585; SPC 2023 interpretation art. 65).** A court or tribunal may raise LDs that fall below the loss and cut LDs "excessively higher" than it. More than 30% above the actual loss is generally treated as excessive. Courts also weigh fault and good faith (WP-27).
- **CISG.** The Convention leaves the validity of agreed sums to national law (Art. 4). Parties are free to agree them, and national penalty controls still apply (WP-28).
- **What courts do with a fast-rising clause.** The clause would be struck as a penalty (common law), or cut to roughly the proven loss (France, Germany for non-merchants and standard terms, China at the 30% rule). Either way the supplier pays about the buyer's real loss, which grows roughly linearly. A rise of 1.65× a day exceeds any loss path within two to three weeks.

## 3. The customer's real loss when robots arrive late

- **While waiting, the loss is about linear per robot-day.** It is the lost net value of a robot-day: lost labour savings, or the cost of a temporary substitute. That is what ψ_low/mid/high in wx measure.
  - FAR tells contracting officers to build the daily rate from expected costs such as **renting substitute property** (WP-11).
  - A buyer can usually rent or cover at a roughly constant daily price: humanoid rentals of about $428 a day in China (WX-39), cobot leases, AMR RaaS.
  - **So the marginal loss per day is bounded by the daily cover price.** It cannot grow exponentially for long.
- **Jumps happen at hard dates.** Missing a pre-peak change freeze can push a warehouse go-live past peak (WP-30). Robots that gate a line launch can expose the buyer to line-level losses: $36k–2.3M per plant-hour (WX-41), with old automotive line-down figures of about $42k per minute (WP-29).
  - These are **one-off steps** at a date, not a daily compounding.
  - The contracts in §1 do not pass them through: LDs are the sole remedy, and lost profit is excluded (WP-1, WP-6, WP-14).
  - Treat them as a separate scenario, as wx did.
- **After the cap.**
  - **Orgalime:** at maximum LDs (or when it is clear that point will come), the buyer sets a final deadline of at least 1 week, then may terminate. It may then claim its loss, with the total including LDs capped at 15% (WP-1).
  - **FAR and Boeing:** LDs run only until substitute goods can reasonably be obtained; then the excess cost of cover is recovered (WP-12, WP-13). **UCC §2-712:** the buyer may cover and recover the cover price minus the contract price, plus incidental losses (WP-31).
  - **Aircraft (Gesner):** after 90 days the buyer may terminate and get its money back with interest; LDs are then not owed (WP-9).
  - **In every case the supplier's exposure stops growing at the cap.** It turns into termination, a refund of the price paid and a bounded cover premium.

## 4. Recommendation

**Shape: linear per late robot per calendar day, with a total cap. Drop the exponential.**
- Flat rates are what is written (§1), what is enforced (§2), and what the buyer actually loses while it waits (§3).
- Charge per **calendar day**, not per commenced week. The weekly staircase is not convex, and per day is the usual continuous form (FAR, FIDIC).
- Charge on the **late robots only**. Clauses compute LDs on the price of the late part (WP-1, WP-4, WP-7), and this matches ψ being per robot.
- **Optional mild rise.** If a rising profile is wanted for the report, use convex steps in the Gesner pattern: 1.00ψ on days 1–30, 1.15ψ on days 31–60, 1.30ψ after. This stays LP-friendly because the slopes rise. Do not compound.

**Rate: keep ψ_mid as the base.** HUM $279.45, COB $96.95, AMR $65.75 per robot-day.
- It is the buyer's rental-equivalent loss, the measure that courts and FAR treat as the right basis.
- On the sale prices below it equals about **2.0%/week (HUM), 1.7%/week (COB) and 1.3%/week (AMR)**. That is buyer-friendly but still enforceable.
- Market clauses sit lower: 0.5–1%/week of price, which is HUM $71–143, COB $29–57 and AMR $25–50 per robot-day, about 0.25–0.75×ψ_mid. Use **1%/week of price as the low (contract) sensitivity**.
- Keep ψ_high (labour substitution) only for the launch-gated scenario.

**Ceiling.**

| | HUM | COB | AMR |
|---|---|---|---|
| Sale price per robot (2025–26 basis, see below) | ~$100,000 | ~$40,000 | ~$35,000 |
| Order value, N=10 | **$1.0M** | **$400k** | **$350k** |
| Order value, N=100 (no volume discount) | $10M | $4M | $3.5M |
| Days to the 10% cap at ψ_mid | 35.8 | 41.3 | 53.2 |
| Days to the 10% cap at 1%/week | 70 | 70 | 70 |
| **LD cap, 10% (N=10)** | **$100k** | **$40k** | **$35k** |
| Hard ceiling, 15% (N=10), incl. termination and cover | $150k | $60k | $52.5k |
| ψ_mid, whole order of 10, per day | $2,795 | $970 | $658 |
| 25 days late, N=10, at ψ_mid | $69.9k | $24.2k | $16.4k |

- **Use a 10% LD cap per robot**, that is, 10% of the price of each late robot. It is the centre of the sourced range: 5% ABB/ZVEI, 7.5% Orgalime, 10% NL 17, Jotun and BCLP, 10–15% BESS, up to 20% in some clauses.
- **Set the hard ceiling for all delay exposure at 15% of order value**, the Orgalime termination total. Use 20% (Jotun) as a buyer-side upper sensitivity and 5% (ABB/ZVEI, German BGH limit) as the low one.
- **The $10M-per-day cap should go.** Real caps are on the total, not per day, and $10M a day is 10× the whole HUM N=10 order.

**Sale prices behind the order values.** All three are reasoned guesses, set above the build cost and inside the public price ranges.
- **HUM, ~$100k.** Public prices run from $30k to over $250k: Unitree H2 $29.9k list (ordering not yet open), Unitree H1 $90k list, AgiBot A2 Lite $44.6k, UBTech Walker S2 about $180k from a reseller, Agility Digit about $250k as a pilot-pricing estimate (WP-32, WP-33). Our build cost is $64k at N=10, so a ~36% gross margin gives about $100k.
- **COB, ~$40k.** UR5e $30–48k, UR10e $45–60k, FANUC CRX-10iA $38–52k, all aggregator estimates (WP-34). Build cost is $16.9k.
- **AMR, ~$35k.** MiR250 about $30k, or $50–80k in another catalogue; AMRs in general $25–150k (WP-35). Build cost is $15.0k.

**Notes for the model.**
1. **A cap makes the cost concave**: min(ψL, cap) has slope 0 after the cap. In a minimising LP that needs a binary per world. Since the cap is reached only after 36–53 days, and A-010's worst world was 25.5 days late, **pure linear ψ·L is exact in all current worlds**. Enforce the cap with one binary per world, or apply it when costs are evaluated, only if a world can exceed about 36 days.
2. **Grace period:** 0 in the base, conservative and simple. Try 14 days (ABB 2025) as a sensitivity.
3. **Line-launch or peak-season tail:** a one-off step at the hard date, not compounding. Keep it a separate scenario using ψ_high or line downtime (WX-41).

## 5. Confidence

| Number or claim | Value | Label | Confidence |
|---|---|---|---|
| Real clauses are flat per day or week, not exponential | 13 of 14 flat, 1 mildly stepped | sourced | **high** |
| Typical rate | 0.5–1% of price per week | sourced (WP-1 to WP-7, WP-18) | **high** |
| Typical LD cap | 5–15%, centre 10% | sourced | **medium-high** |
| Ceiling including termination | 15% (Orgalime), 20% (buyer-side) | sourced (WP-1) | medium |
| Grace periods | 0 / 2 weeks / 30 days | sourced (WP-5, WP-6) | medium |
| Mild stepped rise | +15% per 30-day band | sourced, one contract (WP-9) | medium (only one example) |
| An exponential or fast-rising clause is unenforceable | struck or reduced | sourced law, applied by reasoning | **high** in direction |
| PRC 30% presumption | SPC 2023 art. 65 | secondary source (WP-27) | medium |
| German 5% cap in standard terms | BGH 2003, 2024 | secondary sources (WP-26) | medium-high |
| Buyer's loss is linear while waiting, with steps at hard dates | — | reasoned guess from sourced pieces (WP-11, WP-30, WX-39, WX-41) | medium |
| ψ_mid as the base rate | $279.45 / $96.95 / $65.75 | derived in wx | HUM medium; COB and AMR low-medium |
| Sale price HUM | $100k (range $30k–250k) | reasoned guess on sourced ranges | **low** |
| Sale price COB | $40k (range $30k–60k) | reasoned guess on aggregator estimates | low-medium |
| Sale price AMR | $35k (range $25k–80k) | reasoned guess on aggregator estimates | low |
| Days to cap | 36 / 41 / 53 days at ψ_mid | derived | as good as the prices |

## Pages that did not load (or were not opened)

- **Did not load:** the Chambers Orgalime article (404); the Quarles delay-damages article (404); the Walmart–Symbotic exhibit on streetinsider (403); the Herbert Smith Freehills delay-payments note (403); FANUC's sales terms (the page served website terms instead).
- **PDFs not opened:** NL 17, ABB, Kollmorgen, Boeing H514 and the Orgalime S2012 text. Figures for these come from search-result excerpts of the documents.
- **One accidental save:** a CMS PDF was fetched by mistake, saved to the session cache, and deleted at once. Nothing from it was used.

## Sources

Each entry gives the title, publisher, date and URL, then the fact taken. "Snippet" means the fact comes from a search-result excerpt of the page, not a full read.

- **WP-1.** Jotun addendum to Orgalim S 2012 (reproduces the Orgalime S2012 clauses with Jotun's changes). Jotun, undated page; Orgalime S2012 dates from March 2012. https://www.jotun.com/br-en/our-commitment/supplier-information/policies-and-procedures/orgalim-s-2012
  - Orgalime: 0.5% per commenced week, cap 7.5%, now 1%/10% in the addendum. Termination at maximum LDs after a final period of at least 1 week; total compensation capped at 15% (Jotun 20%). LDs are the sole delay remedy. Claims must be made within 6 months.
- **WP-2.** Orgalime S2012 vs NL 09 comparison. Chambers and Partners, Sept 2012. https://chambers.com/articles/orgalime-s2012 (snippet; the page returned 404). Also the SICOR AGB copy of the clause (snippet).
  - Orgalime 0.5%/week, cap 7.5%. NL 09 1%/week, cap 10%. Overall 15%.
- **WP-3.** NL 17 General Conditions (English), Teknikföretagen et al.; copy hosted by Atlas Copco, 2017. https://shopit.atlascopco.com/content/dam/atlas-copco/local-countries/sweden/documents/NL17-English.pdf (snippet; PDF not opened).
  - 1% of the agreed price per commenced week. Cap 10% of the part of the price on which it is calculated. Claim within 6 months.
- **WP-4.** ABB General Conditions, Machinery and Spare Parts (2024). ABB Switzerland, 2024. https://new.abb.com/docs/librariesprovider27/default-document-library/2024-abb-general-conditions-machinery-and-spare-parts-(2024)_en.pdf (snippet).
  - Not more than 0.5% per full week and 5% in total of the price of the delayed part, only if the delay is the supplier's fault and the buyer proves a loss.
- **WP-5.** ABB General Conditions, Supply of Machinery and Spare Parts (2025). ABB, 2025. https://new.abb.com/docs/librariesprovider27/default-document-library/2025-abb-general-conditions-supply-machinery-and-spare-parts-(2025)_en.pdf (snippet).
  - No damages for the first two weeks of delay.
- **WP-6.** ABB E-mobility terms, direct customers (9AKK108470A1711). ABB E-mobility; the snippet calls it the 2026 version. https://library.e.abb.com/public/4978876912e644d0b6c74765496ff762/9AKK108470A1711_en_C_ABB%20E-mobility_%20Direct%20Customers%20EN.pdf (snippet).
  - 30-day grace, then 0.5% per full week, cap 5%. LDs are the sole delay remedy.
- **WP-7.** General Terms and Conditions of Sale of Kollmorgen Europe GmbH. Kollmorgen, July 2017. https://www.kollmorgen.com/sites/default/files/images/General%20Terms%20and%20Conditions%20of%20Sale%20of%20KOLLMORGEN%20Europe%20GmbH.pdf (snippet). Same search: Fronius, Kärcher Municipal, Bosch Power Tools.
  - 0.5% per completed week on the undelivered part, maximum 5%, if the buyer proves a loss. The same 0.5%/5% appears at the other firms.
- **WP-8.** Terms and Conditions for Standard Bots Equipment Purchase and Software License. Standard Bots, undated, read 4 Dec 2026. https://standardbots.com/standard-bots-purchase-terms
  - Ship dates are estimates only. No damages or penalty for delay. Liability capped at the lesser of the amounts paid or $20,000. Also, from snippets: Robotunits disclaims delay beyond its control; Kawasaki KRI terms (WX-44) not opened.
- **WP-9.** Gesner Investments Ltd v Bombardier Inc [2010] EWHC 2643 (Comm). High Court (England), 2010. https://caselaw.nationalarchives.gov.uk/ewhc/comm/2010/2643
  - Aircraft LDs of $6,500/$7,500/$8,500 per day for days 1–30/31–60/61–90, maximum $675k, on a $44M aircraft. No termination during the 90-day LD period. Afterwards, termination under Art. 9 needs notice and a 10-day cure. No LDs are owed if the buyer terminates.
- **WP-10.** FAR 11.501, Policy (Subpart 11.5, Liquidated Damages). Acquisition.gov, FAC 2026-01. https://www.acquisition.gov/far/subpart-11.5
  - LDs are not punitive and must be a reasonable forecast of just compensation. A maximum amount or period may reflect the maximum probable damage. More than one rate is allowed if probable damage changes over the period.
- **WP-11.** FAR 11.502, Procedures. Acquisition.gov, FAC 2026-01. https://www.acquisition.gov/far/11.502
  - The construction LD rate is per day of delay, built from the daily cost of inspection and superintendence plus other expected costs such as renting substitute property.
- **WP-12.** FAR 52.211-11, Liquidated Damages—Supplies, Services, or R&D. Acquisition.gov, FAC 2026-01 (effective 13 Mar 2026). https://www.acquisition.gov/far/52.211-11 (snippet).
  - $X per calendar day of delay. After a default termination, LDs run until the government reasonably obtains similar supplies, in addition to the excess repurchase costs.
- **WP-13.** Boeing supplier clause H514 (Liquidated Damages). Boeing, 24 Aug 2006. https://www.boeingsuppliers.com/idscommon/clauses/HXXX/h514_20060824.pdf (snippet).
  - LDs per calendar day of delay at the rate set in the contract. They stop when the buyer can reasonably obtain substitute goods.
- **WP-14.** FIDIC Quick Reference Guide, Yellow Book 2017. Clyde & Co, about 2018. https://www.clydeco.com/uploads/Blogs/brexit/FIDIC_Quick_Reference_Guide_-_Yellow_Book_2017.pdf (snippet).
  - Delay Damages are per day at the Contract Data rate, with the total capped at the Contract Data maximum. Recovery requires a claim under 20.2. They are the sole remedy for delay.
- **WP-15.** J. Glover, Delay & Liquidated Damages: some new ideas from FIDIC. Fenwick Elliott, 29 Dec 2022. https://www.fenwickelliott.com/knowledge-hub/annual-review/ar-2022/delay-liquidated-damages-some-new-ideas-from-fidic/
  - Restates the Cavendish test. Courts rarely strike LDs (Alfred McAlpine v Tilebox). South Africa, Qatar and the UAE give courts power to reduce LDs.
- **WP-16.** Construction & delivery risk – BESS projects – liquidated damages and penalties. Freeths, 2026. https://www.freeths.co.uk/insights-events/legal-articles/2026/construction-delivery-risk-bess-projects-liquidated-damages-and-penalties/ (snippet; also WX-28).
  - Delay LD sub-caps of 10–15%. German courts treat delay penalties above 5% in standard terms as presumptively unreasonable.
- **WP-17.** It's all about the money: liquidated damages and the cost of delay (Norton Rose Fulbright, undated); Caps and carve-outs (Clifford Chance, Sept 2019); BCLP FIDIC commentary. https://www.nortonrosefulbright.com/de-de/wissen/publications/1f626865/its-all-about-the-money-liquidated-damages-and-the-cost-of-delay-in-construction-projects ; https://www.cliffordchance.com/insights/resources/blogs/construction-insights/2019/09/caps-and-carve-outs.html (snippets).
  - A 10% cap is common in the UAE and Saudi Arabia (100% seen). A 10% cap is usual (BCLP). Clifford Chance warns against leaning on "market practice".
- **WP-18.** Delay Damages clause samples. Law Insider, undated. https://lawinsider.com/clause/delay-damages/_6 (snippet).
  - 0.5% per week, capped at 20% of the PO price of the delayed delivery. Replacement items: 0.5% per week, cap 10%.
- **WP-19.** Eco World–Ballymore Embassy Gardens Co Ltd v Dobler UK Ltd [2021] EWHC 2207 (TCC). Commentary from CMS, Taylor Wessing, BCLP, 2021–22. https://cms.law/en/gbr/legal-updates/do-unenforceable-liquidated-damages-provisions-operate-as-a-cap-on-general-damages-for-delay (snippet).
  - LD clause with a 7% aggregate cap upheld as not extravagant or unconscionable. A nil-for-the-first-4-weeks structure is reported in one snippet and not verified.
- **WP-20.** UCC §2-718, Liquidation or Limitation of Damages. Cornell LII. https://www.law.cornell.edu/ucc/2/2-718
  - LDs must be reasonable in light of the anticipated or actual harm. Unreasonably large LDs are void as a penalty.
- **WP-21.** Restatement (Second) of Contracts §356, via Cornell Wex "penalty clause" and the DOJ Civil Resource Manual 74. https://www.law.cornell.edu/wex/penalty_clause ; https://www.justice.gov/archives/jm/civil-resource-manual-74-liquidated-damages-provisions (snippets).
  - Reasonable in light of anticipated or actual loss and the difficulty of proof. Unreasonably large terms are unenforceable. Comment a: punishing breach has no justification. The contract survives and actual damages are recovered.
- **WP-22.** Cavendish Square Holding BV v Makdessi; ParkingEye v Beavis [2015] UKSC 67. UK Supreme Court, 4 Nov 2015; summaries by CMS, Norton Rose Fulbright, Osborne Clarke. https://cms.law/en/gbr/legal-updates/supreme-court-clarifies-the-position-on-penalty-clauses (snippet).
  - A clause is a penalty if its detriment is out of all proportion to a legitimate interest. There is no legitimate interest in punishment. For damages clauses the interest is rarely more than compensation.
- **WP-23.** Article 1231-5 of the French Civil Code (English translation). french-business-law.com. https://french-business-law.com/french-legislation-art/article-1231-5-of-the-french-civil-code (snippet).
  - The judge may, even on their own initiative, moderate or increase a penalty that is manifestly excessive or derisory; a contrary stipulation is deemed unwritten.
- **WP-24.** Bürgerliches Gesetzbuch §343, Herabsetzung der Strafe. Bundesamt für Justiz (gesetze-im-internet.de). https://www.gesetze-im-internet.de/bgb/__343.html
  - A disproportionately high forfeited penalty may be reduced to an appropriate amount, considering every legitimate interest of the creditor. There is no reduction after payment.
- **WP-25.** Handelsgesetzbuch §348. buzer.de / gesetze-in-app.de. https://www.buzer.de/348_HGB.htm (snippet).
  - A merchant's penalty cannot be reduced under BGB §343. Standard-term control under §307 still applies (BGH, cited in snippet).
- **WP-26.** BGH, judgment of 23 Jan 2003, VII ZR 210/01. Haufe; also bauprofessor.de (2 Jul 2025) and the GÖRG legal update on BGH 15 Feb 2024, VII ZR 42/22. https://www.haufe.de/id/entscheidung/bgh-urteil-vom-23012003-vii-zr-21001-HI928739.html (snippet).
  - A standard-term penalty with a cap above 5% of the order sum is unfair. BGH 2000: 0.5% per working day is too high even with a 5% cap. Guideline: 0.2% per working day and 5% maximum is valid.
- **WP-27.** China Contract Damages: How Liquidated Damages Give Your Contract Real Teeth. Harris Sliwoski, about Dec 2023. https://harris-sliwoski.com/chinalawblog/china-contract-damages-done-right/
  - Civil Code art. 585: courts may raise LDs below the loss or cut them where they substantially exceed it. SPC 2023 interpretation art. 65: more than 30% above the actual loss is generally excessive. Courts weigh fault and good faith and generally do not cut LDs for malicious breach.
- **WP-28.** CISG Advisory Council Opinion No. 10, Agreed Sums Payable upon Breach of an Obligation in CISG Contracts. CISG-AC (2012), via trans-lex.org. https://www.trans-lex.org/500160/ (snippet).
  - Parties are free to agree sums. Validity is left to national law under Art. 4, so domestic penalty controls apply.
- **WP-29.** Automotive line-down figures. NC State SCRC page; Tractian articles; Mercedes-Benz ExTra chargeback summary. https://scm.ncsu.edu/?p=884 ; https://tractian.com/en/who-we-serve/vp-of-operations/automotive/challenges ; https://supplier.mercedes-benz.com/servlet/JiveServlet/download/1592-6-1932/MB+ExTra+Debit+and+Chargeback+Summary.pdf (snippets).
  - A 2002 OEM line-stop fee of about $41,978 per minute. Now about $10k–100k+ per hour. Mercedes charges back supplier-caused downtime at cost plus a 10% admin fee.
- **WP-30.** Six strategic steps to maximize retail warehouse automation during peak periods. Swisslog, 18 Nov 2025. https://www.swisslog.com/en-gb/blog/2025/11/6-strategic-steps-to-maximize-retail-warehouse-automation-during-peak-periods
  - Retailers should freeze software, hardware and equipment in the weeks before peak, so a late system misses the window: a step in the buyer's loss.
- **WP-31.** UCC §2-712, Cover. Cornell LII. https://www.law.cornell.edu/ucc/2/2-712
  - The buyer may buy substitute goods and recover the cover price minus the contract price, plus incidental and consequential damages, minus expenses saved.
- **WP-32.** Humanoid robot prices. There's A Robot For That (TARFT), body 26 Aug 2026, updated to 5 Oct 2026. https://theresarobotforthat.com/blog/humanoid-robot-prices/
  - Unitree H2 $29,900 list (ordering not enabled). Unitree H1 $90,000 list. G1 $13,500 (Pro $21,500). AgiBot A2 Lite $44,560. No published price for Digit, Figure, Apollo, Optimus or Walker S2.
- **WP-33.** Humanoid price search (TARFT, eWeek, Standard Bots guides), 2026. https://www.eweek.com/news/how-much-does-a-humanoid-robot-cost/ (snippets).
  - Agility Digit about $250k as a pilot-pricing estimate. UBTech Walker S2 $180k from a reseller (another estimate $80–120k). Digit's $8,500 a month is an investor-deck assumption (WX-30).
- **WP-34.** Cobot price guides. Standard Bots, Grab-a-Robot, cobotcost.pages.dev, 2026. https://standardbots.com/guides/collaborative-robot-prices-the-ultimate-guide ; https://grabarobot.com/blog/universal-robots-price-guide-2026/ (snippets).
  - UR5e about $30–48k. UR10e about $45–60k. FANUC CRX-10iA about $38–52k. UR and FANUC publish no list prices.
- **WP-35.** AMR price pages. robotomated.com; MiR finance page, 2026. https://robotomated.com/explore/warehouse/mir250 ; https://robotomated.com/learn/cost/warehouse-robot-cost-guide (snippets).
  - MiR250 about $30k (another catalogue $50–80k). AMRs in general $25k–150k per unit. RaaS $2k–8k per robot-month.
- **WP-36.** B. Wilson, M. Penman, Practical Limitations of Liquidated Damages in Complex Oil and Gas Projects. Clyde & Co, 14 May 2026. https://www.clydeco.com/en/insights/2026/05/practical-limitations-of-liquidated-damages-in
  - Delay LDs are usually a set amount per day, capped as a % of the price. The remedy is exhausted at the cap. A termination right at the cap is a common add-on.
- **WP-37.** Triple Point Technology v PTT [2021] UKSC 29 (see WX-27), via a search snippet on the Ashurst/Pinsent Masons pages. https://www.pinsentmasons.com/en-gb/out-law/news/triple-point-ruling-liquidated-damages-for-delay
  - LDs accrue up to termination, not beyond, unless the contract says otherwise.
