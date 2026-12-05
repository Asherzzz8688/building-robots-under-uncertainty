# Pass-2 world data, track wl: lane days

**Date:** 3 Dec 2026 = day 0. **Files** (in `data/network/staging/pass2_worlds/`):
- `lane_spread_wl.csv`: one row per lane (all 157 lanes in `lanes.csv`);
- `lane_events_wl.csv`: 22 disruption events;
- `sources_wl.csv` (WL-1 to WL-45) and `blocked_wl.csv`.

Labels follow D-031. Every spread and event row is `simulated` / `synthetic`: the inputs are sourced 2026 figures, but the way they combine (probabilities, spreads, correlations) is my guess, and each row says so. About 30 searches and page reads were used.

## 1. What was asked

1. The spread of door-to-door days on each lane group: P10, P50, P90 and P99 relative to `days_typ`, and which percentile `days_bad` is.
2. Which part of the spread is common to a whole lane group in one world, and which part belongs to one shipment.
3. Disruption events that could hit from day 0 to day 365: odds, lanes, added days, timing. Check the status of port labour, Lunar New Year 2027, Panama, the Red Sea, Hormuz, the US port fees, peak season, a shutdown, and anything new.

## 2. What was found (dates matter)

**Ocean reliability, 2026**
- Global on-time share by month (Sea-Intelligence GLP): May 64.5%, Jul 56.4%, Aug 49.9%, Sep 50.6%, Oct 46.6% (lowest since Sep 2022). A late vessel was 6.06 to 6.65 days late (WL-1, WL-3, WL-4).
- Asia in Aug 2026: 32.3% on time, with late vessels 7.28 days late; China 23.9%; Shanghai 21% in July (WL-2, WL-5).
- "On time" means arriving within one day of the schedule (WL-5).
- The transpacific figure alone is in the paid report only (blocked).

**Actual against planned transit**
- Portcast (Q2 2026): ships took longer than planned on all six lanes it tracks, every month. The gap was +4.5 days Asia to North Europe and +3.1 days SE Asia to North America. Asia to the North American West Coast stayed "close to schedule" (WL-6). That was before the Jul to Oct slide.
- **`lanes.csv` port-to-port days are planned schedules.** SchedulesMCP's page is "schedule data as of 3 Dec 2026", with a table of planned departures (WL-8). So vessel delay is not in `days_typ`. This is the main reason the ocean P50 sits above `days_typ` (section 3).

**US gateway dwell and customs**
- LA/LB import dwell (PMSA, via secondary sources): truck 2.95 days (Aug), 3.18 (Sep), 3.60 (Oct 2026); rail 6.75, 7.19 and 8.16 (WL-9, WL-10). On 19 Nov, 27% of import boxes at Los Angeles had been there 9 or more days (WL-11).
- Oakland dwell: not public (app only). Oakland's imports fell in 2026, so its congestion is probably lower than LA/LB's.
- CBP exam rate: not published (CBP does not disclose it). From Flexport: an X-ray exam adds 2 to 3 days; an intensive exam adds 5 to 7 days, and in one case 17 (WL-12, dated 2018). An exam rate of 4% is my simulated guess.

**Air:** Cargo iQ's average door-to-door is 132.5 h (5.5 days), and airlines are about 77 to 80% on time (WL-13). This matches `days_typ` of 5 to 5.5. Dimerco expects 1 to 2-day backlogs at Singapore and US gateways into January (WL-14, 30 Nov 2026).

**Border:** Laredo's World Trade Bridge layout causes peak-hour delays, and CBP is extending Saturday truck hours (WL-33, 15 Nov 2026). No border disruption was found for Nov 2026.

**Status checks (as of 3 Dec 2026)**

| Item | Status | Used as |
|---|---|---|
| West Coast port labour | ILWU–PMA master contract runs to 1 Jul 2028 (WL-17). LA/LB watchmen (ILWU Local 26): tentative deal 21 Nov 2026, ratification not confirmed on 3 Dec, contract extended until the vote (WL-15, WL-16) | E09, 5% |
| East/Gulf port labour | ILA–USMX contract runs to 30 Sep 2030 (WL-18) | no event in the window |
| Lunar New Year 2027 | 6 Feb (day 65); China holiday 5–13 Feb (days 64–72); tightest mid-Jan to late Feb (WL-20). Feb 2026 had 125–136 blank sailings, 63% of them transpacific (WL-19). No 2027 blank list published yet | E01 |
| Front-loading | USTR proposed Section 301 duties on 14–16 economies on 25 Nov: comments due 5 Jan (day 33), hearings 25 Jan (day 53), duties Feb 2027 at the earliest (WL-14, WL-15). Imports were up again in late Nov (LA +18.6% over two weeks) | E02, E03 |
| Panama Canal | **Worse than lanes.md says.** November 2026 was the driest month on record, and the Neopanamax draft goes to 49 ft from 27 Dec (day 24), after 50 ft was restored on 9 Nov (WL-21, WL-24). El Niño is expected; Kpler sees Gatun at 80.7 ft in April 2027 (79.9 ft in a drier case), near the 2023 low, when slots fell to 22 a day (WL-22, WL-23) | E04 |
| Red Sea / Suez | Return under way: about two-thirds of Far East–Europe capacity was on Red Sea routings in late Oct (WL-26). Drewry expects about 80% by Feb; Linerlytica expects a full return in Q1 2027 (WL-25). Houthi advances near Bab el-Mandeb are the risk (WL-27). The `lanes.csv` Asia–Europe days are Cape-based (Shanghai–Rotterdam median 42) | E05 (negative days), E06 |
| Hormuz | Effectively closed on 3 Dec (3 transits on 29 Nov against about 85 a day) (WL-28). Bunker +72% against pre-war by 20 Oct (WL-29). None of our lanes passes Hormuz: mostly a cost item | E19 (small) |
| US port fees on Chinese ships | Suspended to 9 Jan 2027 (day 37); no decision yet (WL-30) | E08 |
| Peak season | The 2026 peak ran long (Jul–Nov) with Asian port congestion. Air rates were the highest since 2022 | E13, E14 |
| Government shutdown | The CR runs to 11 Dec 2026 (day 8) (WL-32). 2026 had a 4-day lapse (31 Jan–3 Feb) and a 76-day DHS-only lapse (14 Feb–30 Apr) with no reported customs, port or border delays (WL-31) | E10, small |
| New: typhoons | 2026 had four Shanghai/Ningbo closures (Bavi in Jul, Dolphin and Saudel in Aug, Champi in Oct), with Yangshan berth waits up to 12 days (WL-38 to WL-41) | E11, E12 |
| New: Mexico | Farmer blockades 14 Oct–6 Nov 2025 (incl. Manzanillo and Arco Norte rail); a national blockade 24 Nov 2025; an indefinite truckers' strike from 6 Apr 2026; roadblocks near Manzanillo in early 2026 (WL-34 to WL-36) | E15, E16 |
| New: Taiwan | Justice Mission 2025 drills (29–30 Dec 2025) put zones around Kaohsiung and Keelung (WL-37) | E17, E18 |
| New: North Europe | ver.di strike shut six German ports 17–18 Aug 2026; a Dutch port strike was called for 4 Sep; Rotterdam yards were 75–90% full (WL-42, WL-43) | E07 |
| New: other | SoCal storm flooded I-710 on 1 Dec 2026 (WL-15). A CBP importer-of-record rule starts 5 Jan 2027 (day 33): foreign importers must be CTPAT-validated or use a CTPAT broker (WL-14); no effect if the plant is the importer. LA/LB inland rail backlog (rail dwell 8 to 12 days) matters only for cargo routed by rail from LA/LB, which our lanes are not (WL-45) | E20; notes only |

## 3. Values chosen and why

**Structure.** A lane's days in a world are the base spread (`lane_spread_wl.csv`) plus any named events that hit it (`lane_events_wl.csv`). The base already contains normal 2026-style congestion through a world-level reliability factor. Events are only the named, dated shocks, so nothing is counted twice.

**Base spread: a component Monte Carlo** (4,000 worlds × 100 shipments per group; the script is not part of the project). For ocean:
- origin handling: tri(−2, 0, 2.5) + N(0, 1) days;
- the world's on-time share, q ~ Beta. The mean is 0.53 for the transpacific (West Coast does better than the global 46.6%) and 0.41 to 0.47 elsewhere. The spread covers the 2026 range, 32% to 65%;
- a late vessel's delay: mean 6.0 to 6.8 days at mean q, longer when q is low. This matches 2026: 5.3 days at 62.6% on time and 7.3 days at 32.3% (Asia, Aug);
- a roll or blank sailing: 5 to 15% chance, +7 days (+14 for 10% of rolls);
- a missed transshipment: 3 to 15% chance, +7 days (+4.5 intra-Asia, where sailings are more frequent);
- an exam: 4% chance (8% Mexico), +2 to 3 days (X-ray) or +5 to 15 days (intensive);
- destination dwell: Gamma, with the world's congestion shift.

Air, truck and rail use the same approach with their own terms (each row's note lists them).

**Results, base world (offset from `days_typ`, days)**

| Group (lanes) | P10 | P50 | P90 | P99 | `days_typ` is | `days_bad` is |
|---|---|---|---|---|---|---|
| TP_EB: CN/JP/KR/TW→US ocean (4) | −1.4 | +3.4 | +12.3 | +23.0 | P21 | P91–93 |
| ASROW_US: SEA/ROW→US ocean (2) | −0.9 | +5.2 | +15.0 | +26.8 | P16 | P86–89 |
| EU_US_PAN: EU↔US ocean via Panama (2) | −1.4 | +3.9 | +13.2 | +24.2 | P19 | P90–95 |
| TP_WB: US→Asia/ROW ocean (6) | −1.3 | +3.3 | +12.1 | +22.8 | P20 | P92 |
| MX_OCEAN: ocean to/from Mexico (15) | −1.0 | +5.5 | +15.5 | +27.0 | P15 | P84–93 |
| AS_EU: Asia/ROW↔EU ocean (12) | −1.4 | +4.3 | +13.8 | +24.7 | P19 | P88–91 |
| INTRA_AP: short-sea Asia-Pacific (30) | −1.1 | +3.2 | +9.4 | +16.6 | P19 | P92–97 |
| AIR_US: air into the US (7) | −1.2 | +0.1 | +2.0 | +4.5 | P46 | above P99 |
| AIR_OTHER (64) | −1.3 | 0.0 | +1.8 | +4.2 | P52 | P99 or above |
| US_TRUCK (1) | −0.7 | −0.1 | +0.6 | +1.8 | P55 | P99 |
| MX_US_TRUCK / US_MX_TRUCK (2) | −1.1 / −0.8 | −0.1 / 0.0 | +1.3 / +1.2 | +3.1 / +2.6 | P53 / P49 | P99 |
| MX_RAIL (2; scaled by √(typ/8)) | −2.2 | −0.1 | +2.9 | +7.0 | P53 | P97–99 |
| Other trucks (10) | −1.0 to −0.4 | 0.0 | +0.5 to +1.7 | +1.3 to +3.7 | P47–53 | P98–100 |

**What this says**
- **Ocean `days_typ` is optimistic: about P15 to P21, not the median.** The median ocean shipment takes 3 to 5.5 days longer. This is not an artifact of the model. `days_typ` is built on planned schedules (WL-8), and with 47 to 53% of vessels on time and late ones about 6.3 days late, the average vessel arrives about 3 to 3.5 days behind schedule. Portcast measured actual-minus-planned gaps of +3 to +5 days on most lanes (WL-6). If the coordinator prefers `days_typ` to stay "typical", the P50 column is the better middle value.
- **Ocean `days_bad` is about the P90 (P84–97) of a normal world.** With the events added, for a Jan–Feb 2027 departure it is about the P76–86 (table below).
- **Air and truck `days_bad` sit at P99 or beyond:** generous for a normal world. With events, Mexico truck `days_bad` drops to about the P88 (blockades).
- **Shape:** right-skewed everywhere. Each row's note gives a shifted-lognormal fit to P10/P50/P90: days = shift + exp(μ + σZ). For ocean this fit overstates P99 by about 1.5 to 2 days; for truck it understates it by about 0.5. It is fine for sampling.

**All-in (base + events) for a few lanes, by departure day.** Supplier lead times: P10 4 weeks, median 10 weeks, P90 26 weeks, so day 28, 70 and 182 are typical departures.

| Lane | Departure day | P50 | P90 | P99 | `days_bad` is |
|---|---|---|---|---|---|
| CN→US ocean (typ 33.5, bad 47.5) | 28 / 70 / 182 | +6.3 / +7.4 / +4.1 | +16.8 / +17.3 / +13.1 | +28 / +28 / +24 | P84 / P82 / P92 |
| SEA→US ocean | 28 / 70 / 182 | +8.0 / +9.0 / +5.9 | +19.3 / +19.9 / +15.8 | +31 / +32 / +28 | P78 / P76 / P87 |
| EU→US ocean (Panama) | 28 / 70 / 182 | +7.8 / +8.3 / +5.6 | +18.7 / +19.4 / +15.1 | +30 / +31 / +26 | P86 / P85 / P93 |
| CN→EU ocean (Suez return) | 28 / 70 / 182 | +0.5 / +3.8 / +1.1 | +11.2 / +15.7 / +12.0 | +23 / +28 / +24 | P95 / P88 / P94 |
| CN→US air | 28 / 70 | +0.8 / +0.2 | +3.1 / +2.3 | +5.6 / +4.7 | above P99 |
| MX→US truck | 28 / 182 | +0.6 / +0.4 | +3.9 / +3.6 | +7.3 / +6.9 | P88 / P89 |

**Events (`lane_events_wl.csv`).** The `prob` column is the chance, per world, that a shipment on the listed lanes moving inside the window is hit. Each event is one Bernoulli per world, shared by every listed lane. If hit, add triangular(low, mode, high) days. The windows are by departure day.

The largest events:

| Event | Lanes | Window | Prob | Added days (low, mode, high) |
|---|---|---|---|---|
| E01 LNY blank sailings | Asia ocean | days 60–95 | 0.40 | 3, 7, 10 |
| E02 front-loading rolls | Asia→US ocean | days 14–63 | 0.30 | 2, 7, 14 |
| E04 Panama drought | EU↔US ocean | days 24–180 | 0.35 | 2, 5, 14 |
| **E05 Suez return** | Asia↔EU ocean | whole year | 0.65 | **−10, −8, −6** |
| E06 re-diversion (only with E05) | Asia↔EU ocean | days 30–365 | 0.10 | 3, 10, 16 |
| E11 typhoons | NE Asia ocean | days 210–332 | 0.35 | 1, 3, 10 |
| E15 Mexico blockades | Mexico truck, rail and ocean | whole year | 0.15 | 0.5, 2, 7 |
| E18 Taiwan quarantine | Taiwan lanes | whole year | 0.02 | 7, 21, 60 |

The rest are small: port fees, a West Coast stoppage, a shutdown, an air ATC outage, fuel and slow steaming, a winter storm, a border slowdown, Taiwan drills, the China–Vietnam border, peak season, and typhoon effects on air.

## 4. How things move together

**Common share** is the part of a lane's base variance that comes from world-level factors (reliability, roll pressure, port dwell, border queue, rail network). Every shipment on the group's lanes shares it.

| Mode | Common share (base) | With events | Reasoning |
|---|---|---|---|
| Ocean | 0.20 (intra-Asia 0.15) | 0.40–0.45 for Jan–Mar departures to the US; about 0.2 mid-year; 0.45–0.55 Asia–Europe (Suez) | Whether a given vessel is late, a given box is rolled or examined, or origin trucking runs late is shipment-specific. Congestion, the month's reliability and the gateway dwell level are common. The MC gives 0.15–0.19 with a latent vessel-lateness correlation of 0.35 |
| Air | 0.15 into the US, 0.10 other | 0.2–0.4 | Offloads bunch in capacity squeezes (common); customs and document holds and missed connections are shipment-specific |
| US truck | 0.15 | — | Weather and traffic are common; appointment misses and breakdowns are not. Storms are E20 |
| Mexico truck | 0.20 | about 0.8 | Border queues are common, and blockades and border slowdowns dominate the variance |
| Mexico rail | 0.40 | — | Rail network congestion hits every car |

**Sampling recipe (proposed).** Use a Gaussian copula on the base spread:
- u_l = Φ(√c_g · F_g + √(1−c_g) · ε_l), then days = quantile_l(u_l), from the row's lognormal fit;
- F_g is the group factor and c_g the common share;
- group factors are correlated: 0.7 among TP_EB, ASROW_US and TP_WB (same trade and gateway); 0.5 among other ocean groups (global reliability, bunker); 0.5 between the two air groups; 0.2 between ocean and air (ocean trouble tightens air space); 0.6 among Mexico truck and rail (same border); 0.3 between US truck and Mexico→US truck (weather); 0 otherwise.

Same-origin co-movement (CN→US and CN→MX) comes mainly from the origin events E01, E11 and E17/E18, plus the 0.5 group link.

**For P-017 item 2 (what can be bought back):** the common, known-before-sailing parts are blank and rolled sailings, origin port closures, strikes, Panama, Suez routing and border blockades. Vessel lateness at sea, exams and dwell become known only on the way.

## 5. Open issues and confidence

- **Confidence:** medium on the ocean middle and P90 (anchored on 2026 GLP, Portcast and PMSA). Low on the P99 tails, all the probabilities, and the common shares (simulated). Low on air, truck and rail spreads (few dated sources).
- **Transpacific-only reliability** is paywalled. I assumed the transpacific runs about 6 points better than global (q mean 0.53).
- **Oakland dwell is unknown.** The LA/LB figures stand in for it.
- **CBP exam rate is not public.** 4% is a guess; GAO PDFs were not opened.
- **Panama odds** depend on the El Niño strength and the ACP's January–March decisions. Re-check in early January.
- **Suez (E05) lowers Asia–Europe days.** If the coordinator rebases `days_typ` to Suez routing, drop E05 and keep E06 as the reversal risk.
- **Events are timed by departure day.** A plan whose shipments move later or earlier than days 28–182 gets different exposure. Event windows assume transits near the window; a precise merge could test overlap of [departure, arrival] with the window.
- **Not researched (budget):** China–Vietnam border data (E21 is a pure guess); US rail intermodal; IATA Cargo iQ 2026 figures; PMSA official releases.
