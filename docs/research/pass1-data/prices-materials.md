# Pass-1 data: prices of battery and material parts (track prices-materials, refs PP-)

*Research date: 2 December 2026. Builds on `docs/research/network/materials.md`, `suppliers-electronics-power.md` and `bom.md`; it does not repeat what they hold.*

## Scope

- **Parts:** CELL-NMC, CELL-LFP, BATT-PACK (per kWh); MAGNET, ESTEEL, CU-WIRE, AL-ALLOY, GEAR-STEEL, HARNESS, CABLE (per kg). Tier-5 raw materials skipped.
- **Order of work:** (1) parts with no price anywhere: ESTEEL, GEAR-STEEL, HARNESS, CABLE; (2) non-China and small-volume cell prices; (3) BATT-PACK prices and assembly-only cost; (4) non-China magnets; (5) current regional CU-WIRE and AL-ALLOY.
- **Volume:** the pilot is 10 robots: about 23 kWh of NMC cells (10 × 2.3 kWh), about 11 kWh of LFP (10 × 1.08 kWh), and tens of kg of each metal. Each value below says which volume it is for. Distributor and retail prices are included on purpose.
- **Currency** (PP-1, Alpha Vantage, 3 Dec 2026 03:53 UTC = evening of 2 Dec in the US): USD/CNY 6.6511, EUR/USD 1.0821, USD/JPY 160.83. Note: `materials.md` used about 1.15 $/€ as an estimate. The live rate is 1.0821.
- **Labels:** confidence as in the brief (high, medium, low, estimate). Any value I converted or derived is `estimate`, and the arithmetic is shown. "Snippet" means the figure was read from a search-result excerpt because the page itself blocked the fetch.
- **Search budget:** all 25 WebSearch calls used. After that I worked only from fetchable pages.

## Files written

| File | Rows |
|---|---|
| `data/network/staging/research2/sources_prices-materials.csv` | 33 sources (PP-1 … PP-33) |
| `data/network/staging/research2/updates_prices-materials.csv` | 13 field updates on 4 existing sites |
| `data/network/staging/research2/suppliers_prices-materials.csv` | 2 new sites (Cloom Tech harness plants, CN and PH) |
| `data/network/staging/research2/part_values_prices-materials.csv` | 22 market-level values |

---

## Findings

### ESTEEL: non-oriented electrical steel (priority 1; no price before)

| Region | Value (US$/kg) | Range | Year | Volume / basis | Source | Confidence |
|---|---|---|---|---|---|---|
| CN | 1.25 | 1.051–1.44 | Q2 2026 | Mill/market average, grade not stated | IMARC $1,051/t (PP-4); Expert Market Research $1.44/kg (PP-5); value = mean | estimate |
| CN | 0.70 | 0.671–0.721 | **2024** | Ex-warehouse Eastern China, 0.5 mm 50W800 class | Fastmarkets NGO assessment, 11 Oct 2024 (PP-2). Deals: SG50W800 at 4,750 RMB/t; Wugang 50WW800 at 5,100 RMB/t | medium |
| EU | 1.86 | 1.69–2.09 | Q2 2026 | Mill/market average | IMARC Germany $1,690/t, France $1,799/t (PP-4); EMR Germany $2.09/kg (PP-5); mean | estimate |
| US | 1.99 | 1.99–5.36 | Q2 2026 | Mill/market average | EMR US $1.99/kg; its 2026 range is $1.95–2.15 (PP-5). IMARC US $5,362/t (PP-4) is kept only as the high and flagged below | low |
| ROW (India) | 1.83 | 1.69–1.97 | Q2 2026 | Mill/market average | IMARC $1,974/t; EMR $1.69/kg; mean | estimate |

- **Grade class:** neither market-research source says whether its price is grain-oriented (GO) or non-oriented (NO). Prices for thin, high-grade NO (0.20–0.35 mm, the servo-motor class) were **not found**:
  - SMM's Shougang 35SW300 page shows only a +0.04% move on 3 Dec 2026, with the price behind a login.
  - Mysteel's Shanghai, Hangzhou, Wuxi and Wuhan NGO tables are paywalled.
- **US component:** Cleveland-Cliffs' non-oriented raw-material surcharge was $315 (Jan), $325, $355, $435 (Apr), $390, $390, then **$415/net ton for Jul–Sep 2026**. $415 per net ton is $0.457/kg (PP-3, read by decompressing the PDF). It is an add-on to an unpublished base price, not a full price.
- **Small-volume ESTEEL:** not found. Small buyers normally buy finished laminations or stator stacks, not coil.

### GEAR-STEEL: alloy bar for gears and bearings (priority 1; no price before)

| Region | Value (US$/kg) | Range | Year | Volume / basis | Source | Confidence |
|---|---|---|---|---|---|---|
| CN | 1.10 | 0.85–1.28 | 2026 | Factory lots, 4140 bar | MWalloys 2026 table (PP-6): HR $850–950, cold-drawn $1,050–1,150, QT $1,150–1,280 per ton | estimate |
| US | 2.60 | 1.80–3.30 | 2026 | Domestic distributor stock, 4140 | Same table: HR 1,800–2,200, CD 2,400–2,800, QT 2,900–3,300 | estimate |
| US (small buyer) | 3.24 | 2.87–4.01 | Jul 2026 | Full bars (10–20 ft), 4340 annealed | Speedy Metals sale list, $1.30–1.82/lb (PP-7). The vendor says these are "below mill cost" | estimate |
| EU (DE) | 2.30 | 1.60–3.10 | 2026 | Stockholder, 4140/42CrMo4 | MWalloys table. Alloy surcharge for 42CrMo4 = 192 €/t, about $0.21/kg (Steeltec, Jul 2026, snippet; PP-33) | estimate |
| ROW (India) | 1.375 | 1.05–1.60 | 2026 | Mill export | MWalloys table | estimate |

- **Conversion:** MWalloys gives USD/ton. I assumed metric tonnes. Each value is the cold-drawn midpoint; the range runs from the hot-rolled low to the QT high.
- **Grade:** 4140/4340 are through-hardening grades. Carburizing gear grades (8620, 20MnCr5, 20CrMnTi) are assumed to be in the same band (not verified). The Mysteel 20CrMnTiH table (Ningbo, 20 Oct 2026) lists the mills and bar sizes but hides the prices.
- **Sources:** both sources are single vendors (low quality). The Fastmarkets US 4140 cold-finished bar index (MB-STE-0204) exists but needs a subscription.

### HARNESS and CABLE (priority 1; no price before)

**HARNESS (per kg, all `estimate`).** These figures are per-robot values divided by the BOM harness mass. The mass (3 kg per humanoid) is Claude's estimate in `bom.csv`, so each per-kg figure moves 1:1 with it.

| Region | Value | Range | Basis | Source |
|---|---|---|---|---|
| CN | $250.6/kg | $200.5–300.7 | CICC: humanoid cable-solution value RMB 4,000–6,000 per robot at maturity (5–10% of BOM); Optimus has 28 cables. RMB 4,000–6,000 / 6.6511 = $601–902; divided by 3 kg | PP-11 (Gelonghui, about mid-2026) |
| * | $166.7/kg | $166.7–400 | QYResearch/LP Information: about $500 per humanoid now, rising to over $1,200 (EL-141, earlier research), divided by 3 kg | EL-141 |

- **Lead time:** Cloom Tech quotes prototypes in 3–4 weeks and mass production in 4–5 weeks (PP-9).
  - `updates`: HARNESS.CLOOM.MEDLEY lead_time_weeks = 4.5, medium.
  - Cloom's site lists **factories in Shijiazhuang (Hebei, CN) and Rosario (Cavite, PH)**. Medley, FL is only a "United States Address".
  - Two new site rows were added: HARNESS.CLOOM.SHIJIAZHUANG and HARNESS.CLOOM.ROSARIO.
- **WellPCB** shares Cloom's Shijiazhuang street address (PP-10). It quotes robotic cable assemblies at "USD 4–180 / unit", prototypes in 2–6 days and a 6–18 day lead time.
- **Consigned builds:** not confirmed for any harness maker.
  - WellPCB builds to "client-supplied BOMs", which is a design input, not customer-supplied material.
  - A directory search turned up general EMS shops that advertise "turnkey or consigned" builds for boards and electro-mechanical assemblies, none of them tied to robot harness work.
  - **`offers` left blank.**

**CABLE (per kg).**
- **igus chainflex CFROBOT8.049** (4×2×0.14 mm², shielded, torsion-rated robot data cable, 8.5 mm OD), at the distributor TME (PP-8), per metre: $62.50 (1 m), $56.25 (20 m), $50.00 (50 m), $43.75 (100 m). Out of stock on 2 Dec 2026.
- **Weight:** TME gives 98.5 g gross per 1 m sales unit. Net kg/km was not found; igus product pages show no weight.
- **Per kg:** $444–635/kg; $507.6/kg at 50 m. Goes to `updates` for CABLE.IGUS.COLOGNE as `estimate`. Gross weight includes packaging, so the per-kg value is a floor for this cable. But this is a premium cable, so it is probably an upper bound for CABLE in general (see reality checks).
- **Cheaper data point without weight:** Mouser lists chainflex CF880 PVC control cable at $0.98/ft, about $3.2/m (search snippet). Its weight was not found, so it was not converted.

### Cells by region (priority 2)

**Small-volume distributor prices (all `estimate`: $/cell converted to $/kWh).**

| Cell | Maker site in file | Seller / volume | $/cell | $/kWh | Source |
|---|---|---|---|---|---|
| Samsung 50S 21700, 18.0 Wh | CELL-NMC.SAMSUNG-SDI.SEREMBAN | Battery Junction (US), 50–99 cells | $7.15 (single $8.25) | **397.2** (458.3) | PP-13 (snippet) |
| Samsung 50S | same | Orbtronic (US), qty 1, sold out | $9.99 | 555.0 | PP-14 |
| Samsung 50S | same | NKON (EU), 10+, ex-VAT, out of stock | €2.85 (= $3.08) | 171.3 | PP-15 (snippet) |
| Molicel P45B 21700, 16.2 Wh | CELL-NMC.MOLICEL.TAINAN | Batteries in a Flash (US), 600+ / 120 / 1 | $13.00 / $14.00 / $15.95 | **802.5** / 864.2 / 984.6 | PP-12 (read directly; in stock) |
| EVE LF105 LFP prismatic, 336 Wh | (China-made; not mapped to a site) | Battery Junction (US), in stock | $59.95 | 178.4 | PP-16 (snippet) |
| EVE LF105 | same | 18650 Battery Store (US), sale (regular $99) | $37.50 | 111.6 | PP-17 (snippet) |

- **What these prices include:**
  - US prices are landed retail, so they include any US duty and the distributor's margin. They should not get duty added again in the model.
  - US duty on Chinese non-EV Li-ion batteries rose to 25% in Jan 2026 (MIT Technology Review, PP-31).
  - In stock at a distributor means days, not the 19.5-week factory lead time in the file. I did not change lead_time_weeks.
- **Pilot quantities:** about 1,280 Samsung 50S cells or 1,420 P45B cells for 23 kWh, so the 600+ P45B tier applies. About 33 LF105 cells for 11 kWh.
- **Bulk non-China cell prices** (factory-direct, KR/JP/SEA/US/EU): **not found for 2026**.
  - Only an old anchor exists: Benchmark put the US average cell cost at $111.18/kWh in Nov **2024** (E&E News, PP-32).
  - MIT Technology Review (Sep 2026, PP-31) says only that US-made and Korean-imported batteries cost "significantly" more than Chinese ones; it gives no figure.
  - No price for LGES Ochang, Murata Fukushima or EVE Kulim.

### BATT-PACK (priority 3)

- **Assembly only (`make_price_usd`), China, EV scale** = pack price minus cell price, from TrendForce (11 Nov 2026, PP-18):

  | Chemistry | Pack | Cell | Gap (RMB/Wh) | Incl. VAT | Ex-VAT (÷1.13) |
  |---|---|---|---|---|---|
  | NCM | 0.78 | 0.6215 | 0.1585 | $23.83/kWh | **$21.09/kWh** |
  | LFP | 0.52 | 0.40 | 0.12 | $18.04/kWh | **$15.97/kWh** |

  - Basis: GWh-scale EV packs. The VAT assumption follows `suppliers.csv`.
  - Confidence: estimate.
- **Small-volume humanoid packs:**
  - Global Info Research (Dec 2025, PP-20): average price about **US$1,096 per pack**, about 14k packs made in 2025, gross margin 20–30%.
  - At the BOM's 2.3 kWh that is **$476.5/kWh**; at 2.5 kWh, $438.4. Confidence: estimate.
- **EV benchmark:** BNEF's 2025 survey (PP-19, 9 Dec 2025): $108/kWh global, China $84. **The 2026 survey was not yet published** on 2 Dec 2026, so the file's 2025 regional values stand.
- **Not found:**
  - Pilot-scale assembly cost (10 packs, including NRE).
  - Whether pack makers (Inventus, Green Cubes, BMZ) accept customer-supplied cells.
  - Pack lead times.

### MAGNET: non-China sintered NdFeB (priority 4)

- **No maker price found** for Japan, the EU or the US (Shin-Etsu, VAC, Neo Narva, MP, USA Rare Earth, Noveon).
- **Benchmark's regional magnet grades** (launched 2 Apr 2026, covering China, North America, Europe and Japan/Korea; PP-22) are subscription-only. Platts' North America assessments are blocked.
- **Derived (`estimate`, rows for US, EU, JP):**
  - Base: China N38(Ce) blank $28.87/kg ex-VAT (file, MA-16).
  - Premium: buyers "willing to pay" **$10–30/kg** over Chinese magnet prices (Reuters via Mining.com, PP-21; snippet, article date not shown, likely 2025).
  - Result: **$38.87–58.87, mid $48.87/kg**.
  - Caveat: high-temperature Dy/Tb grades cost more. China 38UH is already $47.5–50.2/kg ex-VAT.
- **Context, not used as values:**
  - Ex-China oxides (SMM, 24 Apr 2026, PP-29): Nd oxide FOB $167–199/kg, CIF Rotterdam $245–265/kg; Pr oxide FOB $132–136/kg; Tb oxide FOB $1,096–1,184/kg.
  - Radial Magnet (about Jul 2026, PP-30) reports China Nd at about 1,025,000 RMB/t on 10 Jul, more than 80% above a year earlier.

### CU-WIRE (priority 5)

- **US, small volume:** Remington Industries 22 AWG enamelled copper magnet wire (PP-23), 9 spool sizes from 2 oz to 80 lb, price range $13.23–$1,528.61.
  - Assuming the top of the range is the 80-lb spool: $1,528.61 / 36.29 kg = **$42.13/kg**.
  - The 2-oz spool is $233/kg.
  - Confidence: estimate. Origin of the wire is not shown.
- **Bulk:** the file's $16.02/kg derivation stands. No 2026 conversion fee was found.
  - SMM's export processing-fee assessment exists, but its values are paywalled.
  - SMM's 5 Nov 2026 weekly review (PP-28) gives only operating rates: 76.27% that week; 70.96% industry-wide in November.

### AL-ALLOY (priority 5)

- **Regional primary ingot prices** (all `estimate`). Billet and extrusion premiums were not found, so each is a floor for billet and extrusions.

  | Region | Build-up (US$/t) | Total | US$/kg | Dates and sources |
  |---|---|---|---|---|
  | US | LME ~2,843 + Midwest premium 2,469 ($1.12/lb × 2,204.6) | 5,312 | **5.31** | Premium 4 Nov 2026; LME 19 Nov 2026 (PP-24) |
  | US (low) | LME ~2,843 + MWP first-month future 2,388.81 | 5,232 | 5.23 | Future 17 Nov 2026 (PP-24) |
  | JP | LME ~2,843 + Q4 2026 MJP 255 | 3,098 | **3.10** | Platts, 13 Oct 2026; Q3 was $395 (PP-26 snippet; PP-27) |
  | EU | LME ~2,843 + Rotterdam duty-unpaid 425–490 | 3,268–3,333 | **3.30** (mid) | 12 Oct 2026, Platts via snippet (PP-26). Duty-paid premium not found |

- **Midwest premium history:** record $1.19/lb in May–Jun 2026; $1.09/lb on 10 Sep 2026 (PP-25).
- **Not found:**
  - Small-volume aluminium (6061 bar or plate) prices.
  - China (SHFE) aluminium price.

---

## Reality checks

Peer median = median of the same part's priced rows in `suppliers.csv`, plus my other regional values where there are no file rows.

| Value | Compared with | Ratio | Verdict |
|---|---|---|---|
| Samsung 50S US retail $397/kWh | File CELL-NMC median $118 (CATL 82.7; LGES/Panasonic US 118; LGES PL 127) | 3.4× | **Flagged, explained:** small-volume US retail (duty + margin) of a high-power cylindrical cell vs. GWh EV prismatic benchmarks. Keep as the pilot-volume price; don't mix with bulk rows. |
| Molicel P45B $802/kWh | File median $118; Samsung 50S retail $397 | 6.8×; 2.0× | **Flagged.** Partly a spec class (45 A high-power) and Taiwan-made tariff pass-through. A search snippet of the same page showed $8.95 at 600 (≈$552/kWh), an older snapshot. Price may be volatile; get a quote. |
| NKON Samsung 50S €2.85 ex-VAT ($171/kWh) | US retail $397 | 0.43× | **Flagged:** EU retail, out of stock, snippet only; may be stale. Kept as price_low only. |
| EVE LF105 $112–178/kWh | File CELL-LFP median $64.6 | 1.7–2.8× | High end **flagged, explained:** single cells landed in the US, after the 25% duty on Chinese batteries. |
| Humanoid pack $477/kWh | File BATT-PACK median $114.5 (BNEF-based) | 4.2× | **Flagged, explained:** small humanoid packs (about 14k/yr globally) vs. EV/ESS scale; BMS and enclosure spread over about 2 kWh. The modeler should pick which basis the pilot uses. |
| BATT-PACK make_price CN $16–21/kWh | Pack $84–131/kWh | ~15–25% of pack | Plausible for EV scale; **not valid for a 10-pack run**. |
| ESTEEL US IMARC $5.36/kg | Other ESTEEL regional values $1.05–2.09 (median ≈ 1.8) | ~3× | **Flagged, not used as value:** likely includes GO transformer steel (US shortage). EMR US $1.99 used. |
| ESTEEL CN 2024 Fastmarkets $0.70/kg | CN 2026 market-research $1.05–1.44 | 0.5–0.7× | Explained: low-grade 0.5 mm 50W800, and 2024. Thin grades would be higher still. |
| CU-WIRE Remington $42.13/kg | File $16.02 (bulk derivation, all 7 sites) | 2.6× | **Flagged, explained:** US retail spool of fine 22 AWG wire vs. heavy-gauge bulk. The pilot buys kilograms, not tonnes. |
| GEAR-STEEL Speedy Metals $2.87–4.01/kg | Regional median ≈ $1.84 (CN 1.10, ROW 1.375, EU 2.30, US 2.60) | up to 2.2× | Explained: small-buyer full bars. Speedy calls these "below mill cost", which suggests MWalloys' US distributor band ($1.80–3.30) may be low. Mild flag. |
| AL-ALLOY US $5.31/kg | File US rows $4.527 (Alcoa realized); other rows $2.853 (LME only) | 1.17×; 1.86× | Within 2×. Gap = Midwest premium (50% Section 232). |
| MAGNET ex-China $38.9–58.9/kg | File JL Mag $28.87 | 1.35–2.04× | Upper end at 2×, explained by the ex-China premium. Premium source undated: **flagged as weak.** |
| CABLE igus $444–635/kg | No priced CABLE rows; copper $12.30/kg (file) | 36–52× copper | Single data point for a premium thin-core data cable (low copper share). Probably an upper bound for generic robot cable: **flagged.** |
| HARNESS $167–301/kg | CICC vs. QYResearch | consistent | Agree within 2×. But the per-kg basis rests on the unsourced 3 kg BOM mass: **flagged.** |

## Couldn't access

| URL | Problem | What it likely holds |
|---|---|---|
| https://www.mysteel.net/daily-prices/7249713-non-grain-oriented-electrical-steel-prices-shanghai (also Hangzhou 7242437, Wuxi 7244911, Wuhan 7248413) | Paywall / trial | NGO prices by grade and gauge (incl. 0.20–0.35 mm), RMB/t incl. VAT, Nov 2026 |
| https://www.metal.com/flat-products/202506240003 ; https://www.metal.com/flat-products/202302120009 | Login | SMM daily 35SW300 (Shougang) and SG50W800 (Shagang) prices, USD/t |
| https://www.chemanalyst.com/NewsAndDeals/NewsDetails/us-electrical-steel-prices-fall-2-75-in-early-june-2026-42687 | HTTP 403 | US electrical steel price level, Jun 2026 |
| https://www.mysteel.net/daily-prices/7209004-gear-steel-prices-ningbo | Trial wall | 20CrMnTiH gear bar prices by size and mill (20 Oct 2026) |
| https://www.fastmarkets.com/commodity-prices/MB-STE-0204/ | Subscription | US cold-finished 4140 bar, $/cwt monthly |
| https://www.metalsdepot.com/alloy-steel-products/4140-alloy-round-bar ; Zoro alloy bar pages | HTTP 403 | US retail 4140 bar prices per foot |
| https://swisssteel-group.com/content-media/documents/Steeltec/Secure-area-Steeltec/July/Zuschlaege_Surcharges-07_2026.pdf | Table is images only | EU alloy surcharges by grade (42CrMo4, 16MnCr5, 100Cr6) |
| https://www.18650batterystore.com/products/samsung-50s ; …/molicel-p45b ; https://imrbatteries.com/collections/21700-batteries ; https://www.batteryjunction.com/products/… | HTTP 429 (rate limit) | US distributor cell prices and quantity tiers (read via snippets where possible) |
| https://www.nkon.nl/… (Samsung 50S, Molicel P45B) | HTTP 403 | EU distributor cell prices |
| https://www.tme.eu/rs/en/details/cfrobot9.006/… | HTTP 403 on fetch | Hybrid power + data robot cable price per metre |
| https://www.igus.com/product/CFROBOT8?artNr=CFROBOT8.049 ; https://www.igus.eu/product/CFROBOT8_PLUS ; igus CF880 page | No weights or prices shown (configurator) | Cable kg/km and copper index, igus list prices |
| https://www.mining.com/web/rare-earth-magnet-users-jolted-into-paying-premium-prices-for-ex-china-supply (AOL copy: 404) | HTTP 403 | Ex-China magnet premiums, date and buyers |
| https://www.spglobal.com/energy/en/news-research/latest-news/metals/033126-new-platts-rare-earth-assessments-reveal-security-of-supply-premiums-in-north-america | HTTP 403 | Platts North America rare-earth (possibly magnet) assessments |
| https://source.benchmarkminerals.com (magnet price grades) | Subscription | Regional NdFeB magnet $/kg (NA, EU, JP/KR, CN) |
| https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Humanoid-Robot-Battery-Pack-44869782/ | HTTP 403 | Humanoid pack price per unit, by maker |
| https://www.energy-storage.news/us-made-dc-containers-to-be-cost-competitive-with-china-in-2025-thanks-to-ira-says-cea | HTTP 403 | US-made vs. China LFP cell $/kWh (CEA, 2025) |
| https://web.stanford.edu/~kuangxu/papers/BatterySuppChain24/Where%20Are%20Lithium-Ion%20Batteries%20Cheapest%20to%20Manufacture_%20Insights%20from%20Four%20Major%20Markets.pdf | Glyph-encoded text, unreadable | China / Korea / US / EU cell and pack cost model |
| https://pdf.dfcfw.com/pdf/H3_AP202611011831287316_1.pdf | Chinese broker PDF, text not extractable | Humanoid harness and cable value per robot (Nov 2026) |
| https://www.remingtonindustries.com/magnet-wire/magnet-wire-18-awg-enameled-copper-10-spool-sizes/ | HTTP 404 | Per-spool prices, 18 AWG |
| Fastmarkets MB-AL-0052 (6063 billet premium, Midwest) | Subscription (not fetched) | US billet premium over P1020 |
| Alpha Vantage ALUMINUM / COPPER endpoints | Daily API limit reached | Monthly LME-linked aluminium and copper averages |

## Open gaps

1. **Non-China magnet maker prices** (Shin-Etsu, VAC, Neo Narva, MP, USAR, Noveon). The only figure is an undated $10–30/kg premium from a snippet.
2. **Thin high-grade NOES (0.20–0.35 mm) by region.** There is nothing for Japan or Korea, and the 2026 regional values don't state GO or NO.
3. **Factory-direct (bulk) cell prices for non-China makers** (LGES Ochang, Murata, EVE Kulim, Samsung SDI, Molicel). Only US/EU retail prices were found.
4. **Pilot-scale pack assembly** (`make_price_usd` for about 10 packs, NRE) and whether pack makers take customer-supplied cells (`offers`).
5. **Harness and cable gaps:**
   - Consigned harness builds: no maker confirmed.
   - No cobot or AMR harness price.
   - CABLE rests on one premium igus data point.
   - The per-kg harness basis depends on the BOM's estimated mass.
6. **Small-volume aluminium** (6061 bar or extrusion) and billet/extrusion premiums in all regions; China SHFE aluminium price.
7. **Lead times and make times.** Only Cloom's harness lead time was found. No `make_weeks` for any of these parts.
