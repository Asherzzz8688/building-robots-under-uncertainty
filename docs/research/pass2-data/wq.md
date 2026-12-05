# Pass-2 world data, track wq: quote delays

**Date:** 3 Dec 2026 (day 0). **Files:** `data/network/staging/pass2_worlds/quote_delay_wq.csv` (62 rows), `quote_events_wq.csv` (20 rows), `sources_wq.csv` (WQ-1 to WQ-34), `blocked_wq.csv` (8 rows). About 31 searches and page reads.

## What was asked

1. How late makers deliver against their quoted lead times, by region and part family: the share on time, and the delay when late (median, P90).
2. Supply events in the next 12 months that could delay quotes: odds, who is hit, delay, start day. Check the status of China's rare-earth and other mineral export controls and the US–China suspension (A-010 assumed "every China turnkey quote 30 days later" after day 38).
3. How delays move together.

## What was found

**China's export controls (checked 3 Dec 2026)**
- **Rare earths, batteries, graphite:** MOFCOM/GAC Announcement 2026 No. 58 (issued 9 Nov 2026) keeps the October-2025 package suspended from 11 Nov 2026 to **10 Jan 2027 (day 38)** (WQ-1, WQ-2, WQ-3).
  - The package: 2025 Nos. 55–58, 61, 62. It covers five more medium and heavy rare earths, the 0.1% foreign-content rule, rare-earth technology and equipment, lithium batteries and graphite anode, and superhard materials.
  - This confirms R-008's single-source extension; confidence on it rises from low to high.
  - A TechTimes piece of 9 Nov said no extension had been published (WQ-30). The announcement came out that day, so the piece is superseded.
- **Never suspended:** the April-2025 licences (2025 No. 18) on Sm, Gd, Tb, Dy, Lu, Sc and Y and the magnets that contain them are **in force now** (WQ-2, WQ-3, WQ-9).
  - Licences are mostly per shipment. The target is about 45 working days (WQ-11); 60–120+ days are reported, and approvals are "rare" for smaller firms (WQ-9, WQ-10).
- **Gallium, germanium, antimony, superhard materials (US only):** MOFCOM 2026 No. 59 (issued 24 Nov 2026) suspends the US ban (2024 No. 46, para 2) from 28 Nov 2026 to **27 Jan 2027 (day 55)**. Per-shipment licences are still needed (WQ-7, WQ-8).
  - A news-API item stamped 3 Dec 2026 describes an outright ban (WQ-31). Its text (140 Entity List additions the day before) matches the **3 Dec 2024** event, so it is a re-dated old story, not news.
- **The truce:** China's 9 Nov 2026 steps (24% tariff, port fees, entity lists, minerals) all run to 10 Jan 2027 (WQ-6).
  - The Shenzhen APEC meeting (19 Nov 2026) produced no trade deal and only a promise to keep talking on rare earths (WQ-3, WQ-4, WQ-5).
  - Analysts' base case is another extension or a limited compromise (WQ-32).
- **Japan:** since Jan 2026 China bars dual-use exports to Japanese military users; rare-earth licences for Japanese firms are reported slowed. More entities were listed on 29 Jun 2026 (WQ-24, WQ-25, WQ-33).
- **Battery technology:** the July-2025 technology-export list (LFP/LMFP cathode know-how) limits technology transfer, not product shipments, so it has no quote effect (WQ-27). Standard LFP packs fall below the No. 58 thresholds (WQ-28).

**On-time delivery**
- **SourceDay Supplier Reliability Index, Q3 2026:** 66.5% of PO lines on time, after three years of gains. A record 10.9% of POs were changed by the supplier (WQ-12). It is the only 2026 measured figure found: PO-line data from 101,000+ suppliers.
- **APQC median supplier on-time delivery: 90.0%** (4,648 organisations), from a search result only; the page is blocked (WQ-13). APQC measures against the agreed date, usually with a tolerance window, which is why it reads higher than SourceDay.
- **ISM, Nov 2026 (released 1 Dec 2026):** supplier deliveries index 60.2 (slower for 12 months running; 24.5% of firms slower, 4.1% faster) (WQ-14).
  - Production-material lead time is 91 days, up 4 from October.
  - In short supply: electronic components (21 months), electrical components (17), memory (11), PCBs (5), semiconductors, steel (5).
  - Machinery and computer and electronic products report slower deliveries.
- **Electronics lead times** (Future Electronics, 19 Oct 2026, via WQ-15):
  - Micron DRAM: 26–52 weeks, on allocation.
  - MLCC: 52 weeks. MOSFETs: 12–52 weeks. Wide-bandgap: 18–52+ weeks.
  - 32-bit MCUs: 4–18 weeks. Analog: 4–10 weeks.
  - Avnet (4 Nov 2026) says lead times are stretching beyond memory.
- **Memory outlook:** TrendForce (27 Nov 2026) sees DRAM contract prices flatten in H2 2027 and fall from Q1 2028. New fab output comes mainly in H2 2027 (WQ-16, WQ-17).
- **Reducers and screws** (secondary sources, low):
  - Harmonic Drive Apr–Jun 2026: orders ¥24.1 bn (+55.7% y/y), backlog ¥29.5 bn (+45.6%), mainly from semiconductor and surgical robots (WQ-20).
  - Chinese reducer makers are reported booked into next year.
  - Roller screws are a narrow supplier base with 6–9 month lead times; harmonic reducers about 26 weeks (WQ-21).
- **Nexperia:** no progress in talks as of about 30 Nov 2026. Dutch wafer supply to the Dongguan plant is suspended, and Nexperia is suing Wingtech for $2 bn+ (WQ-18, WQ-19).
- **Lunar New Year 2027:** 6 Feb 2027 (day 65). Plan on 2–4 weeks of lost output: slowdown 1–2 weeks before, slow restart after (WQ-22, WQ-23).
- **Taiwan:** drill cycles mainly cause days of shipping disruption. A "law-enforcement" quarantine is the most likely serious escalation but is not seen as imminent. No sourced probability was found (WQ-26).
- **Not found:** any source giving on-time delivery by region, or a measured distribution of days late. Every region split and every late-days figure is therefore a simulated best guess.

## Values chosen and why

**Baseline table (`quote_delay_wq.csv`): a world with no named event.**
- **On time** means delivered by the quoted ready day. Late days are conditional on being late.
- **Late share by family:** set as a guess between SourceDay's 33.5% late and APQC's 10%, and ordered by the ISM shortage list:

  | Family | Late share | Late days as share of quote (p50 / p90) |
  |---|---|---|
  | electronics, silicon | 0.40 | 0.25 / 0.90–1.0 |
  | motion, sensing, power | 0.30 | 0.20 / 0.60 |
  | structure | 0.25 | 0.15 / 0.50 |
  | battery, metals | 0.20 | 0.15 / 0.50 |

- **Region multipliers:**
  - On the late share: JP ×0.7; TW and KR ×0.9; CN, EU and US ×1.0; MX ×1.1; SEA and ROW ×1.2.
  - On the late days: JP ×0.8; SEA and ROW ×1.2.
  - China gets no penalty in the baseline: its Lunar New Year and export-control effects are separate events, so they are not counted twice.
- **Overrides:**
  - TW motion: late share 0.35, p90 share 0.8 (screws).
  - US structure 0.30 and US metals 0.25 late (steel shortage).
  - CN battery 0.15 late (oversupply).
- **Late days:**
  - Days = share × the pair's median turnkey quote, with p50 held to 5–35 days and p90 to 14–120 days.
  - This puts long quotes (EU packs at 54.5 weeks, TW screws at 26 weeks) at the caps.
  - The share column keeps the uncapped share, for a delay proportional to each site's own quote.
- **Check:** averaged over the 225 turnkey sites, the on-time share is 0.69 (range 0.52–0.82), close to SourceDay's 0.665. Nothing looks too good.
- **Rows that enter no quote:**
  - US module and US robot are the own plant: no quote, and make times are fixed (D-047).
  - Battery, metals and silicon have no turnkey site (28 pairs). They matter only if consigned supply gets a delay.
- **Labels:** all rows are `simulated` / `synthetic`. The anchors are sourced (WQ-12 to WQ-17, WQ-20, WQ-21).

**Events (`quote_events_wq.csv`)**
- **How to read a row:**
  - Draw whether the event happens (`prob`).
  - If it does, each listed site is hit with the "site hit share" in the note.
  - A hit adds a triangular(low, mode, high) delay. The draw is common to all hit sites unless the note says per site.
  - `start_day` is the earliest day. "Uniform on a–b" in the note means draw the start; the event delays quotes due on or after it.
- **WQ-E00:** the April-2025 licences, in force (prob 1).
  - CN MAGNET and REO: hit share 0.4.
  - Non-CN magnet parts: hit share 0.1.
  - Delay 0/21/75 days.
- **WQ-E01:** the October-2025 package returns on **day 38**, prob **0.20** (simulated).
  - Reasoning: two renewals so far, no deal at Shenzhen, and analysts' base case is renewal.
  - Suggested link to the tariff track: 0.35 in worlds where the US raises duties, 0.15 otherwise.
  - **The main hit is outside China** (E01a): 43 non-CN turnkey sites make magnet parts (motors, actuators, hands, drive units, encoders, lidar, cameras). Hit share 0.6 (0.3 for sensors), delay 14/45/120 days, felt from about day 68 once magnet stocks run out.
  - **Chinese makers** of the same parts (37 sites) see only paperwork and checks (E01b): hit share 0.2, delay 0/10/30. Finished motors made in China are not listed items.
  - **Batteries:** E01c and E01d.
  - **Later lapse** (E01e): prob 0.12, start uniform on day 60–330.
- **WQ-E02:** the US-only Ga/Ge/Sb ban returns on day 55.
  - Prob 0.9 if E01 fires, else 0.03; about 0.20 overall.
  - Small delays (0/14/60) on GaN power devices and lidar and camera emitters.
- **WQ-E03:** China–Japan magnet squeeze. Prob 0.25; JP magnet parts; hit share 0.5; delay 14/30/90.
- **WQ-E04a/b:** Lunar New Year (certain, by calendar).
  - CN quotes due on day 51–93 (23 Jan–6 Mar 2027): hit share 0.5, delay 3/10/28.
  - TW, SEA and KR quotes due on day 58–80: hit share 0.25, delay 2/5/14.
- **WQ-E05:** memory squeeze deepens. Prob 0.35; SOC and COMPUTE (hit share 0.8), PCBA and DRIVER (0.4); delay 14/42/120.
- **WQ-E06:** Nexperia-type discretes stoppage. Prob 0.15; delay 14/30/90.
- **WQ-E07:** reducer and roller-screw crunch. Prob 0.30; delay 14/45/120.
- **WQ-E08a/b/c:** Taiwan.
  - Drills: prob 0.85, delay 0/2/7. This is mostly a lane effect, so drop it if wl models it.
  - Quarantine: prob 0.02. TW makers 60/180/365. Chips everywhere 30/90/270 at hit share 0.7.
- **WQ-E09:** earthquake or fire at one JP or TW site. Prob 0.10 for JP, 0.08 for TW; delay 7/30/120. The base rate is from Claude's background knowledge, not re-sourced.
- **WQ-E10:** US steel shortage worsens. Prob 0.30; delay 7/14/45.
- **WQ-E11:** single-site failure. Prob 0.03 per site per year (0.06 for start-up humanoid-component makers); delay 21/60/180.

**Against A-010's test ("every China turnkey quote +30 days from day 38"):**
- **Odds:** the trigger is not certain; 0.20 is suggested.
- **Who is hit:** mostly non-CN makers of magnet parts that depend on Chinese magnets, not Chinese turnkey quotes.
- **What does hit Chinese quotes:** the certain Lunar New Year slip for quotes due on day 51–93.
- So a CN30 world overstates the China-quote effect and misses the magnet risk at Japanese, EU, US and other makers.

**Bad case for the robust model:** $Q^{\mathrm{bad}}_i = Q_i$ + the pair's `late_days_p90`, plus the mode of the largest event that hits the site with probability ≥ 0.2. For example, +45 days for non-CN magnet parts (E01a) and +42 for memory-bearing electronics (E05).

## How delays move together

- **Three layers:**
  1. **Own slip** (baseline table): mostly independent per site.
  2. **Common factors on the baseline:** suggested as a Gaussian copula.
     - Latent $z = \sqrt{\rho_f}F_{\text{family}} + \sqrt{\rho_r}G_{\text{region}} + \sqrt{1-\rho_f-\rho_r}\,e_{\text{site}}$; the site is late when $\Phi(z) > p_{\text{on time}}$.
     - $\rho_f = 0.3$ (0.4 for electronics and silicon) and $\rho_r = 0.15$.
     - Sites of the same company (e.g. NVIDIA US, CN and VN) share allocation: correlation about 0.6.
     - All simulated. The evidence for a strong common factor is ISM's breadth: 13 industries slower and only 1 faster, and 24.5% of firms slower against 4.1% faster.
  3. **Named events:** common shocks.
     - Region-wide: Lunar New Year, export controls, Taiwan.
     - Family-wide: memory, Nexperia, reducers.
     - One delay draw per event for all hit sites. Within an event, sites differ only in whether they are hit.
- **Combining:** a site's delay = its baseline draw + the largest event delay that hits it. Using the largest, not the sum, avoids double counting when events overlap (e.g. Lunar New Year and E01b).
- **Links between events:**
  - E01, E01e and E02 share one truce and are drawn jointly.
  - E03 is mildly positively linked to E01.
  - E01 should be linked to the wt track's US tariff states (above).
  - Lunar New Year also slows lanes out of China (wl track).

## Open issues and confidence

- **Confidence:**
  - **High** on the dates and status of the controls (day 38, day 55, the April-2025 licences in force), the ISM figures, and the Lunar New Year date.
  - **Medium** on the lead-time ranges and the SourceDay 66.5%.
  - **Low** on APQC's 90% (snippet only) and on the reducer and screw figures.
  - **Synthetic** on everything by region, all late-days figures, all event probabilities, the hit shares and the correlations.
- **Would turn guesses into data:** SourceDay's report with median days late (PDF), APQC quartiles (403), the FCA thesis on delay distributions (PDF). See `blocked_wq.csv`.
- **The 10 Jan decision:** it lands after day 0 but before most quotes come due. Re-check MOFCOM around 5–10 Jan 2027; a further short extension is the most likely outcome.
- **The 0.1% rule** has never been enforced (WQ-2), so how it would work on foreign makers is a guess.
- **Which parts actually contain NdFeB magnets:** taken as motors, actuators, hands, drive units, encoders, lidar and cameras. This is Claude's assumption from part types, not a bill-of-materials check.
