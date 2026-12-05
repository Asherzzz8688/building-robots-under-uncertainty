# Research round 2, track `tr`: transmission, bearings and wheels (refs TR-n)

Research date: 2026-12-02. Brief: `data/network/staging/research3/BRIEF.md`. Builds on round 1 (`docs/research/pass1-data/prices-motion.md`, PM-n) and `docs/research/network/suppliers-motion.md` (MO-n); it does not repeat them.

## Scope

**Parts:** RED-HARM, RED-PLAN, SCREW-PR, SCREW-BALL, BEARING, WHEEL, CASTER. **Sites:** the 48 in `gaps_tr.csv`, plus 5 new Chinese sites.

**Output files** (all in `data/network/staging/research3/`):

| File | Rows |
|---|---|
| `updates_tr.csv` | 427 (48 existing + 5 new sites) |
| `suppliers_tr.csv` | 5 new sites |
| `part_values_tr.csv` | 37 |
| `price_breaks_tr.csv` | 32 rows in 12 tables |
| `volume_curves_tr.csv` | 35 (7 parts × 5 quantities) |
| `parts_tr.csv` | 7 (kg_per_unit) |
| `sources_tr.csv` | 45 (TR-1 to TR-49; gaps in numbering are unused refs) |
| `blocked_tr.csv` | 16 |

**New sites:** RED-HARM.FENGHUA.SUZHOU, RED-PLAN.QD-CHINESE-SCIENCE.QINGDAO, SCREW-PR.KGG.SHANGHAI, CASTER.CARSUN.DONGGUAN, CASTER.YISHANG.SHANGHAI. I did not add sellers whose only price looks like a teaser (Luoyang Monton bearings, the $10 CRBE seller), nor unnamed Alibaba sellers.

**Budget.** About 57 searches and fetches, then the session's shared web-search limit ran out. Every remaining gap is filled with a labelled guess.

## Conventions

- **Currency.** CNY 6.65 per US$, to match the earlier files. GBP 1.29724 and EUR 1.08237 US$ per unit (Alpha Vantage, 3 Dec 2026, PM-32).
- **Quantity basis (`price_qty`).**
  - Listing and distributor prices: the tier's starting quantity, usually 1.
  - Annual ASPs and bank or broker benchmarks (HDS, Leaderdrive, Laifual, Wuzhou, Shuanglin, Beite, CMBI bearing and micro-screw prices): **10,000**. These are averages over contract sales to robot OEMs. The quantity is my reading, so `price_qty` is labelled `simulated`.
  - Western bank estimates for roller screws (GSA, Saginaw): **100**, also my reading.
- **Basis and terms.**
  - Made-in-China prices are stated as FOB, so `fob`.
  - Alibaba snippets don't state terms, so `unknown`.
  - Zoro ships free over $50, so `delivered`.
  - Everything else: `unknown`.
- **Volume curves** all use `ref_qty` = 1. Ratios are price at qty ÷ price at 1 unit.
- **Labels follow D-031.** A median or ratio of sourced numbers is `derived`. A sourced number placed at a quantity I chose is `derived` (part_values) or `simulated` (curves). Anything else I judged is `simulated`.

## Findings by part

### RED-HARM (strain-wave reducer)

**Break tables** (China, marketplace, search snippets):

| Seller / product | 1 | 10 | 50 | 100 | 500 |
|---|---|---|---|---|---|
| Tinsmith, ratio 50 (TR-1) | $330 | 330 | 309 | 294 | 284 |
| 25 mm unit, ratio 80 (TR-2) | $360 | 360 | 330 | 310 | — |
| TQG CSG17 (TR-3), from 2 units | $435 | 391 | 304 | 304 | — |

- **Single units on Made-in-China** cost $251–573 (Yijiaang HMHG sizes 14–40, MOQ 1, 15 workdays to 1 month, TR-4) and $88–600 (Fenghua/3F, MOQ 1–2, TR-5). Global Sources lists $300 at MOQ 1 with a 15–35-day lead (TR-6).
- **Volume prices.**
  - CMBI's Optimus-class benchmark is RMB 1,000 (~$150, MO-2).
  - Leaderdrive's ASP is $145–168. It fell ~14.6% in 2025 while units rose 72% (TR-8).
  - Laifual's all-size ASP was RMB 802 in 2023, 724 in 2024 and 573 (~$86) in 2025 (TR-7).
- **How price falls with quantity.** 0.97 at 10, 0.86 at 100, 0.73 at 1,000 (interpolated) and 0.42 at 10,000, where the ratio is the volume benchmark ÷ the 1-unit median of $360.
  - Inside a seller's own table the discount stops at about 0.86 by 500 units. Bigger cuts come only from OEM contracts.
- **Western makers.** No break tables. A small buyer pays $800–1,500 (BO-S5, part_values JP). The HDS-group $288 is a China volume ASP, so I set its basis to 10,000 units rather than changing the price.
- **Lead time.** HDS, HD LLC and HD SE set to 14 weeks: a 2026 sourcing blog says harmonic drives are allocated and to plan 12–16 weeks for first articles (TR-10). HDS's reducer backlog was +42% year on year at end FY3/2026 (TR-9).
- **Capacity.** Leaderdrive raised from 840k to 1M per year: a September 2026 report says capacity reached 1M, with 1.5M targeted for end-2026 (TR-8). This conflicts with the May output rate of ~70k a month.
- **Schaeffler** (2027 start): $700 at 1,000 units, 30 weeks, capacity 200k a year (derived from >2M units over 10 years).
- **Mirle:** $180 at 10,000 units, 12 weeks. Both makers' prices are guesses.

### RED-PLAN (planetary gearbox for the AMR wheel drive)

- **One break table only:** OMC TG90-G3 costs $85.04 for 1 unit and $69.75 for 100+, a ratio of 0.82 (TR-12).
- **Single price:** PLF80 for a 750 W servo, $100 FOB, MOQ 1, ships within 15 workdays, weight 1.3 kg (TR-13). Added as a new site.
- **Curve:** 0.95 at 10 (simulated), 0.82 at 100, 0.70 at 1,000 and 0.60 at 10,000 (both simulated, using the harmonic curve's step size).
- **Lead times.** The 21-week placeholder (meant for humanoid reducers in a tight market) doesn't fit catalog industrial gearheads.
  - Neugart: 21 → 4 weeks. Neugart USA ships the economy line in 2 days (TM-20).
  - Wittenstein: 21 → 6 weeks, after its "Fast Lane" offer (no figure) and SEW's US-assembled units at 6 weeks (TM-22). All are simulated.
- **Price guesses:** Nidec-Shimpo $250, Wittenstein $450, Kefeng and Zhongda $100, all at 1 unit.

### SCREW-PR (planetary roller screw)

- **No tier table exists** in what I could read.
- **Single prices:**
  - Kgg (Shanghai) industrial roller screws: $650–3,200, MOQ 1, from 15 workdays to 3 months (TR-15, TR-16). Added as a new site; class `industrial-standard`.
  - A Shenzhen seller: $100 at MOQ 100 (TR-16, snippet).
- **Cost-down as Chinese lines scale:**
  - One report: ~RMB 10,000 down to RMB 2,000 during 2025 (TR-17).
  - MIR: >RMB 4,000 in 2025, down to ~RMB 500 in H1 2026 quotes (MO-39).
  - Shuanglin: RMB 499 (Jan 2026).
  - CMBI: RMB 2,000 now, RMB 300 target (MO-2).
  - Caitong: RMB 7,000–28,000 per robot, i.e. RMB 500–2,000 a screw (TR-18).
  - Capacity: Chinese leaders make 10–20k a month at 60–70% yield; overseas leaders >100k a month at 80–90% (TR-17).
  - Grinders are the bottleneck. 980k roller screws plus 2.1M micro screws need 326 grinders (TR-18). Cold forming is the next cost-down route.
- **Curve (all simulated):** 0.90 at 10, 0.60 at 100, 0.33 at 1,000, 0.13 at 10,000.
  - Anchors: $600 at 1 unit; Wuzhou's 2025 ASP of $205 at ~1,000; RMB ~500 (~$75) at 10,000.
  - The curve mixes the 2025–26 price war with quantity, so it likely overstates the quantity effect alone.
- **Setup:** $15,000 per order (5–30k, simulated) for a custom inverted screw sized to the actuator.

### SCREW-BALL (micro ball screw for hands)

- **Break tables:**
  - LZC0401 ground: $300 for 1–9, $280 for 10+, a ratio of 0.93 (TR-19).
  - SFU08 set: $48, then $44 at 40+, a ratio of 0.92 (TR-20).
- **Single prices:**
  - China: ALM 0601 (C3/C5/C7) $30, MOQ 1, 10–30 days (TR-22). Other makers $6–57 (TR-23).
  - Japan: NSK W0601MA C3 costs £408.10 = $529.40 at RS (TR-24). This becomes NSK's new price_low.
- **Curve:** 0.93 at 10 (derived). 0.85 at 100, 0.72 at 1,000 and 0.45 at 10,000 (simulated, using the harmonic curve's shape).
  - CMBI's RMB 400 → 120 target (0.30) mixes time and scale.
- **Guesses at 1 unit:** THK $550, Hiwin $250, PMI $220, Saginaw $600, Schaeffler $500.

### BEARING (crossed-roller and thin-section)

- **Break tables:**
  - XRBC3010: $53, then $50.50 at 10+ (TR-25).
  - CRBTF305AT: $70, then $68 at 20+ (TR-26).
  - CRBE09025B: $10, then $9 at 100+ (TR-27). This is a teaser price; I use the ratio only.
- **US distributors:** IKO CRBS508 $361.28; IKO CRBH208AUUC1 $521.21; Kaydon KAA10XL0 $424.20 (list $468.04, quote required) (TR-28, TR-29, snippets). Kaydon's price is applied to both Kaydon sites.
- **China at 1 unit:** median of 7 listings, $80 (range $13–206).
- **Curve:** 0.95 at 10 and 0.90 at 100 (derived). 0.70 at 1,000 and 0.45 at 10,000 (simulated). Across sellers, CMBI's $30 ÷ the $80 median gives 0.375.
- **Kaydon lead time.** Over 350 sizes are in stock (TR-32), but robot sizes in production quantities are made to order: 8 weeks (Sumter) and 10 (Monterrey), simulated.

### WHEEL (AMR drive wheel)

- **Break table:** a 180/200 mm PU AGV drive wheel costs $18 for 100–499, $17 for 500–999 and $15 for 1,000+ (TR-35, snippet; listing URL not captured).
- **Colson:** an 8 × 2 PU-on-aluminium wheel (1,500 lb) costs $125.99–139.95 at 1 unit (TR-37). It is a caster wheel, used as a proxy for a drive wheel.
- **Curve:** 0.88 at 10 (simulated), 0.73 at 100 (derived, using Carsun's sample-to-50-unit step), 0.61 at 1,000 (derived), 0.55 at 10,000 (simulated).
- **Lead time.** Hamilton makes to order in 4–6 weeks (TR-46). Blickle ships >8,000 stock items the same day and 12,000 more in 1–3 days (TR-44).
- **Capacity.** Blickle's Rosenfeld plant makes over 15M castors and wheels a year (TR-44, high). Colson's Jonesboro plant employs 190 (TR-45); its capacity is a guess.

### CASTER

- **Break tables:**
  - Carsun 5″ 450 kg: $21.20 sample, $15.51 at 50, $15.30 at 100, $15.00 at 500, FOB, about 30 days (TR-40). Added as a new site.
  - Uline 4 × 2″ 600 lb: $27, then $26 at 4+ (TR-39).
- **Heavier class:** Yishang's AGV casters (1,300 kg, 10.3 kg each) cost $165–308 at MOQ 4 (TR-41). Added as a new site.
- **Curve:** 0.87 at 10, 0.72 at 100, 0.71 at 1,000 (all derived); 0.65 at 10,000 (simulated).

### Weights (`parts_tr.csv`)

| Part | Old → new (kg) | Basis |
|---|---|---|
| RED-HARM | 0.5 → 0.46 | CSF/CSG-17-2UH-LW datasheet; the standard unit is 0.68 |
| RED-PLAN | 2 (kept) | |
| SCREW-PR | 0.6 → 0.5 | geometry |
| SCREW-BALL | 0.03 (kept) | |
| BEARING | 0.2 → 0.14 | mean of IKO CRBS808 (0.122) and CRBS1108 (0.163) |
| WHEEL | 3 → 2.01 | Colson CG-MAX 8″ |
| CASTER | 2 → 1.87 | Uline 600 lb caster |

The harmonic unit mass includes the output bearing, which bom.csv counts separately as BEARING.

### spec_class (H)

**SCREW-PR:**
- `inverted-humanoid-std`: Chinese mass-production inverted roller screws. Beite (both sites), Wuzhou, Shuanglin.
- `inverted-humanoid-precision`: fully ground inverted screws, Western or Taiwanese. GSA, Ewellix, Hiwin.
- `industrial-standard`: standard or recirculating roller screws for industry and defence. Saginaw, Kgg.
- **HUM** needs the inverted type (14 per Optimus-class robot). Tesla qualifying Beite suggests `-std` is acceptable. COB and AMR use none.

**SCREW-BALL:**
- `micro-ground`: Φ4–8 mm, C3–C5. THK, NSK, Hiwin, PMI, Wuzhou, Shuanglin.
- `micro-rolled`: Φ4–8 mm, C7. Marketplace only.
- `industrial`: Saginaw, Schaeffler.
- **HUM** hands use `micro-ground`.

**BEARING:**
- `crossed-roller-slim`: SKF-Leaderdrive, IKO.
- `crossed-roller-std`: THK, Schaeffler, Wuzhou, Suzhou Bearing.
- `thin-section-ball`: both Kaydon sites.
- `flex-wave-gen`: no site tagged. SKF-Leaderdrive makes these too.
- **HUM and COB** joint outputs use crossed-roller, slim or standard. HUM also uses thin-section, angular-contact and miniature bearings (bom: 72 per robot).

16 of the 25 tags rest on a source; 9 are simulated.

### Consigned path (F)

All 41 sites whose part has a recipe are set to `offers = turnkey`. This is simulated reasoning, not a source:
- The only recipe input is GEAR-STEEL, which precision makers buy to their own grade and heat-treat specs.
- No maker was found that accepts steel supplied by the buyer.
- The steel is ~1–5% of the part's price.

So no `make_weeks` or `make_price_usd` was set. Consigned buying makes sense one tier up (ACT-ROT, ACT-LIN), not for these parts.

### Hand-offs to other tracks (not in my CSVs)

- **DRIVE-UNIT:**
  - Alibaba 1,500 kg AGV drive wheel with motor: $658 for 1–199, $560 for 200–999, $460 for 1,000+.
  - 750 W electric drive wheel: $1,150 for 1–20, MOQ 5.
- **ACT-ROT:** Made-in-China harmonic joint module, $1,409 for 1–49, falling to $1,127 at 200+.

## Reality checks

1. **BEARING, Monton CRBS1108 at $12.98 (MOQ 1).**
   - 28× below IKO's $366 for the same slim class, and below CMBI's $30 China volume benchmark.
   - CRBE09025B at $10 for a 90 mm-bore crossed roller is also implausible.
   - Both look like teaser prices. I didn't add them as sites and used the $80 median instead.
2. **SCREW-PR spread of 27×** (Shuanglin $75 vs GSA $2,025).
   - Different class (`-std` vs `-precision`) and different basis (10,000 vs 100 units).
   - Like for like, the gap is smaller. Chinese humanoid screws at 1 unit are ~$600; Western ones are $1,350–2,700, i.e. 2–4.5×.
3. **RED-HARM, Laifual $86** is 0.24× the $360 single-unit Chinese price.
   - It is an all-size ASP at volume and includes small sizes.
   - CMBI's Optimus-class $150 (0.42) is the better 10,000-unit anchor.
4. **WHEEL, Alibaba $15–18 at 100+** is 7–9× below Colson's $126–140 for 1 unit.
   - The specs differ (unknown hub and tread vs cast PU on machined aluminium), as do quantity and channel.
   - The listing couldn't be opened (`blocked_tr.csv`, priority 1). **Flag.**
5. **CASTER, Carsun $15 vs Colson $221** (15×).
   - Uline sells a generic 600 lb PU caster for $26–27.
   - PartsSource sells Colson at ~0.44× Zoro's price.
   - So the Colson figure is a premium-brand retail price, not a market price.
6. **Lead times.** HDS group at 14 weeks is now shorter than Laifual's derived 26.
   - The 14 weeks is a first-article figure, and HDS's backlog is rising, so volume orders may be slower.
   - Chinese marketplace leads (3–4 weeks) apply to small stock lots only.
7. **Volume curves** for SCREW-PR and BEARING at 10,000 units rest on comparisons across sellers and across time. They may overstate how much one seller discounts for quantity.

## Couldn't access

**Nine fetches failed:**

| Page | Result |
|---|---|
| china.org.ru, two pages | HTTP 403 |
| Alibaba LS-LH listing | rendered empty |
| Global Sources | HTTP 429 |
| PBC Linear | HTTP 429 |
| CasterHQ | HTTP 429 |
| RS UK | HTTP 403 |
| OMC StepperOnline | HTTP 403 |
| Made-in-China roller-screw search page | HTTP 403 |

`blocked_tr.csv` lists these, plus 7 snippet-only pages that should be checked: the Tinsmith, TQG and 25 mm reducer tables, NSK at RS, Kaydon and IKO at Motion, XRBC3010, and the AGV wheel table.

**Top priorities:**
- the Tinsmith and TQG harmonic tables;
- Laifual's own listing;
- the AGV drive-wheel table.

## Open gaps

1. **Maker-specific breaks.** No break table belongs to an existing network site; only the new Carsun site has one. Quotes from Leaderdrive and Laifual, Hiwin, and Misumi's configurator (pages load dynamically) would replace the marketplace curves.
2. **RED-PLAN and SCREW-PR.** RED-PLAN has one table. SCREW-PR has none; its curve is simulated.
3. **Western discounts.** No volume discount was found for any Western maker (HD, IKO, NSK, Kaydon, Ewellix).
4. **Capacity.** 40 of 44 capacity values are simulated.
5. **Lead times.** THK, NSK, IKO, Nidec, GSA, Ewellix and Schaeffler keep the 21-week placeholders. A market report cites 14–20 weeks for Japanese ground custom ball screws, but I couldn't attribute it to a URL. NSK's own older figure is 40–70 days built to order, or 20 days on its Premium Lead Time line (TR-34, undated); the placeholders were not changed.
6. **Stale notes in `suppliers.csv`.** The Neugart, NSK and IKO notes still say "no price"; fix at the merge step.

## Coverage (values written, by data_kind)

| File / field | sourced | derived | simulated |
|---|---|---|---|
| updates: unit_price_usd | 8 | 0 | 23 |
| updates: price_low / price_high | 6 / 7 | 0 | 22 / 22 |
| updates: price_year | 8 | 0 | 23 |
| updates: price_qty | 14 | 0 | 39 |
| updates: price_basis / price_terms | 30 / 30 | 0 | 23 / 23 |
| updates: lead_time_weeks | 9 | 0 | 25 |
| updates: capacity | 3 | 1 | 40 |
| updates: moq | 5 | 0 | 0 |
| updates: offers | 0 | 0 | 41 |
| updates: spec_class | 16 | 0 | 9 |
| part_values: price_usd | 6 | 7 | 1 |
| part_values: lead_time_weeks / moq / setup_usd | 9 / 7 / 0 | 0 | 0 / 0 / 7 |
| price_breaks | 32 | 0 | 0 |
| volume_curves | 0 | 19 | 16 |
| parts (kg_per_unit) | 3 | 1 | 3 |
| **Total** | **193** | **28** | **317** |
