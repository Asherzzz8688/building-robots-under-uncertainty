# Pass-1 data, round 2: processed metals (track `mt`, refs MT-)

*Research date: 2 December 2026. Builds on round 1 (`docs/research/pass1-data/prices-materials.md`, refs PP-) and `docs/research/network/materials.md` (refs MA-). It does not repeat their findings. Brief: `data/network/staging/research3/BRIEF.md`.*

## Scope

- **Parts (tier 4, unit = kg):** MAGNET (sintered NdFeB), ESTEEL (non-oriented electrical steel), CU-WIRE (magnet wire), AL-ALLOY (6061 bar/plate, billet, extrusion or casting), GEAR-STEEL (alloy SBQ bar).
- **Sites:** the 41 rows in `gaps_mt.csv`.
- **Item I (weight) skipped:** every part's unit is kg, so `kg_per_unit` = 1 by definition. No `parts_mt.csv` was written.
- **Items F (consigned path) and H (spec_class):** don't apply. The metals have tier-5 recipes, but consigned buying at tier 4 is off by default, and nothing found suggests a mill takes customer-supplied ore or alloy. `offers` is left blank. None of the five parts is on the O-012 list.
- **How much metal the robots need:** per robot, from `bom.csv` rolled up:

  | Robot | MAGNET | ESTEEL | CU-WIRE | AL-ALLOY | GEAR-STEEL |
  |---|---|---|---|---|---|
  | HUM | 3.5 kg | 9.8 kg | 4.3 kg | 27.8 kg | 36.2 kg |
  | COB | 0.7 kg | 2.1 kg | 0.9 kg | 15.1 kg | 5.1 kg |
  | AMR | 0.5 kg | 4.0 kg | 1.2 kg | 63.2 kg | 3.0 kg |

  - A 10-robot pilot needs about 5–600 kg of each metal.
  - 1,000 humanoids need about 3.5 t of magnets and 36 t of gear steel.
  - The price curves below therefore span 1 kg to 10 t.
- **Search budget:** about 48 web calls (28 searches, 20 fetches) plus 3 API calls. The session's shared WebSearch limit was reached near the end, so a few capacity lookups (Zhongwang, Xingfa, Constellium, Hydro, Metallus) were never run. Those values are labeled guesses.

## Conventions

- **Currency:**
  - USD/CNY 6.6511, EUR/USD 1.0821, USD/JPY 160.83 (PP-1, as in round 1).
  - GBP/USD 1.2965 (Alpha Vantage, 3 Dec 2026 04:57 UTC; MT-18).
  - The JL MAG row keeps the 6.6506 rate already used in its note.
- **Units:** every price is USD/kg. Every `qty` (price breaks, curves, `price_qty`) is in kg. Capacity is kg/yr.
- **Magnet weight:** density 7.5 g/cm³ (standard sintered NdFeB). This converts per-piece prices to per-kg.
- **Bar weights:** from the seller's own lb figures × 0.4536.
- **Volume curves:**
  - Every part uses `ref_qty` = 10,000 kg, close to the "market/mill lot" basis of most existing prices.
  - Each curve note gives the reference $/kg it implies.
  - **Why curves as well as break tables:** the brief asks for curves only where no break table is usable. But no single seller spans 1 kg to 10 t, and the caller asked for "price breaks by kg, or a volume curve". So the curves stitch seller classes together (retail cut piece → service centre → mill), and the break tables hold the raw seller data.
- **Labels follow D-031:**
  - A curve ratio counts as `derived` only when both its numerator and its reference price are sourced or derived.
  - Most curve rows are `simulated`, because the 10 t reference price for bar products was not found.
- **Price terms:**
  - US distributor prices exclude shipping (`exw`), except Zoro, which ships free (`delivered`).
  - The LME price is recorded as `exw`: it is in-warehouse and duty-unpaid. The notes say so.

## Findings by part

### Quantity basis of existing prices (item A)

| Sites | Existing price | `price_qty` | `price_basis` | `price_terms` | Comment |
|---|---|---|---|---|---|
| MAGNET.JL-MAG.GANZHOU | $28.87 (SMM N38(Ce) blank) | 1,000 kg | market | exw | Ex-VAT, unfinished blank. Low grade (see reality checks) |
| 7 CU-WIRE sites | $16.02 (COMEX ÷ copper share) | 1,000 kg | estimate | unknown | Bulk derivation |
| Hydro Cressona, Alcoa Massena | $4.527 (Alcoa realized) | 20,000 kg (guess) | market | delivered | Includes Midwest premium; metal, not bar |
| Nemak, Ryobi, Constellium, Zhongwang, Xingfa, Press Metal | $2.853 (LME) | 25,000 kg (one LME lot) | market | exw | Metal only: no regional premium and no conversion |

**Every existing tier-4 metal price is a bulk metal or blank price.** None of them is the price a pilot buyer pays for a finished form.

### Price vs quantity (item B): key ratios

**AL-ALLOY:**
- **Speedy Metals 6061-T6511 2 in round (MT-9), sourced:**

  | Piece | Price |
  |---|---|
  | 1.67 kg (12 in) | $33.07/kg |
  | 3.35 kg | $24.80/kg |
  | 5.02 kg | $22.05/kg |
  | 10.04 kg (72 in) | $16.53/kg |

- A linear fit of that table gives about $33 per cut piece plus about $13.2/kg marginal.
- **Chinese listings (MT-25):**
  - Tiers: $2.20/kg (1–27 t), $2.10 (28–99 t), $2.00 (100+ t). That is −4.5% at 28 t and −9% at 100 t.
  - Lead times by lot size: 5, 15 and 25 days.
  - These prices are below LME (flagged below). Use the slope, not the level.
- **Curve vs a simulated US truckload price of about $7.5/kg:**

  | Quantity | Ratio |
  |---|---|
  | 1 kg | 4.4 |
  | 10 kg | 2.2 |
  | 100 kg | 1.76 |
  | 1 t | 1.27 |

**GEAR-STEEL:**
- **Speedy 4140 cold-finished annealed 2 in round (MT-10):** $12.20/kg (4.8 kg) → $10.68 (9.7 kg) → $8.33/kg (29 kg). That is −32% over a 6× quantity step.
- **Cut-piece cost:** about $22.5 per piece plus $7.56/kg.
- **Speedy 4340 full bars:** $3.24/kg (Jul 2026 sale, PP-7; the vendor says "below mill cost").
- **China 20CrMnTi hot-rolled:** $0.56–0.81/kg at a 1 t MOQ (MT-26, marketplace).
- **Curve vs a simulated US mill-lot price of about $3.6/kg:**

  | Quantity | Ratio |
  |---|---|
  | about 5 kg | 3.4 |
  | 10 kg | 3.0 |
  | 100 kg | 1.9 |
  | 1 t | 1.25 |

- **US 4140 vs China:** about 3× to 5× China mill lots.

**CU-WIRE:**
- **22 AWG MW 80-C spools:**

  | Spool | Seller | Price |
  |---|---|---|
  | 2 oz | Remington | $233/kg |
  | 2 oz | Zoro | $258/kg |
  | 5 lb | Zoro | $51.6/kg |
  | 10 lb | Zoro | $49.4/kg |
  | 80 lb (Remington, top of the price range) | Remington | $42.1/kg |
  | Bulk | file derivation | $16.02/kg |

- **China export:** LME 3M $12.47/kg + SMM processing fee $1.2–1.4/kg = **$13.77/kg FOB** (derived, heavy gauge).
- **Curve vs $16.02:**

  | Quantity | Ratio | Basis |
  |---|---|---|
  | 1 kg | 4.6 | derived, log-log interpolation |
  | 10 kg | 2.9 | derived |
  | 100 kg | 1.75 | simulated |
  | 1 t | 1.12 | simulated |

**ESTEEL:**
- **Chinese trader (Huaxiao, Jun 2025, MT-19), the only tiered source found:**
  - Base, 0.35 mm 35H300 coil, FOB, 5 t MOQ: $3.90–4.40/kg.
  - Below 5 t: +15–25%. Above 20 t: −8–12%.
  - Mills need orders of 50 t or more. Traders mark up 25–40%.
  - Grade spread in the same source:

    | Grade | Price |
    |---|---|
    | Standard 0.5 mm NGO | $1.50–2.80/kg |
    | 0.35 mm high-grade | $3.90–4.40/kg |
    | 0.30 mm EV grade | $7.20–8.60/kg |

- **Kilogram-scale ESTEEL:** not found, so the 1–100 kg ratios (10, 5, 2) are guesses.
- **How small buyers really buy:** stamped laminations, not steel. The MOTOR-FL maker is the realistic ESTEEL buyer, in tonnes.

**MAGNET:**
- **Retail stock blocks barely fall with quantity:**
  - first4magnets 50×25×10 mm N42 (MT-4): $219/kg (1 piece) → $207/kg (60 pieces, 5.6 kg), −5%.
  - K&J BC42 (MT-5, derived weight): $337/kg → $299/kg at 500 pieces, −11%.
- **Custom-part tiers on Alibaba (MT-7):** −20% from 1,000 to 10,000 pieces.
- **Bulk anchors:**
  - China N38(Ce) blank: $28.87/kg.
  - China 38UH blank: **$48.85/kg** (MA-16; added as a CN `part_values` row). UH is the high-temperature class used in servo motors.
- **Curve (simulated) vs about $45–55/kg finished SH-class at 10 t:**

  | Quantity | Ratio |
  |---|---|
  | 1 kg | 5.0 |
  | 10 kg | 2.2 |
  | 100 kg | 1.5 |
  | 1 t | 1.15 |

- **Custom segments:** MOQ about 10 kg and setup about $500 (simulated).

### MAGNET: grade, export controls, makers outside China (priority 3)

- **Grade:** robot joint motors run hot, so they use SH/UH grades (Dy/Tb). The UH blank costs 1.7× the N38(Ce) blank on the JL MAG row.
- **Export controls:**
  - Dy/Tb grades are still under China's April 2025 licensing.
  - Arnold (about Jan 2026, MT-1) says applications "sit for 60–120 days or longer", and licences "often take more than three months".
  - Some large makers got general licences from Dec 2025. JL MAG is likely one of them, but this was not verified.
  - The Oct 2025 expansion is paused to 2027 (MA-18).
  - **Lead time for China Dy/Tb grades:** 6–23 weeks (`part_values` CN, simulated). The JL MAG site keeps its 8 weeks.
- **Supply outside China:**
  - Total non-China NdFeB output is 20,000–25,000 t/yr, against about 250,000 t worldwide (SMM, 4 Sep 2026, MT-3).
  - Neo Narva is going from 2,000 to 5,000 t/yr, commercial in H2 2026.
  - Outside-China oxide prices on 4 Sep 2026: PrNd oxide FOB $115–127/kg, Tb oxide FOB $1,213–1,301/kg.
- **Non-China maker prices:** none found. Round 1's derived $48.87/kg (US/EU/JP) stands. A low-quality 2026 page (MT-6) claims a 40–60% premium ($50 vs $75–80/kg), which is consistent with it.
  - Added: a SEA (Star Group) row at $45 (simulated).
- **Lead times by maker** (all simulated):

  | Maker | Weeks | Reason |
  |---|---|---|
  | MP | 20 | Output committed to GM and Apple; ramping |
  | USAR | 20 | Ramping |
  | Neo Narva | 14 | Schaeffler and Bosch take first output |
  | eVAC | 12 | Capacity freed by GM's exit |
  | VAC Hanau | 12 | |
  | Noveon | 12 | |
  | Star Group | 12 | |
  | Shin-Etsu | 10 | |

- **JL MAG capacity:** about 40,000 t/yr company-wide, rising to 60,000 t/yr by end-2027. 2025 blank output was 34,400 t (MT-8).

### Lead times (item E)

- **AL-ALLOY:** CRU AMU surveys (MT-27, North America, snippets).
  - 6061 mill-finish extrusion: about 7 weeks (May 2026).
  - Primary metal including billet: 6.7 weeks (Jan 2026).
  - Updates: Hydro Cressona (6 → 7) and Alcoa Massena (new, 7), both sourced, low.
  - Casting makers (Nemak, Ryobi): 12 weeks (simulated), because die tooling is needed.
  - Press Metal: 6 weeks (simulated).
- **ESTEEL:** mills quote 12–16 weeks (MT-19).
  - The two Chinese sites move from 12 to 14 (sourced, low).
  - Other ESTEEL sites keep 12 (estimate, inside that range).
- **GEAR-STEEL:** nothing SBQ-specific found. SMU reports flat-rolled lead times at multi-year highs through Sep 2026 (MT-33). The 11-week estimates are kept.
- **CU-WIRE:** nothing found; all guesses.

  | Site | Weeks | Reason |
  |---|---|---|
  | Essex and REA | 4 | Standard round wire |
  | Elektrisola | 6 | Fine wire and litz |
  | Furukawa | 8 | Rectangular traction wire |
  | Jingda | 3 | China capacity 3.74 Mt vs demand 2.4 Mt (MT-13) |

### Capacity (item G)

- **Sourced (5 sites):**

  | Site | Capacity | Scope | Source |
  |---|---|---|---|
  | JL MAG | 40 kt | company | MT-8 |
  | Shougang | 1.986 Mt electrical steel output, 2024 | group, includes GO | MT-22 |
  | Press Metal | 230 kt extrusion | company | MT-32 |
  | Gerdau Monroe | 600 kt melt | site | MT-29; company 1.5 Mt (MT-28) |
  | Ovako Hofors | 500 kt EAF | site | MT-30; company 1 Mt (MT-31) |

- **The other 29 sites are coarse guesses.** Each note says whether the figure is for the site or the company.
- **Capacity doesn't bind at robot scale for any metal.** The smallest figure is USAR's 600 t/yr, against 3.5 t of magnets per 1,000 humanoids. Precision here matters little.

### Prices for sites without one (item D)

- No maker-specific price was found for ESTEEL, GEAR-STEEL or the non-China MAGNET sites, so those site prices stay blank.
- Region values now cover every region in the gap list. New rows:
  - ESTEEL: JP, KR (simulated).
  - GEAR-STEEL: JP (simulated).
  - MAGNET: SEA (simulated) and CN 38UH (sourced).
- **Class rows** (separate classes, so they don't replace the existing values):
  - ESTEEL CN 35H300 0.35 mm $4.15 (sourced, low).
  - GEAR-STEEL CN 20CrMnTi $0.685 (sourced, low).
  - GEAR-STEEL US small-buyer $10.68 at 10 kg (sourced).
  - AL-ALLOY US small-buyer $16.53 at 10 kg (sourced).
  - CU-WIRE CN FOB $13.77 (derived).

### MOQ and setup (item C)

| Part | MOQ | Setup |
|---|---|---|
| ESTEEL | 50 t mill, 3 t trader (MT-19) | |
| AL-ALLOY | 1 t China (200 kg to 5 t seen); US sold by the inch | Bar $0; custom extrusion die $1–3k (simulated); casting die about $60k at Nemak/Ryobi (simulated, only if bought as castings) |
| GEAR-STEEL | 1 t China (10–25 t seen); US cut to length | Speedy's implied cut charges (about $22–33 per piece) are already inside its prices |
| CU-WIRE | Spools from 0.057 kg; about 500 kg mill-direct (simulated) | |
| MAGNET | About 10 kg custom (simulated) | About $500 (simulated) |

## Reality checks

| Item | Compared with | Ratio | Verdict |
|---|---|---|---|
| JL MAG $28.87 (N38(Ce) blank) | 38UH blank $48.85 (same source, MA-16) | 0.59× | **Class mismatch, not a cheap maker.** N38(Ce) is a low-temperature, cerium-diluted grade; robot servo motors use SH/UH. Using $28.87 would make China magnets look about 40% cheaper than they are for this use. The 38UH row was added for the modeler to choose. |
| AL-ALLOY China/MX/JP/EU sites at $2.853 (LME) | US small buyer $16.5–33/kg (Speedy) | 6–12× | **Basis artifact:** metal-only exchange price vs cut bar. A pilot buyer can't buy at LME. Most of the gap is form premium and lot size, not the region. |
| Alibaba / Made-in-China 6061 bar $2.0–2.4/kg FOB | LME $2.853/kg | 0.7–0.84× | **Too good. Likely stale or bait listings** (fabricated bar can't sell below metal). Kept as low-confidence break rows for the tier slope only. |
| China 4140 bar listings $0.41–0.52/kg | China 20CrMnTi $0.56–0.81; MWalloys HR 4140 $0.85–0.95 | about 0.5× | **Too good; dropped** (below rebar). Not in any CSV. |
| Alibaba M19 coil $0.55/kg | Fastmarkets 2024 50W800 $0.67–0.72 | 0.8× | Flagged: likely low grade or bait; kept as one low-confidence row. |
| Round 1's MWalloys US 4140 distributor $2.60/kg | Speedy full-bar sale $3.24/kg, called "below mill cost" | 0.8× | **Mild flag:** the US distributor value looks low. The GEAR-STEEL curve uses about $3.6/kg for US mill lots instead. |
| CU-WIRE $16.02 (file, bulk) | China FOB heavy-gauge $13.77 (derived) | 1.16× | Consistent. US/EU mills and finer gauges cost more. |
| Copper: IMF Oct 2026 average $14.51/kg (MT-17) | File COMEX $12.30/kg (2 Dec) | 0.85× | **Checked:** copper fell in November (LME 3M $12,471/t on 18 Nov; COMEX about $5.30–5.60/lb late Nov). The file value is consistent. |
| Retail magnets $207–337/kg | China blanks $29–49/kg | 4–11× | Explained by lot size (finished, coated, single pieces). Retail tables are nearly flat (−5% to −11%), so a pilot gains little from buying more retail. The step down comes from switching to a maker. |
| Speedy 6061 at 10 kg $16.5/kg | US ingot $5.31/kg | 3.1× | Plausible for distributor cut bar (form premium + margin + cut charge). |

## Couldn't access

These are listed in `blocked_mt.csv` for the Chrome pass:

| Page | Problem |
|---|---|
| K&J Magnetics product pages | HTTP 403 ×2; needed for tier tables and weights |
| Made-in-China NdFeB per-kg search page | HTTP 403 |
| SMM 45SH(Ce) blank price | Login |
| Adamas 2026 magnet outlook PDF | Image-based, unreadable |
| OnlineMetals 6061 round bar | HTTP 403 |
| Metals Depot aluminium round bar | HTTP 403 |
| Remington per-spool prices | Not rendered for automated reads |
| SMM enamelled-wire export fee, current values | Login |
| McMaster electrical steel | Not fetched; script-rendered; listed for the kg-scale ESTEEL anchor |

Read only through search snippets (low confidence): MT-5, MT-6, MT-7, MT-11 to MT-16, MT-20 to MT-23, MT-25 to MT-33.

## Open gaps

1. **Non-China magnet prices by maker** (MP, eVAC, Neo, VAC, Shin-Etsu): none public. The US/EU/JP $48.87 stays a derived premium on a low-grade base. An SH/UH-based ex-China figure would be about $60–80/kg if the $10–30 premium is applied to 38UH (not done; this is a judgment call for the main session).
2. **SH-grade China blank price** (SMM 45SH(Ce)) to replace the UH proxy.
3. **Kilogram-scale ESTEEL** (sheet or slit coil) prices. The ESTEEL curve below 1 t is a guess.
4. **10 t reference prices for US 6061 bar and US 4140 bar** (mill or service-centre truckload). This is the main reason the AL-ALLOY and GEAR-STEEL curves are labeled simulated. Fastmarkets MB-STE-0204 and a Metals Depot or OnlineMetals multi-piece break table would settle it.
5. **SBQ and magnet-wire lead times.** Not found; guesses or round-1 estimates stand.
6. **Capacities:** 29 of 34 are guesses. Low priority, because capacity is not binding.
7. **General export licences:** whether JL MAG holds one (affects the Dy/Tb lead time, 8 vs up to 23 weeks).

## Coverage

Counts of values written by this track, by `data_kind`:

| File / field | Sourced | Derived | Simulated |
|---|---|---|---|
| updates: price_qty | 7 | 7 | 2 |
| updates: price_basis | 9 | 7 | 0 |
| updates: price_terms | 9 | 7 | 0 |
| updates: lead_time_weeks | 4 | 0 | 18 |
| updates: capacity | 5 | 0 | 29 |
| updates: setup_usd | 0 | 0 | 2 |
| part_values: price_usd | 5 | 1 | 4 |
| part_values: lead_time_weeks | 2 | 0 | 1 |
| part_values: moq | 3 | 0 | 2 |
| part_values: setup_usd | 0 | 0 | 2 |
| price_breaks (39 rows): MAGNET / ESTEEL / CU-WIRE / AL-ALLOY / GEAR-STEEL | 3 / 2 / 5 / 11 / 9 | 6 / 2 / 1 / 0 / 0 | 0 |
| volume_curves (25 rows) | 1 | 4 | 20 |
| **Total (190 values)** | **75** | **35** | **80** |

After merging, all 41 sites have a lead time and a capacity. Every site has a price at site level or part × region level, and every priced site has a quantity basis, a price basis and price terms.
