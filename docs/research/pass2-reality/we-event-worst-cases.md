# Pass-2 reality check, track we: event worst cases

**Date:** 4 Dec 2026 (day 0). **Question:** are the delay highs in `quote_events.csv` and `lane_events.csv`, and each lane's worst transit, things that have really happened or been credibly estimated? What does a buyer really do when an event runs long, and where should total delay be capped?
**Inputs read first (not repeated here):** `docs/research/pass2-data/wq.md`, `wl.md`, and `data/network/inputs/worlds/quote_events.csv`, `lane_events.csv`, `lane_spread.csv`. I also read `network/pass2/sampler.py` to see how delays combine.
**Effort:** about 40 searches and page reads. CSIS, Bloomberg, PetaPixel and RealClearDefense pages were blocked (403); figures from them come from search snippets or secondary reports and are marked.
**Labels:** "sourced" = a dated public figure; "derived" = arithmetic on sourced figures; "judgement" = Claude's reading of the evidence. Nothing here is measured on our own suppliers.

## 1. Summary

1. **Most event highs match history.**
   - The one-site quake or fire (WQ-E09, high 120) matches Renesas Naka 2021, which took about 100–110 days to return to full shipments.
   - The Nexperia-type stoppage (WQ-E06, 30/90) matches 2025: about five weeks from ban to exemptions, and three to four weeks with Honda's Mexico line idle.
   - Rare-earth lapse effects (WQ-E01a, 120) match the April–July 2025 magnet squeeze: about three months of acute shortage.
   - The memory squeeze (WQ-E05, 120) matches 2026 DRAM allocation, which runs quarter by quarter with lead times 25–45+ weeks against a normal 8–12.
2. **Three event rows are not supported as written:**
   - **The Taiwan quarantine/blockade (WQ-E08b 60/180/365, WQ-E08c 30/90/270, E18 7/21/60).** Published work splits into two cases:
     - a coast-guard *quarantine*, active for about one to two weeks in CSIS's scenarios, with chips still able to leave by air;
     - a *blockade*, which Bloomberg models as lasting a year, removing all Taiwan chips.
     - Neither case produces a buyer who waits 180–365 days. In the first case the delay is weeks. In the second, supply is lost: a real buyer re-sources, redesigns or cancels.
     - **Suggest:** split the event in two and treat the blockade branch as cancel/re-source, not as a delay.
   - **Reducer/screw crunch (WQ-E07, high 120).** No measured slip was found. Harmonic Drive's backlog is about 1.2 quarters of orders, so a missed slot costs about one quarter. **Suggest 14/30/90** (low confidence).
3. **The biggest unreal number is not an event: it is the baseline quote slip.**
   - `sampler.py` draws a late supplier's slip as an unbounded lognormal through P50 and P90.
   - For 22 of the 60 `quote_delay.csv` rows (P50 35 and P90 120 days, or similar), the slip given that the supplier is late has a P99 of 216–340 days and a P99.9 of 438–781 days. A-014 saw single draws of 760–1,203 days.
   - No source shows a buyer waiting that long. The longest real waits found are about six months:
     - Renesas 2011, until supply was back to pre-quake level;
     - 2022 microcontroller lead times, which rose about 24 weeks above normal.
   - Beyond that, buyers redesign or re-source (AKM 2020, VW→NXP 2026, the Avnet 2021 survey).
4. **Suggested cap: 180 days in total** (baseline slip plus the largest event) added to one supplier's ready date, outside the Taiwan-blockade branch. Past that, treat the supplier as re-sourced or the build as cancelled.
5. **Lane worst cases:**
   - **Ocean:** the 2021–22 record was about +60 days door to door on the transpacific (Flexport OTI 110 days against 45–50).
   - **Air:** about +10–14 days, from a gateway shutdown plus its backlog (Shanghai 2022, the 2010 ash cloud).
   - **Truck:** Mexico→US about +2–7 days (Texas 2022 inspections, blockades).
   - **Rail:** Mexico→US about +10–15 days (the 2023 five-day crossing closure plus backlog).
   - **Base spread:** realistic everywhere (ocean P99.9 is +39 days).
   - **Stacked event highs** can exceed the record on Mexico truck (+18 on a 5.5-day trip) and rail. **Suggest per-mode caps** (§6).

## 2. How the simulator combines delays (why the cap matters)

- **Quote:** `Q = Q0 + slip + the largest event delay that hits the site` (`sampler.py` step 5). The slip is lognormal with no upper bound, and nothing in the code clips the total.
- **Lane:** `days = base lognormal + the sum of the lane events hit` (step 3/4). Nothing clips this either.
- So the realistic-maximum question applies to three things: (a) each event's high, (b) the slip tail and (c) the stacked lane events. Points (b) and (c) matter more than (a).

## 3. Historical event durations (evidence base)

| Event | Out of action | Back to full supply | What buyers did | Sources |
|---|---|---|---|---|
| Renesas Naka, Tōhoku quake, 11 Mar 2011 | Test wafers about 23–25 Apr (≈43 days); mass production resumed by early June (≈80 days) | Target for pre-quake supply moved from end of Oct to Sept 2011 (≈180–200 days); 90% of capacity in Sept | Automakers waited months; Renesas moved some output to other fabs (background knowledge, not re-sourced) | WE-3, WE-4, WE-5 |
| Renesas Naka N3 fire, 19 Mar 2021 | Restart 17 Apr 2021 at under 10% (29 days) | Production 100% on 24 Jun (97 days); shipments about 100 days plus a 7–10 day slip (≈110 days) | Substitute output at other fabs for part of the line, customers on allocation (background knowledge, not re-sourced) | WE-1, WE-2 |
| AKM Nobeoka fire, 20 Oct 2020 | Fire burned 3 days; fab never restarted | Never: the idle plant was sold in Dec 2025 for non-chip use | Outsourced to foundries; shortages into 2021; buyers redesigned | WE-6, WE-7 |
| Sony/Renesas Kumamoto quakes, 14–16 Apr 2016 | Sony sensor fab restart in stages, 9–21 May (25–37 days) | Months for full output (product launches slipped) | Camera makers delayed products | WE-20 |
| Kumamoto M7.1 quake, 28 Jul 2026 | TSMC JASM back about 3 Aug (6 days); Renesas Nishiki next day; Kawashiri 4 Aug (7 days) | Renesas about 3 weeks after restart; Sony full around 19–21 Aug (≈22–24 days); all expected by end of Aug | Inventory covered (Renesas said earnings impact minimal) | WE-18, WE-19 |
| Hualien quake, 3 Apr 2024 (TSMC) | Over 70% of tools back within 10 hours | About 3 days; loss about NT$3 bn | None needed | WE-17 |
| Thailand floods, Oct 2011 (Western Digital) | First drive 46 days after the flood | A couple more months to normal capacity (≈100–120 days); prices stayed high into 2012–13 | Allocation, price rises | WE-21 |
| Meridian magnesium fire, 2 May 2018 (Ford F-150 sole source) | F-series halted about 9 days | About 2 weeks: dies pulled out, tooling flown to Meridian's UK plant | Moved tooling to a sister plant | WE-22 |
| Nexperia export ban (China, early Oct 2025) | Ban to first exemptions about 1 Nov; shipments from about 6–7 Nov; civilian exemption 9 Nov (≈30–36 days) | Wafer supply to Dongguan still suspended in late 2026; Nexperia China qualifying local wafers in H1 2026 | Honda Mexico idle 28 Oct to about 21 Nov (≈24 days); Honda Canada at half rate; VW named NXP as a supplier about a year later | WE-8 to WE-12 |
| China rare-earth licences (4 Apr 2025) | Magnet exports fell about 50% a month in April and May; to the US −93% y/y in May | June +158% m/m; July a six-month high (≈90–110 days of acute shortage) | Ford's Chicago Explorer plant stopped a week in May; European supplier lines stopped; buyers waited for licences | WE-13 to WE-16 |
| 2021–22 chip shortage | Average lead time 26.6–27 weeks (mid-2022); MCUs 35.7 weeks (Feb 2022), against a pre-shortage norm of about 12–14 weeks (commonly cited, not re-sourced here) | About 2 years | 55% redesigned boards, 53% used pin-to-pin and 49% drop-in replacements (Avnet survey) | WE-27, WE-28 |
| 2026 memory squeeze | DRAM lead times 25–45+ weeks against 8–12; above 40 weeks for big orders | Allocated quarterly into 2026–27; new supply mainly H2 2027 (WQ-16) | Buyers who ordered months ahead get supply; Samsung stopped new LPDDR4 orders (redesign trigger) | WE-24 to WE-26 |
| Reducer crunch (2017–18, 2026) | Harmonic Drive stretched delivery times in 2017–18 and expanded capacity about 4×; 2026 backlog ¥29.5 bn on quarterly orders of ¥24.1 bn | Derived: backlog ≈ 1.22 quarters of orders ≈ 110 days of queue | Rivals (Nidec-Shimpo, Nabtesco, Chinese makers) took share | WE-29, WQ-20 |

**Base rate:** McKinsey (2020) found that disruptions of a month or longer hit an industry about every 3.7 years (WE-23).

**What a buyer really does when an event runs long (judgement from the table):**
- **Under about 4–6 weeks:** wait, using buffer stock. The supplier allocates from inventory, and lines may idle briefly (Ford 9 days in 2018 and a week in 2025; Honda 3–4 weeks).
- **About 1–4 months:** wait plus mitigation:
  - the supplier moves output to sister fabs or plants (Renesas 2011/2021, Meridian UK);
  - the buyer pays broker prices or uses pin-to-pin substitutes;
  - air-freights whatever is released.
- **Beyond about 4–6 months, or a permanent loss:**
  - redesign or re-source (AKM 2020; VW→NXP, about 12 months in slow automotive qualification);
  - otherwise cancel or defer the build.
- No case was found of a buyer simply waiting more than about 6–7 months for a supplier's ready date.

## 4. Quote events: current vs evidence

| Event | Current low/mode/high (days) | Historical evidence | Suggested | Confidence |
|---|---|---|---|---|
| WQ-E00 April-2025 licences in force (per site) | 0 / 21 / 75 | Licence target about 45 working days (≈63 calendar days), 60–120+ reported (WQ-9 to WQ-11); in 2025 the acute shortage lasted about 3 months (WE-14 to WE-16) | Keep | Medium |
| WQ-E01a lapse: non-CN magnet parts | 14 / 45 / 120 | April 2025: Western lines stopped 5–9 weeks after the controls (WE-13); exports normal again after about 3–3.5 months (WE-15, WE-16). The high of 120 ≈ the 2025 acute spell plus licence lag | Keep | Medium |
| WQ-E01b lapse: CN magnet-part makers | 0 / 10 / 30 | Paperwork and inspections only; finished motors are not listed items | Keep | Medium-low |
| WQ-E01c CN battery items | 14 / 45 / 90 | One licence cycle is about 63 calendar days; 90 allows one re-file | Keep | Medium-low |
| WQ-E01d graphite users outside CN | 0 / 21 / 60 | As above, less exposure | Keep | Low |
| WQ-E01e later lapse | as E01a | Same mechanism | Keep | Medium |
| WQ-E02 Ga/Ge/Sb ban returns | 0 / 14 / 60 | Not re-checked; per-shipment licences already apply | Keep | Low |
| WQ-E03 China–Japan magnet squeeze | 14 / 30 / 90 | The 2025 analogue lasted about 3 months; licences for Japanese firms reported slowed (WQ-24, WQ-25) | Keep | Medium-low |
| WQ-E04a/b Lunar New Year | 3 / 10 / 28; 2 / 5 / 14 | Calendar; not re-checked | Keep | High (dates) |
| WQ-E05 memory squeeze | 14 / 42 / 120 | Allocation runs quarterly, so a missed allocation ≈ 90 days (WE-24). Lead times are 17–33 weeks above normal (WE-25). MCUs ran about 24 weeks above normal in 2022 (WE-27). A high of 120 ≈ one missed quarter plus slack. Past that, buyers redesign (Samsung LPDDR4 stop, WE-26) | Keep; above 120, re-source (§5) | Medium |
| WQ-E06 Nexperia-type stoppage | 14 / 30 / 90 | 2025: ban to exemptions ≈30–36 days; Honda Mexico idle ≈24 days (WE-8 to WE-11). 90 ≈ time to qualify a drop-in discrete from another maker (WE-28) | Keep | Medium-high |
| WQ-E07 reducer/screw crunch | 14 / 45 / 120 | No measured slip beyond quote. The 2026 backlog ≈ 1.2 quarters of orders (derived from WQ-20), so a missed slot costs about one quarter. Harmonic Drive stretched delivery times in 2017–18 but no figure was found (WE-29). Nothing supports 120 days **on top of** a 26-week quote | **14 / 30 / 90** | Low |
| WQ-E08b Taiwan quarantine/blockade, TW makers | 60 / 180 / 365 at 0.02 | See §5. Quarantine: active ≈1–2+ weeks (WE-32). Blockade: modelled as a year with all TW chips lost (WE-30); "no good short-term options" (WE-35) | **Split:** (a) quarantine, prob ≈0.015 (judgement split of the 0.02): **7 / 30 / 90**; (b) blockade, prob ≈0.005: **supply lost, so cancel/re-source** (if a number is needed: re-source time 90 / 150 / 240, flagged) | Medium-low |
| WQ-E08c spillover to chip-bearing parts anywhere | 30 / 90 / 270, hit share 0.7 | Quarantine: chips mostly leave Taiwan by air (WE-34), so little spillover. Blockade: lagging-edge-chip sectors −35% output (WE-30); Taiwan holds 43% of mature-node capacity (WE-38); chip inventories gone within weeks (WE-31) | (a) quarantine: **0 / 7 / 30**, hit share 0.3; (b) blockade: **60 / 120 / 240**, hit share 0.7, and above 240 → redesign/cancel | Medium-low |
| WQ-E09 / E09t quake or fire at one JP/TW site | 7 / 30 / 120 | Hualien 2024 ≈3 days; Kumamoto 2026 ≈6–30 days; Kumamoto 2016 ≈25–37 days to restart; Renesas 2021 ≈110 days to full shipments; Renesas 2011 ≈80 days to mass production (WE-1 to WE-5, WE-17 to WE-20) | Keep (well supported) | High |
| WQ-E10 US steel shortage | 7 / 14 / 45 | Not researched in this track | Keep | Low |
| WQ-E11 single-site failure (insolvency, fire, quality hold) | 21 / 60 / 180 | Meridian 2018 ≈9–14 days with tooling moved (WE-22); Western Digital 2011: 46 days to first output, ≈100–120 days to normal (WE-21); Renesas 2011 ≈180–200 days to full supply (WE-3, WE-4); AKM 2020: never, so customers re-sourced (WE-6, WE-7). Insolvency: tooling is usually the buyer's and can be recovered through the court in days to weeks, but a new site must pass PPAP (WE-53) | Keep; read 180 as the re-source ceiling, not a wait | Medium |

## 5. Taiwan quarantine or blockade: published estimates

- **CSIS (2024) quarantine scenarios (WE-32).** Two scenarios, both led by the coast guard:
  - **Limited** (one main port): starts 48 hours after it is announced; China begins drawing down after about a week.
  - **Full:** runs for more than two weeks at varying intensity, then a larger presence stays indefinitely.
  - Ships must file declarations or seek authorization, and uncertainty makes carriers delay voyages.
  - Air traffic is not addressed.
- **CSIS "Lights Out?" (Jul 2025, 26 wargames) (WE-33):**
  - a blockade is not a cheap or low-risk option for Beijing, and its escalation pressures are hard to contain;
  - in most games Taiwan's gas would run out in about 10 days, and oil and coal in 7–20 weeks (via Taiwan News).
  - So a tight blockade either breaks within months or turns into a war.
- **Bloomberg Economics:**
  - **2024:** a yearlong blockade costs the world about 5% of GDP; Taiwan's chips are lost entirely; output falls about 35% in sectors using lagging-edge chips and 60% in those using leading-edge chips (WE-30).
  - **Feb 2026 update:** −5.3% global; chip inventories run down within weeks; a blockade's likelihood rated very low (WE-31, secondary).
- **Rhodium (Dec 2022):** a blockade that halts all Taiwan trade puts over $2 trillion of activity at risk, up to $1.6 trillion a year of it chip-linked (WE-37). Rhodium makes no duration forecast.
- **RAND:**
  - 2022 report: a quarantine would let the PRC choose which cargo reaches the island; no duration is given (WE-36).
  - 2023 tabletop exercise: no good short-term options if Taiwan's chip supply is cut; participants underestimated the time and cost of building alternative supply (WE-35).
- **War on the Rocks (Alperovitch, Jun 2024):** most chips leave Taiwan by civilian air. Under a quarantine, Taiwan would likely keep supplying the rest of the world; a full blockade would have to threaten airliners (WE-34).
- **Non-leading-edge buyers.** Taiwan held about 43% of mature-node (≥28 nm) capacity in 2024 and China 34% (WE-38). Many MCUs, PMICs and sensors could be second-sourced from China, Japan, Korea, the US or the EU, but only after a redesign. In 2021–22, 55% of engineers redesigned boards (WE-28). There is no substitute for a TSMC-only SoC (e.g. Jetson-class) except a redesign onto another platform.

**Answer to "is 365 days a credible maximum?"**
- As the **length of the cut-off**, yes: Bloomberg's blockade case is a year.
- As a **delay a buyer waits out**, no. Every source points to re-sourcing, redesign or cancellation well before then.
- **Suggestion:**
  - (1) Split WQ-E08b, WQ-E08c and E18 into a quarantine branch (weeks) and a blockade branch.
  - (2) In the blockade branch, mark the world as "Taiwan supply lost": the plan's TW suppliers and TW-chip parts must be re-sourced (cost and time) or the build is cancelled. Report those worlds separately; do not average a 365-day lateness into expected cost.
  - (3) If the code must keep a number for now, use the re-source times in §4 (high 240), not 365, and flag them as synthetic.

## 6. Lane worst cases by mode

| Mode / lane | Worst real added days (vs normal) | Evidence | Model now (base P99.9 over typ; stacked event highs) | Suggested total cap over `days_typ` |
|---|---|---|---|---|
| Ocean, Asia→US | **≈+60 door to door** (2021–22 record) | Flexport OTI 110 days on 2 Jan 2022 against 45–50 in 2019 (WE-39); LA/LB queue peak 109 ships, 9 Jan 2022 (WE-40); anchorage waits averaged ≈17–19 days in late 2021 (WE-41) | TP_EB: +39 base; events up to +44 (E01, E02, E08, E09, E10, E19 overlap at about day 60) | **+60** (binds only in rare stacks) |
| Ocean, origin-port shutdown | +14–21 | Yantian May–Jun 2021: berth waits from half a day to 2+ weeks, Maersk up to 16 days; boxes on omitted calls over 3 weeks late (WE-42). Shanghai 2022: ≈260,000 TEU of exports not shipped for weeks (WE-48) | E11 typhoon high 10 | E11 high **14** |
| Ocean, US port labour | Closure plus 3–7 days per closed day | 2002 ILWU lockout: 10 days; ≈200 ships waiting; turnaround normal about a month later, full clearance up to 2–3 months (WE-44). 2024 ILA: 3 days; 2–3 weeks to normal; 3–7 days of recovery per closed day (WE-43) | E09 1/4/10 | E09 **1 / 5 / 21** |
| Ocean, canals | Red Sea/Cape +7–10; Panama 2023–24 up to ≈3 weeks for unbooked ships | Cape detour Asia–USEC ≈+7, Asia–N Europe ≈+10 (WE-46); Panama slots cut 31→18/day, queue of 154 ships (Aug 2023), unbooked waits up to ≈3 weeks; liners kept their slots (WE-47) | E04 2/5/14; E06 3/10/16 | Keep |
| Ocean, Asia↔EU | ≈+60 (same as transpacific, 2021–22) | Flexport called FEWB transit times near a record in Dec 2021 (WE-39); Red Sea +10 | AS_EU +38.5 base; +37 events | +60 |
| Air, Asia→US | **≈+10–14** at one gateway (closure plus backlog); ≈+3–4 on average in the 2021–22 crunch | PVG capacity −66% in early Apr 2022, with cargo rerouted (WE-48); ATI at 164% of its Jan 2020 level in Mar 2022 (≈+3.5 days on 5.5) (WE-49); 2010 ash cloud: European airspace mostly shut 15–20/23 Apr, then several days of backlog (WE-50) | AIR_US +6.5 base; events up to +9–12 | **+14** |
| Truck, MX→US | **≈+2–3** per crossing in a border slowdown; **≈+5–7** in a multi-day blockade | Texas inspections 8–15 Apr 2022: Pharr peak wait 320 min and −35% traffic (CBP); industry reported 10–35 hours; the Pharr bridge blocked by protest (WE-51). Mexican blockades lasted days (WL-34 to WL-36) | +4.2 base; events E10+E15+E16+E20 up to +18 | **+7** |
| Rail, MX→US | **≈+10–15** | CBP closed the Eagle Pass and El Paso rail crossings 18–22 Dec 2023 (5 days; 60 trains, ≈4,500 cars) (WE-52). Canada Aug 2024: 1–4 day lockout, 3–5 days of recovery per day lost, weeks to normal (WE-45) | +10 base; events up to +18 | **+15**; E16 for rail lanes **1 / 5 / 12** |
| Truck, US domestic | +1–3 (storms) | wl (WL-15) | +1.8 base; E20 +3 | Keep |

**Lane events, row by row**

| Event | Current | Suggested | Why | Confidence |
|---|---|---|---|---|
| E01 LNY blanks | 3 / 7 / 10 | 3 / 7 / **14** | Two blanked weekly sailings in a row are common after the holiday (wl) | Medium |
| E02 front-load rolls | 2 / 7 / 14 | Keep | One or two rolls | Medium |
| E03 air front-load | 0.5 / 1 / 3 | Keep | | Medium |
| E04 Panama drought | 2 / 5 / 14 | Keep | Liners held their slots in 2023–24; unbooked ships waited up to 3 weeks (WE-47) | Medium |
| E05 Suez return | −10 / −8 / −6 | Keep | Cape adds ≈7–10 days (WE-46) | Medium |
| E06 Red Sea re-diversion | 3 / 10 / 16 | Keep | | Medium |
| E07 North Europe ports | 1 / 3 / 8 | Keep | | Low-medium |
| E08 US port fees | 0 / 1 / 5 | Keep | | Low |
| E09 West Coast labour | 1 / 4 / 10 | 1 / 5 / **21** | A 2002-type closure: 10 days closed plus weeks of backlog (WE-44, WE-43) | Medium |
| E10 shutdown | 0 / 0.5 / 2 | Keep | | Medium |
| E11 typhoon ocean | 1 / 3 / 10 | 1 / 3 / **14** | 2026 Yangshan waits up to 12 days (WL-38 to WL-41); Yantian 2021 up to 16 days (WE-42) | Medium |
| E12 typhoon air | 0 / 1 / 2 | Keep | | Medium |
| E13 peak ocean | 2 / 7 / 10 | 2 / 7 / **14** | Two rolls, same as E02 | Low-medium |
| E14 peak air | 0.5 / 1 / 3 | Keep | | Medium |
| E15 Mexico blockades | 0.5 / 2 / 7 | Keep, but cap the lane total (above) | | Medium |
| E16 US–MX border | 0.5 / 2 / 6 | Truck: keep. Rail lanes: **1 / 5 / 12** | Dec 2023 rail closure (WE-52) | Medium |
| E17 Taiwan drills | 0 / 1 / 3 | Keep | | Medium |
| E18 Taiwan quarantine | 7 / 21 / 60 | Quarantine branch: ocean **3 / 10 / 30**, air **1 / 3 / 10**. Blockade branch: **lane closed** (no transit; route replaced or re-sourced, linked to the WQ-E08b blockade branch) | CSIS: active ≈1–2+ weeks, with declarations and carrier hesitancy (WE-32). Chips fly (WE-34) | Medium-low |
| E19 fuel/slow steaming | 0 / 1 / 3 | Keep | | Low-medium |
| E20 US winter storm | 0.5 / 1 / 3 | Keep | | Medium |
| E21 China–Vietnam border | 1 / 2 / 6 | Keep; not researched | | Low |
| E22 US ATC outage | 0.5 / 1 / 2 | Keep | | Medium |

## 7. Recommended caps and buyer rule

1. **Supplier cap (quotes): at most 180 days added** to one supplier's ready date, counting baseline slip and the largest event together.
   - **Why 180:** it is the longest real wait found.
     - Renesas 2011 took ≈180–200 days to pre-quake supply.
     - The 2022 MCU lead-time stretch was about +24 weeks ≈ 165 days.
     - Western Digital 2011 took ≈100–120 days to normal.
   - Beyond that, buyers redesigned or re-sourced (AKM, VW→NXP, the Avnet survey).
   - **How to apply:**
     - (a) truncate the slip lognormal at its P90 × 1.5, never above 180;
     - (b) clip `Q − Q0` at 180.
   - **In the model's terms,** a clipped world means "re-sourced, part arrives by about day Q0 + 180". This matches A-014's option 2: cap at a researched maximum.
   - A re-source price premium (broker or expedite) would make it honest on cost too. No premium was researched here.
2. **Taiwan blockade branch:** not a delay. Flag the world as "Taiwan supply lost" (re-source or cancel) and report it separately from the delay distribution.
3. **Lane caps over `days_typ`:** ocean +60; air +14; MX truck +7; MX rail +15; other trucks +5. These are the worst real figures found. They bind only when several event highs stack.
4. **Ladder of buyer responses** (for any recourse model):
   - wait if the expected delay is under about 30–45 days;
   - expedite or air-freight released goods, and buy substitutes, between about 45 and 120 days;
   - re-source or redesign above about 120 days, with a re-source lead time of about 60–150 days for catalogue parts and about 90–240 days for custom or chip-bearing modules (judgement from WE-6, WE-11, WE-22, WE-28).

## 8. Gaps and confidence

- **Not found:**
  - a measured distribution of days late beyond the quote (any region);
  - reducer or roller-screw slip data;
  - Flexport ATI day values;
  - CSIS "Lights Out?" durations (403);
  - the Bloomberg 2026 blockade duration (paywall);
  - a sourced re-source time for a failed supplier (legal sources describe the steps, not the time).
- **High confidence:** the one-site quake/fire history (WQ-E09), Nexperia 2025 dates, the 2021–22 ocean record, and the port-labour closure lengths.
- **Medium:** rare-earth 2025 timing, memory allocation, the air and rail worst cases.
- **Low:** reducers and the re-source times (judgement).
- **Not logged:** this track has not added entries to `docs/research-log.md` or `decision-log.md`, and has not changed any CSV. The suggested values are for the coordinator and user to decide.

## 9. Sources

| ID | Title | Publisher | Date | URL | Fact taken |
|---|---|---|---|---|---|
| WE-1 | Update 9: Notice regarding Naka Factory fire (production capacity) | Renesas | Apr 2021 | https://www.renesas.com/us/en/about/press-room/update-9-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity | N3 production restarted 17 Apr 2021 at under 10% of pre-fire capacity (fire 19 Mar) |
| WE-2 | Update 10: Naka Factory fire (production capacity); The Register, Renesas full production next month | Renesas; The Register | 24 Jun 2021; 19 Apr 2021 | https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.theregister.com/2021/04/19/renesas_full_production_next_month/ | N3 back to 100% production on 24 Jun; full shipments about 100 days after the fire, with a 7–10 day slip warned |
| WE-3 | Update 3: Renesas announces resumption of wafer lines production at Naka; moves up schedule | Renesas | 10 Jun 2011 | https://www.renesas.com/en/about/newsroom/update-3-renesas-electronics-announces-resumption-wafer-lines-production-naka-factory-moves-schedule-0 | Mass production resumed on the 200 and 300 mm lines; supply-recovery target moved from October to September |
| WE-4 | Aim to return to pre-earthquake level of supply capacity in October | Renesas | 11 May 2011 | https://www.renesas.com/eu/en/about/press-center/notices/2011/notice20110511.html | Original target: pre-quake supply by October 2011; test production from late April |
| WE-5 | Renesas recounts Japan earthquake recovery | Design News | Oct 2011 | https://www.designnews.com/industry/renesas-recounts-japan-earthquake-recovery | Naka at 90% of capacity in September 2011 |
| WE-6 | AKM factory fire could affect supply of A/D and D/A converters for 12 months | Production Expert | 29 Oct 2020 | https://www.pro-tools-expert.com/production-expert-1/2020/10/29/akm-factory-fire-could-affect-supply-of-a-to-d-and-d-to-a-convertors-for-12-months | Fire from 20 Oct 2020, 3 days to extinguish; supply could be hit about a year; AKM to outsource |
| WE-7 | Transfer of factory facilities in Nobeoka (宮崎県延岡市の工場施設の譲渡について) | Asahi Kasei | 24 Dec 2025 | https://www.asahi-kasei.com/jp/news/2025/el251224.html | The LSI plant, idle since the 2020 fire, sold to Asahi Yukizai (Feb 2026) for non-chip use; it never restarted |
| WE-8 | Nexperia cleared to resume civilian chip shipments | Euronews | 10 Nov 2025 | https://www.euronews.com/2025/11/10/nexperia-cleared-to-resume-civilian-chip-shipments-vital-to-european-car-production | Ban early Oct 2025; case-by-case exemptions about 1 Nov; civilian-use exemption 9 Nov |
| WE-9 | Nexperia chips have begun flowing to Europe again, auto suppliers say | SCMP (Reuters) | Nov 2025 | https://www.scmp.com/economy/china-economy/article/3332272/nexperia-chips-have-begun-flowing-europe-again-auto-suppliers-say | First deliveries reached suppliers about 6–7 Nov 2025 |
| WE-10 | Honda halts Mexico production | Japan Times | 30 Oct 2025 | https://japantimes.co.jp/business/2025/10/30/companies/honda-mexico-production-halt | Honda Celaya halted 28 Oct 2025 for Nexperia chips; restart expected the week of 21 Nov (AP) |
| WE-11 | Nexperia's 2025 wafer shipment halt drove Honda output cuts, VW turns to NXP a year later | GCN | 31 Oct 2026 | https://gcn.com/nexperia-s-2025-wafer-shipment-halt/22890/ | Wafer shipments to Dongguan stopped 26 Oct 2025; Honda Alliston at half rate from 27 Oct, halted 30 Oct, back to half rate 6 Nov; VW named NXP about a year later |
| WE-12 | Nexperia China seeks new wafer suppliers amid legal standoff | Tom's Hardware | late 2025 | https://www.tomshardware.com/tech-industry/nexperia-china-seeks-new-wafer-suppliers-amid-legal-standoff-with-dutch-parent | Local wafer qualification expected to finish Q1–Q2 2026 |
| WE-13 | Ford CEO says rare earth supply is "day to day" after plant halt | Fortune (Bloomberg) | 13 Jun 2025 | https://fortune.com/2025/06/13/ford-ceo-says-rare-earth-supply-is-day-to-day-after-plant-halt/ | Ford's Chicago Explorer plant stopped about a week in May 2025 when a supplier ran out of Chinese magnets |
| WE-14 | China's magnet exports to US slammed in May as rare earth curbs hit | SCMP | Jun 2025 | https://www.scmp.com/economy/china-economy/article/3315251/chinas-magnet-exports-us-slammed-may-beijings-rare-earth-curbs-hit-data | US-bound magnets −93% y/y in May 2025; total fell about half month on month in April and May |
| WE-15 | China's exports of rare earth magnets to the US surge in June | Mining.com (Reuters) | 21 Jul 2025 | https://www.mining.com/web/chinas-exports-of-rare-earth-magnets-to-the-us-surge-in-june | June 2025: 3,188 t, +157.5% on May |
| WE-16 | China's rare earth magnet exports hit six-month high in July | Mining Weekly (Reuters) | 20 Aug 2025 | https://www.miningweekly.com/article/chinas-rare-earth-magnet-exports-hit-six-month-high-in-july-2025-08-20 | July 2025: 5,577 t, the highest since January |
| WE-17 | TSMC resumes chip production following biggest earthquake in 25 years | Tom's Hardware | Apr 2024 | https://www.tomshardware.com/tech-industry/tsmc-resumes-chip-production-following-biggest-earthquake-in-25-years-incurred-no-damage-to-its-critical-tools | Over 70% of tools back within 10 hours; loss about NT$3 bn (TrendForce) |
| WE-18 | Chip plants in quake-hit Kumamoto restarting operations | Jiji via Adnkronos | 5 Aug 2026 | https://english.adnkronos.com/2026/08/05/chip-plants-in-quake-hit-kumamoto-restarting-operations/ | M7.1 quake on 28 Jul 2026; Renesas Nishiki next day, Kawashiri 4 Aug (≈3 weeks to full); TSMC back about 3 Aug; all expected by end of Aug |
| WE-19 | Sony's sensor factory is back to full operation after major earthquake | PetaPixel | 21 Aug 2026 | https://petapixel.com/2026/08/21/sonys-sensor-factory-is-back-to-full-operation-after-major-earthquake/ | Headline only (403): Sony Kumamoto at full operation by about 19–21 Aug 2026 |
| WE-20 | Good news: Sony wafer sensor production will resume on May 21 | Sony Alpha Rumors (quoting Sony) | May 2016 | https://www.sonyalpharumors.com/good-news-sony-wafer-sensor-production-will-resume-on-may-21/ | 2016 restart in stages: testing 9 May, assembly 17 May, wafers 21 May (quake 14–16 Apr) |
| WE-21 | The lessons of Thailand's flood | IEEE Spectrum | 2012 | https://spectrum.ieee.org/the-lessons-of-thailands-flood | Western Digital's first drive 46 days after the flood; a couple more months to normal capacity; prices stayed high |
| WE-22 | Ford restarts F-150 production after fire | Fortune | 16 May 2018 | https://fortune.com/2018/05/16/ford-restarts-f150-truck-series-production-after-fire/ | Meridian fire 2 May 2018; F-series halted about 9 days; tooling airlifted to Meridian's UK plant |
| WE-23 | Risk, resilience, and rebalancing in global value chains | McKinsey Global Institute | Aug 2020 | https://www.mckinsey.com/capabilities/operations/our-insights/risk-resilience-and-rebalancing-in-global-value-chains | Disruptions of a month or longer every 3.7 years on average |
| WE-24 | Memory is breaking product plans | Avnet | 2026 | https://www.avnet.com/americas/resources/article/memory-is-breaking-product-plans/ | DRAM and flash fully allocated into 2026 in embedded markets; allocation often quarterly, favouring customers with a purchase history; DDR4/LPDDR4 above 25 weeks, near 40 |
| WE-25 | The impact of the 2026 memory shortage on data center buyers | SHI | Feb 2026 | https://blog.shi.com/strategic-insights/2026-memory-shortage/ | DRAM lead times above 40 weeks for big orders; 25–45+ weeks against 8–12 historically |
| WE-26 | Samsung to shutter LPDDR4 memory production by the end of 2026 | Notebookcheck (via The Elec/ETNews) | Apr 2026 | https://www.notebookcheck.net/Samsung-to-shutter-LPDDR4-memory-production-by-the-end-of-2026.1277620.0.html | Samsung stopped taking new LPDDR4/4X orders |
| WE-27 | Chip shortages drag on amid signs of industry rout; Wait times for chips grow again in March | Bloomberg (via Law.com); Bloomberg | 12 Aug 2022; 5 Apr 2022 | https://law.com/dailybusinessreview/2022/08/12/chip-shortages-drag-on-amid-signs-of-industry-rout ; https://www.bloomberg.com/news/articles/2022-04-05/wait-times-for-chips-grow-again-in-march-as-shortages-drag-on | Average chip lead time ≈27 weeks (Jun 2022), 26.6 in Mar 2022 (Susquehanna); MCUs 35.7 weeks in Feb 2022 |
| WE-28 | Chip shortage report (Avnet engineer survey) | The Register | 25 Mar 2022 | https://www.theregister.com/2022/03/25/chip_shortage_report | 530 engineers: 55% redesigned boards, 53% pin-to-pin and 49% drop-in replacements |
| WE-29 | Global robot growth causing shortages of critical components | The Robot Report | c. 2017–18 | https://www.therobotreport.com/global-robot-growth-causing-shortages-critical-components/ | Harmonic Drive extended delivery times as demand exceeded capacity; 4× expansion under way |
| WE-30 | Bloomberg Economics Taiwan scenarios (yearlong blockade) | Insurance Journal (Bloomberg) | 11 Jan 2024 | https://www.insurancejournal.com/news/international/2024/01/11/755295.htm | Yearlong blockade: world GDP −5%, Taiwan −12.2%; all Taiwan chips lost; lagging-edge sectors −35%, leading-edge −60% |
| WE-31 | Bloomberg Economics 2026 Taiwan scenarios | Taiwan News (Bloomberg) | Feb 2026 | https://www.taiwannews.com.tw/en/news/6301597 | Snippet only (403): blockade −5.3% world GDP; chip inventories run down within weeks; blockade likelihood very low |
| WE-32 | How China could quarantine Taiwan: mapping out two possible scenarios | CSIS ChinaPower | 2024 | https://features.csis.org/chinapower/china-quarantine-taiwan/ | Limited quarantine: draw-down after about a week; full quarantine more than two weeks, then an indefinite presence; declarations or authorization needed to enter |
| WE-33 | Lights Out? Wargaming a Chinese blockade of Taiwan | CSIS (via MIT SSP, Taiwan News) | 31 Jul 2025 | https://www.csis.org/analysis/lights-out-wargaming-chinese-blockade-taiwan | 26 wargames; a blockade is neither cheap nor low-risk and escalation is hard to contain; gas gone ≈10 days, oil and coal 7–20 weeks (Taiwan News) |
| WE-34 | A Chinese economic blockade of Taiwan would fail or launch a war | War on the Rocks (D. Alperovitch) | 5 Jun 2024 | https://warontherocks.com/2024/06/a-chinese-economic-blockade-of-taiwan-would-fail-or-launch-a-war/ | Chips mostly leave by civilian air; under a quarantine Taiwan would likely keep supplying the world |
| WE-35 | Supply chain interdependence and geopolitical vulnerability | RAND (RR-A2354-1) | 13 Mar 2023 | https://www.rand.org/pubs/research_reports/RRA2354-1.html | No good short-term options if Taiwan's chip supply is disrupted; the time and cost of alternative supply were underestimated |
| WE-36 | Implications of a coercive quarantine of Taiwan by the PRC | RAND (RR-A1279-1) | 23 May 2022 | https://rand.org/pubs/research_reports/RRA1279-1.html | Under a quarantine the PRC decides which cargo reaches Taiwan; no duration given |
| WE-37 | The global economic disruptions from a Taiwan conflict | Rhodium Group | Dec 2022 | https://rhg.com/research/taiwan-economic-disruptions/ | A blockade halting all Taiwan trade puts over $2 tn at risk, up to $1.6 tn a year chip-related; no duration forecast |
| WE-38 | Taiwan's legacy chip industry contemplates future as China eats into share | Taipei Times (Reuters, TrendForce) | 11 Feb 2025 | https://taipeitimes.com/News/biz/archives/2025/02/11/2003831653 | 2024 mature-node (≥28 nm) capacity: Taiwan 43%, China 34% |
| WE-39 | Containers taking twice as long to reach their destination (Flexport OTI) | Splash247 | Jan 2022 | https://splash247.com/?p=157900 | Transpacific OTI 110 days on 2 Jan 2022 against 45–50 in 2019 (cargo ready to delivery) |
| WE-40 | Long Beach container imports rebound in January as terminal congestion eases | S&P Global | 10 Feb 2022 | https://www.spglobal.com/energy/en/news-research/latest-news/shipping/021022-long-beach-container-imports-rebound-in-january-as-terminal-congestion-eases | LA/LB queue peaked at 109 ships on 9 Jan 2022 |
| WE-41 | Checking in on Southern California's containership backup; Record shattered (FreightWaves) | gCaptain; FreightWaves | Nov 2021 | https://gcaptain.com/checking-in-on-southern-californias-containership-backup ; https://www.freightwaves.com/news/record-shattered-61-container-ships-stuck-waiting-off-california | Average anchorage wait 16.9 days (Nov 2021, Port Optimizer); 18.6 days reported as an all-time high |
| WE-42 | China's shipping delays (Yantian) | Fortune (Bloomberg); Maersk | 18 Jun 2021; 27 May 2021 | https://fortune.com/2021/06/18/guangzhou-covid-cases-shipping-delays-suez-canal/ ; https://www.maersk.com/news/articles/2021/05/27/greater-china-yantian-port-operations-update | Berth waits from half a day to 2+ weeks; Maersk delays up to 16 days; boxes on omitted calls over 3 weeks late |
| WE-43 | ILA port strike ends: what shippers should know | Supply Chain Dive | Oct 2024 | https://www.supplychaindive.com/news/ila-port-strike-ends-what-shippers-should-know/729282/ | Strike 1–3 Oct 2024; 3–5 days to clear per closed day (Sea-Intelligence via JOC: 6–7); 2–3 weeks to normal (Fast Company) |
| WE-44 | Cargo backlog at West Coast ports could take up to 10 weeks to clear; CNN Money on the port reopening | Trucking Info; CNN Money | Oct 2002 | https://www.truckinginfo.com/news/cargo-backlog-at-west-coast-ports-could-take-up-to-10-weeks-to-clear ; https://money.cnn.com/2002/10/21/news/companies/ports/index.htm | 10-day lockout ended 9 Oct 2002; about 200 ships waiting; estimates up to 10 weeks; ship turnaround normal by about 11 Nov |
| WE-45 | Canada rail strike recovery (CN, CPKC) | Supply Chain Dive; BNN Bloomberg | Aug–Sep 2024 | https://www.supplychaindive.com/news/canada-rail-strike-recovery-canadian-national-cpkc-labor-strife/725413/ | Lockout 22 Aug 2024, CN back 23 Aug, both ordered to run 26 Aug; 3–5 days of recovery per day lost; several weeks to normal |
| WE-46 | Client advisory: global canal impact update; Red Sea shipping disruptions | Seko Logistics; S&P Global | Jan 2024 | https://www.sekologistics.com/au-en/resource-hub/news/client-advisory-global-canal-impact-update-january-4/ ; https://www.spglobal.com/market-intelligence/en/news-insights/research/supply-chain-red-sea-shipping-disruptions-impact | Cape detour Asia–USEC ≈+7 days; Asia–N Europe ≈+10 days |
| WE-47 | Panama Canal making drastic cuts to booking slots; Panama Canal pileup reaches 154 vessels | Seatrade Maritime; CNBC | Nov 2023; 9 Aug 2023 | https://www.seatrade-maritime.com/containers/panama-canal-making-drastic-cuts-to-booking-slots-as-drought-worsens ; https://www.cnbc.com/2023/08/09/panama-canal-shipping-pileup-due-to-drought-reaches-154-vessels.html | Slots cut 31→18 a day by Feb 2024; liners rely on bookings; unbooked waits of days to about 3 weeks |
| WE-48 | Shanghai PVG air cargo capacity drops by two thirds in April | Air Cargo News | Apr–May 2022 | https://www.aircargonews.net/?p=1048765 | PVG capacity −66.4% in early April 2022 against 2021; ≈260,000 TEU of exports not shipped in the lockdown weeks |
| WE-49 | Freight market update, 7 March 2022 (OTI/ATI) | Flexport (via search) | 7 Mar 2022 | https://www.flexport.com/blog/understanding-the-air-timeliness-indicator/ | From a search snippet of Flexport's 7 Mar 2022 update (page not opened; link is Flexport's ATI method page): TPEB air timeliness at 164% of its Jan 2020 level, ocean at 213% |
| WE-50 | Air travel disruption after the 2010 Eyjafjallajökull eruption | Wikipedia (citing Eurocontrol) | — | https://en.wikipedia.org/wiki/Air_travel_disruption_after_the_2010_Eyjafjallaj%C3%B6kull_eruption | Most European airspace shut 15–20/23 Apr 2010; ≈100,000 flights; several days of freight backlog |
| WE-51 | Fact sheet: commercial traffic delays along Texas border | CBP | Apr 2022 | https://cbp.gov/newsroom/national-media-release/fact-sheet-commercial-traffic-delays-along-texas-border-and | Texas inspections 8–15 Apr 2022: Pharr peak 320 min, −35% traffic; Ysleta about 7 h; industry reported 10–35 h (Texas Tribune, Dallas News) |
| WE-52 | Statement on suspension of rail operations at Eagle Pass and El Paso; Railway Age | CBP; Railway Age | Dec 2023 | https://cbp.gov/newsroom/speeches-and-statements/statement-cbp-suspension-rail-operations-eagle-pass-and-el-paso | Rail crossings closed 18–22 Dec 2023 (5 days); Union Pacific: 60 trains, ≈4,500 cars held |
| WE-53 | GM scrambles after supplier bankruptcy; Considerations for financially distressed suppliers | European Rubber Journal; Foley & Lardner | Jul 2016; Jun 2020 | https://www.european-rubber-journal.com/article/2063984/gm-scrambles-after-supplier-bankruptcy ; https://www.foley.com/insights/publications/2020/06/considerations-financially-distressed-suppliers/ | GM got court access to a bankrupt supplier's tooling within days (Jul 2016); moving production needs PPAP approval; no standard re-source time |

WL-xx and WQ-xx refer to the pass-2 source lists (`sources_wl.csv`, `sources_wq.csv`).
