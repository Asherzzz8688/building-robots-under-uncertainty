# Motion-part suppliers (Tiers 2–3)

Research date: 2026-12-02. Scope: suppliers of motion parts for a humanoid (Optimus/Figure/Unitree class), a 6-axis collaborative arm (UR/FANUC CRX/AUBO class) and a warehouse AMR (Locus/MiR/Geek+ class). The network's regions are US, Mexico, China, Japan, EU and Southeast Asia.

## How to read this file

- **Currency.** Chinese prices are converted at **6.65 RMB per US$**, the spot rate on 2026-12-02 ([Alpha Vantage, 2026-12-02](https://www.alphavantage.co/)). I did the conversions, and I used today's rate for older prices too.
- **Labels.**
  - **"derived"**: my own arithmetic on numbers from a source (for example, revenue ÷ units).
  - **"est."**: my own estimate.
  - **"BG"**: background knowledge from before mid-2026 that I did **not** re-check this session. Treat it as a lead to confirm, not as a finding.
  - **"n/f"**: not found.
- **The main 2026 price benchmark** is the CMBI (China Merchants Bank International) humanoid report of 2026-08-14 ([CMBI 2026-08-14][cmbi]). It prices every part of an Optimus-class humanoid at today's China market price and at a "mid-to-long-term" target price. Its sources are China B2B sites (Aicaigou, Taobao) and supplier websites, so it reflects **China prices**. I quote it for most T3 parts as "CMBI now → target".
- **Coverage gap.** The web-search budget (shared by all researchers on this task) ran out partway through. Reducers, screws, motors and bearings are well sourced. Encoders, sensors, servo drives, hands, AMR drive units and wheels are thin, and several rows there are BG only. The queries I could not run are listed at the end.

---

## Quick summary by part

| Part | Dominant region | Main non-China options | China vs Japan/EU/US price | Lead-time evidence |
|---|---|---|---|---|
| ACT-ROT | China (Tier-1 auto suppliers and startups) | Schaeffler (EU), Hyundai Mobis (Korea), Mirle (Taiwan/Thailand) | CMBI: RMB 4,800 (~$720) now → RMB 1,240 (~$186) target | n/f |
| ACT-LIN | China (Sanhua, Tuopu and screw makers) | Schaeffler/Ewellix (EU), Hiwin (Taiwan) | CMBI: RMB 5,150 (~$775) → RMB 1,090 (~$164) | n/f |
| HAND | China | Psyonic (US), Schunk (EU, BG), Shadow (UK), Tesollo (Korea), Sharpa (Singapore, BG) | CMBI: RMB 50,100 (~$7,530) per hand now → RMB 14,750 (~$2,220) | n/f |
| DRIVE-UNIT | Not established (China likely by volume, BG) | SEW, Bonfiglioli, ebm-papst (EU, BG); Oriental Motor, Nidec (Japan, BG) | n/f | n/f |
| MOTOR-FL | US makers lead globally; China leads humanoid volume | Kollmorgen, Aerotech, Parker (US); TQ-RoboDrive (EU) | China 30–50% below Western | n/f |
| MOTOR-CL | Switzerland/EU (maxon, Faulhaber) at the high end | Faulhaber (EU), Allient (US), Nidec (Japan) | maxon/Faulhaber ≥RMB 4,000 (~$600) vs Moons' RMB 1,200–2,300 ($180–345) | n/f |
| RED-HARM | Japan by value (HDS); China by volume | HDS (Japan), Harmonic Drive LLC (US-made), Harmonic Drive SE (EU), Schaeffler (EU, 2027) | Chinese ASP ~$86–168 vs HDS ~$288 in China (derived): HDS is 1.7–3.3× | China backlog ≈ 6 months (derived) |
| RED-RV | Japan (Nabtesco 59.5% of world RV) | Nabtesco, Sumitomo (Japan); Spinea (EU, BG); GAM (US cycloidal) | Nabtesco cut China prices 15–20% in 2024 | n/f |
| RED-PLAN | Japan/EU high end; China and Taiwan volume | Nidec-Shimpo (Japan), Neugart, Wittenstein (EU), Apex (Taiwan) | Hand-size gearbox RMB 300 (~$45) in China; Western price n/f | n/f |
| SCREW-PR | Switzerland (GSA/Rollvis) and EU historically; China now ramping fast | GSA/Rollvis (Switzerland), Ewellix/Schaeffler (EU), Hiwin (Taiwan), Saginaw Precision (US, new) | ~$1,350–2,700 Western vs RMB 500–2,000 ($75–300) China; up to ~10× gap | Imported thread grinders take 1–2 years; Japan/Korea leaders booked into 2027 |
| SCREW-BALL | Japan/Korea (~40% of China market), Taiwan, China | THK, NSK (Japan), Hiwin, PMI (Taiwan), Bosch Rexroth (EU, BG) | Micro screw RMB 400 (~$60) → 120 | Hiwin ~6 months (≈26 wk) |
| BEARING | Japan/EU (THK, IKO, Schaeffler, SKF); China catching up | SKF (EU, with a China JV), Kaydon (US-made), THK/IKO (Japan) | Crossed-roller RMB 200 (~$30) → 70 | n/f |
| ENCODER | EU/UK/Japan ("foreign giants dominate") | RLS (Slovenia, EU), Heidenhain (EU), Tamagawa (Japan, BG), Celera (US) | RMB 400 (~$60) → 100 | n/f |
| TORQUE-SENS | Mixed; strain gauges are imported | Bota (Switzerland), FUTEK (US, BG), ATI (US), Schaeffler in-house | RMB 1,000 (~$150) → 200; imported strain gauges cost >10× domestic ones | n/f |
| FT-SENS | US/EU (ATI, Schunk) at the high end; China gaining fast | ATI (US-made, Apex NC), Schunk (EU, BG), Bota (Switzerland), Robotiq (Canada) | China leaders RMB 5,000–8,000 (~$750–1,200) in 2026, down from RMB 20,000–30,000 in 2025 | n/f |
| DRIVER | China ("domestic industry mature") | Elmo (Israel), Copley, AMC (US, BG), Synapticon, Ingenia (EU, BG) | RMB 300 (~$45) → 100 | n/f |
| WHEEL | n/f | Colson, Hamilton (US, BG); Blickle, Tente (EU, BG) | n/f | n/f |

---

## Tier 2 parts

### ACT-ROT — rotary joint actuator

What is inside it: a frameless motor, a harmonic or planetary reducer, a crossed-roller bearing, two encoders, a torque sensor and a servo drive ([CMBI 2026-08-14][cmbi]).

**Price benchmarks**
- CMBI puts an Optimus-class rotary joint at RMB 4,800 (~$720) now, with a target of RMB 1,240 (~$186).
- A vendor-compiled 2026 buying guide gives these whole-module prices:
  - Harmonic-type: RMB 1,500–2,500 (~$225–375).
  - RV-type: RMB 2,000–4,000 (~$300–600).
  - Source: [Bilibili guide, 2026][jointguide]. It is not independent.
- Joint modules are more than 50% of a humanoid's bill of materials. One module maker, Quanzhibo, says its module cost fell 10–15% year on year ([TMTPost 2026-06-25][tmtcost]).

**Cobots.** UR, FANUC and AUBO generally build their own joints from the T3 parts below (BG). Treat ACT-ROT for cobots as in-house assembly.

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Tuopu Group (601689) | China. Mexico phase-1 plant fully running and Thailand phase-1 due in 2026, but these are auto-parts plants and robot lines there are not confirmed | Ningbo, Zhejiang | n/f | n/f | Robot-actuator revenue RMB 14.05M (~$2.1M) in H1 2026, +83% YoY. An analyst claims 300k sets/yr capacity (unconfirmed) | Tesla Optimus: Tesla audited Tuopu in Ningbo in Sept 2026; works on linear, rotary and hand actuators (reported) | [10jqka 2026-08-28][tuopuh1]; [Huxiu 2026-06-12][tuopuplants]; [TrendForce 2026-09-21][trendforce] |
| Sanhua Intelligent Controls (002050 / 2050.HK) | China. Large Mexico base in Coahuila (5th plant, US$180M). Says it will expand actuator production overseas but has not named the country | Zhejiang (BG) | n/f | n/f | "Batch delivery and line ramp-up" (Aug 2026). An analyst says robot revenue is not yet meaningful (Sept 2026) | Developing joint actuators "with a major customer", reported to be Tesla | [10jqka 2026-08-26][sanhuaaug]; [MarkLines, Sanhua Mexico][sanhuamx]; [TrendForce 2026-09-21][trendforce] |
| Schaeffler (incl. Ewellix) | Germany (EU); has China plants for humanoid parts | Herzogenaurach HQ (BG) | n/f | n/f | Integrated rotary actuators of 60–250 N·m. In May 2026 became preferred supplier for >50% of one humanoid developer's joint-actuator demand through 2031. Makes nearly all core joint parts in-house | Humanoid (HMND 01), reported | [humanoid.guide, Sept 2026][hglandscape]; [CMBI 2026-08-14][cmbi]; [R&A News 2025-12-30][schces] |
| Leaderdrive (688017) | China | Suzhou | n/f | n/f | Joint-module ("mechatronics") revenue RMB 74M in 2025. The planned 200k modules/yr plant is delayed to end-2028 | AgiBot, UBTech (reported) | [Eastmoney broker note 2026-04-29][ldannual]; [faxiangongchang 2026-05-27][faxian]; [humanoid.guide][hglandscape] |
| Leadshine (002979) | China | Shenzhen | n/f | n/f | Joint modules in batch supply to ~100 customers | Not named | [GGII via Sina 2026-09-28][ggii] |
| Mirle Automation | **Taiwan** (outside the 6 regions). JV with Kedali in **Rayong, Thailand** (SE Asia) | Rayong (JV) | n/f | n/f | n/f | Tesla: harmonic reducers and joint modules (reported by UDN) | [Wccftech 2026-06-22][mirle] |
| Hyundai Mobis | **South Korea** (outside) | n/f | n/f | n/f | Signed for mass production | Boston Dynamics Atlas (reported) | [humanoid.guide][hglandscape] |
| Chinese module startups: Ruierman, Titai (钛虎), Quanzhibo (Wuxi), Yiyou, Encos | China | various | see price benchmarks above | n/f | Mostly sell to Chinese humanoid startups | Not named | [CMBI][cmbi]; [TMTPost][tmtcost] |

**Regional picture.** China dominates both volume and cost. Tesla's chosen route is through Chinese auto Tier-1s (Tuopu, Sanhua), and both have big Mexican plants. Rotary-actuator assembly in Mexico is plausible but **not confirmed**: one search snippet said Sanhua would assemble actuators in Mexico and Tuopu in the US, but I could not trace either claim to a source. The main non-China option is Schaeffler (EU). Korea (Hyundai Mobis) and Taiwan (Mirle) are emerging. No US-made volume rotary actuator was found. Wolong and AgiBot formed a joint-module JV in March 2026 ([ifeng 2026][wolong2]).

**Confidence:** medium on who the suppliers are, low on prices (CMBI only) and capacity.

### ACT-LIN — linear actuator

What is inside it: a frameless motor, an inverted planetary roller screw, a torque sensor, bearings, a drive and an encoder.
- **Price:** CMBI puts an Optimus-class linear joint at RMB 5,150 (~$775) now, with a target of RMB 1,090 (~$164).
- **Who uses them:** only Tesla and XPeng use linear joints in the legs. Most Chinese humanoids, and Figure, use rotary joints ([CMBI][cmbi]).
- **Other robots:** cobots do not use them. AMRs use them only for a lift (BG).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Sanhua Intelligent Controls | China (Mexico base, see ACT-ROT) | Zhejiang (BG) | n/f. A reported order of ~US$685M for Optimus linear actuators is unconfirmed | n/f | Linear-actuator assembly capacity of ~500k sets/yr (reported) | Tesla (reported) | [humanoid.guide][hglandscape]; [Teslarati via Longbridge 2026-09-20][teslarati] |
| Tuopu Group | China (Mexico, Thailand plants) | Ningbo | n/f | n/f | see ACT-ROT | Tesla (reported) | [TrendForce][trendforce] |
| Shuanglin (300100) | China | Ningbo | n/f | n/f | 100k-set screw line in mass production since June 2026. HK IPO plan: 500k linear joints/yr design capacity | XPeng IRON uses its roller screws | [CMBI][cmbi]; [humanoid.guide PRS][hgprs] |
| Zhenyu Technology (300953) | China | n/f | n/f | n/f | Planned 210k humanoid linear modules/yr | Tesla candidate (reported) | [CMBI][cmbi]; [humanoid.guide][hglandscape] |
| Hengli Hydraulic (601100) | China | Changzhou (BG) | n/f | n/f | RMB 1.4B project: 104k ball-screw e-cylinders, 4.5k heavy-duty, 750 roller-screw e-cylinders per year | n/f | [CMBI][cmbi] |
| Schaeffler / Ewellix | EU (Sweden/Germany) | n/f | n/f | n/f | Makes inverted roller screws in-house | Humanoid (HMND 01) | [CMBI][cmbi]; [humanoid.guide][hglandscape] |
| Hiwin | **Taiwan** | Taichung (BG) | n/f | ~6 months (screws) | Roller screws in mass production, planned for humanoid lower-limb modules | Self-branded customers in Taiwan and China | [TechNews 2026-08-19][technews] |
| Exlar (Curtiss-Wright), Tolomatic | US (US-made, BG) | Chanhassen MN; Hamel MN (BG) | n/f | n/f | Industrial roller-screw actuators, not humanoid-sized | n/f | BG |

**Regional picture.** This is China-centric, and it is tied to the roller-screw build-out (see SCREW-PR). Non-China options are Schaeffler/Ewellix (EU) and Hiwin (Taiwan). US makers exist but build industrial-scale actuators.

**Confidence:** low to medium.

### HAND — dexterous hand

**Price benchmarks**
- **CMBI:** RMB 50,100 per hand (~$7,530), with a target of RMB 14,750 (~$2,220).
  - Contents: 17 coreless motors, micro ball screws, planetary gearheads, tactile sensors, tendons, drives and encoders.
- **Counterpoint:** the 22-DoF hand is ~20% of the Optimus V3 bill of materials, and the unit cost is above $60k in H2 2026. That implies about **$6k per hand** (derived) ([Counterpoint 2026-06-10][counterpoint]).
- **Hand for a wheeled humanoid:** ~RMB 20,000 (~$3,000), with a target of RMB 10,000 ([TMTPost 2026-06-25][tmtcost]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Inspire Robots (因时) | China | Beijing (Shijingshan) | n/f (sold via Taobao) | n/f | n/f. Makes its own coreless motors | Listed partners: Unitree, Galbot, AgiBot, UBTech, Noetix, X Square | [Inspire site, news to 2026-12-02][inspire]; [CMBI][cmbi] |
| Zhaowei Electromechanical (003021 / 2692.HK) | China | Shenzhen | n/f | n/f | B20 hand (20 active DoF, 600 g) launched Jan 2026. Makes 4 mm coreless motors | n/f | [CMBI][cmbi] |
| Topband / Yizhi Lingqiao (40% owned) | China | Shenzhen | n/f | n/f | 6-DoF tendon hand in batch supply | n/f | [CMBI][cmbi] |
| Tuopu Group | China | Ningbo | n/f | n/f | Hand actuators and motors | Tesla (reported) | [TrendForce][trendforce] |
| PSYONIC (Ability Hand) | US | San Diego, CA (US company; site does not say where it is made) | n/f (no list price) | n/f | n/f | None named | [PSYONIC site][psyonic] |
| Shadow Robot (DEX-EE) | **UK** (outside) | London (BG) | n/f | n/f | Uses 15 maxon DCX16 motors | Research/OEM (not named) | [Robot Report 2025][maxonrr] |
| Tesollo (DG-5F-S) | **South Korea** (outside) | n/f | n/f | n/f | Own actuators | n/f | Search-result snippet only (source page not opened) |
| Schunk (SVH), Sharpa (Singapore), Linkerbot (Beijing) | EU / SE Asia / China | BG | n/f | n/f | n/f | n/f | BG only |

**Regional picture.** China leads on volume and price. Tesla and Figure design their hands in-house and buy the T3 parts. US: PSYONIC. EU: Schunk (BG). Outside the regions: Shadow (UK) and Tesollo (Korea). SE Asia: Sharpa (Singapore, BG).

**Confidence:** low. Hands need a dedicated follow-up search.

### DRIVE-UNIT — AMR wheel drive

I could not verify any AMR drive-unit supplier this session. Blickle's only electric drive on its site (ErgoMove) is for manually pushed carts, not AMRs ([Blickle site][blickle]). I also found no public reports of which drive-unit suppliers Locus, MiR or Geek+ use.

| Supplier (BG candidates) | Country / region | Plant city | Unit price | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| ZLTECH (Shenzhen Zhongling) — hub servo motors | China | Shenzhen (BG) | n/f | n/f | n/f | n/f | BG (site fetch failed) |
| Kinco (688160) — AGV servo and wheel drives | China | Shanghai (BG) | n/f | n/f | n/f | n/f | BG |
| Oriental Motor; Nidec | Japan | BG | n/f | n/f | n/f | n/f | BG |
| SEW-EURODRIVE; Bonfiglioli; ebm-papst (ArgoDrive) | EU (Germany, Italy) | Bruchsal; Bologna; Mulfingen (BG) | n/f | n/f | n/f | n/f | BG (ArgoDrive page 404) |

**Regional picture:** not established. **Confidence:** very low.

---

## Tier 3 parts

### MOTOR-FL — frameless BLDC/PMSM torque motor

**Market**
- Global sales of frameless permanent-magnet torque motors were US$946M in 2025 (~RMB 6.4B), about 2.7M units (QYResearch via [CMBI][cmbi]). That is roughly **$350 per unit on average** across all uses (derived).
- Kollmorgen, Aerotech and Parker (all US) lead the global market ([CMBI][cmbi]).

**Price**
- CMBI: RMB 1,300 (~$195) per humanoid-joint motor now, with a target of RMB 300 (~$45).
- Chinese motors are said to be 30–50% below Western benchmarks. The same article elsewhere says "a third to half the price", and the two ranges are not reconciled ([humanoid.guide][hgmotor]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Kollmorgen (Regal Rexnord) | US (US-made, BG) | Radford, VA (BG) | n/f | n/f | A global leader. Its TBM2G series is aimed at humanoids | None named | [Kollmorgen humanoid page][kollmorgen]; [CMBI][cmbi] |
| Aerotech; Parker Hannifin | US | Pittsburgh PA (Aerotech, BG) | n/f | n/f | Global leaders | n/f | [CMBI][cmbi] |
| TQ-RoboDrive | Germany (EU) | Seefeld (BG) | n/f | n/f | n/f | PAL Robotics (TALOS, TIAGo) | [humanoid.guide][hgmotor] |
| Kinco (688160) | China | Shanghai (BG) | n/f | n/f | 83k units in 2025 (+248%); 35k in Q1 2026; ~114k in H1 2026 (+400%) | Not named | [CMBI][cmbi]; [GGII 2026-09-28][ggii] |
| Leadshine (002979) | China | Shenzhen | n/f | Backlog >1M units, ~8× 2025 deliveries | >120k delivered in 2025. Automated line plan raised to 3M/yr | ~100 customers | [GGII 2026-09-28][ggii] |
| Wolong Electric Drive (600580) | China | Shaoxing (BG) | n/f | n/f | Robot revenue RMB 516M in 2025 (3.3% of sales) | AgiBot JV (Mar 2026). Unitree rumored. Tesla named in one unverified snippet | [ifeng 2026][wolong2]; [ifeng WAIC 2026][wolong1] |
| Qianghe Motor (强和) | China | n/f | n/f | n/f | 100k units in 2025, 10% exported | n/f | [CMBI][cmbi] |
| Allient (Allied Motion), Moog, Celera Motion | US (BG) | n/f | n/f | n/f | Industrial incumbents pursuing humanoid work | n/f | [humanoid.guide][hgmotor] |

**Regional picture.**
- The US holds the technology lead and is the main US-made option.
- China holds humanoid volume: Kinco and Leadshine alone shipped >200k units in 2025.
- EU option: TQ-RoboDrive. No strong Japanese frameless player was found.
- **New in 2026:** Foxconn and Kenly (both **Taiwan**) bought 52% of Magnax, a Belgian axial-flux motor maker, in January 2026. Robot revenue from it is expected from 2027 ([CMBI][cmbi]).

**Confidence:** medium on suppliers and volumes, low on prices.

### MOTOR-CL — coreless / micro motor for hands

**Price**
- CMBI: RMB 1,400 (~$210) per motor now, 34 per robot, with a target of RMB 250 (~$38).
- Price tiers ([humanoid.guide][hgmotor], citing the TechBuzz tracker):
  - maxon/Faulhaber: ≥RMB 4,000 (~$600+).
  - Moons': RMB 1,200–2,300 (~$180–345).
  - Aoyi (low end): ~RMB 100 (~$15).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| maxon | **Switzerland** (outside) with plants in the EU and Korea (BG) | Sachseln (BG) | ≥$600 (2026, premium tier) | n/f | 5M drive units/yr across all products; 10 production and assembly sites | Shadow DEX-EE; ALLEX humanoid (motor made in Korea); Reachy 2 | [maxon catalog 2026/27][maxoncat]; [maxon ALLEX blog][allex]; [humanoid.guide][hglandscape] |
| Faulhaber | Germany (EU) | Schönaich (BG) | ≥$600 (2026) | n/f | n/f | n/f | [humanoid.guide][hgmotor]; [CMBI][cmbi] |
| Portescap; Allient; Nidec | Switzerland/US (Portescap), US, Japan | BG | n/f | n/f | Listed among the foreign leaders | n/f | [CMBI][cmbi] |
| Moons' Industries (603728) | China. Owns Swiss T Motion (bought 2019); US subsidiaries (BG) | Shanghai | $180–345 (2026) | n/f | Sizes 8–30 mm. Robot revenue +58% in H1 2026 (~9% of sales) | Works with >20 robot makers in China and the US, and >100 hand and humanoid makers | [CMBI][cmbi]; [Eastmoney 2026-10-28][moons] |
| Jiangsu Leili / Dingzhi | China | Changzhou | n/f | n/f | 8 mm in mass production, 6 mm in trial, 4 mm in R&D | Samples to hand makers | [CMBI][cmbi] |
| Zhaowei; Topband; Inovance-class makers | China | Shenzhen | n/f | n/f | Zhaowei 4 mm in small batches. Topband 8/10 mm with small humanoid orders | n/f | [CMBI][cmbi] |

**Regional picture.**
- The high end is Swiss and German (maxon, Faulhaber). Switzerland is outside the 6 regions.
- China is catching up fast on price, but CMBI says a gap remains at the high end. The key bottleneck is winding equipment.
- US: Allient and Portescap (BG). Japan: Nidec.

**Confidence:** medium.

### RED-HARM — harmonic / strain-wave reducer

**Price gap (derived from the 2025 China market data in [CMBI][cmbi]: revenue ÷ units)**

| Maker | ASP (RMB) | ASP (US$) |
|---|---|---|
| Harmonic Drive Systems (HDS) | ~1,917 | ~$288 |
| Leaderdrive | ~963 | ~$145 |
| Shanchuan | ~647 | ~$97 |
| Tongchuan | ~593 | ~$89 |
| Laifual | ~574 | ~$86 |

- So HDS charges **≈2× Leaderdrive and ≈3.3× Laifual** in China.
- Other sources agree: Chinese reducers sell at 40–60% of HDS (some say 30–60%) for similar specs ([faxiangongchang 2026-05-27][faxian]; [Stockstar 2026-08-06][ldstockstar]).
- **CMBI benchmark:** RMB 1,000 (~$150) for an Optimus-class unit now, with a target of RMB 250 (~$38).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Harmonic Drive Systems (6324.T) | Japan | Azumino (Hotaka), Nagano (BG). Sources conflict on China production: one says none, another says Shanghai | ~$288 China ASP (2025, derived). Custom/micro units RMB 7,000–8,000 (~$1,050–1,200) | n/f | Global share ~40% (2024) to ">50%" (sources conflict). China share 4.4% by volume, 8.8% by revenue (2025) | Industrial-robot OEMs. Humanoid orders ¥1.3B in Q2 FY3/26, ~¥2.5B expected for FY3/26. Optimus (reported) | [CMBI][cmbi]; [TMTPost 2026-06-23][tmtprice]; [Stockstar][ldstockstar]; [faxiangongchang][faxian]; [Investing.com, Nov 2025][hdsinv]; [humanoid.guide][hglandscape] |
| Harmonic Drive LLC (HDS group) | **US (US-made)** | Beverly, MA (97,000 sq ft plant, opened 2020) | n/f | n/f | The 2020 opening promised "several hundred percent" more capacity. No 2025–26 expansion found | n/f | [Robot Report 2020][hdllc] |
| Harmonic Drive SE (HDS group) | Germany (EU) | Limburg (BG) | n/f | n/f | n/f | n/f | BG |
| Leaderdrive / 绿的谐波 (688017) | China | Suzhou | $165 (2024 ASP, Bernstein); ~$168 (2025, derived: RMB 476M ÷ 425k units) | Order visibility "into 2027" | 425k sold in 2025 (+72%). Output ~50k/month in early 2026 and ~70k/month in May. China share 27.5%; global ~12% (2024). Says 80–90% of Chinese humanoids that use harmonic reducers buy from it. New 1M-unit plant delayed to end-2028 | AgiBot, UBTech; 4 humanoids at the 2026 CCTV Gala; "international leading robot customer" (Tesla speculated) | [TMTPost][tmtprice]; [Stockstar 2026-08-06][ldstockstar]; [Gelonghui Q3 2026][ldq3]; [humanoid.guide][hglandscape] |
| Laifual / 来福谐波 (3952.HK) | China | Shaoxing, Zhejiang | $86 (2025 ASP: RMB 573, down from RMB 802 in 2023). Unit cost RMB 351 | Backlog >400k at end-July 2026, ≈6 months of July capacity (derived) | 291k in 2025 (21.4% of China). 239.5k in H1 2026 (+112%). Capacity 64.8k/month (Jul 2026), targeting 80k (end-2026) and 150k (end-2027). Utilization 95% | Launched Model 58 for heavy cobots | [TMTPost][tmtprice]; [GGII 2026-09-28][ggii]; [press release][laifual58] |
| Shanchuan (杉川); Tongchuan (同川) | China | n/f | ~$97; ~$89 (derived) | n/f | 170k (12.5%); 135k (9.9%) in China, 2025 | n/f | [CMBI][cmbi] |
| Nidec Drive Technology (Nidec-Shimpo) | Japan | BG | n/f | n/f | "~14.7% of global harmonic capacity" (aggregator, unclear basis) | n/f | [faxiangongchang][faxian] |
| Schaeffler (formed strain-wave gears) | Germany (EU) | Germany first, later other regions | n/f. Claims >25% lower manufacturing cost and >75% less material | Scale production in **2027** | >2M formed strain-wave gears supplied over 10 years (not humanoid-grade) | n/f | [Robot Report 2026-08-21][schswg] |
| Mirle Automation | **Taiwan** + Rayong, **Thailand** JV | Rayong | n/f | n/f | n/f | Tesla (reported) | [Wccftech/UDN 2026-06-22][mirle] |

**Regional picture.**
- Japan (HDS) dominates by value worldwide. China now leads by volume: the top 5 Chinese makers hold >75% of China shipments, and only 4.4% of China volume comes from HDS.
- **Non-China options:**
  - HDS's Japanese plants.
  - Harmonic Drive LLC in Massachusetts, the main **US-made** source.
  - Harmonic Drive SE (EU).
  - Schaeffler (EU), from 2027.
  - SE Asia: Mirle's Thailand JV.
- Cobots (UR class) use harmonic reducers in all six joints (BG).

**New in the last ~3 months**
- Leaderdrive's gross margin fell to 32.7% in the first nine months of 2026, the lowest since 2021, on revenue of RMB 591M (+45%) ([Gelonghui][ldq3]).
- Laifual is ramping capacity sharply (GGII, 2026-09-28).
- Schaeffler announced formed strain-wave gears for humanoids (2026-08-21).
- The SKF–Leaderdrive bearing JV starts at end-2026 (see BEARING).

**Confidence:** high on Chinese volumes and prices, medium on HDS.

### RED-RV — RV / cycloidal reducer

**Relevance (my judgment).** RV reducers are mainly for the base joints of heavy industrial robots. Humanoids and UR-class cobots mostly use harmonic or planetary reducers. RV may matter only for larger cobot base joints, or for miniature cycloidal designs in humanoid legs. The BOM team should confirm whether any of our 3 robots needs it.

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Nabtesco (6268.T) | Japan; China | Tsu, Mie (BG); Changzhou, China | China market average (all brands) RMB 4,350 (~$654) in 2022, down from RMB 5,550 in 2018. Nabtesco cut China prices 15–20% in 2024 | n/f | **59.5% of world RV (2025).** China share 51.8% (2021) → 33.8% (2024). Company claims ~60% of reducers in medium-to-large industrial-robot joints | Fanuc, Yaskawa, Kawasaki, Nachi (aggregator) | [Eastmoney broker report 2026-10-06][rvbroker]; [Zhiyan][chyxxrv]; [faxiangongchang][faxian]; [Jared Watkins, reviewed 2026-10-25][jwnab] |
| Sumitomo Heavy Industries | Japan | n/f | n/f | n/f | 22.3% of world RV/cycloidal (2025) | n/f | [Eastmoney broker report][rvbroker] |
| Shuanghuan Driveline / Huandong Technology (002472) | China | Zhejiang (BG) | Below Nabtesco (no figure) | A promotional article says orders run to 2027 | China share 10.1% (2021) → 25.0% (2024); world 5.2% (2025). ~300k/yr capacity. Huandong revenue RMB 440M in 2025 | n/f | [Eastmoney broker report][rvbroker]; [faxiangongchang][faxian]; [ifeng][rvifeng] |
| Zhongda Leader (002896) | China | Ningbo/Cixi per company name (one source says Taizhou) | n/f | n/f | ~12% of China (2024); ~80k RV/yr | n/f | [faxiangongchang][faxian] |
| Spinea (TwinSpin) | Slovakia (EU) | Prešov (BG) | n/f | n/f | n/f | n/f | BG |
| GAM Enterprises (robotic cycloidal gearboxes) | **US** | Mount Prospect, IL (BG). Bought Schaeffler's PSC precision-drive assets and set up GAM-Melior GmbH in Hameln, Germany | n/f | n/f | n/f | n/f | [Robot Report][gamcyclo]; [engineering.com][gampsc] |

**Regional picture.** Japan dominates the world market (Nabtesco and Sumitomo together hold ~82%). Chinese brands took ~61% of China volume by 2024, but only ~30% by value. Non-China options: Japan, Spinea (EU), and GAM as a US-based cycloidal option. No US-made RV in the Nabtesco style was found.

**Confidence:** medium.

### RED-PLAN — planetary gearbox

**Use.** Planetary is the main reducer in the legs and arms of most Chinese humanoids (Unitree, AgiBot, Leju and others; [CMBI][cmbi]). Fourier uses 32 per robot ([faxiangongchang][faxian]). Hands use micro planetary gearheads, 34 per robot in CMBI's build.

**Price.** A hand-size gearhead costs RMB 300 (~$45) now, with a target of RMB 150 (~$23) ([CMBI][cmbi]). I found no source for industrial servo-planetary prices (Western or Chinese).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Nidec Drive Technology (Shimpo) | Japan | BG | n/f | n/f | No. 1 in China, ~20% (2023) | n/f | [Eastmoney caifuhao 2025-11-07][planshare] |
| Neugart | Germany (EU) | Kippenheim (BG) | n/f | n/f | Global top 5 (2022) | n/f | [CSDN report][plancsdn] |
| Wittenstein alpha | Germany (EU); US plant (BG) | Igersheim; Bartlett, IL (BG) | n/f | n/f | Global top 5 (2022) | n/f | [CSDN report][plancsdn] |
| Apex Dynamics (精锐) | **Taiwan** | Taichung (BG) | n/f | n/f | ~7% of China (2023); global top 5 | n/f | [Eastmoney caifuhao][planshare] |
| Lead-mean (利茗) | **Taiwan** | n/f | n/f | n/f | ~5% of China (2023) | n/f | [Eastmoney caifuhao][planshare] |
| Hubei Kefeng; Newstart (纽氏达特) | China | Hubei; n/f | n/f | n/f | ~12%; ~9% of China (2023) | n/f | [Eastmoney caifuhao][planshare] |
| Zhongda Leader (002896) | China | Ningbo (BG) | n/f | n/f | Listed planetary maker | n/f | [CMBI][cmbi] |

**Regional picture.** Japan (Nidec) and Germany (Neugart, Wittenstein) hold the high end. China (Kefeng, Newstart) and **Taiwan** (Apex, Lead-mean) together hold a large share of China's market. The world market is ~US$1.45–1.47B (2025). US-made options: Wittenstein's US plant (BG) and GAM (BG).

**Confidence:** low to medium. The share data is from 2023 and comes from a repost.

### SCREW-PR — planetary roller screw (incl. inverted type for humanoids)

**Price benchmarks**

| Benchmark | Price | Source |
|---|---|---|
| Western, bank estimate | $1,350–2,700 per screw | [Fast Company, 2025][fastco] |
| International equivalent | >RMB 5,000 (~$750) | China Daily via [humanoid.guide][hgprs] |
| European Φ25 C0-grade screw | RMB 8,000–15,000 (~$1,200–2,250), trade-site estimate | [humanoid.guide][hgprs] |
| China, 2025 | >RMB 4,000 (~$600) per screw | [MIR via Huxiu 2026-06-22][mir] |
| China, H1 2026 quotes | ~RMB 500 (~$75) | [MIR via Huxiu][mir] |
| Shuanglin humanoid screw | RMB 499 (Jan 2026) | [humanoid.guide][hgprs] |
| CMBI Optimus benchmark | RMB 2,000 (~$300) now → RMB 300 (~$45) target | [CMBI][cmbi] |

- Each Optimus uses 14 inverted roller screws.
- The gap between cheap Chinese and Western screws is **up to ~10×**, but precision grades differ.

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| GSA (owns Rollvis since 2016) | **Switzerland** (outside) | n/f | $1,350–2,700 (2025, bank estimate) | n/f | China market 2023: Rollvis ~29% and GSA ~27%, so ~52% combined | Tesla Optimus initial source (reported) | [CMBI][cmbi]; [humanoid.guide][hglandscape] |
| Ewellix (Schaeffler since 2023) | EU (Sweden HQ) | n/f | n/f | n/f | China top 5 in 2023 | n/f | [CMBI][cmbi] |
| Bosch Rexroth; CMC | Germany (EU); US (CMC) | n/f | n/f | n/f | China top 5 in 2023 (the top 5 held >80%) | n/f | [CMBI][cmbi] |
| Hiwin | **Taiwan** | Taichung (BG) | n/f (no price rise planned) | **~6 months**; full until Q1 2027 | Roller-screw capacity +20% since the start of 2026 | Planned for humanoid lower limbs | [TechNews 2026-08-19][technews] |
| Beite Technology / 北特 (603009) | China; **Thailand** plant planned | Kunshan; Thailand (RMB 350M) | n/f | n/f | Kunshan: 3.4M sets/yr planned (site finished end-2025). Thailand: 0.8M sets/yr, start 2027–28 | Optimus qualification (reported) | [CMBI][cmbi] |
| Wuzhou Xinchun (603667) | China | Xinchang, Zhejiang (BG) | ~RMB 1,360 (~$205) average in 2025; ~half of Rollvis | n/f | ~87k shipped in 2025. Plan: 980k roller screws and 2.1M micro ball screws/yr | n/f | [humanoid.guide][hgprs]; [CMBI][cmbi] |
| Shuanglin (300100) | China | Ningbo (owns grinder maker Kezhixin) | RMB 499 (~$75), 2026 | n/f | 100k-set line in mass production since June 2026. IPO plan: 200k inverted roller screws/yr | XPeng IRON | [CMBI][cmbi]; [humanoid.guide][hgprs] |
| Xinjian Transmission (unlisted) | China | n/f | n/f | n/f | 1M-set humanoid roller-screw project finished end-2025; trial production from Q3 2026 | Optimus qualification (reported) | [CMBI][cmbi]; [humanoid.guide][hglandscape] |
| Rongtai (605133) JV; Zhenyu (300953) | China | Jiangsu; n/f | n/f | n/f | Rongtai: 100k (end-2025) → 1M (end-2026). Zhenyu: 560k planned | n/f | [CMBI][cmbi] |
| Nanjing Gongyi; Jining Bote | China | Nanjing; Jining | n/f | n/f | ~6%; ~5% of China (2023), mostly machine tools and defense | n/f | [CMBI][cmbi] |
| **Saginaw Precision (Salient Motion)** — NEW | **US** | Michigan | n/f | n/f | New division (launched 2026-09-28) for precision ball and roller screws for defense and robotics | n/f | [automation.com][salient] (press release could not be opened) |

**Regional picture.**
- Historically **Swiss** (GSA/Rollvis) and EU (Ewellix, Rexroth) firms supplied >80% of China's demand.
- Chinese auto-parts firms are now building capacity in the millions of sets, so China will likely dominate humanoid volume from 2027. The bottleneck is high-end thread grinders from Germany, the UK, Switzerland, the US and Japan: Chinese buyers face **1–2 year waits** for them ([CMBI][cmbi]).
- **Non-China options:**
  - Switzerland (outside the regions).
  - EU (Ewellix/Schaeffler).
  - Taiwan (Hiwin).
  - US: Saginaw Precision (new), plus CMC and Exlar (BG).
  - SE Asia: Beite's Thailand plant (2027–28).
- **New in the last ~3 months:** Saginaw Precision launched (Sept 2026); Xinjian began trial runs (Q3 2026); Hiwin lead times stretched to 6 months.

**Confidence:** medium-high on Chinese capacity plans; medium on prices, since grades are not comparable.

### SCREW-BALL — ball screw (incl. micro screws for hands)

**Market (China, 2025)** ([MIR via Huxiu 2026-06-22][mir])
- Total screw market ~RMB 7.7B, of which rolling-element screws ~RMB 5.5B.
- Brand shares:
  - Japanese and Korean brands: ~40% (~RMB 2.2B), strongest at C3 grade and above.
  - Mainland brands: >30% of rolling screws.
  - **Taiwan** brands: <20% (RMB 0.95B).
  - EU/US brands: <4%.
- Some Japanese and Korean leaders are booked into 2027.

**Price.** A micro screw for hands costs RMB 400 (~$60) now, with a target of RMB 120 (~$18); CMBI's humanoid has 34 of them ([CMBI][cmbi]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| THK; NSK | Japan | multiple (BG) | n/f | Japan/Korea leaders booked into 2027 | Part of the ~40% Japan/Korea share of China | n/f | [MIR][mir] |
| Hiwin | **Taiwan** | Taichung (BG) | n/f; no price increase planned | **~6 months (≈26 weeks)**; full until Q1 2027 | Robotics ~9–10% of revenue. Supplies ball screws for humanoid hands (one cited hand design uses 34) | Self-branded customers in Taiwan and China | [TechNews 2026-08-19][technews]; [Digitimes 2025-11-17][digitimes] |
| PMI; TBI Motion | **Taiwan** | Taichung; n/f (BG) | n/f | n/f | Part of Taiwan's <20% | n/f | BG |
| Wuzhou Xinchun; Zhenyu; Shuanglin | China | Zhejiang | n/f | n/f | Micro ball screws: 2.1M/yr (Wuzhou plan); 640k (Zhenyu); 100k hand screws (Shuanglin) | n/f | [CMBI][cmbi] |
| Best / 贝斯特 (300580); Hengli; Nanjing Gongyi | China | Wuxi; Changzhou; Nanjing | n/f | n/f | Best has batch orders from machine-tool makers | n/f | [CMBI][cmbi] |
| Bosch Rexroth; Schaeffler; SKF/Ewellix | EU | BG | n/f | n/f | <4% of China | n/f | [MIR][mir] |
| Saginaw Precision (NEW); Thomson; Nook | **US** | Michigan; BG | n/f | n/f | n/f | n/f | [automation.com][salient]; BG |

**Regional picture.** Japan and **Korea** lead on precision. **Taiwan** (Hiwin, PMI) is a major mid-to-high-end source and is fully booked. China leads micro-screw capacity plans. US: small, with a new entrant (Saginaw).

**Confidence:** medium.

### BEARING — crossed-roller and thin-section bearings

**Use and price**
- A humanoid uses >120 bearings ([Post-Journal 2026-08-03][skfpj]):
  - ~45% are crossed-roller and flexible (wave-generator) bearings inside harmonic drives.
  - ~35% are thin-section and other bearings.
  - ~20% are miniature bearings for the hands.
- **Price:** crossed-roller RMB 200 (~$30) now → RMB 70 (~$11) target; angular-contact RMB 100 (~$15) → 60. CMBI says "the gap between domestic and foreign makers is closing fast" ([CMBI][cmbi]).
- **Localization gap:** precision miniature bearings are still a big gap for China ([Sina 2026-07-07][sinaloc]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| SKF–Leaderdrive JV (SKF 60%, Leaderdrive 40%) — NEW | EU-owned, China-based | China (n/f) | n/f | Operational end-2026 | Takes over Leaderdrive's crossed-roller and flexible-bearing production. Will sell into the EU, Japan and US | Harmonic-drive and humanoid makers | [SKF/Cision 2026-07-02][skfcision]; [Post-Journal 2026-08-03][skfpj] |
| SKF / Kaydon (Reali-Slim thin-section) | **US-made** (SKF, EU-owned); older source mentions a Monterrey, **Mexico** plant | Muskegon, MI (HQ); Sumter, SC | n/f | n/f | n/f | n/f | [Plant Automation][kaydon]; [OEM Off-Highway][kaydon2] |
| THK; IKO (Nippon Thompson) | Japan | BG | n/f | n/f | n/f | Supply humanoid makers (not named) | [humanoid.guide][hglandscape] |
| Schaeffler (INA) | Germany (EU) | BG | n/f | n/f | Makes humanoid bearings in-house | n/f | [CMBI][cmbi] |
| Wuzhou Xinchun; Suzhou Bearing (苏轴) | China | Zhejiang; Suzhou | n/f | n/f | Wuzhou plans 70k sets/yr of robot bearings | n/f | [CMBI][cmbi]; search snippet |
| NSK, Timken, RBC, Silverthin | Japan; US | BG | n/f | n/f | n/f | n/f | [humanoid.guide][hglandscape]; BG |

**Regional picture.** Japan (THK, IKO) and the EU (Schaeffler, SKF) lead. The China market for crossed-roller bearings was ~RMB 8.6B in 2024 ([Zhiyan][crbzhiyan]); that figure seems high, so use it with care. US-made thin-section bearings: Kaydon (MI/SC), RBC and Silverthin (BG). **New:** SKF is entering humanoid bearings through its China JV with Leaderdrive, starting end-2026.

**Confidence:** medium on structure, low on prices.

### ENCODER — joint and motor encoders

**Price.** CMBI: RMB 400 (~$60) per joint encoder (2 per rotary joint) now → RMB 100 (~$15); hand encoder RMB 300 (~$45) → 100. CMBI says "foreign giants dominate" ([CMBI][cmbi]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| RLS (owned by Renishaw) | Slovenia (EU) | Komenda (BG) | n/f | n/f | Humanoid range: AksIM-2 (up to 20-bit), Orbis, RM08 | PAL Robotics; custom AksIM for TQ-RoboDrive motors | [RLS humanoid page][rls]; [humanoid.guide][hgenc] |
| Renishaw | **UK** (outside) | BG | n/f | n/f | n/f | n/f | [humanoid.guide][hgenc] |
| Heidenhain | Germany (EU) | Traunreut (BG) | n/f | n/f | n/f | n/f | [humanoid.guide][hglandscape] |
| Celera Motion (Novanta) | US | BG | n/f | n/f | Inductive IncOder line aimed at legged robots | n/f | [humanoid.guide][hgenc] |
| Netzer | **Israel** (outside) | BG | n/f | n/f | n/f | n/f | [humanoid.guide][hgenc] |
| Tamagawa Seiki | Japan | BG | n/f | n/f | n/f | n/f | BG |
| Chinese makers (Changchun Yuheng, Ruiying, Moons' in-house) | China | BG | n/f | n/f | Domestic encoders are "good enough" for low-precision joints (CMBI) | n/f | [CMBI][cmbi]; [CSDN 2026][csdnenc] |

**Regional picture.** The EU (RLS, Heidenhain) and UK (Renishaw) lead, with Japan (Tamagawa) and US (Celera) as further options. China is cheaper and good enough for many joints. Magnetic-chip encoders are the low-cost route.

**Confidence:** low. No prices or shares found.

### TORQUE-SENS — joint torque sensor

**Price.** CMBI: RMB 1,000 (~$150) per joint now → RMB 200 (~$30). The main cost is the strain gauges, and **imported gauges cost more than 10× domestic ones** ([CMBI][cmbi]). A torque sensor is ~30% of a rotary actuator's cost (HONPINE via [humanoid.guide][hgenc]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Bota Systems | **Switzerland** (outside); lists a US address at Heidenhain's CONNECT hub in Fremont, CA | Zürich | n/f (quote only) | Custom sensors: "prototypes in weeks" | Joint torque sensors "built for humanoid, medical and collaborative robots" | Integration kits for UR, FANUC CRX, Franka, Unitree G1 (kits, not confirmed customers) | [Bota site, 2026][bota] |
| FUTEK | US | Irvine, CA (BG) | n/f | n/f | n/f | n/f | [humanoid.guide][hgenc] |
| Schaeffler (in-house) | EU | n/f | n/f | n/f | Part of its own actuator stack | n/f | [CMBI][cmbi] |
| Keli Sensing (柯力) | China | Ningbo (BG) | n/f | n/f | n/f | Tesla supply-chain entrant (reported) | [humanoid.guide][hglandscape] |
| Ningbo Joyson Electronic | China | Ningbo | n/f | n/f | n/f | Certified Optimus mass-production partner for "sensors" (reported, Sept 2026) | [TrendForce][trendforce] |

**Regional picture:** mixed. China is cheap but still imports strain gauges. EU, Switzerland and US makers lead on quality.

**Confidence:** low.

### FT-SENS — 6-axis force/torque sensor

**Price**
- **CMBI:** RMB 5,000 (~$750) now, 4 per robot (wrists and ankles), with a target of RMB 1,000 (~$150). CMBI says "foreign giants dominate, Chinese share rising fast" ([CMBI][cmbi]).
- **Chinese leaders' prices:** RMB 20,000–30,000 (~$3,000–4,500) in 2025, falling to RMB 5,000–8,000 (~$750–1,200) in 2026, more than 60% down ([TMTPost 2026-06-25][tmtcost]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| ATI Industrial Automation (Novanta) | **US (US-made, BG)** | Apex, NC | n/f | n/f | n/f | "Thousands of applications" | [ATI site, 2026][ati] |
| Bota Systems | **Switzerland** | Zürich | n/f | weeks (custom) | n/f | see TORQUE-SENS | [Bota site][bota] |
| Schunk | Germany (EU) | Lauffen (BG) | n/f | n/f | n/f | n/f | BG |
| Robotiq | **Canada** (outside) | Lévis, QC (BG) | n/f | n/f | n/f | n/f | BG |
| Keli Sensing; SRI (宇立); Kunwei (坤维) | China | Ningbo; n/f; Changzhou (BG) | ~$750–1,200 (2026, Chinese leaders) | n/f | Keli called "the only Chinese producer at scale" (Yicai) | Keli: Tesla chain entrant (reported) | [humanoid.guide][hglandscape]; [TMTPost][tmtcost] |
| Robotous; AIDIN Robotics | **South Korea** | BG | n/f | n/f | n/f | n/f | [humanoid.guide][hgenc] (Robotous); BG |

**Regional picture.** The US (ATI) and EU (Schunk) lead at the high end. Switzerland (Bota) and Canada (Robotiq) are outside the regions. Chinese makers have cut prices ~4× in a year.

**Confidence:** low to medium.

### DRIVER — servo drive board

**Price.** CMBI: RMB 300 (~$45) per joint drive now → RMB 100 (~$15); hand drive RMB 200 (~$30) → 100. CMBI calls the domestic industry mature ([CMBI][cmbi]).

| Supplier | Country / region | Plant city | Unit price (US$, year) | Lead time | Capacity / share | Robot customers | Source |
|---|---|---|---|---|---|---|---|
| Elmo Motion Control (Bosch group, per site links) | **Israel** (outside) | BG | n/f | n/f | >4.5M drives installed, >2,500 OEMs; Gold/Platinum/Titanium "Twitter" micro drives | Wandercraft (12 Twitter modules per exoskeleton), Avidbots, Humotech, Nauticus | [Elmo site, 2026][elmo] |
| Copley Controls (Novanta); Advanced Motion Controls | US (BG) | Canton, MA; Camarillo, CA (BG) | n/f | n/f | n/f | n/f | BG |
| Synapticon (maxon minority stake); Ingenia | EU (Germany; Spain) | BG | n/f | n/f | n/f | n/f | [Robot Report][synap]; BG |
| Inovance, Kinco, Leadshine, Moons' | China | Shenzhen / Shanghai | n/f | n/f | "Mature" domestic industry | n/f | [CMBI][cmbi] |
| Yaskawa, Panasonic; Delta | Japan; **Taiwan** | BG | n/f | n/f | n/f | n/f | BG |

**Regional picture.** China supplies volume humanoid drives cheaply. The best-known compact drive for legged robots is Elmo (Israel, outside). US (Copley, AMC) and EU (Synapticon, Ingenia) are BG only.

**Confidence:** low.

### WHEEL — AMR drive and caster wheels

Not verified this session. BG candidates:
- **US:** Colson (Jonesboro, AR), Hamilton Caster (Hamilton, OH). US-made.
- **EU:** Blickle (Rosenfeld, Germany; HQ confirmed on [Blickle site][blickle]), Tente (Germany), Elesa (Italy).
- **China:** many polyurethane-tread wheel makers (none verified).

No prices, lead times or AMR customers were found.

**Confidence:** very low. This needs its own search.

---

## Suppliers outside the 6 regions

**Taiwan — strongest case for adding a region**
- Hiwin (Taichung): ball screws, roller screws, linear guides. ~6-month lead time, fully booked to Q1 2027.
- PMI and TBI (BG): ball screws.
- Apex Dynamics (~7% of China planetary) and Lead-mean (~5%).
- Mirle Automation: harmonic reducers and joint modules for Tesla (reported), with a JV in Rayong, Thailand.
- Taiwan brands hold <20% (RMB 0.95B) of China's screw market.
- Foxconn and Kenly bought 52% of Magnax (Belgian axial-flux motors) in January 2026.
- **My view:** add Taiwan if screws or planetary gearboxes are modeled at supplier level. Taiwan is a real non-China alternative with different tariff treatment.

**South Korea — moderate case**
- Hyundai Mobis: actuators for Boston Dynamics Atlas.
- maxon's Korean unit: ALLEX humanoid motors.
- Tesollo: hands.
- Robotous and AIDIN: F/T sensors.
- Unnamed Korean ball-screw leaders, booked into 2027 ([MIR][mir]).
- Smaller than Taiwan for our parts.

**Switzerland — not in the EU; check how the model treats it**
- GSA/Rollvis: ~52% of China's roller-screw market in 2023, and Optimus's initial source (reported).
- maxon (coreless motors).
- Bota Systems (F/T and joint torque sensors).
- Portescap (listed as Swiss by CMBI).
- If "EU" absorbs Switzerland, say so in the model assumptions.

**Other**
- UK: Renishaw (encoders), Shadow Robot (hands).
- Israel: Elmo (drives), Netzer (encoders).
- Canada: Robotiq (F/T sensors).
- Note that Slovakia (Spinea) and Slovenia (RLS) **are** in the EU.

---

## Lead times and modeling notes

**Sourced lead-time evidence (the only items found)**
- Hiwin ball/roller screws and guides: about 6 months (≈26 weeks), with no price increase planned ([TechNews 2026-08-19][technews]).
- Japanese and Korean screw leaders: booked into 2027 ([MIR 2026-06-22][mir]).
- Laifual harmonic reducers: backlog >400k at end-July 2026, ≈6 months of July capacity (derived) ([GGII][ggii]).
- Leaderdrive: order visibility into 2027 ([Stockstar][ldstockstar]).
- Imported high-end thread grinders, which limit new screw capacity: 1–2 years ([CMBI][cmbi]).

**Planning placeholders (est., unsourced; replace with quotes)**
- Chinese catalog parts (reducers, motors, drives, encoders, bearings): 4–12 weeks.
- Japanese and EU precision parts in a tight market: 16–26 weeks.
- Swiss/EU roller screws: 16–26+ weeks.
- New Chinese roller-screw lines: assume capacity, not lead time, is the binding constraint until 2027.

**Price-gap rule of thumb for the model (est., from the sources above)**
- Harmonic reducers: China ≈ 30–60% of the Japanese price.
- Roller screws: China ≈ 10–50% of the Swiss/EU price.
- Coreless motors: China ≈ 3–60% of maxon/Faulhaber (Aoyi at the bottom, Moons' at the top).
- Frameless motors: China ≈ 50–70% of the US/EU price.
- 6-axis F/T sensors: no Western price found, so no ratio is given.
- CMBI expects China prices for most joint parts to fall another 65–85% over the medium term.

**Demand context.** Tesla targets ~50,000 Optimus units in 2026 ([TrendForce 2026-09-21][trendforce]). Supply-chain reports say ~1,000/week by late September 2026, rising to 2,000–2,500/week by year-end ([Teslarati 2026-09-20][teslarati]). Counterpoint estimates unit cost above $60k against the $20k goal ([Counterpoint 2026-06-10][counterpoint]).

---

## Couldn't access

| URL | Problem | What I needed from it |
|---|---|---|
| https://secure.businesswire.com/news/home/20260928035218/en/Salient-Motion-Launches-Saginaw-Precision-to-Manufacture-Precision-Ball-Screws-a-Critical-Link-in-the-Missile-and-Robotics-Supply-Chain | HTTP 403 | Saginaw Precision's exact plant city, whether it makes roller screws as well as ball screws, capacity, investment, start date, robotics customers |
| https://humanoid.guide/wp-content/uploads/2026/05/free-preview-suppliers.pdf | File over the 10 MB fetch limit | Supplier lists for hands, F/T and torque sensors, servo drives, encoders, AMR drives (country, price, customers) |
| https://www.huxiu.com/article/4869197.html | Timeout (I read the mobile copy at m.huxiu.com instead) | China screw market shares and prices. Resolved via the mobile page |
| https://www.zlrobotmotion.com/ | DNS failure; I guessed this URL | ZLTECH AMR hub-motor drive units: plant, price, capacity |
| https://www.ebmpapst.com/us/en/campaigns/product-campaigns/argodrive.html | HTTP 404; I guessed this URL | ebm-papst ArgoDrive AMR drive unit: plant, price, customers |
| https://pdf.dfcfw.com/pdf/H3_AP202608141827986577_1.pdf | WebFetch could not read the PDF. **Resolved:** I extracted the text locally (CMBI report) | — |

**Used from search-result snippets only (never opened; worth checking)**
- [Eastmoney Shuanghuan report 2026-10-06][rvbroker]: global RV shares 2025.
- [cfi.net.cn 2026-08-05][cfild]: Leaderdrive 2025 annual data.
- [Investing.com Nov 2025][hdsinv]: HDS humanoid orders.
- [Fast Company][fastco]: roller-screw price range; publication date not captured.
- [Digitimes 2025-11-17][digitimes]: Hiwin hand ball screws.
- [Gelonghui][ldq3]: Leaderdrive Q3 2026.
- [MarkLines][sanhuamx]: Sanhua Mexico 5th plant; year not shown.
- [Zhiyan][chyxxrv]: RV average prices.
- [Zhiyan][crbzhiyan]: crossed-roller market size.
- [Eastmoney caifuhao][planshare] and [CSDN][plancsdn]: planetary shares.

**Searches not run (web-search budget exhausted)**
- 6-axis F/T and joint-torque sensor market shares and prices: ATI, Schunk, SRI, Kunwei, Keli, Robotiq.
- Servo-drive suppliers for humanoids and cobots: Elmo, Copley, Synapticon, Inovance.
- Dexterous-hand makers and prices: Linkerbot, Sharpa, PSYONIC price, Schunk.
- AMR drive units and wheels, and the suppliers of Locus, MiR and Geek+.
- Cobot joint suppliers for UR, FANUC CRX and AUBO.
- Encoder prices and shares: Tamagawa, Heidenhain, Chinese makers.
- THK/IKO bearing prices.
- Nabtesco and HDS lead times and 2026 capacity.
- Sanhua and Tuopu Mexico actuator lines, to confirm or rule out.
- More Korean and Taiwanese suppliers.

---

## Sources (with dates)

[cmbi]: https://pdf.dfcfw.com/pdf/H3_AP202608141827986577_1.pdf "CMBI 招银国际, humanoid industry report, 2026-08-14"
[tmtprice]: https://www.tmtpost.com/8037787.html "TMTPost 2026-06-23"
[tmtcost]: https://www.tmtpost.com/8041415.html "TMTPost 2026-06-25"
[ldstockstar]: https://wap.stockstar.com/detail/SS2026080600014201 "Stockstar 2026-08-06"
[cfild]: https://www.cfi.net.cn/p20260805002645.html "CFI 2026-08-05"
[ldannual]: https://data.eastmoney.com/report/info/AP202604291821759233.html "Eastmoney broker note on Leaderdrive 2025 results, 2026-04-29"
[ldq3]: https://m.gelonghui.com/news/5344485 "Gelonghui, Leaderdrive Q3 2026 review, ~2026-10-31"
[ggii]: https://finance.sina.com.cn/roll/2026-09-28/doc-initktny2898235.shtml "GGII via Sina 2026-09-28"
[hdsinv]: https://www.investing.com/news/stock-market-news/this-japanese-stock-is-surging-on-positive-outlook-for-humanoid-robot-orders-4367329 "Investing.com Nov 2025"
[hdllc]: https://www.therobotreport.com/harmonic-drive-opens-new-us-headquarters/ "Robot Report 2020"
[schswg]: https://www.therobotreport.com/schaeffler-plans-to-mass-manufacture-gearboxes-for-humanoids-in-2027/ "Robot Report 2026-08-21"
[schces]: https://roboticsandautomationnews.com/2025/12/30/schaeffler-presents-innovative-planetary-gear-actuator-for-humanoid-robots/97939/ "R&A News 2025-12-30"
[gampsc]: https://www.engineering.com/?p=150107 "engineering.com (date not captured)"
[gamcyclo]: https://www.therobotreport.com/gam-releases-new-robotic-cycloidal-gearboxes/ "Robot Report (date not captured)"
[mirle]: https://wccftech.com/teslas-optimus-humanoid-robot-mass-production-nears-as-taiwanese-suppliers-gear-up-to-provide-components-report/amp/ "Wccftech citing UDN, 2026-06-22"
[faxian]: https://faxiangongchang.com/en/reports/china-reducer-deep-dive-2026 "Tianxia Gongchang Research, 2026-05-27"
[hglandscape]: https://humanoid.guide/humanoid-actuator-supplier-landscape/ "humanoid.guide, as of Sept 2026"
[hgprs]: https://humanoid.guide/?p=20588 "humanoid.guide, Aug 2026 edition"
[hgmotor]: https://humanoid.guide/?p=17885 "humanoid.guide, 2026 (undated)"
[hgenc]: https://humanoid.guide/?p=17004 "humanoid.guide, Aug 2026 edition"
[rvbroker]: https://data.eastmoney.com/report/info/AP202610061830170459.html "Eastmoney broker report on Shuanghuan, 2026-10-06"
[rvifeng]: https://finance.ifeng.com/c/8ttqF0LbKrp "ifeng 2026 (promotional)"
[chyxxrv]: https://www.chyxx.com/industry/1223749.html "Zhiyan (undated)"
[jwnab]: https://www.jaredwatkins.com/research/robotics/actuators/nabtesco/ "Jared Watkins research page, reviewed 2026-10-25"
[planshare]: https://caifuhao.eastmoney.com/news/20251107120600549565870 "Eastmoney caifuhao 2025-11-07"
[plancsdn]: https://damodev.csdn.net/6ad0b30d49ed150a32d7e978.html "CSDN industry report (undated)"
[fastco]: https://www.fastcompany.com/91314612 "Fast Company 2025"
[mir]: https://m.huxiu.com/article/4869197.html?type=text "MIR via Huxiu 2026-06-22"
[technews]: https://finance.technews.tw/2026/08/19/mikrosystem/ "TechNews 2026-08-19"
[digitimes]: https://www.digitimes.com/news/a20251117PD220/robot-hiwin-technologies-component-taiwan-supply-chain.html "Digitimes 2025-11-17"
[salient]: https://www.automation.com/article/salient-motion-launches-division-to-manufacture-precision-ball-screws "automation.com, Sept 2026 (press release dated 2026-09-28)"
[skfcision]: https://news.cision.com/skf/r/skf-and-leaderdrive-form-a-venture-for-precision-components-in-humanoids,c4370057 "SKF press release 2026-07-02"
[skfpj]: https://www.post-journal.com/news/top-stories/2026/08/skf-officials-explain-entry-into-humanoid-robot-bearings/ "Post-Journal 2026-08-03"
[kaydon]: https://www.plantautomation-technology.com/suppliers/kaydon-bearings "Plant Automation listing (undated)"
[kaydon2]: https://www.oemoffhighway.com/10055669 "OEM Off-Highway (undated)"
[crbzhiyan]: https://www.chyxx.com/industry/1243682.html "Zhiyan (undated)"
[sinaloc]: https://auto.sina.cn/2026-07-07/detail-inifwwms8579275.d.html "Sina 2026-07-07"
[wolong1]: https://i.ifeng.com/c/8uw8rD9DqyU "ifeng, WAIC 2026 (~Jul 2026)"
[wolong2]: https://finance.ifeng.com/c/8vM3fFve0ah "ifeng 2026"
[kollmorgen]: https://www.kollmorgen.com/en-us/solutions/robotics/humanoid-robots "Kollmorgen (undated)"
[moons]: https://data.eastmoney.com/report/info/AP202610281831089523.html "Eastmoney broker note on Moons', 2026-10-28"
[maxoncat]: https://online.flippingbook.com/view/1042987/6/ "maxon product range 2026/27"
[allex]: https://www.maxongroup.com/en/knowledge-and-support/blog/allex-a-new-paradigm-in-humanoid-robotics-288628 "maxon blog (undated)"
[maxonrr]: https://www.therobotreport.com/rbr50-company-2025/maxon-provides-robot-joints-for-high-efficiency-precision/ "Robot Report RBR50 2025"
[synap]: https://www.therobotreport.com/maxon-group-acquires-minority-stake-in-synapticon/ "Robot Report (date not captured)"
[rls]: https://www.rls.si/eng/applications/humanoid "RLS (undated)"
[csdnenc]: https://damodev.csdn.net/6a423e1810ee7a33f283c06e.html "CSDN 2026 (vendor-style)"
[bota]: https://www.botasys.com/ "Bota Systems site, ©2026"
[ati]: https://www.ati-ia.com/ "ATI site, ©2026"
[elmo]: https://www.elmomc.com/ "Elmo site, 2026"
[inspire]: https://www.inspire-robots.com/ "Inspire Robots site, news to 2026-12-02"
[psyonic]: https://www.psyonic.io/ability-hand "PSYONIC site (undated)"
[blickle]: https://www.blickle.com/ "Blickle site (undated)"
[counterpoint]: https://counterpointresearch.com/cn/insights/blog-tesla-to-leverage-ev-experience-and-chinese-partners-to-ace-humanoids-market-unlock-huge-revenue-potential "Counterpoint 2026-06-10"
[trendforce]: https://trendforce.com/news/2026/09/21/news-tesla-reportedly-audits-china-suppliers-for-optimus-gen-3-ramp-eyes-20000-price-target/ "TrendForce 2026-09-21"
[teslarati]: https://longbridge.com/en/news/299569894 "Teslarati via Longbridge 2026-09-20"
[tuopuh1]: https://stock.10jqka.com.cn/20260828/c679364916.shtml "10jqka 2026-08-28"
[tuopuplants]: https://m.huxiu.com/article/4866691.html "Huxiu 2026-06-12"
[sanhuaaug]: https://stock.10jqka.com.cn/20260826/c679319333.shtml "10jqka 2026-08-26"
[sanhuamx]: https://www.marklines.com/en/news/246553 "MarkLines (year not captured)"
[jointguide]: https://www.bilibili.com/read/cv49820116 "Bilibili joint-module buying guide, 2026 (vendor-compiled)"
[laifual58]: https://www.conwaydailysun.com/online_features/press_releases/meeting-the-heavy-duty-demand-laifual-drive-unveils-model-58-for-next-gen-industrial-cobots/article_47c2f205-0537-5e16-9793-d621186319ac.html "Laifual press release (date not captured)"

| Source | Date | Link |
|---|---|---|
| CMBI (招银国际) humanoid industry report | 2026-08-14 | [PDF][cmbi] |
| TMTPost, harmonic price war | 2026-06-23 | [link][tmtprice] |
| TMTPost, humanoid component cost cuts | 2026-06-25 | [link][tmtcost] |
| Stockstar, Leaderdrive profile | 2026-08-06 | [link][ldstockstar] |
| Gelonghui, Leaderdrive Q3 2026 | ~2026-10-31 | [link][ldq3] |
| GGII via Sina, component makers' H1 2026 | 2026-09-28 | [link][ggii] |
| Robot Report, Schaeffler strain-wave gears | 2026-08-21 | [link][schswg] |
| Wccftech (UDN), Taiwan suppliers to Optimus | 2026-06-22 | [link][mirle] |
| Tianxia Gongchang, China reducer deep dive | 2026-05-27 | [link][faxian] |
| humanoid.guide, actuator supplier landscape | Sept 2026 | [link][hglandscape] |
| humanoid.guide, roller screws | Aug 2026 ed. | [link][hgprs] |
| humanoid.guide, frameless/coreless motors | 2026 | [link][hgmotor] |
| humanoid.guide, encoders and torque sensing | Aug 2026 ed. | [link][hgenc] |
| MIR via Huxiu, China screw market | 2026-06-22 | [link][mir] |
| TechNews, Hiwin chairman | 2026-08-19 | [link][technews] |
| SKF press release, Leaderdrive JV | 2026-07-02 | [link][skfcision] |
| Post-Journal, SKF humanoid bearings | 2026-08-03 | [link][skfpj] |
| TrendForce, Tesla audits Ningbo suppliers | 2026-09-21 | [link][trendforce] |
| Teslarati via Longbridge, Optimus ramp | 2026-09-20 | [link][teslarati] |
| Counterpoint, Optimus cost | 2026-06-10 | [link][counterpoint] |
| 10jqka, Tuopu H1 2026 | 2026-08-28 | [link][tuopuh1] |
| Huxiu, Tuopu plants | 2026-06-12 | [link][tuopuplants] |
| 10jqka, Sanhua H1 2026 | 2026-08-26 | [link][sanhuaaug] |
| Eastmoney, Shuanghuan report (global RV shares) | 2026-10-06 | [link][rvbroker] |
| Eastmoney, Moons' note | 2026-10-28 | [link][moons] |
| automation.com, Salient Motion / Saginaw Precision | Sept 2026 | [link][salient] |
| Investing.com, HDS humanoid orders | Nov 2025 | [link][hdsinv] |
| R&A News, Schaeffler CES actuator | 2025-12-30 | [link][schces] |
| Digitimes, Hiwin | 2025-11-17 | [link][digitimes] |
| Eastmoney caifuhao, planetary shares | 2025-11-07 | [link][planshare] |
| Fast Company, roller-screw prices | 2025 | [link][fastco] |
| Robot Report, Harmonic Drive LLC Beverly | 2020 | [link][hdllc] |
| Company sites (ATI, Bota, Elmo, Inspire, PSYONIC, Blickle, RLS, Kollmorgen, maxon) | read 2026-12-02 | see links above |
| Other undated or aggregator pages (Zhiyan, CSDN, MarkLines, Kaydon listings, GAM, Laifual release) | undated | see links above |
