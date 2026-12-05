# Research round 2, track `ln`: lanes, import fees, tariff updates (refs LN-n)

Research date: 2026-12-02. Brief: `data/network/staging/research3/BRIEF.md`. This builds on round 1: `docs/research/network/lanes.md` (LA-n), `docs/research/pass1-data/tariffs.md` (TA-n) and R-009 in `docs/research-log.md`. It does not repeat them.

## Scope

**Tasks:**
1. Lane-specific times and rates for the 157 rows of `data/network/lanes.csv`, with priority on lanes into the US.
2. Check the R-009 import fees for fiscal 2027.
3. Check `inputs/tariffs.csv` for pending rows and for changes between 10 Nov and 2 Dec 2026.

**Output files** (all in `data/network/staging/research3/`):

| File | Rows | Content |
|---|---|---|
| `lanes_ln.csv` | 509 | Changes and labels: 19 transit times, 23 costs, 7 new LCL rates, 18 note appends, and a `data_kind_cost` and `data_kind_time` label for every lane (314) |
| `import_costs_ln.csv` | 13 | One row per fee item |
| `tariff_changes_ln.csv` | 19 | 13 proposed `new_row`s (S301-EC) and 6 checks or status changes |
| `sources_ln.csv` | 47 | LN-1 to LN-47 |
| `blocked_ln.csv` | 7 | |

**Budget.** About 60 searches and fetches. The shared web-search limit ran out partway through. The gaps that remained were LCL tariffs, air minimum charges, JP/KR/TW air rates, Mexico cross-border fees and Oakland drayage. Each is filled with a labelled guess. Known URLs (Federal Register, eCFR, SchedulesMCP, DAT) were still fetched directly.

**Logs.** This track was told to write only `_ln` files and this notes file, so I did not add entries to `docs/research-log.md` or `docs/decision-log.md`. The main session should log the items marked **(log)** below.

## Conventions

- **Currency.** All values are in USD. KRW is used only for one cross-check: about 1,340 KRW per US$, implied by Yonhap's "9.37m won ≈ $7,000" (LN-19).
- **Units.** Kept the file's conventions:
  - 10,000 kg per FEU or per truckload, so `usd_per_kg` = cost ÷ 10,000.
  - Door-to-door time = port-to-port + 9.5 days typical, or + 22.5 days bad.
  - When I changed `days_port`, I recomputed `days_typ` and `days_bad` with the row's existing offsets and labelled them `derived`.
- **Transit times.** These are SchedulesMCP medians over all tracked sailings, data as of 2 Dec 2026 (LN-24 to LN-47). The median includes transshipment loops, matching round 1. The direct-service time is in the note wherever it differs a lot.
- **Rate dates.**
  - Transpacific rates are on the file's 1 Dec basis (FBX01 $7,462/FEU).
  - KCCI values for other trades are from 16 Nov. They were not rolled forward, because no non-transpacific index for 1 Dec was found.
- **Truck rates.** DAT spot van linehaul for the week ending 27 Nov 2026 (LN-22), plus the DAT fuel surcharge of $0.83/mile (LA-25). The US→US lane uses the Great Lakes rate: $2.61 + $0.83 = $3.44/mile × 2,265 miles. That week includes Thanksgiving. DAT's 35-day forecast of $2.52 national (above the week's $2.40) means rates are firming, so I made no holiday adjustment.
- **LCL** (new field `lcl_usd_per_cbm`): the lane's FCL rate ÷ 17.5 m³, the midpoint of the 15–20 m³ break-even rule in lanes.md. Charged per W/M (1 m³ or 1,000 kg). Labelled `simulated`.
- **Minimum charges** are in notes only, because they are a held-back factor:
  - LCL: 1 m³ W/M plus $150–350 in CFS and documentation fees per shipment.
  - Air: $75–150 airline minimum plus $100–250 forwarder fees. Chargeable weight = max(kg, cm³ ÷ 6,000).
  - Mexico: border transfer (drayage) $150–400 plus agente aduanal $100–250. LTL minimum $150–300.
  - All of these are `simulated`; no 2026 source was found.
- **Labels (D-031), per lane in `data_kind_cost` and `data_kind_time`:**
  - An index read for a lane inside its port basket is `sourced`.
  - Scaled, ratio or reverse-direction proxies are `derived`.
  - A US truck rate applied to foreign trucking, the 0.75 rail-to-truck ratio, and expert offsets only are `simulated`.

## Findings

### Lanes into the US (Bay Area destination)

| Origin | Mode | days_port | Door typ / bad (d) | $/FEU or $/kg | Change this round |
|---|---|---|---|---|---|
| CN | ocean | 24 | 33.5 / 47.5 | $7,462 ($0.746/kg) | None. Cross-checks: Xeneta FE→USWC $8,360 (13 Nov, LN-20); WCI Shanghai–LA $6,437 (26 Nov, LA-4) |
| KR | ocean | **22** (was 18.9) | 31.5 / 44.5 | **$7,241** (was $7,462) | Busan–Oakland median (LN-24). KCCI Busan→USWC $8,210 on 16 Nov = 0.970 × FBX01 that week, rolled to 1 Dec (LN-18) |
| JP | ocean | 18 | 27.5 / 41.5 | $7,462 | None. No Japan-origin rate found; the KCCI ratio suggests FBX01 is within about 5% |
| TW | ocean | **32** (was 21.5) | 41.5 / 54.5 | $7,462 | Kaohsiung–Oakland median, only 32% direct (LN-25). See reality checks |
| SEA | ocean | 30.5 | 39 / 53.5 | $7,462 | None. No Singapore or HCMC→Oakland schedule page exists |
| EU | ocean | 31.5 | 40.5 / 57.5 | $6,138 | None. No EU→USWC rate found |
| ROW | ocean | 37 | 46.5 / 59.5 | $2,432 | None |
| all inbound ocean | LCL | — | — | CN/JP/TW/SEA $426/m³, KR $414, EU $351, ROW $139 | New field, `simulated` |
| CN | air | — | 5.5 / 12 | $10.75/kg | None (Freightos, LA-2) |
| SEA | air | — | 5.5 / 12 | $8.44/kg | None |
| JP, KR, TW | air | — | 5.5 / 12 | $9.60/kg | None. This is the midpoint of Freightos China–US and SE Asia–US. TAC says Seoul and Taipei rates are rising on AI-server demand but gives no $/kg (LA-11) |
| EU | air | — | 5 / 10.5 | **$3.74/kg** (was $3.56) | Freightos N. Europe–N. America $3.56 plus the announced +5% for 1 Dec |
| US | truck | — | 5 / 7 | **$7,792** (was $7,300) | DAT, week ending 27 Nov |
| MX | truck | — | 5.5 / 9 | **$5,683** (was $5,908) | Laredo→Bay Area about 1,850 miles at DAT South Central $1.98 + $0.83 fuel surcharge, plus Monterrey→Laredo at the DAT national rate; border fees in notes |
| MX | rail | — | 10.5 / 18 | **$4,262** (was $4,431) | 0.75 × truck, `simulated` |

### Lanes out of the US and between foreign regions

- **Out of Oakland:**
  - US→CN 24 d (was 19.1).
  - US→KR 14 d (was 17.9).
  - US→TW 20 d (was 20.5).
  - US→JP 24 d (was 16.8). Only 36% of sailings are direct; direct Yang Ming and CMA CGM services take 12–13 d.
- **Intra-Asia times:**
  - KR↔SEA 14 d each way (was 8.5).
  - TW→SEA 10 d.
  - SEA→TW 6 d.
  - SEA→CN 8 d.
- **Asia–Europe times are longer, mostly because of the Cape routing:**
  - KR→EU 55 d and EU→KR 54 d (were 42).
  - TW→EU 46 d and EU→TW 49 d.
  - JP→EU 49 d and EU→JP 59 d.
  - SEA→EU 36 d.
- **Mexico:** MX→CN 36 d (was 22.4). Maersk (19 d) and RCL (21 d) run fast direct services.
- **KCCI costs from Busan, 16 Nov:**
  - Sourced, medium: KR→EU $3,519, KR→SEA $1,686, KR→JP $217, KR→CN $52, KR→ROW $4,847 (Oceania).
  - Derived, by scaling KCCI or FBX01: KR→MX $5,299; CN/JP/TW/SEA→MX $5,461 (KCCI LatAm WC ÷ Busan–USWC = 0.732 × FBX01); CN/JP/TW→SEA $1,686; CN/JP/TW→ROW $4,847.

### Import fees (fiscal 2027): no value changes

| Item | Value | Status |
|---|---|---|
| MPF | 0.3464%, minimum $34.58, cap $670.86 | Confirmed against the primary notice, CBP Dec. 26-14, 91 FR 48398 (LN-1). R-009 had cited a secondary source |
| MPF informal entry | $2.77 automated ($8.30 manual) | New row; it matters now that de minimis is gone |
| HMF | 0.125%, ocean only | Confirmed in 19 CFR 24.24 (LN-2) |
| Broker | $275 per entry | Midpoint of $150–400 (LN-3) |
| Single-entry bond | 0.75%, minimum $50 | Sourced (LN-3) |
| Continuous bond | $750/yr | Sourced, midpoint (LN-3) |
| Drayage | $1,000 per container | `simulated`, kept |
| Insurance | 0.5% | `simulated`, kept |
| In-transit carrying cost | 15%/yr | `simulated`. Anchor: effective fed funds rate 3.88% in Nov 2026 (LN-4) |
| De minimis threshold | $0 | Suspended for all modes since 24 Jun 2026 (LN-5). New row. Every pilot shipment pays duty and an entry fee **(log)** |

### Tariffs

1. **New: Section 301 "structural excess capacity" proposals (S301-EC)** **(log)**.
   - **Status:** USTR filed 14 notices for public inspection on 2 Dec 2026; they publish 3 Dec (LN-7 to LN-17). Comments are due 5 Jan 2027 and hearings start 25 Jan 2027. No effective date is set, so every proposed row is `use=pending`.
   - **Proposed rates (USTR's "up to" rates):**

     | Origin | Proposed | Basis | Today (S301-FL) |
     |---|---|---|---|
     | JP, KR, TW, CH | 15% | all-in (net of MFN and existing 301) | JP, KR, CH 12.5%; TW 10% |
     | EU | 15% | all-in; would end 1 Dec 2028 | 10% |
     | VN | 35% | net of 301, MFN on top | 12.5% |
     | TH | 18% | net of 301, MFN on top | 12.5% |
     | SG | 20% | net of 301, MFN on top | 12.5% |
     | MY | 18% | net of 301, MFN on top | 10% |
     | IN | 25% | net of 301, MFN on top | 10% |
     | CN | 20% (Annex A 10%) | net of the forced-labor 301 only; stacks on MFN and Section 301 Lists 1–3 | 12.5% |

   - **Alternative rates** if talks fail: 20–40%. Lower rates if a reciprocal trade deal is reached: VN 20%, SG 10%, IN 17%.
   - **Exemptions** (every notice except China):
     - Section 232 articles: AL-ALLOY, ESTEEL, GEAR-STEEL, STRUCT, FRAME, and HARNESS/CABLE/WHEEL when under Section 232.
     - Semiconductors: CHIP, POWER-SEMI, IMG-SENSOR.
     - Annex lines with no scope limit: SOC/COMPUTE and MAGNET.
   - **Annex lines that do not exempt our parts.** Our motor, gearbox and battery lines appear in the Annex only for civil-aircraft use, so they are covered.
   - **Biggest moves for the model:**
     - Vietnam goes from +12.5% to +35% on 25 parts.
     - India PCBA goes from 10% to 25%.
     - China: +7.5 points on the 28 parts covered by the forced-labor 301, and +10% on SOC, chips and magnets.
   - Freightos reads the "net of" wording the same way: the higher of S301-EC and S301-FL applies, not both (LA-2).
2. **The pending S301-CN semiconductor increase (23 Jun 2027) is still unannounced.** The row stays `pending`.
3. **No other changes from 10 Nov to 2 Dec 2026** (LN-6):
   - No new proclamations.
   - No Section 232 robotics rate. Proclamation 11077's update is due about 26 Apr 2027.
   - No new AD/CVD orders on our parts.
   - The S301-BR modification (91 FR 77282) covers only sugar and aircraft, so no change for BATT-PACK.
   - The 178 China exclusions still end 9 Jan 2027.
   - Mexico and Norway were investigated, but no proposal has been published yet. Watch item.

## Reality checks

- **Transpacific spread.** On roughly the same dates the indices range from WCI Shanghai–LA $6,437 (26 Nov) to Xeneta FE→USWC $8,360 (13 Nov) and FBX01 $7,462 (1 Dec).
  - Most of the gap is timing: WCI fell 13% in two weeks.
  - KCCI Busan and FBX01 agree within 3% for the same week.
  - Korea Customs' October average (about $7,000) is consistent with both.
  - FBX01 stays the point value.
- **KR→CN $52 and KR→JP $217 per FEU look too good. They are base ocean freight only.** Short-sea base freight is near zero; terminal handling, BAF and documentation usually add several hundred dollars per container. These lanes will look almost free in the model, at about $0.005/kg. If the main session wants door costs, add a local-charges allowance of about $300–600 per FEU (my guess, `simulated`, not in the file).
- **The old intra-Asia per-nautical-mile estimates were too low.** KR→SEA was $633 and is $1,686 on KCCI. KR→ROW was $1,140 and is $4,847 on KCCI Oceania.
  - CN/JP/TW→SEA and →ROW now copy the KCCI ratios. These copies are `derived`, `estimate`: Shanghai or Kaohsiung to Singapore is probably cheaper than Busan to Singapore.
  - ROW as a destination is a mixed bag (Israel, Brazil, India, Canada, Australia). KCCI Oceania stands in for it, so treat ROW destination costs as rough.
- **TW→US at 32 days is a median artifact more than a real lead time.** Only 32% of Kaohsiung–Oakland sailings are direct.
  - Direct Yang Ming and Evergreen services take 20–24 days.
  - Discharging at LA (median 22 days, LN-27) and trucking north for about 1 day gives about 23 days.
  - With 32 days, the model will rank Taiwan behind China (24) on lead time. A shipper who books direct would not see that.
  - US→JP at 24 days (direct 12–13) is the same issue. Main session to decide: median or direct **(log)**.
- **The CN Section 232 stack, my reading.** The China notice lists no Section 232 exemption, and the metal lines are in neither Annex. As written, CN STRUCT would be 2.5% MFN + 25% (Section 301 Lists 1–3) + 50% (Section 232) + 20% (S301-EC) = 97.5%.
  - That row is `derived`, `estimate`, because the notice does not say this explicitly.
  - CN chips would be 50% (Section 301) + 10% (S301-EC) = 60%.
- **Vietnam at 35% (proposed).** It would become the costliest non-China origin for 25 parts, ahead of India at 25%. This could flip SEA site choices. It is a scenario, not a base case.
- **DAT holiday week.** Covered under Conventions: no adjustment made.

## Couldn't access

See `blocked_ln.csv` (7 rows):
- **Public-inspection PDFs of the China and Japan notices (priority 1).** I read the raw text, which loses the Annex table columns.
  - The scope of 9031.80.80 (ENCODER, TORQUE-SENS, FT-SENS, TACTILE) could not be aligned. I assumed it is Aircraft-only (covered).
  - If it is in fact unlimited, those four parts are exempt from S301-EC in every non-China origin.
- **Not reached:**
  - container-news KCCI: HTTP 403. I wanted the 23 and 30 Nov values.
  - Xeneta 27 Nov update: HTTP 404.
  - TAC December page: HTTP 404, probably not yet published.
- **Snippet-only sources, to confirm:** AJOT Xeneta (LN-20) and logi-today JMC (LN-21).

## Open gaps

- **LCL ocean tariffs into Oakland.** Current values are FCL ÷ 17.5, `simulated`. The LCL minimums and CFS fees are guesses too.
- **Air.**
  - JP, KR and TW→US $/kg: there is no lane index, so $9.60 is still the midpoint of the China and SE Asia indices.
  - Air minimum charges and forwarder fees are guesses.
  - Air transit times are expert offsets (`simulated`).
- **EU→US ocean.** No rate and no schedule for Rotterdam→Oakland. The SchedulesMCP page does not exist.
- **SEA→US ocean.** No Singapore- or HCMC-specific rate and no schedule.
- **Mexico cross-border.** Border transfer, customs broker and the Mexican truck leg are all simulated. Rail has no source; it is 0.75 × truck.
- **Oakland drayage.** Still $1,000, `simulated`.
- **S301-EC.**
  - The 9031.80.80 scope (above).
  - The Indonesia, Cambodia and Bangladesh notices were not read; there are no sites of ours there.
  - Mexico and Norway proposals are still to come.
  - Final rates are not expected before February 2027.

## Coverage

Counts of rows by `data_kind`. Label rows (`data_kind_cost`, `data_kind_time`) give the state of each of the 157 lanes after this round.

| File / field | sourced | derived | simulated | Total |
|---|---|---|---|---|
| lanes: `days_port` | 19 | 0 | 0 | 19 |
| lanes: `days_typ`, `days_bad` | 0 | 38 | 0 | 38 |
| lanes: `cost` | 5 | 16 | 2 | 23 |
| lanes: `cost_low`, `cost_high` | 10 | 30 | 4 | 44 |
| lanes: `usd_per_kg`, `rate_date` | 10 | 32 | 4 | 46 |
| lanes: `lcl_usd_per_cbm` (new) | 0 | 0 | 7 | 7 |
| lanes: `notes_append` | 1 | 1 | 16 | 18 |
| lanes: **label `data_kind_cost`** (157 lanes) | 26 | 119 | 12 | 157 |
| lanes: **label `data_kind_time`** (157 lanes) | 25 | 56 | 76 | 157 |
| import costs (13 items) | 10 | 0 | 3 | 13 |
| tariff changes | 18 | 1 | 0 | 19 |

Of the 76 `simulated` `data_kind_time` rows, 71 are air lanes, which use only the lanes.md door-to-door offsets. The other 5 are ocean lanes with no schedule data.
