# Pass-2 world data, track `wt`: tariff states (refs WT-n)

**Date:** 3 Dec 2026 (day 0). **Horizon:** day 0 to day 365 (3 Dec 2027). Budget used: about 30 searches and page reads. No downloads, no browser.

**Files** (`data/network/staging/pass2_worlds/`):

| File | Rows | What |
|---|---|---|
| `tariff_events_wt.csv` | 24 | one row per duty change, origin group and rate; 20 feed the states, 4 are recorded only |
| `tariff_states_wt.csv` | 6 | W0 to W5, probabilities sum to 1 |
| `sources_wt.csv` | 18 | WT-1 to WT-18 |
| `blocked_wt.csv` | 3 | Federal Register pages and one PDF |

## What was asked

Which US duty changes could hit our imports in the next 12 months, and how likely each one is. For each: the parts and origins it hits, the rate it adds after stacking with `inputs/tariffs.csv`, the day it starts, and its probability. Then combine them into at most 6 tariff states for $P_\xi$, $\theta^{\mathrm{new}}_{k\xi}$ and $T^{\mathrm{eff}}_\xi$ (formulation §2, §10).

## What was found (with dates)

### 1. Section 232 robotics and industrial machinery: still no rate, scope or date

- **Status unchanged since R-021.** Proclamation 11077 (signed 28 Oct 2026; FR 2 Nov 2026) found a threat and ordered negotiations, with no rate, product list, HTS codes or date (WT-1 Mintz 12 Nov; WT-2 White House fact sheet; WT-3 Troutman 6 Nov; WT-4 Physical AI Lab 25 Nov).
- **Next step.** Commerce and USTR report on negotiations by about 26 Apr 2027 (day 144). After that the President may impose tariffs, duties, quotas or fees. An incentive program for US production is also reserved.
- **No rate has been floated.** No source names a rate.
  - Troutman suggests modeling a "high ad valorem tariff", a quota and outcomes that differ by country.
  - Its 2026 precedents: 100% on drones; minimum import prices on polysilicon; anti-stockpiling rules (polysilicon).
- **Scope.** The text covers "robotics, industrial machinery, and their parts and components": autonomous and humanoid robots through CNC, presses and metalworking machines.
  - No HTS headings are named. The comments filed in 2025 (NFTC, A3) argued against covering parts broadly.
  - The proclamation stresses "certain foreign entities" and cybersecurity, which points at China.
- **Precedents for the design of a robotics duty** (search snippets, WT-14, WT-15, WT-17):
  - **Drone 232** (Proclamation 11055, 13 Aug 2026):
    - 100% tier from 3 Sep 2026, 21 days after signing;
    - 25% tier for small drones and listed components from 9 Feb 2027, about 180 days after signing;
    - 15% cap for the EU, Japan, Korea, Taiwan and Switzerland; 10% for the UK;
    - an onshoring program.
  - **Polysilicon:** 15% cap for the EU, Japan and Korea from 4 Dec 2026.
  - **Autos:** 15% all-in for the EU, Japan and Korea is still in force after the IEEPA ruling.
- **Negotiate-first 232s rarely end in tariffs soon.** For 5 such actions I found no tariff within about 8 months of the report date:
  - autos (2019), uranium (2019) and titanium sponge (2020), from my background knowledge;
  - critical minerals (Proclamation 11001, 14 Jan 2026; report due 13 Jul 2026; WT-13);
  - semiconductors phase 2 (report due 14 Apr 2026; still "weighing" on 31 Aug 2026; no rate or date found through Nov 2026; WT-12).
- **Related but not a duty:** on 28 Jul 2026 the FCC put foreign-made advanced mobile robots on its Covered List (WT-1). It bars new equipment authorizations, not parts imports.

### 2. US–China truce (ends 10 Jan 2027, day 38): no US duty on our parts snaps back

- **Status.** The truce was extended on 24 Sep 2026 to 10 Jan 2027 (WT-10). The Shenzhen meeting on 19 Nov 2026 produced no deal and no further extension (WT-8, WT-9).
- **What lapses.** On the US side the suspended items are the BIS Affiliates Rule, the Section 301 ship fees and the 178 Section 301 exclusions (to 9 Jan 2027).
  - The IEEPA tariffs the truce once capped were struck down on 20 Feb 2026, so **no US import duty on our parts returns automatically on day 38**.
  - China's side: its 24% on US goods and its rare-earth and other export controls return (the `wq` track covers the controls).
- **Outlook.** On 3 Dec 2026 the truce still ends 10 Jan (WT-11). Bessent: a broader package by January, or the arrangement could "roll forward again". A G20 meeting in Miami on 14–15 Dec may host a Trump–Xi meeting; Xi's attendance is not confirmed.
- **The tariff link is the Section 301 China proposal.** The China notice (WT-5, 91 FR 78284, 3 Dec 2026) proposes:
  - up to 20% on goods outside the annexes, net of the forced-labor 301;
  - up to 10% on Annex A goods;
  - Annex B (the "30-For-30" list) exempt;
  - "up to 40 percent" on all China goods if engagement is judged inadequate.
  - The 20% "accounts for" the 20% rate of the 30 Oct 2025 Kuala Lumpur arrangement, so it is built not to break the truce. The 40% is the lapse case (WT-11: "if Beijing is judged not to have honoured the truce").
- **The 178 exclusions** (incl. DC motors 74.6–735 W, 8501.31.40) end 9 Jan 2027 unless extended. The model never applied them, so no rate changes.

### 3. Section 301 "structural excess capacity" (S301-EC): proposed 25 Nov, published 3 Dec 2026

- **The 13 pending rows in `tariffs.csv` are confirmed**, rates and exemptions included (WT-6 Troutman 30 Nov; WT-5).
- **Dates.** Comments are due 5 Jan 2027 (day 33). Hearings start 25 Jan 2027 (day 53). No effective date is set.
- **Statutory clock.** The investigations opened 11 Mar 2026, so USTR's determination is due by 11 Mar 2027 (day 98; WT-7).
  - USTR normally acts within 30 days of it, so by about 10 Apr 2027 (day 128). It may delay up to 180 days, to about day 278 (19 USC 2414, 2415).
  - Troutman expects final action in Q1 2027.
- **Lower rates with an Agreement on Reciprocal Trade:** VN 20%, SG 10%, IN 17%.
- **Higher alternatives if talks fail:** EU, JP, CH 20%; KR, TW, TH, MY 25%; CN 40%.
- **Mexico and Norway:** no determination yet.
- **In-transit precedent.** The forced-labor 301 (24 Jul 2026) exempted only goods loaded before the start that were entered within 4 days, ocean freight only per one advisory (WT-16).

### 4. Other changes in the horizon

- **China chip 301 increase, 23 Jun 2027 (day 202).** HTS note 31(f)(ii) says the 9903.91.05 rate "shall be increased" that day. The amount is due at least 30 days ahead (TA-2). Not yet announced.
- **Section 232 semiconductors phase 2.** Weighed since Aug 2026, with an offset program tied to US investment. No rate, list or date (WT-12). Phase 1 (25%, narrow advanced chips) does not reach our parts (D-013).
- **Critical minerals 232** (rare-earth magnets named). Negotiations; minimum import prices possible. No action found after the 13 Jul 2026 report date (WT-13).
- **USMCA.** The US declined to renew at the 1 Jul 2026 joint review. Comments for the 2027 review are due 12 Jan 2027 (WT-18). The agreement runs to 2036, and withdrawal needs 6 months' notice. Mexico is asking not to be hit by S301-EC.
- **EU, Japan and Korea deals.** Their 15% rates are now rebuilt through S301-EC (15% all-in) and 232 caps, not IEEPA. The EU S301-EC row is proposed to end 1 Dec 2028.
- **After the horizon:** the Annex III metal-derivative step from 15% to 25% (1 Jan 2028, day 394).

## Values chosen and why

### Events

Rates are net increments over today's `tariffs.csv` defaults, after stacking.

| Event | Parts, origins | Rate added | Start | Prob | Label |
|---|---|---|---|---|---|
| EC-JKC | 28 forced-labor (FL) parts; JP, KR, CH | +2.5 pts (12.5→15 all-in) | day 112 | 0.92 | rate sourced; day derived; prob simulated |
| EC-EUTW | same; EU members, TW | +5 | 112 | 0.92 | as above |
| EC-VN / TH / SG / MY / IN | FL parts | +22.5 / +5.5 / +7.5 / +8 / +15 | 112 | 0.92 | as above |
| EC-CN-FL | 28 FL parts, CN | +7.5 (40% case +27.5) | 112 | 0.76 | sourced |
| EC-CN-A | SOC, COMPUTE, chips, MAGNET; CN | +10 (+40) | 112 | 0.76 | sourced, medium (annex is an image) |
| EC-CN-M | 232 metal articles; CN | +20 (+40) | 112 | 0.76 | derived (no 232 exemption in the China notice) |
| CN-SEMI-INC | CHIP, POWER-SEMI, IMG-SENSOR; CN | +25 (+50 in escalation) | 202 | 0.76 | date sourced; amount simulated |
| R232-CN | 16 core robot parts; CN | +12.5 alone; +25 over the EC state; +50 in W5 | 210 (W5: 180) | 0.22 | simulated |
| R232-TH / SG / IL | core parts | +12.5 alone; +7 / +5 / +12.5 over EC | 210 | 0.22 | simulated |
| R232-JKC, R232-EUTW | core parts; allies | +2.5 / +5 alone; **0** over EC | 210 | 0.22 | simulated |
| R232-NOCHG | MX, CA (USMCA), GB | 0 | 210 | 0.22 | simulated |
| S232-SEMI2-ALLY / -OTH | chips; allies / CN, MY, SG | +15 / +25 | 272 | 0.07 | simulated |
| EXCL-CN, MX-EC, USMCA-END, S232-CRITMIN | see file | 0 / 0 / +10 / +25 | | 0.3 / 0.3 / 0.02 / 0.05 | recorded, **not in the states** |

### Section 232 robotics: why these numbers

- **Core scope (16 parts):** HAND (8479.90.95, "of industrial robots"), actuators, motors, reducers, screws, bearings, servo drivers and joint sensors.
  - A wider scope would add lidar, cameras, IMU, tactile, PCBA and compute.
  - Batteries, chips, magnets and metal articles are left out because other 232s cover them.
- **Rate.** 25%, anchored on the autos, trucks, drone-component and chip phase-1 rates.
  - 15% all-in caps for the EU, Japan, Korea, Switzerland and Taiwan, as in the drone, polysilicon and auto precedents.
  - UK at 10%, equal to its forced-labor rate today, so no change.
  - USMCA goods exempt.
  - China at 50% in the escalation state.
- **Stacking.** A 232 article is exempt from the forced-labor 301 (note 52(f)) and, outside China, from S301-EC.
  - So for capped allies the 232 only **replaces** their 15% EC rate. Net 0.
  - The duty bites on China (Lists 1–3 and the China EC both still stack), Israel, Thailand and Singapore.
- **Day.**
  - Report day 144, a proclamation some weeks later, and duties 2 days to 3 weeks after signing: central 1 Jul 2027 (day 210).
  - Parts could come later. Drone components came 180 days after signing, which would put our parts past day 365.
- **Probability 0.22.** The base rate above points low. The administration's 2025–26 record of 232 tariffs and the China framing push it up.

### States

Each state's events and rates are listed in `event_rates` as `event:rate:day`.

| State | Story | P |
|---|---|---|
| W0 | Quiet: S301-EC misses the horizon, truce rolled, nothing new | 0.08 |
| W1 | China deal: non-China S301-EC from day 112; no China increase, no 232, chip increase deferred | 0.16 |
| W2 | Base: S301-EC for all 14 at the proposed rates (China 20%) from day 112; China chips +25 from day 202 | 0.46 |
| W3 | W2 + robotics 232 from day 210 | 0.15 |
| W4 | Truce lapses: China at 40% from day 112; China chips +50 from day 202 | 0.08 |
| W5 | W4 + robotics 232 from day 180 (China 50%) + chip 232 phase 2 from day 272 | 0.07 |

**Implied marginals:**
- non-China S301-EC: 0.92;
- China S301-EC: 0.61 at 20%, 0.15 at 40%, 0.24 none;
- robotics 232: 0.22;
- truce lapse (W4 + W5): 0.15.

**Reasoning:**
- **Truce lapse 0.15.** The truce has been extended each time so far. The China 20% is designed to fit it. Bessent talks of a package or a roll-forward. Against that, Shenzhen made no progress and rare earths are unresolved.
- **Robotics 232 depends on China:** 0.47 given a lapse, 0.25 in the base, 0 in the deal and quiet states.
- **Chip 232 phase 2:** about 0.12 on its own, but carried only in W5 (0.07) to keep to 6 states.

## Entry date versus start date (the "clear before the start day" promise)

- **Section 301 (S301-EC, the China chip increase).** Expect the forced-labor pattern:
  - goods entered for consumption on or after the start pay;
  - relief only for ocean goods already loaded and entered within about 4 days.
  - So "entered before `start_day`" is the right test. The model's arrival-at-plant rule is on the safe side.
- **Section 232.** No in-transit relief was found in the 2025–26 actions.
  - Commerce has used anti-stockpiling rules (polysilicon). A rush of entries just before a robotics 232 could be challenged.
  - Treat the promise as valid but flag it in the report.

## How things move together

- **One US–China driver.** W4 and W5 are the truce-lapse worlds. The `wq` track's China export-control event (WQ-E01, day 38, prob 0.2) has the same trigger.
  - Suggested coupling: P(WQ-E01 | W4 or W5) ≈ 0.9 and P(WQ-E01 | other states) ≈ 0.08. That keeps its marginal at about 0.2.
  - Lapse also ends the US ship-fee suspension, which raises costs on Chinese-operated vessels (for the `wl` and `wx` tracks).
- **The negotiate-first 232s move together:** robotics, semiconductor phase 2 and critical minerals. They are more likely in the escalation worlds.
- **Non-China S301-EC runs on its own legal clock.** It is mostly independent of China. All 13 non-China economies are taken together, since the actions are one package.
- **Allies' rates converge on 15% all-in** whichever program applies (S301-EC or 232). Their outcomes are low-variance; China, Vietnam and India carry the spread.

## Open issues

1. **The formulation has one $T^{\mathrm{eff}}_\xi$ per state, but most states have 2 or 3 start days** (112, 202, 210). Two options:
   - index the start day by entry and state (the first day a new duty hits entry $k$'s part and origin), with duty as a step function of the entry day;
   - or keep one day per state and use day 112. That overstates the chip and 232 increments before their own days.
   - Main session to decide; this affects S5 and $M^{\mathrm{p}}_a$.
2. **Every rate is an "up to" ceiling.** USTR may lower rates after comments, or reach deals (VN 20%, IN 17%, SG 10%). The states use the ceilings, so they lean high for VN, IN and SG.
3. **China metal articles (EC-CN-M, +20)** rest on a reading that the China notice has no 232 exemption (derived, as LN-7). If an exemption appears, drop the row.
4. **Robotics 232 scope and rate are simulated.** Worth sensitivity runs:
   - a wide scope (sensors, PCBA, compute);
   - China at 100% (the drone top tier);
   - a component phase-in after day 365, which would make the 232 irrelevant to this order.
5. **Not verified:** the full text of Proclamation 11077, the drone proclamation's in-transit terms, and the China annex images (`blocked_wt.csv`). The critical-minerals and chip-phase-2 statuses rest on not finding later actions.
6. **Mexico and Norway S301-EC proposals** are still to come. A Mexico action that drops the USMCA exemption would change MX rows; not modelled (MX-EC, rate 0).

## Confidence

- **High:** what is in force and proposed today; the dates (day 33, 38, 53, 98, 144, 202).
- **Medium:** the timing of S301-EC (statutory clock; final-action dates are estimates).
- **Low:** the probabilities (simulated, reasoned above), and the robotics 232 rate, scope and day (no official number exists).
