# Research round 2 for pass 1: brief for every track

**Date:** 2026-12-02. Earlier research and notes are in:
- `docs/research/network/`
- `docs/research/pass1-data/`, from round 1 (R-021 to R-025)

## Context

The pass-1 model ([design](../../../../docs/pass1-model-design.md), [formulation](../../../../docs/pass1-formulation.md)) picks makers, buying paths and lanes for one order of N robots. N is chosen by the user and can be anything from a 10-robot pilot to thousands (D-028).

Prices depend on the quantity bought (D-029). Each maker has:
- price tiers (an all-units discount);
- a minimum order;
- a one-time setup charge.

So **every price needs the quantity it was quoted at**, and every part needs a way to price other quantities.

**The user's instruction:**
> "Try your best to collect all of the data. If not possible, make the best guess. And ensure that, for parts of the data, for the best simulated data and the real-world-sourced data, have them labeled."

So the target is **no blank values in your scope**. Every value is either found or guessed, and every value carries a label.

## Labels: `data_kind` and `confidence` (D-031)

| `data_kind` | Meaning | `confidence` | `source_ref` |
|---|---|---|---|
| `sourced` | Read from a cited real-world source, as published or quoted. Trivial steps keep this label: currency conversion at your stated rate, unit conversion, the midpoint of a published range, days to weeks | `high` (maker, government, primary filing), `medium` (reputable secondary, distributor, trade press), `low` (search snippet, forum, marketplace listing, undated) | required |
| `derived` | Calculated from sourced numbers by a stated, repeatable method: scaling by a ratio from another source, hours × wage, a median of makers, a price at 1 unit scaled to 1,000 units with a sourced curve | `estimate` | required: the inputs. The method goes in `note` |
| `simulated` | Your best guess where no source gives the number | `synthetic` | optional (context you used). `note` must give the reasoning: what you compared with, and why this number |

**Rules for labels:**
- Don't replace a sourced value with a guess.
- An update replaces a value only with equal or better data. Say why in `note`.
- When you do guess, guess well:
  - anchor on the closest sourced numbers;
  - adjust for brand tier, product class, region and quantity;
  - say so in the note.

## What to collect, for every supplier site of your parts

Your gap list is `gaps_<track>.csv` in this folder. Its notes column carries the existing notes. Read `suppliers.csv` notes in full when you need them.

**A. Quantity basis of every existing price.** For each site with a `unit_price_usd`, record three fields:
- `price_qty`: the order quantity the price was quoted at, in units. 1 for single-unit retail; 1000 for "1KU".
- `price_basis`: one of `list`, `distributor`, `marketplace`, `quote`, `market`, `estimate`.
- `price_terms`: one of `exw`, `fob`, `delivered`, `duty-paid`, `unknown`.

The existing note often already says this; otherwise check the cited source (`sources.csv`).

**B. Price breaks.** How price falls with quantity, from 1 to 10, 100, 1,000 and 10,000 units.
- **Coverage:**
  - For every part: at least two real break tables if they exist, from different sellers or classes.
  - For high-cost parts (actuators, hands, compute, lidar, packs, reducers): more.
- **Good sources:**
  - maker list prices with breaks;
  - distributors with break tables (LCSC, Digi-Key, Mouser, Arrow, RS, Misumi);
  - Alibaba or Made-in-China tiered listings, which give "1–99 pcs $X / 100+ $Y" and a minimum order;
  - instant-quote services and their published examples (JLCPCB, PCBWay, Xometry, Protolabs);
  - published statements such as "1KU price" or "below $X at 10k units", and industry cost-down figures (e.g. humanoid actuator cost at 1k vs 100k robots).
- **Where to write them:** `price_breaks_<track>.csv`. Use `node_id` when the seller is a site in our network. Otherwise leave `node_id` blank and give company and region.

**C. Minimum order and setup charges.**
- `moq`: the minimum order, in units.
- `setup_usd`: a one-time charge per order, such as a stencil, tooling, fixture, programming or NRE.

Collect these where they apply. If a quoted price already spreads a one-time charge over its quantity, say so and give the charge.

**D. Price for every site.** Every site without a price gets one, in this order:
1. A sourced price.
2. A maker-level best guess, when something sets the maker apart (brand tier, class, region).
3. Otherwise, leave the site blank. In that case, make sure your part × region has a value in `part_values_<track>.csv` (sourced, derived or simulated).

**E. Lead time for every tier 1–4 site** (`lead_time_weeks`, the maker's production lead time; shipping is separate).
- Sourced, or a best guess. A part × region value is fine when nothing is maker-specific.
- Note the quantity the quote is for, if known.

**F. The consigned path.** This covers parts with a recipe, in tiers 1–3, where we send the inputs and the maker only assembles. For key makers, record:
- `offers`: `turnkey`, `consigned` or `both`;
- `make_weeks`: the assembly-only time;
- `make_price_usd`: the assembly-only price.

If nothing is maker-specific, give part × region values in `part_values`.

**G. Capacity** (units of the part per year; kg per year for materials).
- Sourced where found. Otherwise a coarse best guess from company size, revenue or headcount (simulated).
- Say whether the figure is for the site or the whole company.

**H. Product class** (`spec_class`). This applies to sites of the parts below, where one part number holds very different products (O-012): IMU, TACTILE, SOC, HAND, MOTOR-CL, DRIVER, SCREW-PR, LIDAR, BEARING, SCREW-BALL, FT-SENS, POWER-SEMI, CELL-NMC, COMPUTE, FRAME.
- Define a short vocabulary per part in your notes, e.g. IMU: `consumer-mems`, `industrial-mems`, `tactical`, `navigation`.
- Tag every site, and note which class each reference robot uses.
- Don't decide how the model should use this.

**I. Weight** (`kg_per_unit`) of each part in your scope. Use a datasheet weight for a representative product of the class the robots use (see the `parts.csv` notes).

## Rules

- **Factory-gate prices.** Record when a price includes delivery or duty (e.g. US distributor stock of an import) in `price_terms`.
- **Currency.** Use one recent rate per currency and state it in your notes.
- **Dates.** Prefer 2026 sources, and date everything. Today is 2026-12-02.
- **Pages that block automated reads** (Digi-Key, Mouser, Arrow, often Alibaba, some PDFs).
  - Don't fight them. After two failed tries, move on.
  - List each one in `blocked_<track>.csv`. The main session will read them in the user's browser.
  - Name the exact product or MPN, so the page can be found.
- **Budget.** About 60 searches and fetches.
  - Spend first on the expensive parts, and on the makers most likely to be chosen (the cheapest credible ones).
  - Guesses cost no searches. Fill every remaining gap with a labeled best guess before you finish.
- **Data only.** Report data, not model changes.
- **Reality checks (D-023).** If a maker looks far cheaper or faster than all the others, check whether it is the same class and the same quantity basis, and write that up in your notes.
- **Files you may touch.** Write only your files in this folder and your notes file. Never edit `data/network/*.csv` or any other track's files.

## Files: folder `data/network/staging/research3/`; `<track>` is your track id

Use UTF-8 CSV with exactly these columns, in this order. Leave a cell blank when it does not apply.

| File | Columns | Notes |
|---|---|---|
| `sources_<track>.csv` | `source_ref,title,publisher,url,date,file` | Refs use your prefix (e.g. `EC-1`). `file` is your notes path. You may also cite existing refs from `data/network/sources.csv` |
| `updates_<track>.csv` | `node_id,field,old_value,new_value,data_kind,confidence,source_ref,note` | Values for existing or new sites. Fields: `unit_price_usd`, `price_low_usd`, `price_high_usd`, `price_year`, `price_qty`, `price_basis`, `price_terms`, `moq`, `setup_usd`, `lead_time_weeks`, `capacity`, `us_made` (yes/no), `offers`, `make_weeks`, `make_price_usd`, `spec_class` |
| `suppliers_<track>.csv` | `node_id,company,part_id,region,country,city,lat,lon,unit_price_usd,price_low_usd,price_high_usd,price_year,lead_time_weeks,capacity,us_made,robot_customers,notes,confidence,source_ref` | New sites only. Leave the number columns blank and give every number as an `updates` row. `node_id` is `PART.COMPANY.CITY` in capitals with hyphens. `region` is one of US, MX, CN, JP, EU, SEA, TW, KR, ROW. If you place the city yourself, say "Coordinates: a representative city, placed by Claude" in `notes` |
| `part_values_<track>.csv` | `part_id,region,field,value,low,high,unit,year,qty,volume,data_kind,confidence,source_ref,note` | Part × region values; `region` may be `*`. Fields: `price_usd`, `lead_time_weeks`, `make_weeks`, `make_price_usd`, `moq`, `setup_usd`. `qty` is the quantity basis as a number; `volume` is the same in words |
| `price_breaks_<track>.csv` | `part_id,node_id,company,region,product,qty,unit_price_usd,price_basis,price_terms,year,data_kind,confidence,source_ref,note` | One row per break. `qty` is the break's starting quantity. Rows of one table share a `product` |
| `volume_curves_<track>.csv` | `part_id,qty,ratio,ref_qty,data_kind,confidence,source_ref,note` | Only for parts with no usable break tables. `ratio` is the price at `qty` ÷ the price at `ref_qty`. Give `qty` = 1, 10, 100, 1000 and 10000 |
| `parts_<track>.csv` | `part_id,field,old_value,new_value,data_kind,confidence,source_ref,note` | `field` is `kg_per_unit` |
| `blocked_<track>.csv` | `url,part_id,node_id,product,wanted,priority,note` | `priority` is 1–3 |

**Notes file:** `docs/research/pass1-data2/<track>.md`, with these sections:
- Scope
- Conventions (currency rates, quantity assumptions)
- Findings by part
- Reality checks
- Couldn't access
- Open gaps
- Coverage: per field, the count of values that are sourced, derived and simulated
