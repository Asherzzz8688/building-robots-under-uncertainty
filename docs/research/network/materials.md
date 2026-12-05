# Materials research: tier 4 (processed) and tier 5 (raw)

**Project:** IEOR 240 robot-parts supply network (humanoid, 6-axis cobot arm, warehouse AMR; final assembly in the SF Bay Area)
**Regions in the model:** US, Mexico, China, Japan, EU, Southeast Asia (SE Asia)
**Research date:** 2 December 2026
**Scope:** T4 = MAGNET, ESTEEL, CU-WIRE, AL-ALLOY, GEAR-STEEL, CELL, CHIP, IMG-SENSOR, POWER-SEMI. T5 = REO, FE, AL, CU, LI, GRAPHITE, NI-CO, SI.

## How to read this file

- **Sources.** Each table row has a source link with its publication date. The two anchor sources are the [USGS Mineral Commodity Summaries 2026 (Feb 2026, v1.1 Mar 2026)](https://pubs.usgs.gov/publication/mcs2026) and the [IEA Global Critical Minerals Outlook 2026 (published mid-2026; full PDF)](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf). Shares marked "(USGS)" are my arithmetic on USGS 2025 estimates.
- **Labels.**
  - **bg** = background fact from before mid-2026 that could not be re-checked this session. Treat it as unconfirmed for 2026.
  - **est.** = my own estimate, not a sourced figure.
  - **"not found"** = searched, nothing reliable found. No number was invented.
- **Currency.** Chinese domestic prices usually include 13% VAT. Conversions use USD/CNY 6.6506 (Alpha Vantage, 2 Dec 2026). EUR conversions use about 1.15 $/€ (est.).
- **Limits of this research.** The shared web-search budget for this session ran out partway through. After that, work continued only by opening known first-party pages directly. Coverage is therefore uneven:
  - Strong for REO, MAGNET, CU, AL, LI, NI-CO, SI and FE.
  - Weaker for ESTEEL, GEAR-STEEL and CU-WIRE (few readable price or share data).
  - Pages that could not be opened are listed at the end, under "Couldn't access".
- **Regions.** SE Asia includes Myanmar, Indonesia, the Philippines, Malaysia, Vietnam, Thailand and Singapore. Several important raw-material sources (Myanmar heavy rare earths, Indonesian nickel and cobalt, Grasberg copper) therefore fall inside the model's SE Asia region.

---

## Summary table

| ID | Dominant country (mining) | Dominant country (processing) | Main non-China options, 2026 status | Recent price (date) | What changed recently |
|---|---|---|---|---|---|
| MAGNET | n/a | China about 94% of sintered NdFeB (IEA, 2024 data) | **Japan:** Shin-Etsu, Proterial (operating). **US:** MP Fort Worth (GM deliveries from Q4 2026); USA Rare Earth Stillwater (600 t/yr run-rate by end-2026); Noveon; eVAC Sumter (2,000 t/yr, lost GM contract); Vulcan (10,000 t/yr, not yet producing). **EU:** Neo Narva (2,000 t/yr since Sep 2026); VAC Hanau | China N38(Ce) blank 212–222 RMB/kg ≈ $32–33/kg incl. VAT (20 Oct 2026); ex-China price not found | China extended its export-control pause to 10 Jan 2027; GM cancelled VAC; Energy Fuels buying VAC |
| REO | China 69% (USGS 2025) | China about 85% of magnet-REE separation; near-total for Dy/Tb | US (MP Mountain Pass); Australia/Malaysia (Lynas); EU (Neo Silmet, Solvay, Caremag 2026); Australia (Iluka 2027) | NdPr China about $109/kg, ex-China CIF $106.5/kg (Sep 2026). Dy ex-China $3,500/kg, about 16× China | Ex-China Dy/Tb premiums surged in Q3 2026; April 2025 heavy-REE controls still in force |
| ESTEEL | n/a | China (est. 65–75%) | Japan (Nippon Steel, JFE); EU (thyssenkrupp, voestalpine, ArcelorMittal); US (Cleveland-Cliffs, Big River) | Not found | Little new; US 50% Section 232 tariffs cover laminations and cores |
| GEAR-STEEL | n/a | China (est. >50%) | Japan (Sanyo Special Steel, Daido, Aichi); EU (Ovako, Saarstahl); US (Metallus, Gerdau SSNA) | Not found | Sanyo Special Steel being absorbed into Nippon Steel |
| FE | Australia 38%, Brazil 16% of ore | China 52% of crude steel | Ore: US (MN/MI), Sweden (LKAB). Steel: all regions | 61–62% Fe ore about $90–97/dmt CFR China; US HRC $1,310/st (16 Nov 2026) | Simandou (Guinea) ramping; US HRC up 18 weeks running |
| CU-WIRE | n/a | China (est.) | US/Mexico/Canada (Essex Solutions: Fort Wayne, Torreón); REA (Elektrisola) Fort Wayne | Copper price + conversion premium (premium not found) | Essex Torreón got Mexican customs (OEA) certification, Sep 2026 |
| CU | Chile 23%, DRC 14%, Peru 12% | China 48% of refined copper | US (Freeport, Rio Kennecott); Mexico (Southern Copper); Japan; EU (Aurubis, KGHM); Indonesia (Grasberg/Gresik) | COMEX $5.58/lb ≈ $12,290/t (2 Dec 2026); 2026 record $6.85/lb (Sep) | Grasberg at about 67% of normal; Gresik smelter restarted Aug 2026; $0/t smelter fees |
| AL | Guinea 34% of bauxite | China 62% of alumina, 61% of primary aluminium | Canada, Middle East, India, Russia (outside); US (Alcoa, Century); EU (San Ciprián, Trimet); Malaysia and Indonesia | LME about $2,853/t (2 Dec 2026); Alcoa realized $4,527/t (Q3 2026, incl. premiums) | Middle East war from 28 Feb 2026 cut about one-third of Gulf output; EGA Al Taweelah 75% restored |
| AL-ALLOY | n/a | China (est.) | US (Hydro Extrusions, Kaiser); Mexico (Nemak castings); Japan (UACJ, Ryobi); EU (Hydro, Constellium); Malaysia (Press Metal) | Billet = LME + premiums (billet premium not found) | Hydro started a new Cressona, PA press line (Oct 2026) |
| CELL | n/a | China about 80% of cells | Korea (LGES, SDI, SK On); Japan (Panasonic, Murata); US (LGES Arizona/Michigan, Panasonic, Tesla); EU (Poland, Hungary); Malaysia (EVE, SDI) | China LFP EV cell about $60/kWh, NCM about $93/kWh (11 Nov 2026) | LGES US 46-series cells by end-2026, LFP 2170 from 2027; new US Section 301 proposal |
| CHIP | n/a | Taiwan (TSMC 72.5% of foundry revenue; all N3/N2) | US (TSMC Arizona N4, Intel 18A, Samsung Taylor); Japan (JASM, Rapidus 2027); EU/US/Japan in-house MCU fabs | N2 about $30k/wafer, N3 $20–27k (reported); Jetson T5000 $2,999 | MCU lead times 26–52+ weeks; price rises Oct 2026 – Jan 2027 |
| IMG-SENSOR | n/a | Japan (Sony about 50%) | Japan (Sony); Korea (Samsung); OmniVision (fabless; China-owned) | Not found | Sony–TSMC image-sensor JV (Aug 2026; output 2029) |
| POWER-SEMI | n/a | Spread: EU, Japan, US fabs; China/SE Asia assembly; China rising in SiC substrates | EU (Infineon, ST, Nexperia EU); US (Wolfspeed, onsemi); Japan (Rohm, Mitsubishi, Toshiba); Malaysia (Infineon Kulim) | Discrete prices +5–70% (Nexperia); China SiC wafer about $400 vs about $1,200 in the West | Nexperia split into separate China and EU supply chains; lead times 40–55+ weeks |
| LI | Australia 32%, China 21%, Chile 19% (mining) | China about 75% of refining | Chile (SQM, Albemarle); US (Albemarle Silver Peak; Thacker Pass about late 2027); EU (AMG, Vulcan, early stage) | China carbonate 86,800 RMB/t ≈ $11,550/t ex-VAT (2 Dec 2026); US DDP $18.75–22/kg | Prices fell from a May peak; CATL Jianxiawo mine restart |
| GRAPHITE | China 78–82% of natural graphite | China >90% of anode material | US (Syrah Vidalia 11.25 kt/yr; Novonix, Westwater, Graphite One pre-production); Indonesia (now top synthetic supplier to the US); Japan (Resonac) | China high-end synthetic anode about $7,940/t (11 Nov 2026) | US tariffs on Chinese graphite cut to about 35% |
| NI-CO | Indonesia 67% of nickel; DRC 73–74% of cobalt | Indonesia largest for nickel; China >75% of cobalt refining | Japan (Sumitomo Metal Mining); EU (Finland: Kokkola, Terrafame); Canada (outside) | LME nickel $16,025/t (1 Dec 2026); cobalt $17.40–21.20/lb (Rotterdam, 13 Nov 2026) | Indonesia's 2027 ore quota 225–250 Mt; DRC cobalt quota; possible new DRC ban (unconfirmed) |
| SI | n/a | China 92% of polysilicon | US (Hemlock, Wacker Charleston, GlobalWafers Sherman); EU (Wacker, Siltronic); Japan (Tokuyama, Shin-Etsu, SUMCO); Malaysia (OCI) | China n-type CNY 39–40/kg ≈ $5.2–5.3/kg; non-China $18.50/kg (2 Dec 2026) | US Section 232 minimum import price of $21/kg from 4 Dec 2026 |

---

# Part A: Tier 4 (processed materials)

## MAGNET: sintered NdFeB magnets

**Where it is produced.**
- **China:** the IEA puts China at about **94% of global sintered permanent-magnet production** in 2024 ([IEA chart, 2024 data](https://www.iea.org/data-and-statistics/charts/china-s-share-in-rare-earth-magnet-production-2024), via search summary). Other industry estimates range from about 85% to 90% or more. An industry estimate puts installed Chinese sintered NdFeB capacity at about **380 kt in 2025**, rising toward 450 kt by 2027 ([Skillings, 2026](https://www.skillings.net/rare-earths-supply-chain-2026-magnet-capacity-reaches-300000-tonnes/); est., not official).
- **Outside China:** S&P Global puts ex-China output at only **about 20–25 kt/yr**, against global demand of about 250 kt/yr ([S&P Global, 27 Jan 2026](https://www.spglobal.com/energy/en/news-research/latest-news/metals/012726-rare-earth-supply-bottlenecks-set-to-persist-in-2026), via search summary). Japan holds most of that ex-China output (bg).
- **Planned build-out falls short:** the IEA finds that planned magnet production outside China would cover only "well below 20%" of ex-China magnet demand in 2035 ([IEA GCMO 2026](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf)).

**Supply-chain stages.** Mining → separation (oxide) → metal and alloy → magnet. See REO for the first two stages. Metal and alloy making outside China is thin:
- MP Materials makes NdPr metal in Fort Worth (since Jan 2025).
- Less Common Metals (UK, owned by USA Rare Earth) makes metals and alloys, and is building a second plant at Lacq, France.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| MP Materials (Independence) | US | Fort Worth, TX | First plan about 1,000 t/yr NdFeB (Jan 2025). First commercial-scale magnets Dec 2025 | NdPr oxide Q4 2026 guidance about $100/kg realized (secondary report) | GM qualification completed; saleable deliveries and revenue start Q4 2026. US DoD (now "Department of War", DoW) holds $400M in preferred equity and guarantees a $110/kg NdPr price floor. Long-term Apple agreement | [MP Q3 2026 results, 5 Nov 2026](https://investors.mpmaterials.com/investor-news/news-details/2026/MP-Materials-Reports-Third-Quarter-2026-Results/default.aspx); [MP, 22 Jan 2025](https://mpmaterials.com/news/mp-materials-restores-u-s-rare-earth-magnet-production); [247wallst Q3 summary, Nov 2026](https://247wallst.com/cards/mp-materials-q3-2026-earnings-mp-01m6pw5rybxy1nbkfz55feqnyy); [IEA GCMO 2026](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf) |
| MP Materials (10X campus) | US | Northlake, TX (under 10 miles from Independence) | Brings MP to about **10,000 t/yr** in total; commissioning **2028**; over $1.25B | — | 10-year DoD offtake of 100% of 10X output; feed from Mountain Pass | [MP, 26 Feb 2026](https://investors.mpmaterials.com/investor-news/news-details/2026/MP-Materials-Selects-Northlake-Texas-as-the-Site-of-10X-a-New-U-S--Rare-Earth-Magnet-Manufacturing-Campus/default.aspx) |
| USA Rare Earth | US (+UK metals) | Stillwater, OK | Phase 1a commissioned 26 Mar 2026; **600 t/yr run-rate by end-Q4 2026**; Phase 1b → **1,200 t/yr by Q1 2027** | Not found | Owns Less Common Metals (UK metals/alloys; Lacq, France plant under construction). Independent proof of deliveries not found | [USAR release, 26 Mar 2026](https://usare.gcs-web.com/news-releases/news-release-details/usa-rare-earth-achieves-major-operational-and-strategic) |
| Noveon Magnetics | US | San Marcos, TX | $215M Series C (Jan 2026) to take capacity "beyond 2,000 tons per year" | Not found | Uses recycled magnet feed (EcoFlux process) | [Noveon, 19 Jan 2026](https://noveon.co/noveon-completes-series-c) |
| Vulcan Elements | US | Benson, NC | Planned **10,000 t/yr**; $918M; $50M CHIPS equipment award | — | Racing to become operational (Oct 2026). Start date not found | [NC Commerce, 18 Nov 2025](https://www.commerce.nc.gov/news/press-releases/2025/11/18/governor-stein-announces-vulcan-elements-selects-johnston-county-1000-job-magnet-factory-investing); [Axios, 20 Oct 2026](https://www.axios.com/local/raleigh/2026/10/20/vulcan-elements-will-partner-with-unc-on-magnets-research) |
| VAC / eVAC (Vacuumschmelze) | US + EU | Sumter, SC; Hanau, Germany (HQ) | Sumter **about 2,000 t/yr** nameplate (opened late 2025), scalable to 12,000 t | — | GM ended its supply agreement on 1 Jul 2026; VAC is in arbitration. GM had been planned to take about 90% of Sumter output. Energy Fuels is buying VAC for $1.9B (signed 23 Jun 2026; close expected early 2027) | [electrive, 26 Oct 2026](https://electrive.com/2026/10/26/gm-terminates-contract-with-vacuumschmelze); [Energy Fuels VAC page](https://www.energyfuels.com/vac-acquisition/); [Mining.com/Reuters, 23 Jun 2026](https://www.mining.com/web/energy-fuels-to-buy-germanys-vac-as-rare-earths-magnet-race-heats-up/) |
| Neo Performance Materials | EU | Narva, Estonia | Phase 1A **2,000 t/yr**, commercial from Sep 2026. Phase 1B adds up to 3,000 t/yr (EU Innovation Fund grant up to €126M). Long-term goal 20,000 t/yr | — | Offtake contracts with Schaeffler and Bosch. Fed by Neo's Silmet separation plant (Estonia) | [Mining Weekly, 20 Oct 2026](https://www.miningweekly.com/article/neo-secures-126m-grant-from-eu-innovation-fund-ahead-of-permanent-magnet-scale-up-2026-10-20) |
| Shin-Etsu Chemical | Japan | Takefu plant, Echizen, Fukui | Top-level Japanese capacity (tonnage not disclosed) | — | Plans a new rare-earth refinery in Fukui (about ¥35B, government-backed, Jun 2026). Magnet recycling with Daikin from 2027 | [nippon.com/Jiji, 11 Jun 2026](https://www.nippon.com/en/news/yjj2026061100578/); [Fastmarkets, Jun 2026](https://www.fastmarkets.com/insights/shin-etsu-chemical-launches-rare-earths-refinery-japan/) |
| Proterial (ex-Hitachi Metals) | Japan (+ India) | Japanese plants (bg); new plant in Andhra Pradesh, India | India plant **1,200 t/yr** sintered NdFeB ($225M) | — | Japanese output not disclosed | [SMM news, 2026](https://news.metal.com/newscontent/103985139-proterial-인도-안드라프라데시-희토류-자석-공장에-2억-2500만-달러-투자) |
| Star Group (SGI Vina) | SE Asia | Quang Nam, Vietnam | $80M magnet plant, planned start Feb 2025 | — | Korean-owned; supplies POSCO International's non-China magnet contracts (bg). 2026 status not verified | [The Investor (VN)](https://theinvestor.vn/s-koreas-star-group-to-operate-80-mln-magnet-factory-in-vietnam-from-feb-d13941.html) |
| Chinese majors (JL Mag, Ningbo Yunsheng, Zhong Ke San Huan, others; bg) | China | Ganzhou, Ningbo, Beijing/Baotou (bg) | About 94% of world output | **N38(Ce) blank 212–222 RMB/kg ≈ $32–33/kg; 38UH 357–377 RMB/kg ≈ $54–57/kg** (incl. VAT, 20 Oct 2026). N52(Ce) $30.35–31.60/kg (8 Dec 2025) | Exports of Dy/Tb-containing products need licences (April 2025 controls) | [SMM, 20 Oct 2026](https://news.metal.com/newscontent/104166617-smm-rare-earth-morning-meeting-summary-pr-nd-chain-pulls-back-across-the-board-dy-and-tb-hold-steady); [SMM magnet table, Dec 2025 (via search)](https://www.metal.com/Rare-Earth-Magnets) |
| Mexico | Mexico | — | No NdFeB magnet plant found | — | — | — |

**Price.**
- **China:** N38(Ce) blanks were 212–222 RMB/kg (≈ $32–33/kg incl. VAT) and high-temperature 38UH blanks 357–377 RMB/kg (≈ $54–57/kg) on 20 Oct 2026 (SMM).
- **Ex-China:** no magnet price found.
- **Cost structure (IEA):** rare earths make up about 40% of an NdFeB magnet's price. Dysprosium is about 20% of the magnet price, NdPr about 15% and terbium about 10%. A tripling of rare-earth prices would roughly double the magnet price.
- **Implication (est.):** ex-China Dy and Tb cost about 10–16× China prices (see REO). So the ex-China premium will be largest for high-temperature (H/SH/UH) grades, which contain Dy or Tb. Grades without Dy or Tb, like the N-grades often used in cobot and AMR motors, should carry a much smaller premium.

**Lead time.**
- Not found in any source.
- S&P and Radial Magnet (2026) say standard grades move at "relatively normal" lead times, while custom, high-temperature and heavy-rare-earth grades see longer, unpredictable delays ([Radial Magnet, 2026](https://radialmagnet.com/?p=19881)).
- *Planning assumption (est.):* 6–10 weeks for standard Chinese grades, plus licence time for Dy/Tb grades. Ex-China supply is capacity-limited, so expect allocation rather than a fixed lead time.

**Recent changes (Jun–Nov 2026).**
- **China export controls.** On 9 Nov 2026 MOFCOM extended its pause of the October 2025 controls (rare earths, Li-ion batteries, graphite anode) to **10 Jan 2027** ([Benchmark, 10 Nov 2026](https://source.benchmarkminerals.com/article/china-extends-pause-on-rare-earth-and-battery-export-controls-until-2027); [The Star, 9 Nov 2026](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/09/china-extends-suspension-of-rare-earth-export-controls-until-january)). The April 2025 controls on seven heavy rare earths (Sm, Gd, Tb, Dy, Lu, Sc, Y) remain in force; China issues general licences to selected exporters ([USGS MCS 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf)).
- **GM and VAC.** GM terminated its VAC Sumter magnet contract (effective 1 Jul 2026; reported Oct 2026). This frees Sumter capacity for other buyers.
- **Energy Fuels buying VAC.** Agreed 23 Jun 2026. This creates a US mine-to-magnet group (White Mesa separation + VAC Hanau/Sumter magnets).
- **MP Materials.** GM qualification is complete and commercial deliveries start Q4 2026. The 10X site (Northlake, TX) was chosen in Feb 2026.
- **New capacity coming online.** USA Rare Earth Stillwater (Mar 2026) and Neo Narva (commercial Sep 2026, EU grant Oct 2026).
- **US defence rule.** A US defence procurement ban on Chinese-origin magnets takes effect in 2027. S&P reports it is "likely to require waivers" ([S&P headline, 16 Oct 2026](https://www.spglobal.com/energy/en/news-research/latest-news/metals/101626-pentagon-magnet-ban-likely-to-require-waivers-as-2027-deadline-nears); article not opened).

**Regional picture.**
- **China:** sets volume and price; it is the only region with large spare capacity.
- **Japan:** the established non-China source (Shin-Etsu, Proterial, TDK; bg), but most of its output goes to Japanese automakers.
- **US:** five projects at different stages:
  - MP Fort Worth: shipping from Q4 2026; 10X in 2028.
  - USA Rare Earth Stillwater: about 600 t/yr by end-2026.
  - Noveon San Marcos: about 2,000 t/yr+.
  - eVAC Sumter: 2,000 t/yr, now without GM.
  - Vulcan Benson: not yet operating.
- **US total (est.):** under about 5,000 t/yr of 2026–27 capacity, against US demand reported at tens of thousands of tonnes.
- **EU:** VAC Hanau and Neo Narva (2,000 t/yr, expanding).
- **SE Asia:** small; Star Group in Vietnam.
- **Mexico:** none.

**Confidence: medium.** Company statuses come from first-party releases dated 2026. China prices are sourced. The ex-China magnet price, lead times and Japanese tonnages were not found.

---

## ESTEEL: non-oriented electrical steel (NOES/NGO), thin 0.20–0.35 mm grades

**Where it is produced.** No readable industry source (CRU, SMM or Metal Expert) gave country shares.

*My estimate (est., low confidence):*

| Country / region | Share of world NOES output |
|---|---|
| China | about 65–75% |
| Japan | about 6–8% |
| EU | about 6–8% |
| South Korea | about 4–5% |
| India | about 3% |
| US | about 2–3% |
| Taiwan | about 2% |

**Thin high-grade gauges (≤0.30 mm)** used in servo and EV motors come mainly from:
- **China:** Baosteel, Shougang.
- **Japan:** Nippon Steel, JFE.
- **Korea:** POSCO.

China's depth in thin gauges is confirmed by Mysteel's Shanghai price list of 20 Nov 2026. It lists 70 NGO products from 14 Chinese mills, including Baosteel B25AV1300/B27AV1400 and Shougang 15SW1200/20SW1200 (0.15–0.20 mm) ([Mysteel, 20 Nov 2026](https://www.mysteel.net/daily-prices/7249713-non-grain-oriented-electrical-steel-prices-shanghai); price values behind a paywall).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Baosteel (Baowu), incl. WISCO | China | Shanghai Baoshan; Wuhan | Largest NOES maker (bg); 28 grades listed | Not found (paywall) | Full thin-gauge range, 0.25–0.50 mm | [Mysteel, 20 Nov 2026](https://www.mysteel.net/daily-prices/7249713-non-grain-oriented-electrical-steel-prices-shanghai) |
| Shougang (Zhixin) | China | Qian'an, Hebei | 11 grades, down to 0.15 mm | Not found | Major EV traction-motor supplier (bg) | Same |
| Ansteel, Masteel, TISCO, Shagang | China | Anshan; Ma'anshan; Taiyuan; Zhangjiagang | Listed producers | SMM's 0.5 mm 50W800 eased slightly (−0.35% on 20 Nov; −0.17% on 2 Dec 2026); price level hidden | Mostly mid and low grades | [SMM SG50W800, 2 Dec 2026](https://www.metal.com/flat-products/202302120009) |
| Cleveland-Cliffs | US | Butler, PA; Zanesville, OH | Only US GOES maker (grain-oriented, for transformers); makes MOTOR-MAX NOES (since 2022). "Stainless and electrical" = 4% of Q3 2026 shipments | Not found | $200M Butler GOES expansion (+25%, DOE grant $75M; due 2028 per Cliffs, 2029 per DOE). No NOES expansion found | [Cliffs Q3 2026, 19 Oct 2026](https://www.clevelandcliffs.com/news/news-releases/detail/705/cleveland-cliffs-reports-third-quarter-2026-results); [GMK, 7 Oct 2026](https://gmk.center/?p=129880) |
| U.S. Steel (Nippon Steel): Big River Steel | US | Osceola, AR | NGO line about 200 kt/yr, running since about 2023 (bg) | Not found | Nothing new on NGO in 2026 releases | [U.S. Steel, 30 Oct 2026](https://www.ussteel.com/media/newsroom/-/blogs/u-s-steel-breaks-ground-on-1-9-billion-arkansas-direct-reduced-iron-production-plant) |
| ArcelorMittal | US / EU | Calvert, AL (new NOES plant about 150 kt/yr, start about 2027; bg); Mardyck and St-Chély-d'Apcher, France (bg) | bg | Not found | 2026 status not verified (press site blocked) | — |
| Nippon Steel; JFE Steel | Japan | Yawata (Kyushu), Hirohata (Setouchi); Kurashiki | High-grade NOES expansions announced 2021–22 (bg) | Not found | JFE also building GOES in India (JSW JFE, 350 kt/yr by about 2030) | [Nippon Steel newsroom 2026](https://www.nipponsteel.com/en/newsroom/news/2026/); [JFE, 4 Aug 2025](https://www.jfe-steel.co.jp/en/release/2025/08/250804.html) |
| thyssenkrupp Steel; voestalpine; Cogent/Surahammar | EU | Bochum (DE); Linz (AT); Surahammar (SE) | bg | Not found | thyssenkrupp steel-unit sale status not found | [thyssenkrupp press](https://www.thyssenkrupp.com/en/newsroom/press-releases) |
| POSCO | South Korea (outside) | Gwangyang | High-grade "Hyper NO" expansion (bg) | Not found | Cliffs mentions an MOU with POSCO (Q3 2026, no details). No POSCO NOES plant in Mexico found | Cliffs Q3 2026 |

**Price.** Not found in US$ for China, the US or the EU; SMM and Mysteel values sit behind logins.
- **Direction:** China's 0.5 mm 50W800 eased slightly in Nov–Dec 2026.
- **US premium over China:** historically large (bg); no 2026 figure found.

**Lead time.** Not found. *Planning assumption (est.):* 8–16 weeks mill lead time; high-grade thin gauge at the long end.

**Recent changes (Jun–Nov 2026).**
- **Cliffs Butler GOES expansion.** Publicised Oct 2026. It is grain-oriented steel for transformers, not motor-grade NOES.
- **Nippon Steel–U.S. Steel investments.** About $11B in total (Mon Valley hot strip mill, Big River DRI plant), with no NOES component ([Nippon Steel, 23 Oct 2026](https://www.nipponsteel.com/en/newsroom/news/2026/20261023_100.html)).
- **US tariffs.** Motor laminations and cores have been covered as steel derivatives under the 50% Section 232 tariff since Aug 2025 ([Cliffs/BusinessWire, 17 Aug 2025](https://www.businesswire.com/news/home/20250817291768/en)). This keeps imported cores costly for US motor makers. No Jun–Nov 2026 change verified.

**Regional picture.**
- **China:** dominates volume and is deep in thin gauges.
- **Japan:** the main non-Chinese source of top-grade 0.20–0.30 mm NOES.
- **EU:** several mid-sized producers.
- **US:** only Cliffs and Big River (ArcelorMittal Calvert coming about 2027, bg), protected by 50% tariffs.
- **Mexico and SE Asia:** no verified NOES mill.
- **Outside the six regions:** Korea (POSCO) and Taiwan (China Steel) are important sources.

**Confidence: low.** Producer identities are well established, but no readable 2026 price or share data were found, and the shares above are my estimates.

---

## CU-WIRE: copper magnet wire (enamelled winding wire)

**Where it is produced.** No sourced country shares were found.
- *Estimate (est., low confidence):* China makes well over half of the world's enamelled copper wire. Tongling Jingda (Anhui) is generally cited as the largest single maker (bg).
- **North America:** supplied mainly by Essex Solutions (formerly Essex Furukawa) and REA Magnet Wire (now part of Elektrisola), with plants in the US Midwest, Mexico and Canada.
- **Japan and EU:** domestic makers (bg).

The metal content follows the CU section: wire-rod and magnet-wire makers buy copper cathode at exchange prices plus a premium.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Essex Solutions (ex-Essex Furukawa) | US / Mexico / Canada | HQ Atlanta, GA; Fort Wayne, IN; Columbia City, IN (ECOR rod and foundry); **Torreón, Mexico**; Simcoe (plant) | Not disclosed | Not found | Torreón received Mexican "Authorized Economic Operator" (OEA) customs certification (9 Sep 2026). Fort Wayne enamel-chemistry operation rebranded IVA USA (Aug 2026). Columbia City recertified under The Copper Mark (Aug 2026). MagForceX structure expanding in Europe (Sep 2026) | [Essex Solutions news, 2026](https://essexsolutions.com/news) |
| REA Magnet Wire (an Elektrisola company) | US | Fort Wayne, IN (corporate office) | Plant list not on site | Not found | Magnet, copper and aluminium wire for motors, EVs and transformers | [REA site, accessed 2 Dec 2026](https://www.reawire.com/) |
| Elektrisola | EU (Germany) + global | Reichshof-Eckenhagen, DE (bg); other plants not verified | bg | Not found | Fine and ultra-fine wire, litz wire (relevant for small servo motors) | Site placeholder only |
| Furukawa Electric; Sumitomo Electric (Wintec); Proterial | Japan | Japanese plants (bg) | bg | Not found | Rectangular (flat) winding wire for traction motors (bg) | bg |
| Tongling Jingda; other Chinese enamelled-wire makers | China | Tongling, Anhui (bg) | Largest global volume (bg) | Not found | — | bg |
| SE Asia | SE Asia | — | Not verified | — | — | — |

**Price.**
- **Copper content:** priced off copper (COMEX $5.58/lb ≈ $12,290/t on 2 Dec 2026; see CU).
- **Conversion premium:** for magnet wire (enamelling and drawing), not found.
- **Rule of thumb (est.):** copper is roughly 70–85% of the cost of round enamelled magnet wire in heavier gauges, and less in fine gauges. Model magnet wire as copper price × (1 + conversion margin), with the margin a parameter.

**Lead time.** Not found.

**Recent changes (Jun–Nov 2026).**
- **Essex Torreón OEA certification (Sep 2026).** Eases Mexico–US border flows, which suits a Mexico node.
- **Aurubis–Prysmian deal.** Long-term copper wire-rod supply agreement (23 Sep 2026) ([Aurubis press 2026](https://www.aurubis.com/en/media/press-releases/press-releases-2026)).
- **US tariffs.** The 50% Section 232 tariff on semi-finished copper products and copper-intensive derivatives continues (bg, from Aug 2025). This favours US- and USMCA-made wire.

**Regional picture.**
- **US/Mexico:** Essex (Indiana, Torreón) and REA (Indiana) give a USMCA magnet-wire base.
- **China:** dominant and cheapest.
- **Japan and EU:** specialty (flat wire, fine wire, litz).
- **SE Asia:** not verified.

**Confidence: low.** Plant locations come from Essex's own 2026 news; volumes, prices and shares were not found.

---

## AL-ALLOY: aluminium billet, extrusions and castings

**Where it is produced.** The metal follows primary and recycled aluminium (see AL): China makes about 61% of primary aluminium (USGS).
- *Estimate (est.):* China also makes well over half of global extrusions.
- **Die and structural castings** for motor housings and robot frames are spread across automotive supply regions. Mexico is a major casting base (Nemak) (bg).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Hydro Extrusions | US (+ EU) | Cressona, PA (new line); many US/EU extrusion plants (bg) | New 5,900-tonne (press force) indirect extrusion line at Cressona; construction began 28 Oct 2026 (investment shown as "USD 53.5 milli[on]", truncated) | — | Hydro–Mercedes low-carbon offtake (10 Nov 2026). Selling its Feltre, Italy remelt plant (17 Nov 2026) | [Hydro news, Oct–Nov 2026](https://www.hydro.com/en/media/news/) |
| Alcoa (billet/value-add from smelters) | US / EU / Australia | Massena NY, Warrick IN (bg); San Ciprián ES | 2026 aluminium output guidance 2.4–2.6 Mt (all products) | **Realized $4,527/t, Q3 2026** (includes regional premiums and value-add) | Selling parts of the Massena East site (expected to close within 6 months of the Q3 report) | [Alcoa Q3 2026, 15 Oct 2026](https://news.alcoa.com/press-releases/press-release-details/2026/Alcoa-Corporation-Reports-Third-Quarter-2026-Results/default.aspx) |
| Kaiser Aluminum | US | Multiple US mills (bg) | bg | Not found | Extrusions and plate (bg) | bg |
| Nemak | Mexico (+ US, EU, China) | HQ García, Nuevo León | Not read (3Q26 PDF not opened) | Not found | Leading aluminium casting supplier (engine and EV structural/housing parts) | [Nemak investors](https://nemak.com/investors/) |
| Ryobi; UACJ; Kobe Steel | Japan (+ Mexico, US; bg) | bg | bg | Not found | Ryobi die castings (bg); UACJ extrusions and sheet (bg) | bg |
| China Zhongwang; Xingfa; others | China | Liaoyang; Foshan (bg) | Largest extrusion volumes (bg) | Not found | — | bg |
| Press Metal | SE Asia (Malaysia) | Samalaju and Mukah, Sarawak (smelters); extrusion plants (bg) | Malaysia 1.1 Mt primary (2025, USGS) | Not found | Integrated smelter–extruder (bg) | [USGS MCS 2026 Aluminum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf) |
| Constellium | EU (+ US) | Singen DE; Muscle Shoals AL (bg) | bg | Not found | — | bg |

**Price.**
- **Build-up:** billet or extrusion price = LME + regional premium + product (billet or extrusion) premium.
  - LME: $2,853/t on 2 Dec 2026 ([Trading Economics](https://tradingeconomics.com/commodity/aluminum)).
  - Billet and extrusion premiums: not found.
- **US anchor:** Alcoa's realized price of $4,527/t in Q3 2026, against an LME Q3 average of about $3,230/t (my average of IMF monthly prices via Alpha Vantage). This implies roughly $1,300/t of US premium plus value-add (est.), driven by the 50% Section 232 tariff and Middle East supply losses.

**Lead time.** Not found. *Assumption (est.):* standard extrusion profiles 4–8 weeks; new dies add 2–4 weeks; new castings need tooling lead times of months.

**Recent changes (Jun–Nov 2026).**
- **Hydro Cressona.** New extrusion press line under construction (Oct 2026).
- **Alcoa buying South32's aluminium assets.** Shareholders approved on 15 Oct 2026; close expected H1 2027.
- **US recycling capacity.** USGS notes a new 650 kt/yr recycled flat-rolled mill in Mississippi and a Minnesota billet expansion to 165 kt/yr (both 2025).
- **Middle East disruption.** Raised premiums for billet in the US, EU and Japan (see AL).

**Regional picture.**
- **US:** large extrusion and casting base fed by domestic and Canadian metal, with high premiums.
- **Mexico:** strong in castings (Nemak; Japanese die-casters, bg) but has no primary smelter, so it imports metal.
- **China:** cheapest and largest.
- **Japan:** high-quality extrusions and die-castings on imported metal.
- **EU:** Hydro, Constellium and others; energy-cost pressured.
- **SE Asia:** Malaysia's Press Metal is integrated from smelter to extrusion.

**Confidence: low–medium.** The price anchor is first-party (Alcoa). Plant capacities are mostly background.

---

## GEAR-STEEL: alloy gear steel and bearing steel (SBQ)

**Scope.** Grades 20MnCr5, 18CrNiMo7-6, 4140/4340 and 8620, and bearing steel 52100/100Cr6/SUJ2. These are special-bar-quality (SBQ) clean steels for strain-wave, cycloidal and planetary gearboxes and for bearings.

**Where it is produced.** No industry share data were accessible. *My estimate (est., low confidence):*
- **China:** more than half of world alloy SBQ tonnage. CITIC Pacific Special Steel (Xingcheng, Jiangyin) is generally cited as the world's largest bearing-steel producer (bg).
- **Japan:** the top tier for ultra-clean bearing steel (Sanyo, Daido, Aichi, Kobe).
- **EU:** Ovako (Sweden/Finland), Saarstahl, Georgsmarienhütte, DEW (Germany) and Ascometal (France).
- **US:** Metallus, Gerdau SSNA, Nucor, Steel Dynamics and Charter, mostly serving domestic demand.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Metallus (ex-TimkenSteel) | US | Canton, OH (Faircrest, Harrison) | About 2 Mt/yr melt (bg) | Monthly surcharge PDFs exist for Jun–Dec 2026, but could not be read | US leader in bearing and gear SBQ | [Metallus surcharges](https://metallus.com/surcharges/) |
| Gerdau Special Steel N.A. | US | Monroe, MI; Jackson, MI; Fort Smith, AR (bg) | bg | Not found | 2026 news not found | [Gerdau SSNA](https://gsn.gerdau.com/) |
| Nucor (Steel Memphis SBQ); Steel Dynamics; Charter Steel | US | Memphis, TN; Pittsboro, IN; Saukville, WI / Cleveland, OH (bg) | bg | Not found | — | bg |
| Sanyo Special Steel | Japan | Himeji | Leading SUJ2 bearing-steel maker (bg) | Not found | Merger into Nippon Steel announced 13 May 2026; brings Ovako under direct Nippon Steel control | [Sanyo news, 2026](https://www.sanyo-steel.co.jp/english/) |
| Daido Steel; Aichi Steel; Kobe Steel | Japan | Chita; Tokai; Kobe (bg) | bg | Not found | Supply NSK, NTN, JTEKT (bg) | bg |
| Ovako (Sanyo/Nippon Steel group) | EU | Hofors, Hällefors, Smedjebacken (SE); Imatra (FI) | Major European bearing-steel source; SKF is its key customer (bg) | Not found | 2026 news non-operational | [Ovako newsroom](https://www.ovako.com/en/newsroom/) |
| Saarstahl; Georgsmarienhütte; Swiss Steel/DEW; Ascometal | EU | Völklingen; Georgsmarienhütte; Witten/Siegen; Hagondange (bg) | bg | Not found | Ownership status in 2026 not verified | bg |
| CITIC Pacific Special Steel (Xingcheng); Dongbei Special Steel | China | Jiangyin; Dalian (bg) | Largest bearing-steel volumes (bg) | GCr15 price not found | Main Chinese source of bearing and gear bar | bg |
| Mexico | Mexico | — | No bearing-grade SBQ mill verified | — | Frisa (Monterrey) is a forger and buyer, not a steelmaker (bg) | — |

**Price.** Not found; MEPS, Argus and SMM GCr15 data and the Metallus surcharge PDFs were not readable.
- **Proxy:** US HRC was $1,310/short ton on 16 Nov 2026 (see FE).
- *Estimate (est.):* alloy SBQ and bearing bar trade at a meaningful premium to HRC plus alloy surcharges (Cr, Mo, Ni).

**Lead time.** Not found.
- Cleveland-Cliffs says US steel "lead times are extended" (Q3 2026).
- *Planning assumption (est.):* 8–14 weeks for alloy SBQ bar, longer for vacuum-degassed bearing grades.

**Recent changes (Jun–Nov 2026).**
- **Sanyo Special Steel.** Being absorbed into Nippon Steel (announced May 2026).
- **US steel supply.** Imports "well below historical levels" (Cliffs, Q3 2026). This likely tightens SBQ too (inference).
- **Capacity.** No new SBQ capacity or closures found.

**Regional picture.**
- **US:** largely self-sufficient in gear and bearing SBQ behind 50% tariffs.
- **Japan:** the premium bearing-steel source; Japanese bearing makers buy domestically.
- **EU:** strong (Ovako supplies SKF; German mills supply Schaeffler, bg) but cost-pressured.
- **China:** largest and cheapest.
- **Mexico:** imports bar.
- **SE Asia:** mostly bar processing and bearing assembly, not clean-steel melting (not verified).

**Confidence: low.** No 2026 prices, capacities or lead times were verified.

---

## CELL: Li-ion cells (cylindrical and prismatic, NMC and LFP)

**Where it is produced.** The IEA says China made **80% of global battery cells** in 2025. It also made 98% of LFP cathode and about two-thirds of nickel-based cathode ([IEA GCMO 2026](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf)).
- **Outside China:** cell making is led by Korean firms (LGES, Samsung SDI, SK On) and Japan's Panasonic, with plants in the US, EU (Poland, Hungary), Korea, Japan and Malaysia.
- **High-power cylindrical cells used in robots** come mainly from:
  - Samsung SDI and LGES (Korea, Malaysia)
  - Murata and Panasonic (Japan)
  - Molicel (Taiwan)
  - EVE, BAK and Lishen (China; EVE also in Malaysia)
- **LFP:** 55% of global EV batteries and 90% of storage batteries in 2025 (IEA).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| CATL | China (+ EU) | Ningde, Fujian; Debrecen, Hungary | No. 1 globally (bg); Q3 2026 revenue 165.2 bn yuan (+58.6% y/y) | China EV LFP prismatic cell 0.40 RMB/Wh ≈ **$60/kWh** (11 Nov 2026) | On the US DoD 1260H list since Jan 2025 (a sourcing risk for US buyers, bg) | [Fastmarkets, 25 Nov 2026](https://www.fastmarkets.com/insights/catl-shares-lithium-prices-fall-as-eu-hybrid-curbs-add-to-demand-concerns/); [TrendForce, 11 Nov 2026](https://www.trendforce.com/price/battery-price/battery_cell_and_pack) |
| BYD / FinDreams | China | Several (bg) | No. 2 globally (bg) | — | Blade LFP | bg |
| EVE Energy | China + SE Asia | Huizhou/Jingmen, China; **Kulim, Malaysia** | Malaysia is EVE's "first overseas mass-production facility" | — | Small cylindrical + LFP; a likely SE Asian source of robot cylindrical cells | [EVE, 18 Nov 2026](https://www.evebattery.com/en/news-1902) |
| LG Energy Solution | US; EU; Korea | Queen Creek, AZ; Holland, MI; Wrocław, PL; Ochang, KR | US **46-series cylindrical by end-2026**; North America cylindrical >20 GWh and ESS >70 GWh by end-2027; **high-power LFP 2170 from 2027** | — | Q3 2026 revenue KRW 9.6 tn, incl. KRW 416.9 bn of US production credits. Michigan unit's capital-payment deadline moved from end-2026 to end-2028 | [LGES Q3, 3 Nov 2026](https://news.lgensol.com/company-news/press-releases/5549/); [SMM, 2 Dec 2026](https://news.metal.com/en/newscontent/X7ZF26LLUIC4ZE4V4SHJMH3XHIKW65HYQGNRT6A-lg-energy-solution-extends-michigan-unit-funding-deadline-by-2-years) |
| Panasonic Energy | US; Japan | Sparks, NV; De Soto, KS; Wakayama (bg) | bg | — | 2170 cylindrical, mostly for Tesla (bg) | bg |
| Samsung SDI | SE Asia; EU; US | Seremban, Malaysia; Göd, Hungary; Kokomo, IN (StarPlus) (bg) | bg | — | High-power 21700 widely used in tools and robots (bg) | bg |
| Tesla | US | Austin, TX (4680); Sparks, NV (bg) | bg | — | Captive; not sold to others | bg |
| Ford BlueOval Battery Park | US | Marshall, MI (bg) | LFP under CATL licence; 2026 start planned (bg) | — | Status not checked | bg |
| ACC | EU | Billy-Berclau/Douvrin, France (bg) | bg | — | German and Italian plants paused (bg) | bg |
| Murata | Japan (+ China, Singapore) | Fukushima (bg) | bg | — | High-power 18650/21700 (ex-Sony) (bg) | bg |
| Mexico | Mexico | — | No cell production at scale found | — | — | — |

**Price (China; TrendForce, 11 Nov 2026).**

| Cell / pack | RMB/Wh | ≈ US$/kWh |
|---|---|---|
| EV LFP prismatic cell | 0.40 | 60 |
| EV NCM prismatic cell | 0.6215 | 93 |
| ESS LFP cell | 0.38 | 57 |
| LFP pack | 0.52 | 78 |
| NCM pack | 0.78 | 117 |

- **Other China quotes:**
  - Fastmarkets: 314Ah LFP ESS cell 0.34–0.38 RMB/Wh ($0.05–0.06/Wh) on 30 Oct 2026, down from 0.35–0.40 in late Sep ([Fastmarkets, 19 Nov 2026](https://www.fastmarkets.com/insights/china-maps-shift-to-market-based-energy-storage-what-does-it-mean-for-batteries/)).
  - SMM: a 50–60Ah NCM prismatic cell at $0.077/Wh ([SMM](https://www.metal.com/en/battery-cell-and-module), accessed 2 Dec 2026).
- **Global average:** the 2025 pack price was **$108/kWh** (−8%).
- **China vs US/EU gap (pack level only):** China packs were **30% cheaper than North America and 35% cheaper than Europe** in 2025. LFP packs were over 40% cheaper than NMC (IEA). No US or EU cell quote was found.
- **21700 cylindrical cell price:** not found.

**Lead time.** Not found. *Assumption (est.):* direct factory orders for catalogue high-power cylindrical cells about 3–6 months; Chinese LFP cells shorter. Fastmarkets reports "sufficient market supply" in China.

**Recent changes (Jun–Nov 2026).**
- **LGES US formats.** LGES confirmed US 46-series output by end-2026 and high-power LFP 2170 from 2027. Both are relevant to robots and AMRs.
- **China policy.** China's 15th Five-Year storage plan (13 Nov 2026) calls for curbing "excessive expansion" of lithium battery capacity.
- **China export-control pause.** The pause on battery, graphite-anode and cathode-technology controls now runs to 10 Jan 2027.
- **US Section 301 proposal (25 Nov 2026).** USTR proposed new country-by-country "overcapacity" tariffs covering Li-ion batteries ([SMM, 27 Nov 2026](https://news.metal.com/en/newscontent/TLGAXDPWOTHFE4RJZXC5UV3U3KYOZPVKRHBEXPA-smm-analysis-us-proposes-section-301-overcapacity-tariffs-solar-modules-and-storage-batteries-miss-out-on-exemptions)). Proposed caps:
  - China 20%
  - Vietnam 35%
  - Malaysia, Indonesia and Thailand 18%
  - EU, Japan, Korea and Taiwan 15%

  Comments are due 5 Jan 2027. This could change relative landed costs between regions.
- **US tax-credit rules (bg).** "Prohibited foreign entity" rules for US tax credits penalise Chinese-content cells from 2026.

**Regional picture.**
- **China:** cheapest and largest (LFP cells about $57–60/kWh).
- **SE Asia (Malaysia):** EVE and Samsung SDI cylindrical lines.
- **Japan:** Panasonic and Murata, high-quality cylindrical.
- **EU:** LGES Poland, SDI and CATL Hungary, ACC France; mostly EV formats.
- **US:** LGES Arizona/Michigan, Panasonic, Tesla, Ford; robot-relevant cylindrical and LFP formats only arrive late 2026–2027, at higher cost.
- **Mexico:** none.
- **Outside the six regions:** Korea and Taiwan (Molicel) are key high-power cylindrical sources.

**Confidence: medium.** China prices are well sourced. Non-China prices, cylindrical prices, lead times and many plant statuses (bg) are not.

---

## CHIP: advanced logic SoC/GPU dies and MCUs (where they are fabbed)

**Where it is produced.**
- **Foundry revenue, Q2 2026 (TrendForce):**

  | Foundry | Share |
  |---|---|
  | TSMC | 72.5% |
  | Samsung | 5.9% |
  | SMIC | 5.4% |
  | UMC | 3.9% |
  | GlobalFoundries | 3.2% |
  | Hua Hong | about 2.4% |

  By company headquarters: Taiwan about 78%, China about 8.5%, Korea about 6%, US about 3% ([TrendForce, 9 Sep 2026](https://www.trendforce.com/presscenter/news/20260909-13225.html); smaller shares computed from TrendForce revenue).
- **Leading edge (N3/N2):** essentially all in Taiwan in 2026.
  - TSMC Arizona Fab 1 runs N4. Arizona N3 starts 2H 2027; Kumamoto (Japan) 3 nm in 2028.
  - The only 2 nm-class output outside Taiwan is Intel 18A (Arizona, Oregon) and Samsung SF2 (Korea, and Taylor, TX ramping).
- **MCUs:** 40 nm and above are mostly made in vendors' own fabs (EU, Japan, US, Singapore). Newer 28 nm automotive MCUs move to TSMC (e.g., Infineon AURIX TC4xx). No share split by fab location was found.
- **NVIDIA Jetson Thor / Orin-class robot SoCs:** made at TSMC, so mainly Taiwan.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| TSMC | Taiwan (outside) + US + Japan | Hsinchu/Kaohsiung (N2), Tainan (N3); **Phoenix, AZ Fab 1 (N4)** | 72.5% of foundry revenue. AZ Fab 1 about 10k wafers/month, plan 30k. AZ Fab 2 (N3) volume 2H 2027; AZ Fab 3 (N2) about 2029. Arizona pledge $265B | **N2 about $30k/wafer; N3 about $20–27k** (press reports, not official) | 3Q26 wafer revenue mix: N2 8%, N3 33%, N5 28%; N3/N5 fully booked | [TSMC 3Q26, 15 Oct 2026](https://pr.tsmc.com/english/news/3346); [TrendForce, 16 Apr 2026](https://www.trendforce.com/news/2026/04/16/news-tsmc-n3-tightens-on-ai-demand-arizona-2nd-fab-3nm-volume-production-in-2h27-kumamoto-in-2028/); [Wikipedia: TSMC Arizona, ed. Nov 2026](https://en.wikipedia.org/wiki/TSMC_Arizona) |
| Intel Foundry | US | Fab 52, Chandler, AZ (18A); Oregon | About 30k wafers/month of 18A (unverified snippet) | Not found | Fab 52 operational since Oct 2025; yields reported improving in 2026 (partly rumour) | [Intel, 9 Oct 2025](https://www.intel.com/content/www/us/en/newsroom/news/client-computing/intel-unveils-panther-lake-architecture-first-ai-pc-platform-built-on-18a.html) |
| Samsung Foundry | Korea (outside) + US | Taylor, TX (2 nm) | 5.9% of foundry revenue; Taylor about 30% utilised (Sep 2026) | Not found | Tesla AI5 production began early; full volume likely 2027 | [Korea Times, 13 Jul 2026](https://www.koreatimes.co.kr/business/tech-science/20260713/samsung-taylor-fab-enters-production-phase-for-teslas-ai5-chip); [SamMobile, 16 Sep 2026](https://www.sammobile.com/news/push-to-make-tesla-chips-sees-samsungs-texas-fab-begin-production-early/) |
| Texas Instruments | US | Sherman, TX; Lehi, UT (300 mm) | Not found | TI MCU price rise of 10–15% expected Oct 2026 | MCU lead times 40+ weeks; buying Silicon Labs (announced Feb 2026) | [Fusion Worldwide, 29 Oct 2026](https://info.fusionww.com/blog/the-greensheet-october-2026) |
| GlobalFoundries | US / EU / SE Asia | Malta, NY; Dresden, DE; Singapore | 3.2% of foundry revenue. Dresden €1.1B expansion to >1M wafers/yr by end-2028 | — | Specialty nodes for MCUs, RF and power management | [Wikipedia: GlobalFoundries](https://en.wikipedia.org/wiki/GlobalFoundries) |
| SMIC | China | Shanghai, Beijing, Shenzhen, Tianjin | 5.4%; 3Q26 revenue $3.19B | — | US export controls make China a non-option for US-bound advanced AI SoCs | [SMIC, 12 Nov 2026](https://www.smics.com/en/site/news_read/7964) |
| JASM (TSMC with Sony, Denso, Toyota) | Japan | Kikuyo, Kumamoto | Fab 1 about 55k wafers/month (28/22, 16/12 nm); Fab 2 upgraded to 3 nm, volume 2028 | — | Logic for Sony and Denso | [Wikipedia: JASM](https://en.wikipedia.org/wiki/Japan_Advanced_Semiconductor_Manufacturing) |
| Rapidus | Japan | Chitose, Hokkaido | 2 nm pilot since Apr 2025; mass production late 2027 | — | Extra ¥631.5B state funding (Apr 2026) | [Wikipedia: Rapidus](https://en.wikipedia.org/wiki/Rapidus) |
| NVIDIA Jetson Thor (designer) | Wafers from TSMC (Taiwan; Blackwell also at AZ Fab 1) | — | — | **Jetson AGX Thor dev kit $3,499; T5000 module $2,999 at 1k units** (Aug 2025) | Humanoid-class robot computer | [CNX Software, 19 Aug 2025](https://www.cnx-software.com/2025/08/19/3499-nvidia-jetson-agx-thor-developer-kit-2070-tops-jetson-t5000-som-for-robotics-and-edge-ai/) |
| Mexico | Mexico | — | No logic or MCU wafer fab found (assembly and test only; not verified) | — | — | — |

**Price.**
- **Wafers:** N2 about $30k per 300 mm wafer; N3 about $20–27k (press reports).
- **Mature nodes:** TSMC mature-node prices reportedly +3–10% from Jan 2027, and MCU/PMIC makers weighing further rises (TrendForce, 5 Oct 2026, via [CircuitDigest](https://circuitdigest.com/news/mcu-and-sensor-lead-times-hit-26-weeks-as-chip-suppliers-weigh-more-price-hikes)).
- **Vendor notices:** Renesas and Altera +20–30% from 17 Jan 2027 ([Fusion, Nov 2026](https://info.fusionww.com/blog/the-greensheet-november-2026)).
- **MCU unit price:** not found. *Est.:* general 32-bit MCU $1–5; automotive $5–20.

**Lead time.**
- **Avnet (Q3 2026):** all MCU classes 26+ weeks. By vendor: Microchip 10–40, Renesas 18–36, Nordic 20–30 weeks.
- **Sourceability (15 Oct 2026):** select ST and other MCU families 40–52 weeks.
- **Fusion (Nov 2026):** ST 52–60+, Renesas >50, Silicon Labs 52 weeks on allocation.
- **Advanced SoCs and modules:** not found. N3 is fully booked.

**Recent changes (Jun–Nov 2026).**
- **Samsung Taylor:** AI5 production started early.
- **TSMC Arizona:** pledge raised to $265B.
- **Price rises:** a wave of MCU and mature-node increases (Oct 2026 – Jan 2027). Sourceability counted 27 notices from 20 makers in Q3.
- **Memory:** DRAM contract prices +10–15% QoQ in 4Q26 ([TrendForce, 1 Dec 2026](https://www.trendforce.com/presscenter/news/20261201-13333.html)), raising robot-computer module costs (inference).
- **US tariffs (sourcing impact only):** a narrow 25% Section 232 tariff on advanced compute chips (Jan 2026), with broad exemptions (bg via Wikipedia).

**Regional picture.**
- **US:** the only in-region source of leading-edge wafers (TSMC AZ N4 now, N3 from 2H 2027; Intel 18A; Samsung Taylor), plus TI and GF for MCUs and specialty logic.
- **Japan:** JASM (28–12 nm; 3 nm in 2028), Rapidus (2 nm, 2027), Renesas in-house MCUs.
- **EU:** GF Dresden, Infineon Dresden, ST Crolles/Agrate for MCUs; no leading edge.
- **China:** SMIC and Hua Hong for mature to 7 nm-class nodes; not usable for US-bound advanced AI chips.
- **SE Asia:** GF Singapore (mature foundry) and large assembly/test in Malaysia.
- **Mexico:** no fabs.
- **Bottom line:** Thor/Orin-class SoCs stay Taiwan-dependent until at least 2027.

**Confidence: medium.** Foundry shares and TSMC data are first-party or TrendForce. Wafer prices and Intel yields are press reports or rumours.

---

## IMG-SENSOR: CMOS image sensors

**Where it is produced.**
- **Sony** had about **50% of global CMOS image sensor revenue in 2025**, from fabs in Kyushu (Nagasaki, Kumamoto). That makes **Japan the main producing region** ([Wikipedia: Sony](https://en.wikipedia.org/wiki/Sony), citing two sources).
- **Others** (shares not verified):
  - Samsung (Korea): No. 2.
  - OmniVision (fabless; US-headquartered, Chinese parent Will Semi): No. 3, uses TSMC.
  - GalaxyCore and SmartSens (China): growing.
- **Exit:** SK hynix left the CIS business in 2025 ([TrendForce, 6 Mar 2025](https://www.trendforce.com/news/2025/03/06/news-sk-hynix-reportedly-exits-cis-to-focus-on-ai-memory-amid-weak-demand-and-fierce-china-competition/)).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Sony Semiconductor Solutions | Japan | Nagasaki; Kumamoto; new Koshi fab moving into a JV | About 50% of revenue (2025) | Not found | JV with TSMC ("Advanced Vision Semiconductor Manufacturing") signed 11 Aug 2026: Sony ¥465B, TSMC ¥282B. Volume production 2029; targets smartphones, autos and **robotics** | [Sony, 11 Aug 2026](https://www.sony-semicon.com/en/news/2026/2026081101.html); [Sony, 8 May 2026](https://www.sony-semicon.com/en/news/2026/2026050801.html) |
| TSMC / JASM | Japan (Taiwan parent) | Kumamoto | Logic wafers for Sony's stacked sensors | — | Minority JV partner | [TrendForce, 8 May 2026](https://www.trendforce.com/news/2026/05/08/news-tsmc-sony-to-form-jv-for-image-sensors-including-new-production-lines-for-ai-and-automotive-use/) |
| Samsung System LSI | Korea (outside) (+ possibly Austin, TX) | Korean fabs | No. 2 (share not verified) | Not found | Gaining share of Apple's image-sensor supply (May 2026) | Same TrendForce article |
| OmniVision | US HQ / China parent; fabless | TSMC (Taiwan); other foundries not verified | No. 3 (share not verified) | Not found | Picking up orders as Sony supply "instability" shifts demand (Nov 2026). China ownership is a compliance consideration for US robots | [Fusion, Nov 2026](https://info.fusionww.com/blog/the-greensheet-november-2026); [Wikipedia: OmniVision](https://en.wikipedia.org/wiki/OmniVision_Technologies) |
| onsemi (Hyperlux) | US | Fab sites not verified | Not found | Not found | Important for automotive and machine vision (bg) | — |
| Mitsubishi Electric + Sony | Japan | — | — | — | JV for AI vision-sensor solutions for factories (22 Jul 2026, headline only) | [Sony news list](https://www.sony-semicon.com/en/news/index.html) |

**Price.** Not found. *Estimate (est., low confidence):* automotive 8 MP or industrial global-shutter sensors $5–20 per unit.

**Lead time.** CIS-specific figure not found. Avnet (Q3 2026) puts "sensors and actuators" at 26+ weeks, and Fusion reports Sony supply instability (Nov 2026).

**Recent changes (Jun–Nov 2026).**
- **Sony–TSMC JV.** Made binding 11 Aug 2026; adds Japanese capacity, but only from 2029.
- **Mitsubishi Electric–Sony JV.** Announced 22 Jul 2026.
- **Demand shift.** Some orders moving from Sony to OmniVision (Nov 2026).

**Regional picture.**
- **Japan:** the core region (Sony, JASM logic).
- **US:** design (OmniVision HQ, onsemi), with little sensor wafer output.
- **China:** OmniVision's parent, GalaxyCore and SmartSens (low-cost tier).
- **EU:** ST makes specialty imaging and time-of-flight sensors (not verified).
- **SE Asia:** packaging only (not verified).
- **Mexico:** none.
- **Outside the six regions:** Korea (Samsung) and Taiwan (TSMC wafers for OmniVision).

**Confidence: low–medium.** Sony and TSMC facts are first-party. Other shares and all prices were not found.

---

## POWER-SEMI: MOSFET, GaN and SiC power devices

**Where it is produced.**
- **Silicon MOSFETs and discretes:** wafer fabs are spread across Europe, Japan, the US and China. Assembly is concentrated in China and SE Asia.
- **SiC substrates (n-type, 2025, TrendForce):**

  | Supplier | Country | Share |
  |---|---|---|
  | Wolfspeed | US | 27.6% |
  | SICC | China | 21.5% |
  | TankeBlue | China | 20.1% |

- **SiC substrate cost:** reportedly about **$400 per wafer in China versus about $1,200 in the West** ([TrendForce, 8 Jun 2026](https://www.trendforce.com/news/2026/06/08/news-onsemi-reportedly-plans-up-to-300-job-cuts-in-czech-plant-as-low-cost-chinese-sic-competition-intensifies/)).
- **Device-level shares** (Infineon, ST, onsemi and others): not verified.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Infineon | EU + SE Asia | Dresden (new fab opened Feb 2026); Villach, AT; **Kulim, Malaysia (SiC)** | Not verified | Power stages +10–50% QoQ (Oct 2026) | Power-stage lead times 80–90+ weeks (Oct 2026). Some GaN products barred from sale in China after an Innoscience patent ruling (Jun 2026) | [Fusion, Oct 2026](https://info.fusionww.com/blog/the-greensheet-october-2026); [TrendForce, 15 Jun 2026](https://www.trendforce.com/news/2026/06/15/news-infineon-found-to-infringe-innoscience-gan-patent-barred-from-selling-certain-products-in-china/) |
| STMicroelectronics | EU + SE Asia | Catania, IT (SiC); Norrköping, SE (SiC wafers); Ang Mo Kio, Singapore | Not verified | Not found | — | [Wikipedia: ST](https://en.wikipedia.org/wiki/STMicroelectronics) |
| onsemi | US / EU / SE Asia | Rožnov, CZ (SiC); Carmona, Philippines; others | Not verified | Price rises Oct 2026 | Lead times 50+ weeks, up to 2 years on some parts. Says in-house SiC wafer making is "no longer economically viable" and is moving to buying wafers. Up to 300 job cuts at Rožnov (Jun 2026) | [TrendForce, 8 Jun 2026](https://www.trendforce.com/news/2026/06/08/news-onsemi-reportedly-plans-up-to-300-job-cuts-in-czech-plant-as-low-cost-chinese-sic-competition-intensifies/); [Fusion, Nov 2026](https://info.fusionww.com/blog/the-greensheet-november-2026) |
| Wolfspeed | US | North Carolina (materials); Mohawk Valley, NY (device fab) | 27.6% of n-type SiC substrates (2025) | Quarterly revenue about $155M; non-GAAP gross margin −13% (quarter to 27 Sep 2026) | Left Chapter 11 on 29 Sep 2025. Conditional $1.5B, 30-year Department of War loan (7 Oct 2026) | [Wolfspeed, 7 Oct 2026](https://www.wolfspeed.com/company/news-events/news/wolfspeed-announces-conditional-30-year-loan-commitment-from-us-department-of-war-to-advance-domestic-wide-bandgap-supply-chain/); [Q1 FY27 release, 4 Nov 2026](https://assets.wolfspeed.com/uploads/2026/11/Wolfspeed_Q1_2027_Earnings_Release.pdf) |
| Nexperia (Netherlands-run; Wingtech-owned) | EU + SE Asia (+ UK) | Wafer fabs Hamburg, DE and Manchester, UK; assembly Seremban, MY and Cabuyao, PH | Not verified | **Prices +5–70% after Aug 2026**; another rise expected Jan 2027 | Lead times 36–40+ weeks (Oct) and about 52 weeks (Nov). Malaysia output being added. Partnership with Tata (India) (Sep 2026) | [Fusion, Oct](https://info.fusionww.com/blog/the-greensheet-october-2026) / [Nov 2026](https://info.fusionww.com/blog/the-greensheet-november-2026); [Wikipedia: Nexperia](https://en.wikipedia.org/wiki/Nexperia) |
| Nexperia China; SICC; TankeBlue | China | Dongguan (12-inch lines); SiC substrate plants | SICC 21.5%, TankeBlue 20.1% of SiC substrates | China SiC wafer about $400 | Nexperia China says it has fully domestic MOSFET and logic supply chains | [TrendForce, 2 Jun 2026](https://www.trendforce.com/news/2026/06/02/news-nexperia-china-says-mosfet-logic-ic-supply-chains-complete-as-independent-operations-largely-in-place/) |
| Rohm; Mitsubishi Electric; Toshiba | Japan (+ EU for Rohm's SiCrystal) | Miyazaki/Chikugo; Kumamoto; Kaga (bg); SiCrystal Nuremberg, DE (bg) | Not verified | Not found | SiC and IGBT majors; 2026 status not verified | bg |
| Vishay; Diodes Inc. | US HQ, global fabs | — | — | — | Vishay MOSFETs for AI servers 104+ weeks, automotive 52+ weeks. Diodes 40–55 weeks | [Fusion, Oct/Nov 2026](https://info.fusionww.com/blog/the-greensheet-november-2026) |
| Mexico | Mexico | — | No power-device fab found | — | — | — |

**Price.**
- **Silicon MOSFETs and discretes:** rising. Nexperia +5–70%, Infineon power stages +10–50%, onsemi increases in Oct 2026. Littelfuse/IXYS is exiting fast-recovery diodes (last-time buy 4 Jan 2027).
- **SiC:** the opposite trend. Chinese substrates cost about one-third of Western ones and are pushing prices down.
- **SiC device list prices:** not found.

**Lead time.**
- **MOSFETs and discretes:** about 40–55 weeks typical, on partial allocation. Outliers: up to 104+ weeks (Vishay, AI-server parts) and up to 2 years (some onsemi parts).
- **SiC:** not found; listed among the "tighter" categories (Sourceability, Q3 2026).

**Recent changes (Jun–Nov 2026).**
- **Nexperia split.** The China and EU halves now run as separate supply chains:
  - A Chinese court froze about $300M of Nexperia's China assets (31 Aug 2026).
  - Nexperia China launched 12-inch lines.
  - Nexperia sued Wingtech in a Dutch court (Oct 2026).

  As a result, a buyer's exposure depends on the legal entity and country of origin.
- **Wolfspeed:** Department of War loan offer (Oct 2026).
- **onsemi:** cutting in-house SiC wafer output.
- **Infineon GaN:** certain products barred in China.
- **TSMC GaN exit:** TSMC is exiting GaN foundry work (reported date mid-2027, not re-verified). GlobalFoundries licensed TSMC's GaN technology (Nov 2025).
- **Demand:** AI data-centre power demand is tightening MOSFET allocation.

**Regional picture.**
- **EU:** the strongest in-region base (Infineon, ST, Nexperia EU, onsemi Czech).
- **US:** SiC substrates and devices (Wolfspeed, onsemi) and discrete brands with mostly offshore fabs.
- **Japan:** Rohm, Mitsubishi Electric, Toshiba (SiC, IGBT).
- **China:** fast-growing in SiC substrates and now a self-contained Nexperia China.
- **SE Asia:** Infineon Kulim SiC, plus assembly hubs in Malaysia and the Philippines.
- **Mexico:** no fabs.

**Confidence: medium** on lead times, prices and Nexperia/Wolfspeed status; **low** on market shares.

---

# Part B: Tier 5 (raw materials)

## REO: rare-earth oxides (NdPr; heavy Dy/Tb): mining and separation

**Where it is produced.**

**Mining, 2025** ([USGS MCS 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf); total 390 kt REO):

| Country | kt REO | Share of world |
|---|---|---|
| China | 270 | 69% |
| United States | 51 | 13% |
| Australia | 29 | 7.4% |
| Myanmar (Burma) | 22 | 5.6% |
| Thailand | 4.8 | 1.2% |
| India | 2.9 | 0.7% |
| Madagascar | 2.7 | 0.7% |
| Russia | 2.6 | 0.7% |
| Brazil | 2.0 | 0.5% |
| Nigeria | 1.5 | 0.4% |

- Myanmar, Madagascar and Thailand figures are estimated from Chinese import data.
- Myanmar and Thailand are in the model's SE Asia region, but their ore (mostly ionic-clay heavy rare earths) goes to China for separation.

**Separation (oxides):**
- China accounts for about **85% of magnet rare-earth separation** in 2025, down from over 90% in 2023. The fall came from new US (MP) and Malaysian (Lynas) output ([IEA GCMO 2026](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf)).
- Heavy rare earths (Dy, Tb) are still almost entirely separated in China. Lynas Malaysia is the only commercial producer of separated heavy rare-earth oxides outside China (company claim).

**Stage split:**

| Stage | China | Largest non-China sources |
|---|---|---|
| Mining | 69% | US 13%, Australia 7% |
| Separation | about 85% | Malaysia, US |
| Metal | Dominant | MP Fort Worth, LCM (UK) |
| Magnets | about 94% | See MAGNET |

**Concentrate flow.** US mine output in 2025 was 51 kt REO. Exports of US concentrate fell from 37.5 kt to 14 kt as MP shifted to separating in-house (USGS).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| China Northern Rare Earth; China Rare Earth Group (bg) | China | Baotou, Inner Mongolia; Ganzhou, Jiangxi (bg) | China 270 kt mine output (69%); about 85% of separation | **NdPr (PrNd) oxide China, Sep 2026 avg RMB 729,500/t ≈ $108.7/kg** (Benchmark). Platts FOB China $112/kg (Jul 2026) | Production quotas; exports of 7 heavy REEs need licences | [Benchmark Q3 2026 review, 25 Sep / 9 Oct 2026](https://source.benchmarkminerals.com/article/ex-china-heavy-rare-earths-continue-to-surge-q3-2026-rare-earths-price-review); [S&P Global, 18 Aug 2026](https://www.spglobal.com/energy/en/news-research/latest-news/metals/081826-rare-earths-ndpr-oxide-sales-heard-below-support-levels-of-110kg-cif-north-america) (via search summary) |
| MP Materials | US | Mountain Pass, CA (mine + separation); Fort Worth, TX (metal) | **NdPr 1,018 t in Q3 2026** (+41% y/y); sales 1,020 t | Q4 2026 guidance about 1,000 t at about $100/kg (secondary report). DoD price floor $110/kg (10 years) | $150M DoD loan to expand heavy-REE separation. Sold heavy-REE (SEG+) concentrate to a US defence customer ($31.6M, Q3 2026) | [MP Q3 2026, 5 Nov 2026](https://investors.mpmaterials.com/investor-news/news-details/2026/MP-Materials-Reports-Third-Quarter-2026-Results/default.aspx); [IEA GCMO 2026](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf) |
| Lynas Rare Earths | Australia (outside) + **SE Asia (Malaysia)** | Mt Weld, WA (mine); Kalgoorlie, WA (cracking); **Kuantan, Malaysia (separation, incl. heavy REE)** | **NdPr 2,082 t, Sep-2026 quarter** (record); total REO 4,254 t; **Dy+Tb 23 t** | Average selling price **A$102.1/kg** (record; +88% y/y) | About 1-month Malaysia shutdown planned in the Dec-2026 quarter. DoD letter of intent (about $96M, NdPr floor $110/kg). Seadrift, Texas heavy-REE plant uncertain | [Kitco/Reuters, 29 Oct 2026](https://www.kitco.com/news/off-the-wire/2026-10-29/lynas-posts-55-revenue-jump-record-prices-flags-plant-shutdowns); [SMM, Oct 2026](https://news.metal.com/newscontent/104186440-lynas-q1-fy27-sees-record-ndpr-production-higher-prices-expansion-projects-advance); [Argus](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2748095-lynas-rare-earth-output-rises-in-3q) |
| Energy Fuels | US | White Mesa Mill, Blanding, UT | Separated NdPr since 2024 (bg) | Not found | Buying VAC (magnets) for $1.9B; close expected early 2027 | [Energy Fuels VAC page](https://www.energyfuels.com/vac-acquisition/) |
| POSCO International + ReElement Technologies | US (Korean sponsor) | US site (not named) | Planned 6,000 t/yr separation and purification; $200M | — | Southeast Asian feed → US refining → US magnets (announced May 2026) | [Korea Times, 22 May 2026](https://www.koreatimes.co.kr/amp/business/companies/20260522/posco-international-bets-big-on-us-rare-earth-supply-chain) |
| Neo Performance Materials (Silmet) | EU | Sillamäe, Estonia | Separation; **first heavy-REE batch Jun 2026** | — | Feeds the Narva magnet plant | [Mining.com, Jun 2026](https://www.mining.com/neo-performance-begins-producing-heavy-rare-earths-at-estonia-plant/) |
| Caremag (Carester) | EU | Lacq, France | Recycle 2,000 t/yr magnets + refine 5,000 t/yr concentrate → **about 600 t/yr Dy+Tb oxides**; start H2 / end-2026 | — | Offtake with Stellantis and Japanese buyers; €216M funding. Start-up not yet confirmed | [Carester](https://carester.fr/en/caremag); [SMM, 2026](https://news.metal.com/en/newscontent/103844521-Caremag-SAS-to-Launch-Europe’s-First-Large-Scale-Rare-Earth-Recycling-and-Refining-Plant-in-2026) |
| Solvay | EU | La Rochelle, France | Expanded separation (bg) | Not found | 2026 status not found | bg |
| Shin-Etsu Chemical | Japan | Takefu, Fukui (separation since the 1960s) | New Fukui refinery about ¥35B (Jun 2026; timing not given) | — | Japan currently imports oxides, including Lynas supply via Japanese partners (bg) | [nippon.com, 11 Jun 2026](https://www.nippon.com/en/news/yjj2026061100578/) |
| Iluka Resources | Australia (outside) | Eneabba, WA (refinery) | Light + heavy separated oxides; **commissioning 2027**; capex A$1,101M to 30 Jun 2026; about 60% built | — | A$1.65B Australian government loan; first offtake signed | [Motley Fool AU, 28 Jul 2026](https://www.fool.com.au/2026/07/28/iluka-resources-h1-2026-results-rare-earths-milestones-and-production-update/); [Mining Weekly, 26 Jun 2026](https://www.miningweekly.com/article/eneabba-rare-earths-refinery-australia-update-2026-06-26) |
| Myanmar ionic-clay mines (Kachin State) | SE Asia | Kachin State | 22 kt REO (2025, USGS est.) | — | Main heavy-REE feed for China. Conflict disruption since the Kachin Independence Army seized areas in 2024 (IEA) | USGS; IEA |
| Serra Verde | Brazil (outside) | Minaçu, Goiás (bg) | bg | **Dy price floor $575/kg** (deal-specific) | — | [Benchmark](https://source.benchmarkminerals.com/article/ex-china-ndpr-prices-slip-below-110-kg-price-floor-as-oversupply-builds) |

**Price.**

*NdPr oxide:*
- **2025 average:** $69/kg FOB China (USGS, Argus).
- **Peak:** about **$125/kg in Feb 2026**, nearly double in seven months (IEA).
- **Sep 2026:** China about $108.7/kg (RMB 729,500/t). Ex-China CIF Europe/North America **$106.5/kg**, below the $110/kg US floor (Benchmark).
- **Jul 2026 (Platts):** FOB China $112/kg; CIF North America $115/kg; August trades $115–120/kg (S&P, via search summary).
- **Undated low:** Benchmark separately reported ex-China NdPr at $95/kg (date unclear).
- **November:** China's rare-earth price index fell to 254.7 on 9 Nov 2026 ([REEx](https://rareearthexchanges.com/?p=192489)).
- **Gap:** for NdPr, China and ex-China prices are roughly equal (within ±5%). There is no structural premium.

*Dysprosium oxide (Benchmark):*
- CIF Europe averaged **$3,500/kg in Sep 2026**, about **16.3× the China domestic price** (6.8× at end-Q2).
- Implied China price about $215/kg (my calculation).

*Terbium oxide (Benchmark):*
- CIF Europe **$6,745/kg in Sep 2026**.

*Other:*
- Yttrium oxide CIF North America is about 196× China (Benchmark).
- Western buyers face Dy/Tb premiums of "up to 10×" Chinese domestic rates ([REEx summary, 3 Nov 2026](https://rareearthexchanges.com/news/china-dysprosium-terbium-prices-november/); full text paywalled).

**Lead time.** Not found.
- Separated oxides trade mostly on long-term contracts.
- Benchmark describes ex-China heavy-REE supply as "acutely under-supplied" and light REEs as "oversupplied, though this dynamic is stabilising".

**Recent changes (Jun–Nov 2026).**
- **China export-control pause extended.** The pause on the Oct-2025 controls now runs to **10 Jan 2027** (announced 9 Nov 2026). The April 2025 heavy-REE licensing stays, and China began issuing general licences to selected exporters.
- **Ex-China heavy-REE premiums.** These widened sharply in Q3 2026.
- **New and growing capacity.** MP output +41% y/y; Lynas record NdPr output; Neo Silmet first heavy-REE batch (Jun 2026). Iluka slipped to 2027.
- **US price floors.** The $110/kg NdPr floor (MP, Lynas) and a $575/kg Dy floor (Serra Verde) set a minimum for non-China supply contracts.
- **US heavy-REE separation.** Funding via a $150M DoD loan to MP (IEA).
- **Middle East war (from 28 Feb 2026).** Higher sulphuric acid prices raised acid's share of rare-earth processing cash costs from about 5% to over 20% (IEA).

**Regional picture.**
- **China:** mining, separation and especially heavy REEs.
- **US:** the second-largest miner (Mountain Pass) and now a real NdPr separator; no commercial heavy-REE separation yet.
- **SE Asia:**
  - Myanmar and Thailand mine heavy-REE clays (feeding China).
  - Lynas Malaysia is the only non-China heavy-REE separator.
  - Malaysia bans raw REE exports.
  - Vietnam is minor.
- **EU:** separation and recycling start-ups (Silmet, Solvay, Caremag).
- **Japan:** separation know-how (Shin-Etsu), new refinery planned; relies on imported oxides (Lynas, bg).
- **Mexico:** none.
- **Outside the six regions:** Australia (Lynas mine; Iluka 2027) and Brazil (Serra Verde) are important.

**Confidence: high** for mining shares and separation share (USGS, IEA); **medium** for prices (several dated Benchmark/Platts figures, partly via summaries).

---

## FE: iron ore and steel

**Where it is produced** ([USGS MCS 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-iron-ore.pdf), 2025 estimates).

**Usable iron ore** (2.6 Gt world):

| Country | Share |
|---|---|
| Australia | 980 Mt (38%) |
| Brazil | 420 Mt (16%) |
| India | 310 Mt (12%) |
| China | 290 Mt (11%, low grade) |
| Iran | 93 Mt |
| Russia | 86 Mt |
| Canada | 69 Mt |
| South Africa | 66 Mt |
| Ukraine | 52 Mt |
| US | 38 Mt (1.5%) |
| Sweden | 26 Mt (1%) |
| Mexico | 7.7 Mt (0.3%) |

**Crude steel** (1.9 Gt world; [USGS iron and steel](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-iron-steel.pdf)):

| Country | Share |
|---|---|
| China | 980 Mt (52%) |
| India | 160 Mt |
| US | 82 Mt (4.3%) |
| Japan | 81 Mt (4.3%) |
| Russia | 65 Mt |
| Korea | 60 Mt |
| Germany | 38 Mt |
| Vietnam | 23 Mt |

*Estimates (est.):* EU-27 about 7% of crude steel; Mexico under 1%.

**Mining vs processing.** Ore comes mainly from Australia and Brazil (outside the six regions). Steelmaking is concentrated in China.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Rio Tinto | Australia (outside); Canada; Guinea | Pilbara; IOC Labrador; Simandou | Pilbara 83.4 Mt in Q3 2026. 2026 guidance: Pilbara 323–338 Mt, Simandou 5–10 Mt | **61% Fe CFR China avg $97/dmt Q3 2026** ($105 in Q2); $93 at end-Sep | Benchmark moved to 61% Fe from 1 Jan 2026 | [Rio Tinto Q3 2026, 14 Oct 2026](https://cdn-rio.dataweavers.io/-/media/content/documents/invest/financial-news-and-performance/production/2026/2026-third-qor.pdf) |
| Simandou (SimFer + WCS) | Guinea (outside) | Simandou | About 10 Mt/yr run-rate in Q3 2026; target 120 Mt/yr exports by end-2027 | 65% Fe index $113/dmt (Q3 2026) | Ramping faster than early guidance | [Fastmarkets, 2 Jul 2026](https://www.fastmarkets.com/insights/simandou-supply-growth-reshapes-outlook-for-freight-premiums-decarbonization-iron-ore-decoded-2026/); [Mining Weekly, 3 Jun 2026](https://www.miningweekly.com/article/guineas-simandou-iron-exports-surge-six-months-after-first-ore-2026-06-03) |
| Vale; BHP; Fortescue | Brazil; Australia (outside) | Carajás; Pilbara | Not re-checked | Carajás fines $111.12/t (52-week low, 13 Nov 2026) | — | [SMM, 13 Nov 2026](https://news.metal.com/newscontent/OURD6ZK4XNYORDFBEZGUMUVN245VSYG4Q4E3R4I-carajás-iron-ore-hits-52-week-low-falls-for-fourth-straight-session-in-china) |
| Cleveland-Cliffs | US | Minnesota/Michigan pellet mines (bg); Middletown, OH; Butler, PA | 4.15 Mt steel shipped Q3 2026 | Average selling price **$1,177/net ton** (Q3 2026) | $1B Middletown blast-furnace rebuild (DOE $500M; 2030) | [Cliffs Q3 2026, 19 Oct 2026](https://www.clevelandcliffs.com/news/news-releases/detail/705/cleveland-cliffs-reports-third-quarter-2026-results) |
| U.S. Steel (Nippon Steel) | US | Minntac/Keetac, MN (bg); Big River, Osceola, AR; Gary, IN; Mon Valley, PA | $1.9B direct-reduced-iron (DRI) plant at Big River broke ground 30 Oct 2026; Gary blast furnace #14 back in service (Sep 2026) | — | Mon Valley hot strip mill to 3.5 Mt/yr (late 2029) | [U.S. Steel, 30 Oct 2026](https://www.ussteel.com/media/newsroom/-/blogs/u-s-steel-breaks-ground-on-1-9-billion-arkansas-direct-reduced-iron-production-plant) |
| Nucor | US | US electric-arc-furnace (EAF) mills | — | **HRC $1,310/short ton (16 Nov 2026)**, 18th straight weekly rise; lead time 3–5 weeks | — | [GMK Center, 17 Nov 2026](https://gmk.center/en/news/nucor-has-once-again-raised-its-hot-rolled-coil-price-by-15-t/) |
| Ternium Mexico; ArcelorMittal Mexico; AHMSA | Mexico | Pesquería/Monterrey; Lázaro Cárdenas; Monclova (bg) | Mexico ore 7.7 Mt | Not found | AHMSA believed idle since its 2023 bankruptcy (bg) | bg |
| Baowu; China Mineral Resources Group | China | — | 52% of world crude steel | **62% Fe (Qingdao) $90.3/t CFR (27 Oct 2026)**; Dalian futures 674.5 yuan/t (2 Dec 2026) | China's state ore-buying group signed a long-term contract with Rio Tinto (Nov 2026 – May 2028) | [GMK, 29 Oct 2026](https://gmk.center/?p=130909); [SMM, 16 Nov 2026](https://news.metal.com/newscontent/54ZMU2DBONYZ32LRSORF2PIXOSQXJNQRHX4SCTI-mmi-daily-iron-ore-report-november-16) |
| Nippon Steel; JFE | Japan | Imports all ore | 4.3% of crude steel | — | Nippon Steel tested DRI from low-grade ore with 100% hydrogen (4 Nov 2026) | [Nippon Steel, 4 Nov 2026](https://www.nipponsteel.com/en/newsroom/news/2026/20261104_100.html) |
| LKAB; thyssenkrupp; ArcelorMittal Europe | EU | Kiruna/Malmberget, SE (bg); Duisburg, DE; Gijón, ES | Sweden 1% of world ore | **EU HRC €770–790/t** ex-works N. Europe (26 Nov 2026) | thyssenkrupp hydrogen tender for Duisburg DRI (23 Nov 2026) | [GMK, 26 Nov 2026](https://gmk.center/en/news/limited-imports-and-rising-costs-fuel-eu-hrc-price-increases-wsd/) |
| Hoa Phat; Formosa Ha Tinh; Krakatau | SE Asia | Dung Quat and Ha Tinh, Vietnam; Cilegon, Indonesia (bg) | Vietnam 23 Mt crude steel | Not found | Import ore | bg |

**Price.**
- **Iron ore:** 61% Fe CFR China averaged $97/dmt in Q3 2026. The 62% Fe series was about $90/dmt in late Oct to mid-Nov 2026.
- **HRC (hot-rolled coil):**

  | Market | Price (date) |
  |---|---|
  | US | $1,310/short ton (Nucor, 16 Nov 2026); Kallanish $1,350–1,400 (13 Nov); a year earlier $830–865 |
  | EU | €770–790/t (26 Nov 2026) |
  | China | Not found |

- **US vs EU gap (est.):** US HRC ≈ $1,440/metric t vs EU ≈ $900/t, about a 60% premium.

**Lead time.**
- US HRC: 3–5 weeks (Nucor, Nov 2026).
- Seaborne ore *(est.)*: Australia–China voyage about 2–3 weeks; Brazil/Guinea–China about 6–8 weeks.

**Recent changes (Jun–Nov 2026).**
- **Simandou:** ramping faster than expected.
- **Iron ore price:** fell from about $105 (Q2) to about $90 (Nov) on weak Chinese demand, high port stocks and Simandou.
- **China steel exports:** running at about 122 Mt/yr (Rio Tinto).
- **US prices and investment:** HRC up 18 weeks in a row; new US DRI and rolling investments.
- **EU:** buyers are pricing in carbon border tax (CBAM) costs and import quotas (WSD, Nov 2026).

**Regional picture.**
- **US:** has domestic ore (MN/MI pellets) and EAF/DRI steel, with very high prices behind tariffs.
- **Mexico:** small ore output; Ternium and ArcelorMittal Mexico are the main steelmakers.
- **China:** the price-setting buyer of most seaborne ore and maker of half the world's steel.
- **Japan:** imports all its ore.
- **EU:** LKAB is the only major ore source; mills are moving to DRI.
- **SE Asia:** Vietnamese and Indonesian integrated mills import ore.
- **Ore overall:** dominated by producers outside the six regions (Australia, Brazil, Guinea, India).

**Confidence: medium–high** for ore and HRC prices and first-party producer data; **medium–low** for Mexico and SE Asia status.

---

## AL: bauxite → alumina → primary aluminium

**Where it is produced** ([USGS MCS 2026: bauxite and alumina](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-bauxite-alumina.pdf); [aluminum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf); 2025 estimates).

| Stage (world total) | Main producers |
|---|---|
| Bauxite (440 Mt) | Guinea 150 Mt (34%); Australia 97 Mt (22%); China 87 Mt (20%); Brazil 33 Mt (7.5%); India 25 Mt (5.7%); Indonesia 10 Mt (2.3%); Jamaica 6.2 Mt |
| Alumina (150 Mt) | **China 93 Mt (62%)**; Australia 17 Mt (11%); Brazil 11 Mt (7%); India 8.2 Mt (5.5%); Russia 2.9 Mt; UAE 2.3 Mt; US 0.71 Mt |
| Primary aluminium (74 Mt) | **China 45 Mt (61%)**; India 4.2 Mt (5.7%); Russia 3.9 Mt (5.3%); Canada 3.3 Mt (4.5%); UAE 2.7 Mt (3.6%); Bahrain 1.6 Mt; Australia 1.5 Mt; Norway 1.3 Mt; Brazil 1.2 Mt; Malaysia 1.1 Mt (1.5%); Iceland 0.75 Mt; **US 0.66 Mt (0.9%)** |

- **China:** runs above its 45 Mt cap; 2026 output is on track to exceed a record 46 Mt ([Trading Economics, 2 Dec 2026](https://tradingeconomics.com/commodity/aluminum)).
- **Middle East:** about **8% of global primary aluminium**, rising to **one-fifth of supply outside China** (IEA).
- **Japan and Mexico:** neither has a primary smelter (USGS lists none).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Alcoa | US / EU / Australia / Brazil | Massena, NY; Warrick, IN (bg); San Ciprián, Spain; Pinjarra, WA (alumina) | 3Q26: aluminium 649 kt, alumina 2,467 kt. 2026 guidance: aluminium 2.4–2.6 Mt, alumina 9.5–9.6 Mt | **Realized $4,527/t (3Q26)**; alumina $353/t | Buying South32's bauxite, alumina and aluminium interests (about $3.1B cash; close H1 2027). Selling parts of the Massena East site | [Alcoa Q3 2026, 15 Oct 2026](https://news.alcoa.com/press-releases/press-release-details/2026/Alcoa-Corporation-Reports-Third-Quarter-2026-Results/default.aspx) |
| Century Aluminum | US | Mt. Holly, SC (229 kt/yr; restart of >50 kt idled capacity, full output planned mid-2026); Sebree, KY (bg) | US total 0.66 Mt (2025) | Not found | 2026 status page not reachable | [USGS MCS 2026 Aluminum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf) |
| Emirates Global Aluminium (EGA) | Middle East (outside) | Al Taweelah, Abu Dhabi; Jebel Ali, Dubai | UAE 2.7 Mt (2025) | — | Hit during the 2026 Middle East conflict. Al Taweelah **"75% restored"**, full capacity expected Q1 2027 | [Trading Economics, 2 Dec 2026](https://tradingeconomics.com/commodity/aluminum); [IEA GCMO 2026](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf) |
| China Hongqiao; Chalco (bg) | China | Shandong, Yunnan; nationwide | 61% of world primary | — | Smelters resumed or added potlines in Guangxi, Guizhou, Qinghai, Sichuan and Yunnan (2025) | USGS |
| Alcoa San Ciprián; Trimet; Aluminium Dunkerque (bg) | EU | San Ciprián, ES (228 kt/yr; restarted, full output mid-2026); Hamburg/Essen, DE; Dunkirk, FR (bg) | — | — | — | USGS |
| Hydro | Norway (EEA, outside EU) + EU + Qatar + Brazil | Norwegian smelters; Neuss, DE (bg); Qatalum (50%) | Norway 1.3 Mt | — | Qatalum exposed to Gulf disruption (bg); first aluminium from HalZero zero-emission process (19 Oct 2026) | [Hydro news](https://www.hydro.com/en/media/news/) |
| Press Metal | SE Asia | Samalaju and Mukah, Sarawak, Malaysia | Malaysia 1.1 Mt (2025) | — | — | USGS |
| Indonesian smelters (Inalum; Kalimantan Aluminium Industry; Hua Chin) | SE Asia | Kuala Tanjung; North Kalimantan (500 kt/yr, start around end-2025); Hua Chin 480 kt/yr | — | — | LME moving to approve Hua Chin metal for delivery (2026) | USGS; [Trading Economics](https://tradingeconomics.com/commodity/aluminum) |
| Guinea bauxite (SMB-Winning, CBG, others; bg) | Guinea (outside) | Boké region (bg) | 34% of world bauxite | — | Feeds mostly Chinese refineries (bg) | USGS |

**Price.**
- **LME / global benchmark:**

  | Date | Price | Source |
  |---|---|---|
  | Apr 2026 | Four-year high of almost $3,700/t | IEA |
  | May 2026 | $3,658/t (monthly average) | IMF via Alpha Vantage |
  | Oct 2026 | $3,061/t (monthly average) | IMF via Alpha Vantage |
  | 2 Dec 2026 | **$2,853/t** (−6.3% m/m, −1.7% y/y; 51-week low $2,819 on 18 Nov) | [Trading Economics](https://tradingeconomics.com/commodity/aluminum) |

- **US delivered:** Alcoa's realized price was $4,527/t in 3Q26, against an LME 3Q average of about $3,230/t (my average of IMF monthly data). The difference reflects the US Midwest premium, driven by the 50% Section 232 tariff, plus product premiums.
- **Context:** the 2025 US spot ingot average was 180 ¢/lb ≈ $3,970/t (USGS).
- **Midwest premium:** not found.

**Lead time.** Not found. Primary metal is commodity-traded. Ocean freight from the Gulf or Canada takes weeks *(est.)*.

**Recent changes (Jun–Nov 2026).**
- **Middle East conflict (from 28 Feb 2026).** About one-third of Gulf output was lost during the conflict (IEA).
  - Before the war, Gulf exports were over 10% of supply for the EU, Japan, Korea and Mexico, and just under 20% for the US (IEA).
  - EGA Al Taweelah is restoring capacity (full in Q1 2027).
  - Calcined petroleum coke, an anode input for smelters, also rose (green coke +35% Feb–Apr 2026).
- **Price retreat.** LME has fallen about 23% from its April peak.
- **Alcoa–South32 deal.** Approved 15 Oct 2026; close expected H1 2027.
- **China above cap.** Running over its 45 Mt cap.
- **Indonesia.** New Indonesian smelters (Hua Chin) are gaining LME delivery status.

**Regional picture.**
- **China:** dominates alumina and metal.
- **US:** a small primary producer (0.9%) that relies on Canada (3.3 Mt) and imports, so US prices carry a large tariff premium.
- **Mexico and Japan:** no primary smelting; both import (historically partly from the Gulf).
- **EU:** mid-sized smelters (Spain restart; Germany, France).
- **SE Asia:** a growing hub (Malaysia 1.1 Mt; Indonesia's new smelters; Indonesian bauxite).
- **Outside the six regions:** Guinea and Australia (bauxite), Australia (alumina), Canada, India, Russia and the Gulf (metal) are critical.

**Confidence: high** for shares and benchmark prices; **medium** for US premium and plant status.

---

## CU: copper mining and refining

**Where it is produced** ([USGS MCS 2026 Copper](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf), 2025 estimates).

| Stage (world total) | Main producers |
|---|---|
| Mining (23 Mt) | **Chile 5.3 Mt (23%)**; DRC 3.2 Mt (14%); Peru 2.7 Mt (12%); China 1.8 Mt (7.8%); Russia 1.3 Mt; **US 1.0 Mt (4.3%)**; Zambia 0.94 Mt; Australia 0.73 Mt; **Indonesia 0.71 Mt (3.1%; Grasberg outage)**; Kazakhstan 0.71 Mt; **Mexico 0.69 Mt (3.0%)**; Canada 0.50 Mt |
| Refining (29 Mt) | **China 14 Mt (48%)**; DRC 2.8 Mt (9.7%); Chile 1.7 Mt (5.9%); **Japan 1.4 Mt (4.8%)**; Russia 0.95 Mt; **US 0.85 Mt (2.9%)**; India 0.62 Mt; Korea 0.61 Mt; Germany 0.61 Mt; Poland 0.56 Mt; Kazakhstan 0.50 Mt; **Mexico 0.48 Mt (1.7%)**; Australia 0.46 Mt; Indonesia 0.40 Mt |

**Smelting.** The IEA says China has about **50% of global copper smelting**, up from about 15% in 2005, and "just under 50%" of refining capacity. Benchmark smelter fees (TC/RCs) settled at **$0/t for 2026**, the lowest ever, so smelters outside China are under margin pressure.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Freeport-McMoRan (US) | US | Morenci, AZ; **Bagdad, AZ**; Miami, AZ smelter (bg) | US mine 1.0 Mt (2025) | — | $4.5B Bagdad expansion approved 4 Nov 2026: copper to >400 Mlb/yr (+225 Mlb), first output mid-2030 | [Freeport, 4 Nov 2026](https://investors.fcx.com/investors/news-releases/news-release-details/2026/Freeport-Announces-Plans-to-Boost-U-S--Copper--Molybdenum-Production/default.aspx) |
| Freeport Indonesia (PTFI) | SE Asia | **Grasberg, Papua; smelters in Gresik, East Java** | Grasberg mill about 140 kt ore/day in Q3 2026 = **about 67% of pre-incident rates**; 80% by mid-2027, near full by end-2027. Smelting capacity incl. PT Smelting about **800 kt/yr cathode** | — | PTFI smelter was suspended after the Sep 2025 mud rush and **restarted late Aug 2026**. Mining rights extended for the life of the resource (Feb 2026) | [Freeport Q3 2026 update, 2 Oct 2026](https://investors.fcx.com/investors/news-releases/news-release-details/2026/Freeport-Provides-Third-Quarter-2026-Operational-Update/default.aspx) |
| Rio Tinto Kennecott | US | Bingham Canyon, UT (mine, smelter, refinery) (bg) | bg | — | — | bg |
| Aurubis Richmond | US | Augusta (Richmond County), GA (secondary smelter) | Recycling smelter (USGS: new secondary smelter in Georgia, 2025) | — | **Extended ramp-up**: furnace suspension-system modifications needed; FY2026/27 earnings guidance cut (24 Nov 2026) | [Aurubis press 2026](https://www.aurubis.com/en/media/press-releases/press-releases-2026) |
| Southern Copper (Grupo México) | Mexico | Buenavista del Cobre, Sonora (mine); La Caridad, Nacozari (smelter, refinery; bg) | Mexico mine 0.69 Mt, refined 0.48 Mt (2025) | Not found | 2026 status not verified (site blocked) | USGS; bg |
| Jiangxi Copper; Tongling Nonferrous; Zijin (bg) | China | Guixi; Tongling; others (bg) | China refined 14 Mt (48%) | — | Price-setting refiners | USGS; IEA |
| JX Advanced Metals / Pan Pacific Copper; Mitsubishi Materials; Sumitomo Metal Mining (bg) | Japan | Saganoseki; Naoshima; Toyo (bg) | Japan refined 1.4 Mt (4.8%) | — | Import concentrate (Chile, Peru, Indonesia) (bg) | USGS |
| Aurubis; KGHM; Boliden (bg) | EU | Hamburg, DE; Pirdop, BG; Głogów/Legnica, PL; Rönnskär, SE; Harjavalta, FI | Germany 0.61 Mt, Poland 0.56 Mt refined; Poland mine 0.41 Mt | — | Aurubis FY2025/26 EBT +46% to €516M (2 Dec 2026); Prysmian wire-rod deal (23 Sep 2026) | [Aurubis press 2026](https://www.aurubis.com/en/media/press-releases/press-releases-2026) |
| Codelco; Escondida (BHP) (bg) | Chile (outside) | Several | Chile 23% of mine output | — | Chilean output 425.5 kt in Oct 2026 (vs 387.9 kt prior month) | [Trading Economics, 2 Dec 2026](https://tradingeconomics.com/commodity/copper) |
| CMOC (Tenke Fungurume); Ivanhoe (Kamoa-Kakula) (bg) | DRC (outside) | Lualaba | DRC 14% of mine, 9.7% of refined | — | Strike at Tenke Fungurume disrupted output (Jun 2026) | IEA |

**Price.**
- **Global copper (IMF monthly average, via Alpha Vantage):** $13,512/t in May 2026; **$14,508/t in Oct 2026**.
- **Record:** the IEA notes a record above $14,000/t in May 2026. Trading Economics shows a 2026 COMEX high of **$6.85/lb** (≈ $15,100/t; my conversion) in Sep 2026.
- **Latest:** COMEX **$5.58/lb ≈ $12,290/t on 2 Dec 2026** (−12.6% m/m, +4.5% y/y) ([Trading Economics](https://tradingeconomics.com/commodity/copper); CFD-based, not an official benchmark).
- **US vs world gap:** not quantified. US tariffs on copper semi-products have pulled inventory into COMEX warehouses (IEA).

**Lead time.** Not found. Cathode trades off-the-shelf against annual contracts *(est.)*.

**Recent changes (Jun–Nov 2026).**
- **Grasberg recovery.** About two-thirds of normal in Q3 2026; the Gresik smelter restarted late Aug 2026.
- **Bagdad expansion.** Freeport's $4.5B project (Nov 2026; output 2030).
- **Aurubis Richmond (US recycling).** Ramp-up delayed (Nov 2026).
- **Middle East war.** Over 15% of primary copper uses sulphuric acid leaching (SX-EW). The DRC and Chile are most exposed to the acid shortage (IEA).
- **DRC.** Strike at Tenke Fungurume (Jun 2026).
- **Price.** Copper hit a record in Sep 2026, then fell about 13% in November.

**Regional picture.**
- **US:** mines about 1 Mt and refines 0.85 Mt; more mine output comes in 2030 (Bagdad).
- **Mexico:** a real mid-sized producer (0.69 Mt mine), which fits USMCA flows.
- **China:** refines half the world's copper from imported concentrate.
- **Japan:** a large smelter-refiner on imported concentrate.
- **EU:** Aurubis, KGHM, Boliden.
- **SE Asia:** Indonesia's Grasberg and Gresik (recovering).
- **Outside the six regions:** Chile, DRC and Peru dominate mining.

**Confidence: high** for shares and Freeport/Aurubis status; **medium** for spot prices (Trading Economics CFD and IMF monthly).

---

## LI: lithium chemicals (carbonate, hydroxide)

**Where it is produced.**
- **Mining, 2025** ([USGS MCS 2026 Lithium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf); 290 kt Li, excluding the US, which is withheld):

  | Country | kt Li | Share |
  |---|---|---|
  | Australia | 92 | 32% |
  | China | 62 | 21% |
  | Chile | 56 | 19% |
  | Zimbabwe | 28 | 10% |
  | Argentina | 23 | 8% |
  | Brazil | 12 | 4% |
  | Mali | 9.4 | 3% |
  | Canada | 5.6 | 2% |

- **Refining:** China's share rose from 70% in 2024 to **75% in 2025** (IEA). Most of the rest is Chilean carbonate, plus hydroxide from Australia, Korea, the US, Japan and Germany.
- **Ownership:** over 65% of new African lithium mining capacity is owned by Chinese companies (IEA).
- **Argentina:** capacity is about 275 kt LCE (lithium carbonate equivalent) by end-2026 ([Fastmarkets, 28 Oct 2026](https://www.fastmarkets.com/insights/lithium-cobalt-markets-cautious-on-chinas-demand-lme-week-2026/)).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Albemarle | US; Australia; Chile | Silver Peak, NV; Kings Mountain, NC; Kemerton, WA; Salar de Atacama | bg | Wodgina spodumene auction **$2,307/dmt CIF China**, 6% Li₂O basis (2 Sep 2026) | Kemerton partly idled (bg) | [SMM, 2 Sep 2026](https://news.metal.com/newscontent/104093779-smm-flash-albemarle-completes-wodgina-spodumene-concentrate-auction-at-us2307dmt-cif-china) |
| Lithium Americas (GM 38%; US DOE 5% equity) | US | Thacker Pass, NV | Phase 1 about 40 kt/yr Li₂CO₃ (bg) | — | Not yet operating; first output target about late 2027 (bg) | [Wikipedia: Thacker Pass](https://en.wikipedia.org/wiki/Thacker_Pass_lithium_mine) |
| Smackover Lithium (Standard Lithium / Equinor) | US | SW Arkansas (direct lithium extraction from brine); Franklin, E. Texas | Franklin early-stage study (PEA) 70 kt/yr (20 Oct 2026) | — | Binding offtake with LGES (31 Aug 2026). No final investment decision found | [Standard Lithium releases](https://www.standardlithium.com/news/press-releases/) |
| Empower (EIT) | US | Dallas, TX | Output target 4Q 2027 | Reference: US DDP carbonate **$18.75–22.00/kg** (25 Nov 2026) | 10-year offtake with Glencore, up to 100 kt, index-priced | [Fastmarkets, 1 Dec 2026](https://www.fastmarkets.com/insights/empower-glencore-to-reference-fastmarkets-prices-in-lithium-offtake-agreement-empower-ceo/) |
| Tesla; ExxonMobil | US | Robstown, TX (hydroxide refinery); Arkansas brine | bg | — | Not re-checked | bg |
| Ganfeng; Tianqi | China | Xinyu, Jiangxi; Suining, Sichuan (bg) | China refines about 75% | **China battery-grade carbonate 86,800 RMB/t avg (84,600–89,000) ≈ $13,050/t incl. VAT ≈ $11,550/t ex-VAT (2 Dec 2026)** | — | [SMM, 2 Dec 2026](https://news.metal.com/en/newscontent/EEDM4W3G5TN4C7JXQJHMFSMHVYDOGBO3ZLVSOSA-smm-lithium-carbonate-daily-review-on-december-2-the-average-spot-price-of-lithium-carbonate-rose-by-1500-yuanmt-and-the-most-traded-futures-contract-retreated-after-a-rapid-rise-before-closing-higher) |
| CATL (Jianxiawo lepidolite mine) | China | Yichun, Jiangxi | Restart "advancing" | — | A bearish supply factor | [Mysteel, 12 Nov 2026](https://www.mysteel.net/analysis/5148508-lithium-prices-hinge-on-spots-market-and-1q27-orders-despite-sustained-monthly-destocking) |
| Toyota Tsusho | Japan (+ Argentina) | Naraha hydroxide plant; Olaroz brine (bg) | bg | — | — | bg |
| AMG Lithium; Vulcan Energy | EU (Germany) | Bitterfeld (hydroxide); Landau / Frankfurt-Höchst (bg) | Small or early stage (bg) | — | — | bg |
| LitioMx (state company) | Mexico | Sonora | No output | — | Lithium nationalised; Ganfeng concessions cancelled 2023 (bg) | bg |
| SE Asia | SE Asia | — | No lithium chemical production found | — | — | — |

**Price.**

| Product | Price | Date | Source |
|---|---|---|---|
| China battery-grade carbonate | 86,800 RMB/t ≈ $11,550/t ex-VAT | 2 Dec 2026 | SMM |
| Same, earlier points | 93,800 RMB/t; 122,350 RMB/t | 3 Nov; 9 Oct 2026 | SMM |
| China EXW carbonate | 83,500–86,500 RMB/t | 25 Nov 2026 | Fastmarkets |
| Carbonate CIF China/Japan/Korea | **$12.80–15.00/kg** (vs $24.50–25.80 on 11 May 2026) | 27 Oct 2026 | Fastmarkets |
| Carbonate DDP US/Canada | **$18.75–22.00/kg** | 25 Nov 2026 | Fastmarkets |
| China battery-grade hydroxide | 103,400 RMB/t ≈ $15,550/t | 11 Nov 2026 | [TrendForce](https://www.trendforce.com/price/battery-price/li_co_ni) |
| Spodumene SC6 CIF China | About $1,590/t (TrendForce shows "159.00 USD/ton", read as $1,590; interpretation) | 11 Nov 2026 | TrendForce |
| Spodumene SC6 FOB Australia | Not found | — | — |

- **Gap (my calculation):** US-delivered carbonate costs about **60–100% more** than China ex-VAT.
- **Context:** the 2025 US contract average was $9,000/t (USGS). The IEA says lithium prices about doubled from Jan 2025 to Apr 2026.

**Lead time.** Not found.
- Chinese cathode makers buy mainly on long-term contracts.
- New Western offtakes run 10 years, index-priced (Empower–Glencore).

**Recent changes (Jun–Nov 2026).**
- **Price slide.** Prices slid from a May 2026 peak to 2026 lows in Nov–Dec. Reasons cited:
  - CATL's Jianxiawo mine restart
  - Ore imports into China
  - A weaker storage outlook
  - EU curbs on Chinese hybrid imports
- **Supply restarts and investment:** Bald Hill (MinRes) and Finniss (Core) restarted in Australia; Rio Tinto added $1.4B in Argentina ([Trading Economics](https://tradingeconomics.com/commodity/lithium)).
- **US offtakes:** LGES–Smackover (Aug 2026), LGES–Elevra Canadian spodumene (Oct 2026), Empower–Glencore (Nov 2026).
- **Zimbabwe:** shipments via Beira (Mozambique) delayed (Oct 2026). Zimbabwe's raw-lithium export restrictions also helped push prices up earlier (IEA).

**Regional picture.**
- **China:** sets the price and refines about three-quarters.
- **US:** small output (Silver Peak, Tesla Robstown); Thacker Pass, Smackover and Empower target 2027+; delivered costs well above China's.
- **EU:** AMG and Vulcan, small or early stage.
- **Japan:** Toyota Tsusho refines Argentine feed.
- **Mexico:** nationalised, no output.
- **SE Asia:** none.
- **Outside the six regions:** Australia (ore), Chile (brine and carbonate), Argentina, Zimbabwe and Canada are key.

**Confidence: medium–high** for prices (several dated sources agree); **low–medium** for US project status (bg).

---

## GRAPHITE: anode graphite (natural flake, spherical purified, synthetic, coated anode)

**Where it is produced.**
- **Natural graphite mining, 2025** ([USGS MCS 2026 Graphite](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf)): China 1.4 Mt of 1.8 Mt (**78–82%**; the text says 82%, the table rounds to 78%). Then Madagascar 80 kt, Tanzania 75 kt, Brazil 65 kt, Mozambique 60 kt, Russia 25 kt, India 17 kt.
- **Synthetic graphite:** China about 60% ([Fastmarkets, 17 Nov 2026](https://www.fastmarkets.com/insights/us-graphite-supply-exposed-to-china-despite-diversification-push/), citing NETL).
- **Battery-grade graphite / anode material:** China **over 90%** (IEA). The IEA projects China's mining share falls to 53% by 2035, but its battery-grade processing stays above 90%.
- **New Chinese-owned spherical graphite plants abroad:** Indonesia (Central Java), with others considered in Finland, Malaysia, Morocco, Oman and Sweden (USGS).
- **US imports:** in 2026 **Indonesia overtook China as the top supplier of synthetic graphite to the US** (Fastmarkets).

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| BTR New Material (bg) | China; SE Asia | Shenzhen; Indonesia plant (bg) | bg | — | Indonesia is now the top synthetic graphite supplier to the US (likely Chinese-owned plants; inference) | [Fastmarkets, 17 Nov 2026](https://www.fastmarkets.com/insights/us-graphite-supply-exposed-to-china-despite-diversification-push/); USGS |
| Shanshan; Putailai (bg) | China | Ningbo; Shanghai / Inner Mongolia (bg) | China >90% of anode | **High-end synthetic anode 52,800 RMB/t ≈ $7,940/t (11 Nov 2026)** | — | [TrendForce anode prices](https://www.trendforce.com/price/battery-price/anode_material) |
| Syrah Resources | US + Mozambique (outside) | **Vidalia, LA**; Balama, Mozambique | Vidalia **11.25 kt/yr** active anode material | — | Vidalia Phase 2 discussed (Nov 2026); US$15M DFC loan drawdown (25 Oct 2026) | [Syrah](https://www.syrahresources.com.au/); [Syrah news](https://www.syrahresources.com.au/news/vidalia-in-focus-with-louisiana-government-leaders) |
| NOVONIX | US | Chattanooga, TN | bg | — | MoU with ACP Technologies for fully domestic pitch-coated synthetic graphite (16 Sep 2026) | [NOVONIX, 16 Sep 2026](https://www.novonixgroup.com/news/novonix-and-acp-technologies-partner-to-strengthen-domestic-supply-chain-for-battery-grade-anode-materials/) |
| Westwater Resources | US | Kellyton, AL; Coosa deposit | Phase I 12.5 kt / Phase II 37.5 kt coated spherical graphite | — | US EXIM $25M (Aug 2026) | [Westwater](https://westwaterresources.com/) |
| Graphite One | US | Graphite Creek, AK; Warren, OH | $80M Phase 1 anode plant | — | Final Ohio air permit (2 Nov 2026) | [Graphite One news](https://www.graphiteoneinc.com/news/) |
| Resonac; Mitsubishi Chemical (bg) | Japan | bg | bg | — | Synthetic anode for Japanese cell makers | bg |
| Talga (bg) | EU (Sweden) | Vittangi / Luleå | bg | — | Early stage | bg |
| Vianode | Norway (EEA, outside EU); Canada | Herøya; St. Thomas, ON | — | — | Recycling partnerships (Jun and Sep 2026) | [Vianode news](https://www.vianode.com/news) |

**Price (China anode material, TrendForce, 11 Nov 2026).**

| Grade | Natural graphite anode | Synthetic graphite anode |
|---|---|---|
| High | 48,938 RMB/t ≈ $7,360/t | 52,800 RMB/t ≈ $7,940/t |
| Mid | 29,700 RMB/t ≈ $4,470/t | 29,060 RMB/t ≈ $4,370/t |
| Low | 22,300 RMB/t ≈ $3,350/t | 21,700 RMB/t ≈ $3,260/t |

- **Graphitisation (processing) cost:** 8,606–10,405 RMB/t.
- **Trend:** the IEA says synthetic anode prices roughly halved from 2022 to 2025, and the market stays oversupplied.
- **Not found:** flake 94–95% and spherical graphite prices (paywalled), and the China vs US price gap.

**Lead time.** Not found.

**Recent changes (Jun–Nov 2026).**
- **US tariffs.** Total US tariffs on Chinese graphite fell from **over 200% (Feb 2026) to about 35% (late Mar 2026)** after Supreme Court and US International Trade Commission rulings (IEA). The remainder is 25% Section 301, plus 10% Section 122 on synthetic graphite (Fastmarkets).
- **China export controls.** The pause on China's Oct-2025 anode-material controls runs to 10 Jan 2027. Spherical graphite exports from China to the US have been halted since Apr 2025 (IEA).
- **US projects.** Graphite One permit, Westwater EXIM loan, Syrah DFC drawdown, and US Army agreements to run two graphite processing facilities (Jun 2026).
- **Sourcing shift.** Indonesia replaced China as the top US synthetic graphite source.

**Regional picture.**
- **China:** dominates every stage.
- **SE Asia (Indonesia):** now the main non-China route into the US, though largely Chinese-owned.
- **US:** small but real (Syrah Vidalia operating); others pre-production.
- **Japan:** Resonac, Mitsubishi Chemical.
- **EU:** Talga (Sweden), with Vianode in nearby Norway; early stage.
- **Mexico:** small natural output (0.74 kt), not battery-grade.
- **Outside the six regions:** Mozambique, Madagascar, Tanzania and Brazil (mining) and Korea (POSCO Future M anode, bg).

**Confidence: low–medium.** Mining shares and anode prices are sourced; flake and spherical prices and most plant statuses are not.

---

## NI-CO: nickel and cobalt

**Where it is produced.**
- **Nickel mining, 2025** ([USGS MCS 2026 Nickel](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf); 3.9 Mt):

  | Country | Mt Ni | Share |
  |---|---|---|
  | **Indonesia** | 2.6 | **67%** |
  | Philippines | 0.27 | 7% |
  | Russia | 0.20 | 5% |
  | New Caledonia | 0.14 | 3.6% |
  | Canada | 0.14 | 3.6% |
  | China | 0.12 | 3% |
  | Brazil | 0.07 | 1.8% |
  | Australia | 0.045 | 1.2% (−54%, mines on care and maintenance) |
  | US | 0.01 | 0.3% |

  The IEA expects Indonesia's share to rise above 70%.
- **Nickel refining:** Indonesia is the largest refined producer (nickel pig iron, matte, and mixed hydroxide precipitate (MHP) from high-pressure acid leaching (HPAL)). China does most battery-grade sulphate processing; Indonesia exported about 25% of its supply as matte to China in 2025 (IEA).
- **Cobalt mining, 2025** ([USGS MCS 2026 Cobalt](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf); 310 kt): **DRC 230 kt (73–74%)**, Indonesia 44 kt (14%, from MHP), Russia 7.7 kt, Madagascar 3.9 kt, Australia 3.7 kt, Philippines 3.7 kt, Canada 3.5 kt.
- **Cobalt refining:** China **over 75%** (IEA). The rest comes from Finland, Japan, Canada, Norway and Belgium.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Tsingshan; Huayou (bg) | SE Asia (Indonesia); China | IMIP Morowali; Weda Bay; Huayou HPAL; Tongxiang | Indonesia 67% of nickel mining | **Indonesian MHP payable values $13,133/t Ni and $31,749/t Co (FOB, 2 Dec 2026)** | Reports of possible HPAL cuts of up to 50% (sulphuric acid shortage, water); unconfirmed | [SMM, 2 Dec 2026](https://news.metal.com/en/newscontent/B6OUGUACNSSLVQTTQVFCBDVSJCRZW5UGN32TCAY-smm-nickel-intermediate-product-daily-review-december-2-mhp-and-high-grade-nickel-matte-nickel-prices-rise-cobalt-prices-rise); [SMM, 4 Nov 2026](https://news.metal.com/newscontent/104204762-smm-nickel-flash-news-indonesia-signals-more-aggressive-nickel-ore-rkab-cuts-for-2027) |
| Harita Nickel; Nickel Industries; PT Vale Indonesia (bg) | SE Asia (Indonesia) | Obi Island; Morowali; Sorowako/Pomalaa | bg | High-grade nickel matte $14,282/t Ni (2 Dec 2026) | — | SMM, 2 Dec 2026 |
| GEM (bg) | China + Indonesia | Jingmen; QMB Morowali | bg | China battery-grade nickel sulphate 29,620 RMB/t (11 Nov 2026) | — | [TrendForce](https://www.trendforce.com/price/battery-price/li_co_ni) |
| Nickel Asia (bg) | SE Asia (Philippines) | Surigao, others | Philippines 270 kt (2025) | — | Ore exporter. Indonesia–Philippines MOU: 200 kt ore/month to Indonesian smelters from Jun 2026 (IEA) | USGS; IEA |
| Sumitomo Metal Mining | Japan (+ Philippines) | Niihama refinery; Coral Bay / Taganito HPAL (Philippines) (bg) | bg | — | Class 1 nickel and cobalt | bg |
| Umicore / Jervois Finland; Terrafame | EU (Finland) | Kokkola (cobalt); Sotkamo (nickel sulphate) (bg) | bg | **Rotterdam standard-grade cobalt $17.40–21.20/lb (13 Nov 2026)** | China–Europe cobalt price gap has closed | [Fastmarkets, 23 Nov 2026](https://www.fastmarkets.com/insights/china-europe-cobalt-metal-arbitrage-closes-exchange-sentiment-up/) |
| Lundin (Eagle mine); Talon (Tamarack) | US | Michigan; Minnesota | US mine 10 kt Ni (2025), almost all from Eagle (bg) | — | Tamarack in permitting. Small pilot nickel refinery in Oklahoma (USGS). **No US cobalt refinery** | USGS |
| CMOC; Glencore; ERG (bg) | DRC (outside) | Tenke Fungurume/KFM; KCC/Mutanda; Metalkol | DRC 73–74% of cobalt mining | **Cobalt hydroxide $13.00–14.00/lb CIF China (27 Oct 2026)** | DRC quota 96.6 kt/yr for 2026–27 | [Fastmarkets, 28 Oct 2026](https://www.fastmarkets.com/insights/lithium-cobalt-markets-cautious-on-chinas-demand-lme-week-2026/); USGS |
| Vale Base Metals; Electra Battery Materials | Canada (outside) | Sudbury, Long Harbour; Ontario cobalt sulphate refinery | bg / commissioning | — | Electra: commissioning feed secured (Aug 2026); on budget (Oct 2026) | [Electra news](https://www.electrabmc.com/news/) |
| Mexico | Mexico | — | None found | — | — | — |

**Price.**
- **Nickel:**
  - LME 3-month **$16,025/t** (settlement, 1 Dec 2026) and $15,955 (2 Dec), after a November low of about $15,100 ([SMM, 2 Dec 2026](https://news.metal.com/en/newscontent/R2DZWTGBOAHKNVECHS4KEMS57PCBQB4JT7GCYPA-smm-nickel-midday-review-december-2-indonesian-quota-expectations-confirmed-shfe-nickel-reclaims-the-120000-level-with-midday-gains-exceeding-2); [Trading Economics](https://tradingeconomics.com/commodity/nickel)).
  - Shanghai (SHFE) about 121,600 RMB/t.
  - China nickel sulphate (22% Ni) 29,620 RMB/t, which is about $20,200/t of contained nickel incl. VAT (my calculation), a premium to LME.
- **Cobalt:**
  - Rotterdam metal $17.40–21.20/lb (13 Nov 2026); the 2026 peak was $25.65–27.10 (29 Jun).
  - LME cobalt about $46,575/t ≈ $21.1/lb (1 Dec 2026), +39% over the month ([Trading Economics](https://tradingeconomics.com/commodity/cobalt)).
  - Cobalt hydroxide $13–14/lb (27 Oct 2026).
  - Gap: the China–Europe gap is about zero (Fastmarkets).

**Lead time.** Not found.
- MHP and matte trade on payables, i.e. a percentage of a reference index.
- DRC cobalt ships under monthly quota caps (about 8,050 t/month).

**Recent changes (Jun–Nov 2026).**
- **Indonesia's 2027 nickel-ore quota.** The quota (RKAB) target is **225–250 Mt (wet)**, down from about 265 Mt in 2026 (announced 1 Dec 2026). The government's stated aim is LME nickel at $18–19k/t ([SMM, 1 Dec 2026](https://news.metal.com/en/newscontent/W7QL3CRB5WSK6DLWZUWYBSHK5N4T4RAJTYMJO3A-smm-nickel-flash-indonesia-eyes-225%E2%80%93250-million-mt-nickel-ore-quota-for-2027)). Indonesia also changed its ore pricing formula (Apr 2026) and imports Philippine ore (IEA).
- **DRC cobalt quota.** In force (96.6 kt/yr), with talk of tightening. SMM (2 Dec 2026) mentions a "sudden cobalt export ban in the DRC". **This is unconfirmed** by a second source, but it fits LME cobalt's +39% monthly rise.
- **Middle East war.** Raised sulphuric acid costs for Indonesian HPAL (Indonesia gets 75% of its sulphur imports from the Middle East) (IEA).
- **Surplus estimates conflict.** INSG: 19 kt (2026) and 70 kt (2027). SMM: about 800 kt (likely counting accumulated stocks).

**Regional picture.**
- **SE Asia:** the core nickel source (Indonesia mining and refining, Philippine ore) and a growing cobalt source (Indonesian MHP). Much of the Indonesian capacity is Chinese-controlled (bg).
- **China:** refines most battery-grade nickel sulphate and over 75% of cobalt.
- **Japan:** Sumitomo Metal Mining (Class 1 nickel and cobalt).
- **EU:** Finland (Kokkola cobalt, Terrafame nickel).
- **US:** tiny (Eagle mine); no cobalt refinery.
- **Mexico:** none.
- **Outside the six regions:** the DRC (cobalt), plus Canada, Russia, New Caledonia and Australia (nickel).

**Confidence: medium.** Prices and Indonesian policy are well sourced; the DRC "ban" and many plant statuses are not.

---

## SI: polysilicon and silicon wafers

**Where it is produced.**
- **Polysilicon:** China made **92.1% of world output in 2025**, and 9 of the top 10 producers are Chinese ([Bernreuter, 26 Aug 2026](https://www.bernreuter.com/newsroom/polysilicon-news/article/us-section-232-solar-import-hurdles-well-meant-not-well-done/)).
- **Semiconductor-grade (electronic-grade) polysilicon:** a different picture, led by Wacker (Germany/US) and Hemlock (US), with Tokuyama and Mitsubishi Materials (Japan) and OCI (Korea) ([Bernreuter manufacturers list](https://www.bernreuter.com/polysilicon/manufacturers/)). Shares not found.
- **300 mm prime wafers:** Japan is the largest region (Shin-Etsu Handotai, SUMCO). GlobalWafers (Taiwan), Siltronic (Germany) and SK Siltron (Korea) follow. *Est.:* Shin-Etsu plus SUMCO is roughly half the market.

| Producer | Country / region | Site | Capacity / share | Price (US$, date) | Notes | Source |
|---|---|---|---|---|---|---|
| Tongwei | China | Leshan; Baotou; Baoshan | About 910 kt; about 36% after its Lihao takeover | **China n-type CNY 39–40/kg ≈ $5.2–5.3/kg ex-VAT** (25 Nov – 2 Dec 2026) | Took over No. 5 producer Qinghai Lihao (Feb 2026) | [Bernreuter price trend, 2 Dec 2026](https://www.bernreuter.com/polysilicon/price-trend/); [InfoLink, 2 Dec 2026](https://www.infolink-group.com/spot-price) |
| GCL Tech | China | Xuzhou, Leshan, Baotou, Ordos | 480 kt | Granular CNY 40/kg (2 Dec 2026) | Granular (fluidised-bed) leader | Bernreuter |
| Daqo | China | Shihezi (Xinjiang), Baotou | About 350 kt; 3Q26 output 53,469 t | Selling price $4.12/kg vs cash cost $4.23/kg (3Q26) | Xinjiang origin effectively barred from the US (forced-labour law) | [Bernreuter, 4 Nov 2026](https://www.bernreuter.com/newsroom/polysilicon-news/article/polysilicon-margins-improve-across-the-board-in-third-quarter/) |
| Wacker Chemie | EU + US | Burghausen, Nünchritz (DE); Charleston, TN | About 75 kt; No. 1 in semiconductor grade | Polysilicon sales €224.9M in 3Q26 | Electronic-grade sales growing; will not close Charleston (mostly electronic grade) | [Bernreuter, 6 Sep 2026](https://www.bernreuter.com/newsroom/polysilicon-news/article/speculation-on-closure-of-wacker-s-polysilicon-plant-in-the-us/) |
| Hemlock Semiconductor (Corning) | US | Hemlock, MI | About 35 kt; No. 2 in semiconductor grade; CHIPS award $325M (Jan 2025) | **Non-China polysilicon index $18.50/kg** (range $12.0–26.7, 2 Dec 2026) | Supplies GlobalWafers Sherman (bg) | [InfoLink](https://www.infolink-group.com/spot-price) |
| OCI TerraSolar (OCI TerraSus) | SE Asia (Malaysia) | Bintulu, Sarawak | 35 kt; doubling to 70 kt by 2029 | — | Main non-China solar-grade source; negotiating with a US customer | [Bernreuter, 1 Sep 2026](https://www.bernreuter.com/newsroom/polysilicon-news/article/weak-demand-still-weighed-on-polysilicon-makers-results-in-q2/) |
| Tokuyama; Mitsubishi Materials | Japan | bg | Electronic grade | Not found | — | Bernreuter |
| Shin-Etsu Handotai; SUMCO | Japan | bg | No. 1 and No. 2 in wafers (shares not verified); SUMCO FY2025 sales ¥409.6B | Not found | — | [SUMCO IR](https://www.sumcosi.com/english/ir/) |
| GlobalWafers America | US (Taiwan parent) | Sherman, TX | Opened May 2025 | Not found | 300 mm wafers for TSMC Arizona and TI | [Wikipedia: GlobalWafers](https://en.wikipedia.org/wiki/GlobalWafers) |
| Siltronic | EU + SE Asia + US | Burghausen, Freiberg (DE); Singapore; Portland, OR | bg | Not found | — | [Wikipedia: Siltronic](https://en.wikipedia.org/wiki/Siltronic) |

**Price.**
- **China polysilicon:** n-type CNY 39–40/kg ≈ $5.2–5.3/kg ex-VAT; global average $5.61/kg (2 Dec 2026).
- **Non-China polysilicon:** $18.50/kg (InfoLink), **about 3.5× China**.
- **US floor:** Section 232 minimum import price of **$21/kg** from 4 Dec 2026.
- **Semiconductor-grade polysilicon and 300 mm prime wafers:** prices not found. *Est.:* about $100–150 per polished 300 mm prime wafer.

**Lead time.** Not found.
- Chinese solar-grade polysilicon is oversupplied, with high inventories.
- Electronic-grade polysilicon and prime wafers are sold on long-term contracts.

**Recent changes (Jun–Nov 2026).**
- **US Section 232 solar/silicon measure.** Announced 6 Aug 2026, effective 4 Dec 2026, regardless of origin:

  | Product | Minimum import price | Extra duty |
  |---|---|---|
  | Polysilicon | $21/kg | None |
  | Ingots and wafers | $100/kg | 15% |
  | Cells | 22 ¢/W | 15% |
  | Modules | 38 ¢/W | 15% |

  Whether it covers semiconductor prime wafers is unclear.
- **China polysilicon market.** The market regulator warned against below-cost sales (31 Jul 2026). Monthly output is being cut: about 108 kt in Oct, 97 kt in Nov, about 84 kt planned for Dec ([Bernreuter, 2 Nov 2026](https://www.bernreuter.com/newsroom/polysilicon-news/article/why-polysilicon-futures-trade-much-lower-than-the-spot-price/)).
- **OCI Malaysia.** Plant doubling announced (Sep 2026).

**Regional picture.**
- **China:** solar-grade volume and price setter, largely shut out of US supply by Section 232 floors and forced-labour rules.
- **US:** Hemlock and Wacker Charleston (electronic grade); GlobalWafers Sherman (300 mm).
- **EU:** Wacker, Siltronic.
- **Japan:** Tokuyama and Mitsubishi Materials polysilicon; Shin-Etsu and SUMCO, the core of world 300 mm wafer supply.
- **SE Asia:** OCI Malaysia; Siltronic Singapore.
- **Mexico:** none.

**Confidence: high** for polysilicon prices, China share and Section 232; **low** for semiconductor wafer shares and prices.

---

# Part C: Important producers outside the six regions

| Country | What it supplies (share of world, 2025 unless noted) | Who | Suggested treatment |
|---|---|---|---|
| **Taiwan** | **CHIP:** TSMC has 72.5% of foundry revenue and essentially all N3/N2 output in 2026. UMC 3.9%. OmniVision sensor wafers. **CELL:** Molicel high-power 21700 (bg). **SI:** GlobalWafers (No. 3 wafer maker) | TSMC, UMC, GlobalWafers, Molicel | **Add as a region.** It is the sole source of the robot SoC tier until TSMC Arizona N3 (2H 2027) |
| **South Korea** | **CELL:** LGES, Samsung SDI, SK On home plants. **ESTEEL:** POSCO high-grade NOES. **CHIP:** Samsung Foundry 5.9%. **IMG-SENSOR:** Samsung No. 2. **GRAPHITE:** POSCO Future M anode (bg). **CU:** refined 0.61 Mt. **SI:** SK Siltron | LGES, SDI, SK On, POSCO, Samsung | **Add as a region**, or model Korean firms through their US, EU and Malaysia plants |
| **Australia** | **REO** 7.4% mining (Lynas Mt Weld; Iluka Eneabba refinery 2027). **LI** 32% mining. **Bauxite** 22%; **alumina** 11%. **Iron ore** 38%. **CU** 3% mine. **NI** about 1% (mines idled) | Lynas, Iluka, Albemarle/Greenbushes, PLS, Rio Tinto, BHP, Fortescue, Alcoa (Pinjarra) | **Add as a raw-material region or outside-source node.** It is the main allied source for REO, LI, bauxite/alumina and FE |
| **Chile** | **CU** 23% mine, 5.9% refined. **LI** 19% mine, and the main non-China carbonate refiner | Codelco, BHP (Escondida), SQM, Albemarle | Outside source (CU, LI) |
| **Peru** | **CU** 12% mine | Various (bg) | Outside source |
| **DRC** | **Cobalt** 73–74% mine (export quota). **CU** 14% mine, 9.7% refined | CMOC, Glencore, ERG, Ivanhoe | Outside source; high policy risk |
| **Guinea** | **Bauxite** 34%. **Iron ore:** Simandou ramping (about 10 Mt/yr run-rate; 120 Mt/yr target by end-2027) | SMB-Winning, CBG, Rio Tinto (Simfer) | Outside source (AL, FE) |
| **Brazil** | **Iron ore** 16%. **Bauxite** 7.5%; **alumina** 7%. **REO:** Serra Verde (Dy price floor $575/kg). **Graphite** 4% | Vale, Serra Verde | Outside source |
| **Canada** | **Primary aluminium** 3.3 Mt (4.5%; the main US import source). **Nickel** 3.6%. **Cobalt** refining (Electra). **Iron ore** 2.7% | Rio Tinto, Alcoa, Vale, Glencore, Electra | Outside source; close to the US (could merge with the US as "North America") |
| **India** | **Iron ore** 12%; **crude steel** 8%. **Primary aluminium** 5.7%. New NdFeB plant (Proterial, 1,200 t/yr). Nexperia–Tata partnership | JSW, Tata, Vedanta, Hindalco | Outside source |
| **Middle East (UAE, Bahrain, Saudi Arabia, Qatar, Oman)** | **Primary aluminium** about 8% of world (one-fifth of ex-China supply); hit by the 2026 conflict | EGA, Alba, Ma'aden, Qatalum, Sohar | Outside source with disruption risk |
| **Russia** | **Nickel** 5%. **Primary aluminium** 5.3%. **REO** 0.7% | Nornickel, Rusal | Outside; sanctions risk |
| **Zimbabwe, Argentina, Mali** | **LI** 10%, 8% and 3% of mining | Chinese-owned mines (Zimbabwe, Mali) | Outside source |
| **Mozambique, Madagascar, Tanzania** | **Natural graphite** about 3–4% each | Syrah (Balama), others | Outside source |
| **New Caledonia** | **Nickel** 3.6% | bg | Outside source |
| **Norway, Iceland** (EEA, not EU) | **Primary aluminium** 1.3 Mt and 0.75 Mt. Vianode graphite | Hydro, Alcoa (bg) | Could fold into the EU region |
| **UK** | Rare-earth metals and alloys (Less Common Metals, owned by USA Rare Earth). Nexperia Manchester fab | LCM, Nexperia | Could fold into the EU region |
| **Israel** | Tower Semiconductor (about 0.9% of foundry revenue) | Tower | Minor |

**Inside SE Asia, note** that the model's SE Asia region already contains several key raw sources:
- **Myanmar:** heavy-REE clays, 5.6% of REO.
- **Indonesia:** 67% of nickel mining, 14% of cobalt, Grasberg copper, new aluminium smelters.
- **Philippines:** 7% of nickel.
- **Malaysia:** Lynas heavy-REE separation, OCI polysilicon, Infineon SiC, EVE and Samsung SDI cells.

---

# Couldn't access

Pages that could not be opened or read (blocked, error, paywall, unreadable PDF). The URL is listed with what was needed from it.

**Opened by me (lead researcher)**

| URL | Problem | What I needed |
|---|---|---|
| https://www.spglobal.com/energy/en/news-research/latest-news/metals/093026-north-american-rare-earths-at-new-highs-on-us-stockpiling-tight-chinese-exports | 403 | Sep 2026 Platts NdPr, Dy and Tb prices, CIF North America vs FOB China |
| https://www.aol.com/news/rare-earth-magnet-users-jolted-103239892.html | 404 | Ex-China NdFeB magnet price premium vs China |
| https://www.mining.com/?p=1179474 | 403 | IEA 2026 refining-share coverage (covered instead from the IEA PDF) |
| https://rareearthexchanges.com/news/china-dysprosium-terbium-prices-november/ | Paywall | Nov 2026 China NdPr, Dy and Tb oxide prices; Western Dy and Tb prices |
| https://www.metal.com/prices/201102250247 | Login required (per search result; not fetched) | SMM Dy oxide price, Nov 2026 |
| https://www.metal.com/Rare-Earth-Magnets | Login required (per search result; not fetched) | SMM NdFeB N52 and other magnet-blank prices, 2026 |
| https://www.ega.ae/en/media-releases | 404 | EGA Al Taweelah damage and restoration timeline; EGA US smelter project |
| https://www.aurubis.com/en/media/press-releases/press-releases-2026 (individual 2 Dec 2026 FY release) | Release page not found (404 on direct link) | Copper premium for 2027, cathode output, Richmond status detail |
| https://www.hydro.com/en/media/news/2026/ | 404 (Q3 2026 release not read) | Extrusion volumes, billet premiums, Qatalum status |
| https://centuryaluminum.com/news-releases | 404 | Mt. Holly restart status, new US smelter project, Q3 2026 results |
| https://southerncoppercorp.com/eng/ | 403 | 2026 Mexican copper output (Buenavista, La Caridad) and projects |
| https://www.elektrisola.com/en/company/locations and https://www.elektrisola.com/ | 404 / placeholder page | Elektrisola magnet-wire plant locations (Mexico, Malaysia, etc.) |
| https://nemak.com/investors/ | Page loads but no data; 3Q26 PDF not opened | Nemak Q3 2026 volumes and casting plant list |
| WebSearch | Session search budget (200) used up | Further "newest / what replaced" checks for CU, AL, AL-ALLOY, CU-WIRE (e.g., LME vs COMEX spread, Midwest premium, billet premium, magnet-wire premium) |

Useful pages **not attempted** (likely blocked or worth opening in a browser):
- https://www.spglobal.com/energy/en/news-research/latest-news/metals/101626-pentagon-magnet-ban-likely-to-require-waivers-as-2027-deadline-nears (S&P pages returned 403 elsewhere): 2027 US defence magnet-ban details and ex-China magnet capacity.
- https://s22.q4cdn.com/529358580/files/doc_news/2026/FCX_261027_3Q_2026_Earnings_Release.pdf: Freeport Q3 2026 realized copper price and unit costs.

**From the battery-materials helper**

| URL | Problem | What was needed |
|---|---|---|
| https://www.spglobal.com/energy/en/news-research/latest-news/metals/110226-indonesia-signals-further-nickel-ore-quota-cuts-as-global-surplus-weighs-on-prices | 403 | Platts nickel prices; Indonesia ore quota |
| https://www.spglobal.com/energy/en/news-research/latest-news/metals/101226-trade-review-asian-lithium-market-likely-to-ease-late-q4-on-feedstock-arrivals | 403 | Platts lithium hydroxide and spodumene prices |
| https://www.spglobal.com/energy/en/news-research/latest-news/metals/101326-trade-review-asian-cobalt-market-to-remain-pressured-in-q4-amid-lackluster-demand | 403 | Cobalt and hydroxide prices |
| https://www.metal.com/lithium/202311300003 | Login required | SC6 spodumene CIF China values |
| https://www.fastmarkets.com/metals-and-mining/battery-raw-materials/lithium/lithium-prices/ | No values shown | Lithium price assessments |
| https://www.fastmarkets.com/metals-and-mining/battery-raw-materials/graphite/ | No values shown | Flake and spherical graphite prices |
| https://www.mining.com/commodity/graphite/ (also /lithium/, /cobalt/, /nickel/) | 403 | News lists |
| https://investors.albemarle.com/news-releases | 404 | Albemarle Q3 2026; Kemerton and Kings Mountain status |
| https://www.lithiumamericas.com/news ; https://lithiumamericas.com/news/default.aspx ; https://lithiumamericas.com/thacker-pass/default.aspx | Loaded without content | Thacker Pass 2026 status |
| https://www.standardlithium.com/investors/news-events/press-releases | No content | Smackover detail |
| https://v-er.eu/news/ | 404 | Vulcan Energy status |
| https://www.syrahresources.com.au/announcements ; https://www.syrahresources.com.au/investors/asx-announcements | 404 / no content | Syrah Balama and Vidalia volumes and prices |
| Syrah Sep-2026 quarterly PDF (ASX file server) | Fetch blocked by a permission rule | Balama prices and volumes |
| https://www.talgagroup.com/announcements/ | 404 | Talga Vittangi/Luleå status |
| https://westwaterresources.com/ (news section) | Empty template | Kellyton status |
| https://www.terrafame.com/news-from-the-mine.html | 404 | Terrafame nickel sulphate status |
| https://talonmetals.com/news/ | No content | Tamarack status |
| https://www.samsungsdi.com/sdi-now/sdi-news/index.html | HTTP 400 | Samsung SDI plant status (Seremban, Göd, Kokomo) |
| http://news.panasonic.com/global/press/ ; https://holdings.panasonic/global/corporate/investors/release.html | No content / 403 | Panasonic Energy De Soto and Sparks status |
| https://www.molicel.com/news/ | 404 | Molicel high-power cylindrical capacity and price |
| https://www.energytrend.com/pricequotes.html | 404 | Cell price quotes |
| https://about.bnef.com/insights/clean-transport/ | No 2026 survey yet | 2026 battery pack price survey (usually December) |
| https://en.wikipedia.org/wiki/Ford_BlueOval_Battery_Park_Michigan | 404 | Ford Marshall LFP plant status |

**From the semiconductor helper**

| URL | Problem | What was needed |
|---|---|---|
| https://www.semi.org/en/news-media-press-releases/semi-press-releases | 403 | Q3 2026 silicon wafer shipments; fab capacity by region |
| https://investor.wolfspeed.com/news-releases | 404 | Wolfspeed 2026 releases (used wolfspeed.com instead) |
| https://assets.wolfspeed.com/uploads/2026/11/Wolfspeed_Q1_2027_Earnings_Release.pdf | Fetch tool could not read; decoded locally (medium confidence) | Q1 FY27 figures; Mohawk Valley / Siler City detail |
| https://www.nexperia.com/about/news-events/press-releases | 403 | Nexperia 2026 statements on supply and the China split |
| https://www.techpowerup.com/350487/ ; https://www.techspot.com/news/113023-intel-troubled-18a-chip-process-finally-running-smoothly.html | 403 | Intel 18A output and yields |
| https://www.yolegroup.com/press-release/ | 403 | CIS, SiC and power-device market shares |
| https://www.tsmc.com/english/news/3346 | 404 | TSMC 3Q26 (used pr.tsmc.com instead) |
| https://www.infineon.com/cms/en/about-infineon/press/press-releases/ | Navigation only | Power-semi shares; Kulim and Dresden status |
| https://www.sumcosi.com/english/ir/library/presentations.html | No content | 300 mm wafer price, demand and utilisation |
| https://en.wikipedia.org/wiki/Semiconductor_industry_in_Malaysia ; /Semiconductor_industry_in_Mexico ; /Rohm_(company) | 404 | Malaysia and Mexico back-end footprint; Rohm SiC status |
| Avnet Silica Q4 2026 Trendliner | Not reached | Q4 2026 lead times |

**From the steel helper**

| URL | Problem | What was needed |
|---|---|---|
| https://www.mysteel.net/daily-prices/7249713-non-grain-oriented-electrical-steel-prices-shanghai ; https://www.mysteel.net/daily-prices/7244206-non-grain-oriented-electrical-steel-prices-hangzhou | Price columns blank (paywall) | China NOES prices (yuan/t) |
| https://www.metal.com/flat-products/202302120009 | Login required | SMM NOES 50W800 price level |
| https://www.clevelandcliffs.com/_assets/_a633a2ae81aed054642af0480f020f83/clevelandcliffs/db/1185/12008/description/CLF_SurchargeTable_Electrical_102026.pdf | Unreadable PDF | Cliffs electrical-steel surcharges (Oct 2026) |
| https://www.sanyo-steel.co.jp/system/upload/news_en/20261106_en.pdf ; https://www.sanyo-steel.co.jp/system/upload/news_en/20260513_en.pdf ; https://www.nipponsteel.com/en/newsroom/news/2026/__icsFiles/afieldfile/2026/05/13/20260513_250.pdf | Unreadable PDFs | Bearing-steel volumes; Ovako; merger date |
| https://metallus.com/wp-content/uploads/2026/11/December-2026-Public-Surcharges.pdf | Unreadable PDF | SBQ surcharges (Dec 2026) |
| https://investors.metallus.com/news/default.aspx | JavaScript-only page | Metallus Q3 2026 results |
| https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001598014&type=8-K | Timed out | Metallus 8-K filings |
| https://corporate.arcelormittal.com/media/press-releases | 403 | Calvert NOES plant status; Mexico operations |
| https://kalkine.com.au/news/mining/iron-ore-near-us90-how-do-fortescue-and-rio-tinto-differ | 403 | Iron ore price (used via search snippet only) |
| https://worldsteel.org/media/press-releases/ ; https://worldsteel.org/media/press-releases/2026/october-2026-crude-steel-production/ | No content | 2026 crude steel by country |
| https://www.northernminer.com/?p=1003897679 | Paywall | Simandou 2026 detail |
| metal.com/Bearing-Steel (SMM) | 404 | China GCr15 bearing-steel price |
| swisssteel-group.com/en/media/news | 404 | DEW and Ascometal status |
| daido.co.jp/en/news | 404 | Daido Steel 2026 news |
| https://nucor.com/news ; https://barometer.nucor.com/ ; https://www2.gerdau.com/us/en/news ; https://newsroom.posco.com/en/ | Loaded but no usable content | Nucor SBQ, Gerdau SSNA, POSCO NOES news |
