# Chrome pass on blocked pages (refs CH-n)

**Date:** 2 Dec 2026. These are pages the research tracks could not read automatically. I read them in the user's Chrome, read only: no sign-in, no forms, no cookie choices, no clicks beyond scrolling. Sources are CH-1 to CH-9 in `data/network/staging/research3/sources_chrome.csv`.

## Read, and what changed

| Ref | Page | Found | Effect |
|---|---|---|---|
| CH-1 | Alibaba, TQG CSG17 harmonic reducer | 2–9 pcs $435, 10–29 $391, 30–49 $348, ≥50 $304 | Confirms the track's snippet values (`price_breaks_tr`). Label unchanged: a marketplace listing stays `low` |
| CH-2 | Analog Devices, ADIS16470 | 1ku list price from $379.68 | New break (`price_breaks_chrome`): 1,000 units is 0.69× DigiKey's 1-unit price |
| CH-3 | Arrow, RealSense D435i | Out of stock, lead time 26 weeks, no price shown | The 1000+ $363.69 snippet can't be confirmed |
| CH-4 | LCSC, STM32G474RET6 | 1+ $12.66, 10+ $11.14, 30+ $10.58, 100+ $9.49; 998 in stock | **Corrects a stale snapshot.** The track had $6.31 / $4.65. LCSC is now above DigiKey ($10.70 at 1), so the "too good" China MCU price is gone |
| CH-5 | LCSC, PSMN6R9-100YSFQ | 1+ $0.662 … 1,500+ $0.354; out of stock | Confirms the track's values and adds the 10, 30 and 500 breaks |
| CH-6 | LCSC, GD32F303RCT6 | 1+ $1.368 … 960+ $0.809; 1,572 in stock | Replaces an undated snapshot that was 15–25% lower (breaks, the GigaDevice site price, and the CN market value) |
| CH-7 | Arrow, Jetson T5000 900-13834-0080-000 | $3,799 at 1+, 33 in stock (US), lead time 12 weeks, marked "Discontinued Item" | New break, flagged: likely old stock priced before NVIDIA's July 2026 rise, so not a guide for new orders |
| CH-8 | element14 NZ, SICK nanoScan3 NANS3-CAAZ30AA1 | NZD ex GST: 1+ 7,981.30; 5+ 7,821.67; 10+ 7,662.05; 25+ 7,502.42; 50+ 7,342.80. Manufacturer lead time 5 weeks | Replaces the track's snippet value and derived tiers with the real table: $4,316 at 1 to $3,971 at 50 (0.92×). Lead time 11 → 5 weeks |
| CH-9 | Alibaba, Livox Mid-360 (Hong Kong trading company) | $710–770, minimum order 1, no quantity tiers | Confirms the track's value |

## Could not read

Each of these was tried once. I made no attempt to get around a block.

| Site | Why |
|---|---|
| Mouser (Jetson T5000 and others) | "Access Denied": blocks automated browsing even in the user's browser |
| Alibaba, Kunwei 6-axis F/T sensor | Captcha |
| MacroFab pricing | Access denied |
| china.org.ru (Laifual listing) | 403 Forbidden |
| SMM NdFeB 45SH(Ce) price | Login needed |
| Robotiq FT 300-S | No price published, so the $1,950 vs $10,643 conflict stays open |
| LCSC GC2053 and OV9282 | Not listed at LCSC |
| Alibaba Tinsmith harmonic reducer | Listing removed |
| StepperOnline TG90 planetary | Single price only (£47.12; the page showed GBP), no quantity table |

## Not tried

- **Federal Register Section 301 notices (PDF).** They are proposed actions with no effective date, already entered as `pending` rows.
- **Chinese prospectus PDFs (JAKA, Geek+).** Very long; own-plant hours stay labeled best guesses.
- **Instant-quote forms (PCBWay, JLCPCB).** They need forms filled in.
- **Remaining Alibaba listings and DigiKey/Mouser pages.** Their sites block automated access.
