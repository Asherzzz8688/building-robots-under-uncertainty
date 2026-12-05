# Gap-filling pass in the user's Chrome (2026-12-02)

The research tracks hit the session's 200-search limit and several blocked pages. This pass opened the most valuable ones in the user's own Chrome, reading only. Each finding below gives what was read and where.

## Found

### Ocean rates: Freightos Baltic Index (FBX), read 2 Dec 2026
Source: [Freightos FBX page](https://www.freightos.com/enterprise/terminal/freightos-baltic-index-global-container-pricing-index/). US$ per 40-ft container (FEU); weekly change in brackets.

| Lane | Code | US$/FEU |
|---|---|---|
| China/East Asia → North America West Coast | FBX01 | 7,462 (−6.55%) |
| North America West Coast → China/East Asia | FBX02 | 312 |
| China/East Asia → North America East Coast | FBX03 | 9,054 (−8.12%) |
| China/East Asia → North Europe | FBX11 | 3,522 (+4.39%) |
| North Europe → China/East Asia | FBX12 | 593 |
| China/East Asia → Mediterranean | FBX13 | 5,553 |
| North America East Coast → North Europe | FBX21 | 1,002 |
| North Europe → North America East Coast | FBX22 | 2,647 (−0.65%) |
| Global composite | FBX | 3,395 |

**Key point: which ports count as "China/East Asia".** The page's FAQ lists Ningbo, Shanghai, Yantian, Hong Kong, **Kobe (Japan), Busan (South Korea), Singapore, Kaohsiung (Taiwan) and Vung Tau (Vietnam)**.
- So FBX01 is a blended rate that covers our Japan, Korea, Taiwan and SE Asia lanes into the US West Coast, Oakland included. This fills the "no rate found" gap in lanes.md.
- It is a blend, so lane-specific differences, e.g. Japan cheaper than China, are not visible.

North America West Coast ports in the index are Vancouver, LA, Long Beach, **Oakland**, Seattle and Tacoma.

### Cobot cost structure
- **Core-component cost shares (industrial robots).** Reducers 30%, servo system 22%, controller 10% ([Eastmoney Securities, 26 Feb 2024](https://pdf.dfcfw.com/pdf/H3_AP202402261624048585_1.pdf), via Google snippet). Another Eastmoney report gives 2022 China shares: reducers 32%, servo motors 22%, controllers 12%; core components are about 70% of manufacturing cost (Eastmoney, 3 Jun 2024, snippet).
- **Cobot parts.** Cobots use harmonic reducers and integrated frameless motors; the three core parts are the reducer, control cabinet and servo ([Supplyframe 四方维, 7 Feb 2025](https://cn.supplyframe.com/article/8301.html), citing JAKA's IPO prospectus).
- **Gross margins:**
  - JAKA: ≥48% (2020–23), 56.1% (H1 2024).
  - Dobot: 43.5% (2023), 43.9% (H1 2024).
  - Same source. So cost of goods is roughly 44–57% of the selling price.
- **Cobot prices:** $3,000–30,000+, with Chinese self-developed-servo cobots at about $4,000–10,000 ([Hitbot, 18 Apr 2025](https://www.hitbotrobot.com/), Google snippet).
- **Market facts:**
  - 57k cobots sold worldwide in 2023 (IFR). China took 41% of global sales.
  - Cobots rose from 2.7% of industrial robots in 2017 to 10.5% in 2023 (Supplyframe, citing IFR/MIR).
- **AUBO-i5:** assembled, tested and shipped from Changzhou, Jiangsu ([AUBO USA catalog, Jan 2025](https://aubo-usa.com/), snippet).
- **Claude's estimate (not sourced):**
  - China-sourced cobot cost of goods ≈ 0.44–0.57 × $4k–10k ≈ **$2k–6k**.
  - A Western cobot (UR/FANUC, priced about $25k–35k), at a similar ~50% margin, gives **$12k–17k**.
  - This narrows bom.md's own estimate.

### AMR cost trends
- **2025 vs 2021:** AMR unit price is down 42%. Lidar's share of cost fell from 25% to 11%, and vision module cost fell 60% ([IIM信息, 17 Apr 2025](https://www.iim.net.cn/view-4521-1), snippet; low–medium confidence).
- **Lidar share:** about a quarter of whole-machine cost in older designs ([CSDN, 8 Oct 2026](https://bbs.csdn.net/), snippet).
- **Drive system:** typically a BLDC motor plus a planetary reducer, or a hub motor (same source).
- **Purchased parts:** over 90% of logistics-robot cost ([Zhihu column, 15 Mar 2024](https://zhuanlan.zhihu.com/), snippet).

### Saginaw Precision (new US screw maker), confirmed
Source: [Business Wire, 28 Sep 2026](https://www.businesswire.com/news/home/20260928035218/en/Salient-Motion-Launches-Saginaw-Precision-to-Manufacture-Precision-Ball-Screws-a-Critical-Link-in-the-Missile-and-Robotics-Supply-Chain).
- A division of Salient Motion (Hawthorne, CA), based in **Saginaw, Michigan**.
- Makes **ball screws and roller screws** for aerospace, defense and robotics.
- Plant SP-1 targets **about 50,000 ball screws a year by 2027**.
- Custom actuator prototypes take **about 8 weeks**.

### Section 232 processed critical minerals, now verified
- [Thompson Hine, 23 Jan 2026](https://www.thompsonhine.com/insights/no-section-232-tariff-now-on-processed-critical-minerals-and-their-derivative-products/): Proclamation 11001 (14 Jan 2026) imposed **no additional Section 232 tariff "now"** on processed critical minerals and derivative products. It ordered 180 days of negotiations, with a tariff possible by about July 2026. Earlier this was snippet-only and marked unverified.
- **What has followed** (materials.md): a separate Section 232 solar/silicon measure (announced 6 Aug 2026, effective **4 Dec 2026**, any origin) sets minimum import prices:
  - polysilicon $21/kg
  - ingots and wafers $100/kg + 15%
  - cells 22¢/W + 15%
  - modules 38¢/W + 15%
- No general critical-minerals tariff was found.

## Tried, not accessible
- **Shanghai Shipping Exchange SCFI:** lane values need a member login. Only the composite showed: 3,569.54 on 27 Nov 2026.
- **Morgan Stanley "The Humanoid 100" PDF (Feb 2025):** opens in Chrome, but the viewer exposes no text, and a direct fetch times out. Not read. bom.md already carries its module-level figures from secondary sources.
- **SCMP article (21 Dec 2025)** on Morgan Stanley's Robot Almanac: paywalled; only the lead paragraph is visible ("China issued five times as many humanoid-related patents as the US over five years").

## Not attempted
These were lower value for building the network; they can be done on request:
- the remaining "Couldn't access" lists in the five research files
- Bank of America PDFs (404 at source)
- TAC air index (login)
- carrier schedule PDFs
- company location pages
