# Shipping lanes: transit time and freight cost by mode

Research date: 2026-12-02. Scope: time and freight cost only. Tariffs, customs fees, insurance and drayage fees are covered in other files.

## How to read this file

- **Port-to-port (P2P)** days for ocean come mainly from carrier schedules collected by SchedulesMCP (data dated 2 Dec 2026; the sailings it covers run July to October 2026). "Median" is the middle of all tracked sailings on the lane, across carriers. "Fastest" is the fastest carrier's median. Many lanes mix direct and transshipment sailings, which pulls the median up.
- **(E)** marks my own estimate. It is not a published number. The method is given in the notes below the table.
- **Not found** means I looked and did not find a usable 2026 figure.
- **The ocean rates are spot rates.** They are not contract rates, and they cover base freight plus the usual carrier surcharges. They do not include destination charges, customs or drayage.
- Main rate dates: Drewry WCI, 26 Nov 2026. Freightos FBX and the Freightos Air Index, 25 Nov and 1 Dec 2026. DAT trucking, October and the week of 7 to 13 Nov 2026.

### Door-to-door method (E)

- **Ocean FCL into the Bay Area.** Door-to-door = P2P + 7 to 12 days.
  - Origin: trucking to the port, export clearance, and waiting for a weekly sailing take 4 to 7 days.
  - Destination: discharge to out-gate takes 2 to 4 days. Import customs usually clears in parallel when the ISF and entry are filed early. Truck to a Bay Area site takes about 1 day.
  - **Bad case** = P2P + about 20 to 25 days. That covers a late vessel (+6 to 7 days, the 2026 average delay; see Reliability), being rolled to the next weekly sailing or hit by a blank sailing (+7 days), and a customs exam or terminal congestion (+5 to 10 days).
- **Ocean LCL.** Add 5 to 7 days to FCL for consolidation and deconsolidation at a freight station (E).
- **Air.** Airport to airport takes 1 to 3 days, including connections (E). Door-to-door is 4 to 7 days typical and 10 to 14 days in a bad case, such as peak-season offloads or customs holds (E).
- **Truck.** A solo driver covers about 500 miles a day under hours-of-service limits; a team covers about 1,000 (E). Add 0.5 to 2 days for a Mexico border crossing (E).

### Truck cost method (E)

Cost = road miles × per-mile rate. The rate is DAT regional outbound dry-van spot linehaul for the week ending 13 Nov 2026, plus DAT's average fuel surcharge of $0.83/mile for October 2026. The national all-in van spot rate ($3.05 to $3.11/mile) is used as a cross-check.

- Regional linehaul: South Central (Texas) $1.91; Great Lakes $2.54; Upper Atlantic $2.17; California $2.81.
- So the all-in rate is roughly $2.74 (Texas), $3.37 (Great Lakes), $3.00 (Northeast) and $3.64 (California).
- Mileages are my approximations.

---

## 1. Main table

### 1a. Into the Bay Area

| Origin | Destination | Mode | Port-to-port days | Door-to-door days (typical / bad case) | Cost (US$, unit, date) | Source |
|---|---|---|---|---|---|---|
| Shanghai | Oakland | Ocean FCL | Median 24; fastest carrier 22 (Yang Ming); CMA CGM sailings 19–23; MSC 41 (transshipment) | 31–36 / 45–50 (E) | Shanghai–Los Angeles $6,437/FEU (WCI, 26 Nov 2026). FBX01 Asia–USWC about $7,100–7,500/FEU (1 Dec 2026). Oakland is assumed to be a USWC base port at the same rate (E; check with carriers). | [SMCP Shanghai–Oakland](https://schedulesmcp.com/lanes/shanghai-to-oakland); [Drewry WCI](https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry); [Freightos 1 Dec](https://www.freightos.com/freight-resources/new-tariffs-could-spur-more-frontloading-december-1-2026-update/) |
| Shanghai | Bay Area via LA/LB + truck | Ocean FCL + truck | Shanghai–LA median 15 (fastest 14) + truck LA→Bay Area about 1 day | 23–28 / 38–42 (E) | $6,437/FEU (WCI Shanghai–LA, 26 Nov 2026) + truck about $1,200–1,400/load (E) | [SMCP Shanghai–LA](https://schedulesmcp.com/lanes/shanghai-to-los-angeles); WCI; DAT |
| Shenzhen/Yantian | Oakland | Ocean FCL | Median 24 (77% direct); carrier medians 24–25 | 31–36 / 45–50 (E) | FBX01 about $7,100–7,500/FEU (1 Dec 2026); South China is covered by the same index | [SMCP Shenzhen–Oakland](https://schedulesmcp.com/lanes/shenzhen-to-oakland); Freightos |
| Ningbo | Oakland | Ocean FCL | Median 26; fastest 23 (CMA CGM); MSC outlier 96 (4 sailings) | 33–38 / 48–52 (E) | FBX01 about $7,100–7,500/FEU (1 Dec 2026) | [SMCP Ningbo–Oakland](https://schedulesmcp.com/lanes/ningbo-to-oakland) |
| China (any of the above) | Oakland | Ocean LCL | Same as FCL | FCL + 5–7 (E) | **Not found.** (E): about $350–500/m³ ocean only, from FBX01 ÷ 15–20 m³ (a common LCL-to-FCL break-even), plus freight-station fees. Low confidence. | — |
| Shanghai PVG / Shenzhen SZX / Hong Kong HKG | SFO / OAK | Air | 1–3 (E) | 4–7 / 10–14 (E) | China–N. America $8.40/kg (week to 25 Nov 2026), then +28% to **$10.75/kg** China–US (1 Dec 2026, highest since May 2022). HKG–USWC spot HK$56.99/kg ≈ US$7.3/kg (30 Oct 2026; my conversion at ~7.8 HKD/USD). | [Freightos 25 Nov](https://www.freightos.com/freight-resources/transpac-ocean-rates-finally-ease-us-tariff-announcement-coming-but-new-duties-could-be-months-away-november-25-2026-update/); Freightos 1 Dec; [TAC 5 Nov](https://www.tacindex.com/air-freight-rates-costs-latest-november-2026) |
| Tokyo | Oakland | Ocean FCL | Median 18 (100% direct); 18–19 by carrier | 25–30 / 40–43 (E) | **Not found** for Japan. Proxy: FBX01 East Asia–USWC about $7,100–7,500/FEU (1 Dec 2026). Likely an upper bound, since FBX01 is mostly China. | [SMCP Tokyo–Oakland](https://schedulesmcp.com/lanes/tokyo-to-oakland) |
| Yokohama | Oakland | Ocean FCL | Median 21; fastest 17 (CMA CGM); 71% transshipment | 26–33 / 42–46 (E) | Not found (proxy as for Tokyo) | [SMCP Yokohama–Oakland](https://schedulesmcp.com/lanes/yokohama-to-oakland) |
| Nagoya | Oakland | Ocean FCL | Median 20 (100% direct); 19–20 by carrier | 27–32 / 42–45 (E) | Not found (proxy as for Tokyo) | [SMCP Nagoya–Oakland](https://schedulesmcp.com/lanes/nagoya-aichi-to-oakland) |
| Osaka/Kobe | Oakland | Ocean FCL | Not on SchedulesMCP. (E) about 20–23: the PS1 loop calls Kobe–Nagoya–Tokyo–LA/LB–Oakland, and Kobe is the first call. | 28–35 / 43–48 (E) | Not found | [Port of Oakland services, May 2026](https://www.oaklandseaport.com/wp-content/uploads/2026/04/Port-of-Oakland-Ocean-Carrier-Services-updated-Apr-29-2026.pdf) |
| Japan (NRT / KIX / NGO) | SFO | Air | 1–2 (E) | 4–7 / 10–14 (E) | **Not found** for Japan–US per kg | — |
| Rotterdam / Hamburg / Antwerp | Oakland | Ocean FCL, all-water via Panama | Not found in schedules. (E) about 28–35. Services: Premier Alliance AL5 (Southampton–Le Havre–Hamburg–Antwerp–Miami–Cartagena–Panama–LA/LB–Oakland) and MSC California Express from the Mediterranean. | 36–45 / 55–60 (E) | **Not found** (North Europe–USWC) | Port of Oakland services, May 2026 |
| Rotterdam | Bay Area via New York/New Jersey + rail or truck | Ocean FCL + land bridge | Rotterdam–New York median 15 (Evergreen 13) + rail 5–7 or truck 5–6 across the US (E) | 27–32 / 40–45 (E) | Ocean **not found** (the WCI Rotterdam–New York figure is in a chart only). Truck NJ→Bay Area about $8,700–9,000/load (E). | [SMCP Rotterdam–New York](https://schedulesmcp.com/lanes/rotterdam-to-new-york); DAT |
| Frankfurt FRA | SFO | Air | 1–2 (E) | 4–6 / 9–12 (E) | N. Europe–N. America **$3.56/kg** (week to 25 Nov 2026, highest since June 2022). +5% on 1 Dec 2026 (≈$3.7/kg, my calculation). | Freightos 25 Nov, 1 Dec |
| Ho Chi Minh City (Cai Mep) | Oakland | Ocean FCL | To LA: median 22, fastest 22 (65% direct). To Oakland (E): 25–27; Oakland is usually the second US call, 2–5 days after LA/LB. | 32–38 / 47–52 (E) | **Not found** for SE Asia–USWC. FBX01 covers China/East Asia only. | [SMCP HCMC–LA](https://schedulesmcp.com/lanes/ho-chi-minh-city-to-los-angeles); Port of Oakland services |
| Hai Phong | Oakland | Ocean FCL | To LA: median 25, fastest 22 (43% direct). To Oakland (E): 26–30. The MSC Sentosa and PS7 loops call Haiphong and Oakland. | 33–40 / 48–54 (E) | Not found | [SMCP Haiphong–LA](https://schedulesmcp.com/lanes/haiphong-to-los-angeles) |
| Laem Chabang (Bangkok) | Oakland | Ocean FCL | To LA: median 27, fastest 23 (ZIM), slowest 34 (32% direct). To Oakland (E): 27–31. | 34–41 / 50–55 (E) | Not found | [SMCP Laem Chabang–LA](https://schedulesmcp.com/lanes/laem-chabang-to-los-angeles) |
| Port Klang / Penang | Oakland | Ocean FCL | Port Klang–LA: median 32, fastest 30 (listed 100% transshipment). Oakland's list does show Port Klang on direct loops. To Oakland (E): 30–36. Penang: not found; (E) add a 2–5 day feeder to Port Klang or Singapore. | 38–46 / 53–60 (E) | Not found | [SMCP Port Klang–LA](https://schedulesmcp.com/lanes/port-klang-to-los-angeles) |
| Singapore | Oakland | Ocean FCL | To LA: median 31, fastest 25 (Yang Ming, ONE), 21% direct. To Oakland (E): 27–34. | 35–43 / 50–57 (E) | Not found | [SMCP Singapore–LA](https://schedulesmcp.com/lanes/singapore-to-los-angeles) |
| SE Asia (SGN / HAN / BKK / KUL / PEN / SIN) | SFO | Air | 1–3 (E) | 4–7 / 10–14 (E) | SE Asia–N. America about $8.00/kg (25 Nov 2026, +50% y/y); SE Asia–US **$8.44/kg** (1 Dec 2026) | Freightos 25 Nov, 1 Dec |
| Tijuana | Bay Area | Truck via Otay Mesa | — | 2 / 4 (E); about 510 miles plus the crossing | US leg about $1,600–1,900/load (E). Mexican leg and crossing cost: not found. | DAT; [CBP wait times](https://bwt.cbp.gov/) |
| Juárez | Bay Area | Truck via El Paso (Ysleta/BOTA) or Santa Teresa | — | 3–4 / 6 (E); about 1,170 miles from El Paso | US leg about $3,200–3,600/load (E) | DAT; CBP |
| Monterrey | Bay Area | Truck via Laredo (World Trade Bridge) | — | 5–6 / 9 (E); about 150 miles to Laredo, then about 1,850 miles | US leg from Laredo about $5,100–5,800/load (E). Mexican leg and transfer: not found. | DAT; CBP |
| Guadalajara | Bay Area | Truck via Nogales (or Tijuana) | — | 5–7 / 10 (E); about 1,000 miles to Nogales, then about 900 miles | US leg from Nogales about $2,700–2,800/load (E). Mexican leg: not found. | DAT; CBP |
| Mexico (all four cities) | Bay Area | Rail | Not found. I found no published direct Mexico–Bay Area intermodal service. | Not found. (E) 7–14 days by carload or a mix of rail and truck. | Not found | — |
| Los Angeles / Southern California | Bay Area | Truck | — | 1 / 2 (E); about 380 miles | About $1,200–1,400/load (E) | DAT |
| Long Beach | Oakland | Coastal ship (Pacific Direct Line) | 3 (33 sailings, one carrier) | 5–7 / 10 (E) | Not found | [SMCP Long Beach–Oakland](https://schedulesmcp.com/lanes/long-beach-to-oakland) |
| Texas (Dallas) | Bay Area | Truck | — | 4 solo, 2 team / 6 (E); about 1,730 miles | About $4,700–5,400/load (E) | DAT |
| Texas (Dallas) | Bay Area | Rail intermodal | (E) 4–5 days ramp to ramp | 6–8 / 12 (E) | Not found | — |
| Michigan/Midwest (Detroit, Chicago) | Bay Area | Truck | — | 5 solo, 3 team / 7 (E); about 2,130–2,400 miles | About $6,500–8,100/load (E) | DAT |
| Chicago | Oakland | Rail intermodal | (E) 4–5 days ramp to ramp | 6–8 / 12 (E) | Not found | — |
| Northeast (NJ/NY) | Bay Area | Truck | — | 6 solo, 3–4 team / 8 (E); about 2,900 miles | About $8,700–9,000/load (E) | DAT |
| Northeast (NJ/NY) | Oakland | Rail intermodal | (E) 6–7 days ramp to ramp (usually via Chicago) | 8–10 / 14 (E) | Not found | — |
| Any US region | SFO/OAK | Air (domestic) | Next day or 2 days (E) | 1–3 / 4 (E) | Not found | — |

### 1b. Between regions (before the final leg to the US)

| Origin | Destination | Mode | Port-to-port days | Door-to-door days (typical / bad case) | Cost (US$, unit, date) | Source |
|---|---|---|---|---|---|---|
| China (Shanghai) | Japan (Tokyo/Yokohama/Osaka) | Ocean FCL | Not on SchedulesMCP. (E) 2–4 on direct short-sea services. | 8–12 / 20 (E) | **Not found.** SCFI has East and West Japan lanes, but their values were not readable. | — |
| China | Japan | Air | (E) 1 | 3–5 / 8 (E) | Not found | — |
| Japan | China | Ocean FCL | Not found. (E) 2–4. | 8–12 / 20 (E) | Not found | — |
| Shanghai | Ho Chi Minh City | Ocean FCL | Median 10; fastest 4 (SM Line); 55% direct | 12–18 / 28 (E) | Not found (SCFI SE Asia lane not readable) | [SMCP Shanghai–HCMC](https://schedulesmcp.com/lanes/shanghai-to-ho-chi-minh-city) |
| Shanghai / Shenzhen | Hai Phong | Ocean FCL | Shanghai: median 17, fastest 3 (KMTC), 22% direct. Shenzhen: median 16, fastest 5 (ONE), 9% direct. **Use 3–6 for a direct service.** | 10–14 / 25 (E) | Not found | [SMCP Shanghai–Haiphong](https://schedulesmcp.com/lanes/shanghai-to-haiphong); [SMCP Shenzhen–Haiphong](https://schedulesmcp.com/lanes/shenzhen-to-haiphong) |
| South China | North Vietnam | Truck (Pingxiang–Lang Son border) | — | Not found. (E) 2–4. | Not found | — |
| Shanghai / Shenzhen | Laem Chabang | Ocean FCL | Shanghai: median 11, fastest 7 (RCL, KMTC, SM Line, COSCO), 53% direct. Shenzhen: median 19, 96% transshipment on the 3 carriers tracked. | 15–20 / 30 (E) | Not found | [SMCP Shanghai–Laem Chabang](https://schedulesmcp.com/lanes/shanghai-to-laem-chabang); [SMCP Shenzhen–Laem Chabang](https://schedulesmcp.com/lanes/shenzhen-to-laem-chabang) |
| Shanghai / Ningbo | Manzanillo (Mexico) | Ocean FCL | Shanghai: median 22, fastest 19 (Evergreen, CMA CGM), 96% direct. Ningbo: median 24, fastest 18 (Evergreen). | 30–35 / 45–50 (E), to Guadalajara or Mexico City, including Mexican clearance | **Not found.** SCFI has a "Central/South America West Coast (Manzanillo)" lane, but its value was not readable. | [SMCP Shanghai–Manzanillo](https://schedulesmcp.com/lanes/shanghai-to-manzanillo); [SMCP Ningbo–Manzanillo](https://schedulesmcp.com/lanes/ningbo-to-manzanillo) |
| China | Lázaro Cárdenas | Ocean FCL | Not on SchedulesMCP. (E) similar to Manzanillo, 20–25. | 30–37 / 50 (E) | Not found | — |
| Shanghai | Rotterdam / Hamburg / Antwerp | Ocean FCL (mostly round the Cape) | Rotterdam: median 42, fastest 40. Hamburg: median 45, fastest 44. Antwerp: median 47, fastest 44. | 50–56 / 65–70 (E) | Shanghai–Rotterdam **$3,485/FEU** (WCI, 26 Nov 2026, flat w/w). FBX11 Asia–N. Europe **$3,522/FEU** (1 Dec 2026). Carriers announced peak-season surcharges of $1,000–1,500/FEU from 1 Dec. | [SMCP Shanghai–Rotterdam](https://schedulesmcp.com/lanes/shanghai-to-rotterdam); [SMCP Shanghai–Hamburg](https://schedulesmcp.com/lanes/shanghai-to-hamburg); [SMCP Shanghai–Antwerp](https://schedulesmcp.com/lanes/shanghai-to-antwerpen); WCI; Freightos |
| China | EU | Air | 1–2 (E) | 4–7 / 10 (E) | China–N. Europe **$5.40/kg** (1 Dec 2026; up more than 40% since early October). Freightos' "China–Europe" figure was $4.74/kg on 25 Nov. | Freightos 25 Nov, 1 Dec |
| China | EU | Rail (China–Europe Railway Express) | Not researched (search budget ran out) | Not found | Not found | — |
| Rotterdam / Hamburg | Shanghai | Ocean FCL | Rotterdam: median 46, fastest 45. Hamburg: median 46, fastest 41 (OOCL). | 54–58 / 70 (E) | **Not found.** The WCI Rotterdam–Shanghai figure is in a chart only. | [SMCP Rotterdam–Shanghai](https://schedulesmcp.com/lanes/rotterdam-to-shanghai); [SMCP Hamburg–Shanghai](https://schedulesmcp.com/lanes/hamburg-to-shanghai) |
| SE Asia (Vietnam/Thailand) | Mexico (Manzanillo) | Ocean FCL | Not found. (E) 25–35, often transshipped in China, Korea or Singapore. | 35–45 / 55–60 (E) | Not found | — |
| Japan | Mexico (Manzanillo / Lázaro Cárdenas) | Ocean FCL | Not found. (E) 15–25. | 25–35 / 45 (E) | Not found | — |
| US (Texas) | Mexico (Monterrey) | Truck via Laredo | — | 2–3 / 5 (E); Dallas–Laredo about 430 miles, then 150 miles | US leg about $1,200–1,350/load (E). Crossing and Mexican leg: not found. | DAT; CBP |

---

## 2. Rate history, 2025–2026 (for ranges)

| Index / lane | Late 2025 | 2026 path | Latest | Source |
|---|---|---|---|---|
| FBX01 Asia–US West Coast ($/FEU) | Low about $1,400 (early Oct 2025); $1,903 (26 Nov 2025); $2,617 (week to 6 Jan 2026) | About $3,200 implied before the June jump; about $4,800 (9 Jun); about $6,700 (early Jul); July high about $7,600; $6,826 (12 Aug); peak about $8,300 (Sep–Nov) | About $7,100–7,500 (1 Dec 2026), the lowest since early August | Freightos [26 Nov 2025](https://airfreight.news/articles/full/freightos-weekly-update-transpac-ocean-rates-fizzle-red-sea-return-coming-soon), [Supply Chain Dive 7 Jan 2026](https://www.supplychaindive.com/news/transpacific-ocean-rates-spike-2026-freightos/808979/), [9 Jun](https://freightos.com/freight-industry-updates/weekly-freight-updates/ocean-rates-climbing-with-more-increases-expected-soon-june-9-2026-update), [8 Jul](https://www.freightos.com/freight-resources/container-rates-jump-another-1k-feu-but-is-demand-peaking-july-8-2026-update/), [12 Aug](https://theuncontained.com/articles/full/freightos-weekly-update-hormuz-hopes-dashed-asia-europe-and-transpac-ocean-rates-diverge-on-extended-us-peak), [3 Nov](https://www.freightos.com/freight-resources/asia-us-air-rates-already-nearing-last-years-high-on-peak-season-volumes-november-3-2026-update/), [10 Nov](https://www.freightos.com/freight-resources/la-lb-strike-deadline-extended-dem-win-increasing-trade-uncertainty-november-10-2026-update/), 1 Dec |
| WCI Shanghai–Los Angeles ($/FEU) | $2,328 (13 Nov 2025) | About $7,000 on 19 Nov 2026 (my back-calculation from −8%) | $6,437 (26 Nov 2026), 8th straight weekly fall; Drewry expects further falls | [Cyprus Shipping News on WCI, 19 Nov 2025](https://cyprusshippingnews.com/2025/11/19/drewrys-world-container-index-decreased-5-to-1859-per-40ft-container-last-week/); Drewry |
| FBX03 / WCI to US East Coast ($/FEU) | FBX03 $3,443 (26 Nov 2025) | About $9,000 (Jul); high about $9,900 (early Nov) | FBX03 about $9,000 (1 Dec); WCI Shanghai–New York $7,615 (26 Nov) | Freightos; Drewry |
| FBX11 Asia–N. Europe ($/FEU) | $2,457 (26 Nov 2025) | About $4,000 (Jun); about $5,400 (early Jul); $5,085 (12 Aug); $3,400 (10 Nov) | $3,522 (1 Dec); WCI Shanghai–Rotterdam $3,485 (26 Nov) vs $2,028 (13 Nov 2025) | Freightos; Drewry |
| Air China–N. America ($/kg) | $6.50 (26 Nov 2025); 2025 peak about $8.00 | $6.56 (early Jul); $5.99 (12 Aug); $7.76 (3 Nov); $9.25 (17 Nov); $8.40 (25 Nov) | $10.75 China–US (1 Dec 2026) | Freightos |
| Air N. Europe–N. America ($/kg) | $2.33 (26 Nov 2025) | $1.96 (12 Aug); $2.90 (early Nov); $3.27 (17 Nov) | $3.56 (25 Nov); about $3.7 (1 Dec, my calculation) | Freightos |
| Air China–N. Europe ($/kg) | $3.97 (26 Nov 2025) | Early-2026 high about $5.25; $4.21 (Jul); $4.39 (3 Nov); $4.87 (10 Nov) | $5.40 (1 Dec) | Freightos |
| TAC / Baltic Air Freight Index (BAI00) | — | +28.2% y/y (week to 9 Nov) | 2,988 (30 Nov 2026), +26.2% y/y (seen in search results only) | [TAC 5 Nov](https://www.tacindex.com/air-freight-rates-costs-latest-november-2026); [Air Cargo News 12 Nov](https://www.aircargonews.net/data/2026/11/airfreight-rates-reach-2026-high-on-peak-season-demand/) |
| SCFI composite | — | — | 3,569.54 (27 Nov 2026), +1.9% w/w; route values not readable | [SSE SCFI](https://en.sse.net.cn/indices/scfinew.jsp) |
| DAT van spot, all-in ($/mile) | About $2.07 (Oct 2025; my back-calculation from +$0.98 y/y) | — | $3.05 (Oct 2026, highest since Feb 2022); linehaul $2.27 ex-fuel (week to 13 Nov). Contract $3.28 all-in, matching the record. | [DAT release 10 Nov 2026](https://www.dat.com/company/news-events/news-releases/dat-van-spot-rate-rises-to-3-05-a-mile-highest-since-early-2022); [DAT blog 16 Nov 2026](https://www.dat.com/blog/dry-van-report-october-imports-hit-a-record-teu-as-five-big-ports-surge-at-once?post_id=27734) |
| US diesel ($/gal) | About $3.65 (Oct 2025; my back-calculation) | — | About $6.25 (Oct 2026). Fuel surcharge $0.83/mile for van, about double a year earlier. | DAT release 10 Nov 2026 |

**Short-term outlook from the sources:**
- Transpacific rates are falling. Carriers are adding blank sailings (7 next week, per Drewry) and have announced $1,000–1,500/FEU increases for December.
- Freightos expects a possible pre-Lunar New Year rush, because new Section 301 tariffs could follow after hearings that begin 25 January.
- Asia–Europe rates are rising for now, on surcharges and North Europe congestion.
- Air rates are at 2026 highs. The drivers are peak season, data-centre cargo and high jet fuel prices.

---

## 3. Reliability and dwell

### Ocean schedule reliability (Sea-Intelligence Global Liner Performance)

| Month (2026) | Global on-time % | Average delay of late vessels | Note |
|---|---|---|---|
| May | 64.5% | — | 2026 high |
| June | 62.6% | — | |
| July | 56.4% | 6.06 days | Drop driven by Asian port congestion; all 14 of Asia's busiest ports had fewer on-time arrivals |
| August | 49.9% | — | Asia region alone: **32.3%**, with an average delay of 7.28 days |
| September | 50.6% | 6.65 days | Maersk 64.8%, Hapag-Lloyd 60.4%, MSC 57.7%, CMA CGM 51.8%, Wan Hai 26.7% |
| October | **46.6%** | 6.34 days | Lowest since Sep 2022. Maersk 61.7%, Hapag-Lloyd 56.5%, MSC 54.0%, Wan Hai 21.9%. No carrier improved year on year. |
| *October 2025, for comparison* | *61.4%* | — | |

- **The transpacific (Asia–North America West Coast) figure was not found.** It is in the paid report only.
- (E) For modelling: assume about a 45–50% chance a vessel arrives on time. When late, it arrives about 6–7 days late on average. On Asia-origin lanes, expect a worse on-time rate, closer to 30–40%.
- Sources: [Oct GLP, 27 Nov 2026](https://sea-intelligence.com/press-room/425-global-schedule-reliability-drops-3-7-pp-m-m-in-october-2026); [Sep GLP, 28 Oct 2026](https://sea-intelligence.com/press-room/415-global-schedule-reliability-records-a-marginal-gain-in-september); [Jul GLP, 2 Sep 2026](https://sea-intelligence.com/press-room/406-sharp-reliability-drop-from-asian-port-congestion); [Asia Aug, 30 Sep 2026](https://sea-intelligence.com/press-room/411-august-2026-reliability-in-asia-at-32-3); [press room list](https://sea-intelligence.com/press-room), which carries the June and May headlines; the August figure comes from the September report.
- **Note on September:** Sea-Intelligence issued a correction on 6 Nov. The October release implies about 50.3% for September (46.6 + 3.7). Treat September as 50.3–50.6%.

### Oakland routing effect

- Almost every Asia loop calls LA/Long Beach first and Oakland 2–5 days later. Examples: PS1, PS3, PS4, PS7, PS8, MS2, CPS, Sentosa and EX1, on the Port of Oakland list dated May 2026.
- That is why the median P2P to Oakland (about 22–26 days from China) is much longer than to LA (15 days).
- Discharging at LA/LB and trucking north (about 1 day) is often faster. The trade-off is the extra truck cost and exposure to LA/LB risks.
- Maersk TP7 added a direct Oakland call from August 2026 (Busan–Ningbo–LA–Oakland–Yokohama). ONE PS5 returned to Oakland on 13 November; I saw this only in search results and could not open the source.

### Port and customs dwell

- **Oakland import dwell in 2026: not found.** The Port of Oakland launched a dwell-time dashboard in its "Oakland Portal" app in September 2025. I found no public 2026 figure. Older press figures (9–12 days including rail; free time cut from 7 to 4 days) date from the 2021–22 congestion and are not current.
- **Oakland volume:** October 2026 throughput was 178,361 TEU, −2.5% y/y, with loaded imports −11.5% y/y. This came from search results; I did not open the source. Lower imports suggest no import congestion at Oakland now.
- **SFO/OAK air cargo dwell: not found.** (E) Air shipments usually clear CBP within 1–2 days of arrival. Exams add 2–5 days.
- **Ocean customs (E):** with ISF and entry filed early, CBP release usually happens before or at discharge. An exam adds roughly 3–10 days.
- **LA/LB inland rail backlog:** a serious backlog is slowing inland rail moves from LA/LB (Freightos, 10 and 17 Nov 2026). Days were not quantified. This matters if Bay Area cargo is routed through LA/LB.

### US–Mexico border crossing

CBP commercial wait-time snapshot, 2 Dec 2026, about 1–4 pm local time. Standard lane / FAST lane:

| Crossing | Standard | FAST |
|---|---|---|
| Laredo World Trade Bridge | 60 min | 5 min |
| Laredo Colombia Solidarity | 5 min | 5 min |
| Pharr | 55 min | 50 min |
| Eagle Pass Bridge II | 60 min | — |
| El Paso Ysleta | 50 min | 20 min |
| Santa Teresa | 45 min | 40 min |
| Otay Mesa | 25 min | 15 min |
| Calexico East | 30 min | 15 min |
| Nogales Mariposa | 5 min | 5 min |

- This is one afternoon's snapshot from the [CBP Border Wait Times data feed](https://bwt.cbp.gov/). It covers only the US primary-inspection queue. The full crossing also includes Mexican export clearance and usually a transfer between Mexican and US carriers, so (E) allow 0.5–2 days in total.
- I did not research border disruptions in 2026 news. The search budget ran out.

---

## 4. Disruptions affecting these lanes in 2026

1. **Strait of Hormuz crisis and the fuel shock (since 28 Feb 2026).**
   - **What happened:**
     - US and Israeli strikes on Iran led to the strait's closure, then a ceasefire on 8 April. A US blockade of Iranian ports ran 13 April to 29 May.
     - A memorandum on 17 June did not last. Iran closed the strait again on 20 June, and the truce collapsed on 8 July after Iran struck commercial ships.
     - Flows partly recovered: oil at about 82% of pre-war levels by 21 Oct (Kpler, via Wikipedia). Trackers in late November still describe the strait as restricted or effectively closed; their counts conflict and I did not verify them.
     - Brent peaked at $126 a barrel.
   - **What it does to our lanes:**
     - None of our lanes passes through Hormuz. The impact is through **cost**:
       - Carrier emergency bunker surcharges (Maersk from 25 March).
       - A quarterly BAF jump of about 80% in July.
       - US diesel at about $6.25/gal (+$2.60 y/y), which doubled truck fuel surcharges to about $0.83/mile.
       - Jet fuel +112.8% y/y to 30 Oct, pushing air rates to their 2026 highs.
     - Ship diversions also added demand for Panama Canal slots.
   - Sources: [Wikipedia, 2026 Strait of Hormuz crisis](https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis) (timeline to 1 Nov 2026); Freightos 9 Jun, 8 Jul, 12 Aug; TAC 5 Nov; DAT 10 Nov.
2. **Red Sea / Suez (affects China↔EU and EU↔Asia).**
   - **Status:** Cape of Good Hope routing has been standard since December 2023. A partial return is under way:
     - Sea-Intelligence put normalisation at 27% in September 2026: 13–25% for Asia→Europe and 25–47% for Europe→Asia.
     - Drewry counted 60 vessels through Suez in the week before 26 Nov.
     - Freightos (17 Nov) says carriers are returning on Asia–Europe services, which raises the risk of overcapacity and lower rates in 2027.
     - Iranian-proxy attacks reached Bab el-Mandeb in August 2026.
   - **Effect:** going round the Cape adds about 7–10 days to Asia–Europe sailings. A full Suez return would cut the 40–47 day medians above by roughly that much, and would likely lower rates.
   - Sources: [Sea-Intelligence, 16 Sep 2026](https://sea-intelligence.com/press-room/408-read-sea-crisis-is-27-normalized); Drewry; Freightos 26 Nov 2025 and 17 Nov 2026.
3. **Panama Canal (affects EU→Oakland all-water services and East Coast↔West Coast).**
   - **Status:**
     - A dry season (below-average rain May to August) brought restrictions.
     - The maximum Neopanamax draft was held at 48.0 ft from September. A planned cut to 47.5 ft on 1 Oct was postponed.
     - Daily slots were cut in September and restored to 33 on 15 Oct.
     - On 9 Nov 2026 the canal restored the 50 ft draft and raised slots to 34.
     - Diversions caused by the Middle East crisis are increasing competition for slots.
   - **Effect now:** small. Ships without bookings can face long waits.
   - Sources: [ACP advisory, 4 Sep 2026](https://pancanal.com/en/?p=56228); [Marine Insight, 12 Nov 2026](https://www.marineinsight.com/panama-canal-raises-daily-transits-to-34-and-restores-50-foot-neopanamax-draft-as-water-levels-recover/).
4. **USTR Section 301 port fees on Chinese-operated or Chinese-built ships.**
   - **Status:** the fees were suspended from 10 Nov 2025 to 9 Nov 2026. A Federal Register notice on 10 Nov 2026 extended the suspension to **9 Jan 2027**. China's reciprocal fees are also paused.
   - **If the fees resume:**
     - Under the 17 April 2026 tier: Annex I (Chinese operators) is $80 per net ton. Annex II (Chinese-built ships) is $23 per net ton or $153 per container discharged, whichever is higher. Each vessel is charged at most 5 times a year.
     - Which tier applies is not confirmed.
     - The pass-through to shippers is unclear. Expect carrier surcharges or redeployment of ships away from US calls.
   - Sources: [newsletter, 18 Nov 2026](https://alexs-newsletter-408c44.beehiiv.com/p/us-port-fees-chinese-ships-suspended-january-2027); [Tradlinx, 14 Aug 2026](https://blogs.tradlinx.com/what-returns-on-november-10-when-the-china-ship-fee-suspension-expires/); Freightos 10 Nov.
5. **LA/Long Beach labor.** ILWU Local 26 (terminal watchmen) threatened a strike. The deadline was extended to 4 Nov, then 20 Nov. A tentative agreement was reached about 21 Nov 2026; ratification is pending. If this fails, Oakland-direct services become more valuable. Sources: Freightos 3, 10, 17 and 25 Nov.
6. **US–China trade timing.**
   - The interim trade agreement expires 10 Jan 2027.
   - USTR's Section 301 excess-capacity findings would restore tariffs to roughly IEEPA-era levels. China would start at 20%. Hearings begin 25 Jan.
   - Freightos expects possible frontloading before Lunar New Year (about 6 Feb 2027, my date). That could push transpacific rates back up in January.
   - Tariff detail is covered in another file. Source: Freightos 1 Dec 2026.
7. **US air traffic control outage (mid-Nov 2026).** It grounded thousands of flights and caused some air freight delays. International air rates to the US did not jump because of it. Source: [Freightos 17 Nov](https://www.freightos.com/freight-resources/us-air-cargo-recovering-from-outage-new-us-cn-tensions-ahead-of-talks-november-17-2026-update/).
8. **Port congestion.** Asian ports (July–August 2026) were the main reason reliability fell. North European hubs are congested now and are expected to get worse around Lunar New Year. Sources: Sea-Intelligence; Drewry; Freightos.
9. **US–Mexico border.** I found no specific 2026 disruption. Searches ran out before this was covered. See the CBP snapshot above.

---

## 5. Confidence by lane group

| Lane group | Time confidence | Cost confidence | Why |
|---|---|---|---|
| China → Bay Area, ocean | **Medium-high** | **High** | Port-to-port from carrier schedules (Jul–Oct 2026 sailings). Rates from Drewry and Freightos dated 26 Nov – 1 Dec 2026. Door-to-door is my estimate. Rates are moving fast, so the 2025–26 range is wide ($1,400–8,400/FEU). |
| China → Bay Area, air | Low-medium (time is estimated) | **High** | Freightos Air Index, dated. TAC lane figure for HKG–USWC. |
| Japan → Bay Area | Medium | **Low** | Schedules found. No Japan-specific ocean or air rate. |
| EU → Bay Area | Low (ocean) | Medium (air) / **none** (ocean) | No EU–USWC schedule or rate found. Air from the Freightos transatlantic index. |
| SE Asia → Bay Area | Medium (to LA; Oakland is my estimate) | Medium (air) / **none** (ocean) | Ocean rate not found. Air SE Asia–US from Freightos. |
| Mexico → Bay Area | Low (my estimates) | Low (US leg only, my estimate) | Search budget ran out before Mexico freight sources were found. Built from DAT rates × miles. |
| US domestic → Bay Area | Medium (truck) / low (rail, air) | Medium (truck, estimate from DAT) / **none** (rail, air) | DAT regional and national rates are dated. No rail or air tariffs found. |
| China ↔ SE Asia | Medium (transshipment inflates medians) | **None** | SCFI lane values not readable. |
| China → Mexico | Medium-high | **None** | Good schedule data; no rate. |
| China ↔ EU | Medium-high | **High** (China→EU) / **none** (EU→China) | Drewry and Freightos for eastbound-to-Europe rates. Backhaul in a chart only. |
| China ↔ Japan, Japan → Mexico, SE Asia → Mexico, US → Mexico | Low (my estimates) | **None** | Not found. |

---

## 6. Sources (all accessed 2 Dec 2026)

**Ocean rates**
- Drewry, World Container Index, assessment of 26 Nov 2026: <https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry>
- Cyprus Shipping News, "Drewry's WCI decreased 5% to $1,859", 19 Nov 2025 (WCI of 13 Nov 2025): <https://cyprusshippingnews.com/2025/11/19/drewrys-world-container-index-decreased-5-to-1859-per-40ft-container-last-week/>
- Freightos weekly updates:
  - 1 Dec 2026: <https://www.freightos.com/freight-resources/new-tariffs-could-spur-more-frontloading-december-1-2026-update/>
  - 25 Nov 2026: <https://www.freightos.com/freight-resources/transpac-ocean-rates-finally-ease-us-tariff-announcement-coming-but-new-duties-could-be-months-away-november-25-2026-update/>
  - 17 Nov 2026: <https://www.freightos.com/freight-resources/us-air-cargo-recovering-from-outage-new-us-cn-tensions-ahead-of-talks-november-17-2026-update/>
  - 10 Nov 2026: <https://www.freightos.com/freight-resources/la-lb-strike-deadline-extended-dem-win-increasing-trade-uncertainty-november-10-2026-update/>
  - 3 Nov 2026: <https://www.freightos.com/freight-resources/asia-us-air-rates-already-nearing-last-years-high-on-peak-season-volumes-november-3-2026-update/>
  - 12 Aug 2026 (republished by The Uncontained): <https://theuncontained.com/articles/full/freightos-weekly-update-hormuz-hopes-dashed-asia-europe-and-transpac-ocean-rates-diverge-on-extended-us-peak>
  - 8 Jul 2026: <https://www.freightos.com/freight-resources/container-rates-jump-another-1k-feu-but-is-demand-peaking-july-8-2026-update/>
  - 9 Jun 2026: <https://freightos.com/freight-industry-updates/weekly-freight-updates/ocean-rates-climbing-with-more-increases-expected-soon-june-9-2026-update>
  - 26 Nov 2025 (republished by Air Freight News): <https://airfreight.news/articles/full/freightos-weekly-update-transpac-ocean-rates-fizzle-red-sea-return-coming-soon>
- Supply Chain Dive, "Transpacific ocean rates spike to start 2026", 7 Jan 2026: <https://www.supplychaindive.com/news/transpacific-ocean-rates-spike-2026-freightos/808979/>
- Shanghai Shipping Exchange, SCFI (composite only readable), 27 Nov 2026: <https://en.sse.net.cn/indices/scfinew.jsp>

**Air rates**
- TAC Index, "Air freight rates surge past previous peak season highs as jet fuel prices soar", 5 Nov 2026: <https://www.tacindex.com/air-freight-rates-costs-latest-november-2026>
- Air Cargo News, "Airfreight rates reach 2026 high on peak season demand", 12 Nov 2026: <https://www.aircargonews.net/data/2026/11/airfreight-rates-reach-2026-high-on-peak-season-demand/>

**Schedules and transit times**
- SchedulesMCP lane pages, schedule data dated 2 Dec 2026:
  - China → Oakland: [Shanghai–Oakland](https://schedulesmcp.com/lanes/shanghai-to-oakland), [Shenzhen–Oakland](https://schedulesmcp.com/lanes/shenzhen-to-oakland), [Ningbo–Oakland](https://schedulesmcp.com/lanes/ningbo-to-oakland)
  - Japan → Oakland: [Tokyo–Oakland](https://schedulesmcp.com/lanes/tokyo-to-oakland), [Yokohama–Oakland](https://schedulesmcp.com/lanes/yokohama-to-oakland), [Nagoya–Oakland](https://schedulesmcp.com/lanes/nagoya-aichi-to-oakland)
  - Asia → Los Angeles: [Shanghai–LA](https://schedulesmcp.com/lanes/shanghai-to-los-angeles), [HCMC–LA](https://schedulesmcp.com/lanes/ho-chi-minh-city-to-los-angeles), [Haiphong–LA](https://schedulesmcp.com/lanes/haiphong-to-los-angeles), [Laem Chabang–LA](https://schedulesmcp.com/lanes/laem-chabang-to-los-angeles), [Port Klang–LA](https://schedulesmcp.com/lanes/port-klang-to-los-angeles), [Singapore–LA](https://schedulesmcp.com/lanes/singapore-to-los-angeles)
  - US coastal: [Long Beach–Oakland](https://schedulesmcp.com/lanes/long-beach-to-oakland)
  - China → Mexico: [Shanghai–Manzanillo](https://schedulesmcp.com/lanes/shanghai-to-manzanillo), [Ningbo–Manzanillo](https://schedulesmcp.com/lanes/ningbo-to-manzanillo)
  - China → SE Asia: [Shanghai–Haiphong](https://schedulesmcp.com/lanes/shanghai-to-haiphong), [Shenzhen–Haiphong](https://schedulesmcp.com/lanes/shenzhen-to-haiphong), [Shanghai–HCMC](https://schedulesmcp.com/lanes/shanghai-to-ho-chi-minh-city), [Shanghai–Laem Chabang](https://schedulesmcp.com/lanes/shanghai-to-laem-chabang), [Shenzhen–Laem Chabang](https://schedulesmcp.com/lanes/shenzhen-to-laem-chabang)
  - China → Europe: [Shanghai–Rotterdam](https://schedulesmcp.com/lanes/shanghai-to-rotterdam), [Shanghai–Hamburg](https://schedulesmcp.com/lanes/shanghai-to-hamburg), [Shanghai–Antwerp](https://schedulesmcp.com/lanes/shanghai-to-antwerpen)
  - Europe → China and US East Coast: [Rotterdam–Shanghai](https://schedulesmcp.com/lanes/rotterdam-to-shanghai), [Hamburg–Shanghai](https://schedulesmcp.com/lanes/hamburg-to-shanghai), [Rotterdam–New York](https://schedulesmcp.com/lanes/rotterdam-to-new-york)
- Port of Oakland, Ocean Carrier Services (rotations), May 2026 edition: <https://www.oaklandseaport.com/wp-content/uploads/2026/04/Port-of-Oakland-Ocean-Carrier-Services-updated-Apr-29-2026.pdf>
- COSCO Shipping, Transpacific Service Overview (an older edition, about 2017; used only to confirm that Oakland is called about 4–5 days after Long Beach): <https://lines.coscoshipping.com/lines_resource/pdf/OceanUSen.pdf>

**Reliability**
- Sea-Intelligence press releases:
  - 27 Nov 2026 (October): <https://sea-intelligence.com/press-room/425-global-schedule-reliability-drops-3-7-pp-m-m-in-october-2026>
  - 28 Oct 2026 (September): <https://sea-intelligence.com/press-room/415-global-schedule-reliability-records-a-marginal-gain-in-september>
  - 30 Sep 2026 (Asia, August): <https://sea-intelligence.com/press-room/411-august-2026-reliability-in-asia-at-32-3>
  - 16 Sep 2026 (Red Sea): <https://sea-intelligence.com/press-room/408-read-sea-crisis-is-27-normalized>
  - 2 Sep 2026 (July): <https://sea-intelligence.com/press-room/406-sharp-reliability-drop-from-asian-port-congestion>
  - Press room list: <https://sea-intelligence.com/press-room>

**Trucking and border**
- DAT news release, 10 Nov 2026: <https://www.dat.com/company/news-events/news-releases/dat-van-spot-rate-rises-to-3-05-a-mile-highest-since-early-2022>
- DAT dry van report, 16 Nov 2026: <https://www.dat.com/blog/dry-van-report-october-imports-hit-a-record-teu-as-five-big-ports-surge-at-once?post_id=27734>
- US CBP Border Wait Times data feed, snapshot 2 Dec 2026: <https://bwt.cbp.gov/>

**Disruptions**
- Wikipedia, "2026 Strait of Hormuz crisis" (timeline to 1 Nov 2026): <https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis>
- Panama Canal Authority advisory, 4 Sep 2026: <https://pancanal.com/en/?p=56228>
- Marine Insight on the ACP advisory of 9 Nov 2026, published 12 Nov 2026: <https://www.marineinsight.com/panama-canal-raises-daily-transits-to-34-and-restores-50-foot-neopanamax-draft-as-water-levels-recover/>
- Newsletter on the USTR extension, 18 Nov 2026: <https://alexs-newsletter-408c44.beehiiv.com/p/us-port-fees-chinese-ships-suspended-january-2027>
- Tradlinx, port-fee schedule, 14 Aug 2026: <https://blogs.tradlinx.com/what-returns-on-november-10-when-the-china-ship-fee-suspension-expires/>

**Seen only in search results (pages not opened; treat as unverified)**
- Port of Oakland, October 2026 volumes, via AJOT: <https://www.ajot.com/news/port-of-oakland-loaded-exports-rise-in-october-despite-overall-volume-decline>
- ONE PS5 returns to Oakland, via GoFreight: <https://gofreight.com/blog/freights-snap/port-of-oakland-on-the-rebound-one-is-about-to-resume-service.html?hs_amp=true>
- Hormuz status, late Nov 2026: <https://hormuz.now/faq>, <https://straits.live/briefs/2026-11-29>
- TAC dashboard, BAI00 2,988 on 30 Nov 2026: <https://dashboard.tacindex.com/>

**Research note.** The shared web-search budget ran out partway through this task. These gaps were not searched: Mexico truck, rail and cross-border rates; Japan and SE Asia air rates; LCL tariffs; intra-Asia and Asia–Mexico rates; US rail intermodal; SFO dwell; and 2026 border news. A follow-up session could fill them.

---

## 7. Couldn't access

These are pages I could not open or read. Each entry gives the URL and what I needed from it.

1. <https://www.ajot.com/news/freightos-weekly-update-new-us-tariffs-could-spur-more-frontloading>. HTTP 403. Needed the 1 Dec 2026 FBX and air figures. I got most of them from freightos.com instead; the exact weekly FBX01 figure ($7,462) is still unverified.
2. <https://container-news.com/freightos-weekly-update-new-tariffs-could-spur-more-frontloading/>. HTTP 403. Same need as item 1.
3. <https://www.ajot.com/news/freightos-weekly-update-la-lb-strike-deadline-extended-dem-win-increasing-trade-uncertainty>. HTTP 403. Needed the 10 Nov 2026 update (read on freightos.com instead).
4. <https://www.ajot.com/news/weekly-air-cargo-trends-november-9-to-15-2026>. HTTP 403. Needed WorldACD per-kg air rates by origin, especially Japan, Vietnam and Thailand to the US.
5. <https://www.ajot.com/news/port-of-oakland-loaded-exports-rise-in-october-despite-overall-volume-decline>. Not attempted; AJOT returned 403 on every other page. Needed Port of Oakland October 2026 volumes and any dwell data.
6. <https://www.greenworldwide.com/freight-market-update-week-47-2026/>. Content truncated or unreadable. Needed the weekly market roundup: air rates by lane, trucking, the Mexico border.
7. <https://www.greenworldwide.com/freight-market-update-week-46-2026/>. Same problem and need as item 6.
8. <https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry>. Partly readable. Rotterdam–Shanghai, LA–Shanghai, Rotterdam–New York, New York–Rotterdam and the year-ago values are in chart images only.
9. <https://www.drewry.co.uk/logistics-executive-briefing/logistics-executive-briefing-articles/world-container-index-detailed-assessment>. HTTP 404. Needed the full WCI lane table, including backhaul lanes.
10. <https://www.freightos.com/enterprise/terminal/freightos-baltic-index-global-container-pricing-index/>. Lane values did not load (JavaScript). Needed current FBX lane values, including FBX21 N. Europe–US East Coast.
11. <https://dashboard.tacindex.com/>. JavaScript dashboard; no values readable. Needed per-kg lane rates: PVG, HKG, FRA, NRT, SIN and BKK to North America.
12. <https://en.sse.net.cn/indices/scfinew.jsp> and its data feed `https://en.sse.net.cn/currentIndex?indexName=scfi`. Route values blank (composite only). A retry on `https://www.sse.net.cn/currentIndex?indexName=scfi` returned nothing, and a second attempt was blocked by permission rules. Needed SCFI lanes: East and West Japan, Southeast Asia (Singapore), Central/South America West Coast (Manzanillo), USWC and Europe.
13. <https://www.maersk.com/news/articles/2026/07/22/tp7-service-direct-oakland-call-maersk>. Parse error (header overflow). Needed the TP7 rotation and transit days to Oakland.
14. <https://us.one-line.com/sites/unitedstates/files/2026-06/2026%20TRANSPACIFIC%20SERVICE%20%2822June2026%29.pdf>. Redirected to `cms-resources-us.one-line.com`, which returned 404. Needed ONE transpacific transit times to Oakland from China, Japan and SE Asia.
15. <https://www.msc.com/zh/newsroom/customer-advisories/2026/august/port-rotation-changes-asia-to-uswc-services>. HTTP 403. Needed the MSC Asia–USWC rotations adding Haiphong and Oakland.
16. <https://www.hmm21.com/data_files/ebiz/service-network/HMM%20SVC%202026%20Q3.pdf>. Timed out. Needed HMM Q3 2026 transit days to Oakland and Asia–Mexico.
17. <https://sea-intelligence.com/press-room/420-is-2026-tp-peak-season-driven-by-ai>. Data in a chart image. Needed 2026 transpacific volumes by goods category.
18. Sea-Intelligence GLP trade-lane figures (paid report). Not in the press releases. Needed transpacific (Asia–North America West Coast) on-time % and delay.
19. <https://www.seatrade-maritime.com/containers/container-shipping-market-outlook-for-h2-2026>. HTTP 403. Needed H2 2026 market figures on bunker, surcharges and capacity.
20. <https://wwd.com/sourcing-journal/logistics/us-china-extend-port-fee-pause-january-2027-ustr-two-months-1239407439/>. Redirects to a paywall (`tollbit.wwd.com`). Needed the USTR port-fee extension details; I confirmed the main facts elsewhere.
21. <https://www.freightos.com/freight-resources/uncertainty-surges-again-as-scotus-decides-and-trump-responds-february-24-2026-update/>. HTTP 410. Needed February 2026 FBX levels, to fix the 2026 low.
22. <https://freightos.com/logistics-technology-insights/industry-updates/global-freight-year-in-review-and-2026-lookahead-december-2025>. HTTP 410. Needed the 2025 high and low for each FBX lane and the air index.
23. <https://www.freightos.com/freight-resources/freightos-weekly-update/>. HTTP 404. This was a URL I guessed; nothing was lost.
24. Port of Oakland dwell-time dashboard ("Oakland Portal" app). No public URL found. Needed 2026 average import dwell days.
