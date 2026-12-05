# Network data: robot parts, milestone 1

The candidate network for the 3 robot types: every part, every supplier site that could make it, and every lane that could carry it to the Bay Area build. This is the input network. A plan (pass 1, approach B) picks from it.

Research behind every number: `docs/research/network/*.md`. Each row's `source_ref` points at a row of `sources.csv`. Rows marked `confidence = synthetic` are filled in by Claude where no source gave a number. They're labeled so they can be replaced.

## Files

| File | One row is | Columns, in order |
|---|---|---|
| `regions.csv` | A region | `region`, `name`, `gateway`, `lat`, `lon`, `status` (`decided` or `proposed`), `countries` |
| `parts.csv` | A part or material | `part_id`, `name`, `tier` (0 = finished robot … 5 = raw material), `unit`, `kg_per_unit`, `family`, `robots`, `notes`, `confidence`, `source_ref` |
| `bom.csv` | One recipe line: a parent needs `qty` of a child | `robot`, `parent`, `child`, `qty`, `notes`, `confidence`, `source_ref` |
| `suppliers.csv` | One supplier site making one part | `node_id`, `company`, `part_id`, `region`, `country`, `city`, `lat`, `lon`, `unit_price_usd`, `price_low_usd`, `price_high_usd`, `price_year`, `lead_time_weeks`, `capacity`, `us_made`, `robot_customers`, `notes`, `confidence`, `source_ref` |
| `lanes.csv` | One region-to-region link by one mode | `origin`, `dest`, `mode`, `gateway_pair`, `days_port`, `days_typ`, `days_bad`, `cost`, `cost_low`, `cost_high`, `cost_unit`, `usd_per_kg`, `rate_date`, `notes`, `confidence`, `source_ref` |
| `sources.csv` | One source | `source_ref`, `title`, `publisher`, `url`, `date`, `file` (which research notes file cites it) |

`confidence` is one of `high`, `medium`, `low`, `estimate` (Claude's or a research track's own estimate, labeled in the notes) or `synthetic` (no source; a best guess to replace). Every value also has a label, sourced, derived or simulated: see *Data labels* below. `us_made` is `yes`, `no` or blank (unknown). `source_ref` can list several refs separated by `;`.

## Conventions

- **Tiers:**
  - 5 raw materials
  - 4 processed materials
  - 3 components
  - 2 sub-assemblies
  - 1 modules
  - 0 finished robot, built in the Bay Area
- **Robots:** `HUM` humanoid, `COB` collaborative arm, `AMR` mobile robot.
- **Regions:** `US`, `MX`, `CN`, `JP`, `EU`, `SEA` are decided. `TW` (Taiwan), `KR` (South Korea) and `ROW` (rest of world: Australia, Chile, DR Congo, Canada, Israel, India and others) are proposed, pending O-010. UK and Swiss sites sit in `EU` for now, also pending O-010. Every supplier row keeps its `country`, so regions can be regrouped later.
- **Modes:** `ocean`, `air`, `truck`, `rail`.
- **Prices:** US$ per `unit` of the part, for the year in `price_year`.
- **Lead time:** the supplier's production lead time, in weeks. Shipping time is on the lane.
- A blank cell means "not found", never zero.
- **Recipes** (`bom.csv`) are per robot, because the same part can hold different things in different robots (a humanoid's battery pack holds NMC cells; an AMR's holds LFP cells).
- **Parts without a recipe** are bought finished. The chain stops there (e.g. wheels, casters, tactile sensors).
- **Parts:** `confidence` and `notes` in `parts.csv` describe `kg_per_unit`, the only number in that file.
- **Lanes:** `usd_per_kg` converts each lane's rate to US$ per kg of freight, so every mode can be compared. The conversion is in the row's notes.
- **Own plant:** rows with company `Own plant (Bay Area)` are the build site. They assemble the modules (tier 1) and the robots. They are labeled `synthetic`.
- `staging/` holds each extraction track's rows before they are merged into the files above.

`network/check_network.py` checks these files against each other and writes `network.json` for the sketch.

## Pass-1 data research (2026-12-02)

Five research tracks (tariffs; prices of motion, electronics and material parts; time and assembly) wrote their findings to `staging/research2/`. `network/merge_research.py` applies them on top of the tables above. It runs `merge_staging.py` first, so it gives the same result however often it is run. Their notes are in `docs/research/pass1-data/`.

- **`suppliers.csv` gains three columns:**
  - `offers`: `turnkey`, `consigned` or `both`; blank means not known.
  - `make_weeks`: the consigned make time.
  - `make_price_usd`: the assembly-only price per unit.
- **`field_sources.csv`:** one row per value set by the research. Each row gives the site, field, new and old value, confidence, source and track. A site's own `confidence` column still describes the original row; for a field the research set, this file is the better guide.
- **`inputs/part_values.csv`:** market-level values for a part in a region, used when no maker has its own value. Fields: `price_usd`, `lead_time_weeks`, `make_weeks`, `make_price_usd`. Each value carries its volume basis.
- **`inputs/tariffs.csv`:** one row per program × origin × part group, read from the 2026 tariff schedule (HTS Rev 23) and the Federal Register.
  - `rate` is a decimal on the customs value.
  - `excludes` names the programs a row replaces or doesn't stack with.
  - `use` is `default`, `alternative` (a classification choice), `pending` (rate not announced) or `held-back` (D-013).
- **`inputs/own_plant.csv`:** labor hours, wage, overhead share, cost per unit and batch days for each robot and tier-1 module. Most hours are still blank.
- **Conflicts:** when two tracks set the same field on the same site, the higher confidence wins, and a tie is reported.
- **Clearing a value:** an empty `new_value` clears the field.

## Data labels (D-031)

Every value in these tables has one of three labels.

| Label | Meaning | `confidence` | `source_ref` |
|---|---|---|---|
| **sourced** | Read from a cited real-world source, as published or quoted. Currency or unit conversion and the midpoint of a published range keep this label | `high`, `medium` or `low` (how reliable the source is) | required |
| **derived** | Calculated from sourced numbers by a stated method (a ratio, hours × wage, a median, a volume curve from real breaks) | `estimate` | required: the inputs; the method is in the note |
| **simulated** | Claude's best guess where no source gives the number. The note gives the reasoning | `synthetic` | optional |

- **`provenance.csv`:** one row per value (table, key, field, value, label, confidence, source, rule, note, note_scope). It is written by `network/label_data.py`.
  - `note` is the written reason for the value.
  - `note_scope` is `value` when the reason was written for this value: a research update's note, a part-level row's note, a lane note's "Time:" or "Cost:" part, or a site note that speaks to the field. It is `row` when only the row's general note exists (A-008).
- **`provenance_summary.csv`:** the counts per table and field. These are for the report's appendix.
- **How a label is decided,** first match wins:
  1. the row's own `data_kind` column (research round 2 onward);
  2. for a value the research set, its record in `field_sources.csv`;
  3. two per-field rules: own-plant wages and benefit shares are BLS figures (sourced), and coordinates "placed by Claude" are simulated;
  4. the row's `confidence` and `source_ref`, mapped as in the table. A row with a confidence level but no `source_ref` counts as simulated.
  - A lane's times take its `data_kind_time` label and its costs its `data_kind_cost` label (step 3).
- **Blanks** are labeled by reason in the `rule` column:
  - `n/a`: the field does not apply, e.g. port time on an air lane, or a make time at a turnkey-only maker;
  - `fill`: a design §5.6 rule supplies the value when the model is built, e.g. a site price from the part's market value;
  - `gap`: nothing supplies it. On 2 Dec 2026 there are none.
- **Limit.** Values from the first network build (R-019) take their row's confidence, which may describe the row more than that field.

## Pass-1 data research, round 2 (2026-12-02)

The aim is to fill every gap: real data where it can be found, otherwise a labeled best guess. Price by quantity is a new need (D-029). Eight tracks write to `staging/research3/` in the format of `staging/research3/BRIEF.md`; their notes are in `docs/research/pass1-data2/`.

Then run:

```bash
python3 network/merge_research.py
```

```bash
python3 network/label_data.py
```

```bash
python3 network/check_network.py
```

```bash
python3 network/check_prices.py
```

```bash
python3 network/check_grades.py
```

`check_prices.py` is the reality check on prices (D-023). It brings every site price to 10, 100 and 1,000 units, using the same rules as the model (D-033), and flags sites below ⅓ or above 3× the median of their part and product class (D-035). Its `open_to` column lists the robots whose required grade the site meets (`all` for parts with one class, `none` when no robot accepts the class). Results go to `price_check.csv`, and the write-up is `docs/research/pass1-data2/merge-and-checks.md`.

`check_grades.py` checks the required grades (D-035) and writes `grade_check.csv`. For each robot and graded part it lists the classes the robot accepts, the sites left open (`own_plant` says whether the own plant is one of them), and the smallest order size at which an open site's minimum order fits the need without spares. It stops with an error if a robot is left with no site for a part, or if an open site has no price of its own. The write-up is `docs/research/pass1-data2/required-grade.md`. Every main-session edit to a track file is listed in `staging/research3/RECONCILE.md`.

What round 2 adds:
- **`suppliers.csv` gains six columns:**
  - `price_qty`: the quantity the price was quoted at;
  - `price_basis`: `list`, `distributor`, `marketplace`, `quote`, `market` or `estimate`;
  - `price_terms`: `exw`, `fob`, `delivered`, `duty-paid` or `unknown`;
  - `moq`: the minimum order;
  - `setup_usd`: a one-time charge per order;
  - `spec_class`: the product class, for parts that hold very different products (O-012).
- **`inputs/price_breaks.csv`:** one row per price break (part, seller, product, starting quantity, unit price).
- **`inputs/volume_curves.csv`:** price ratios by quantity, for parts with no break tables.
- **`inputs/import_costs.csv`:** import fees and rates.
- **`inputs/part_values.csv`** gains `qty` (the quantity basis as a number) and `data_kind`.
- **`inputs/own_plant.csv`** gains `batch_units` and `setup_usd`. `cost_per_unit_usd` is recomputed as hours × wage × (1 + benefits share). A FRAME row (per kg) was added with D-036: the own plant can assemble frames from bought STRUCT parts (site `FRAME.OWN.BAY-AREA`).
- **Other tables.** Research can now also change `parts.csv` weights, `bom.csv` quantities and `lanes.csv` fields. `field_sources.csv` records every such change, with a `table` column.
- **`lanes.csv`** gains:
  - `lcl_usd_per_cbm`: an LCL rate, on ocean lanes into the US;
  - `data_kind_time`, `confidence_time` and `source_ref_time`: one label for the lane's times;
  - `data_kind_cost`, `confidence_cost` and `source_ref_cost`: one label for its costs.
- **`inputs/tariffs.csv`:** a row's `origin` may be a region, a country code, or a `;`-list of country codes (e.g. the EU member states in the data). The 13 Section 301 rows proposed on 2 Dec 2026 have `use` = pending.
- **`inputs/lead_times.csv` and `inputs/make_times.csv`:** fallbacks by tier (design §5.6, D-033).
- **`inputs/required_class.csv`** (D-035): one row per robot, graded part and accepted class (`spec_class`). `role` is `reference` (the class the reference design uses) or `alternative` (another class the research names for that robot). Each row is labeled like any value. Own-plant sites carry the class their recipe builds (D-036): the hand and the frame.
- **Round-1 `part_values_*.csv`** may carry a `qty` column after `year`.
- **`staging/base/`** keeps the original `parts.csv` and `bom.csv`, so the merge can rebuild them from scratch.

## Pass-1 model code (2026-12-03)

The pass-1 model reads these tables directly: `network/pass1/` (design §8, D-038). It needs Python 3.11 with Gurobi 13 (`gurobipy`), pytest and matplotlib; the project's `.venv` has them.

- **Run one request** from the project root:

  ```bash
  .venv/bin/python -m network.pass1.run --robot HUM --n 10 --deadline 270 --budget 800000 --curve --sizes 50,500
  ```

  - `--robot` (HUM, COB or AMR) and `--n` are required. Deadline (days) and budget (US$) are optional.
  - Other settings: `--lines`, `--us-floor`, `--us-level`, `--no-spares`, `--multi-supplier`, `--exclude-regions`, `--exclude-companies`, `--tier4-consigned`, `--time-limit`, `--mip-gap`, `--out`. The solver searches to the proven best plan (gap 0, D-039); `--mip-gap 0.0001` restores Gurobi's default.
  - `--exclude-regions` takes the `region` codes of `suppliers.csv` (e.g. `CN,US`) in any case. `--exclude-companies` takes company names as written there, in any case. An unknown code or name stops the run with its name.
  - **Exit codes:** 0, a plan was written; 1, the step-by-step recompute found problems (the files are still written); 2, no plan fits (the diagnosis is written) or the data cannot give a model.
- **Outputs:** one folder per run, `results/pass1/<robot>-N<n>-D<deadline|none>-B<budget|none>-<YYYYmmdd-HHMMSS>/`, holding `report.md`, the sourcing plan, shipments, route map, landed cost, timeline, what-if values, curve, other sizes, reality checks, "no plan fits" and `solver.json` (design §6).
- **Tests:** `.venv/bin/python -m pytest -q`. Toy networks are checked against brute force; the real-data tests solve each robot at N = 1, 10, 500 and 10,000.
- **New input: `inputs/cost_ranges.csv`.** One row per robot: the researched cost per robot (`low_usd`, `high_usd`, `basis`), labeled like any value. The reality check flags a plan whose cost per robot falls outside it.
  - HUM $15,000–150,000 (sourced, low confidence);
  - COB $5,000–30,000 (derived);
  - AMR $5,000–20,000 (derived).
- **First runs:** `docs/research/pass1-code/first-runs.md`. Their flags are resolved in the milestone-1 report (R-039).
- **Milestone-1 cases (2026-12-03, D-040, R-039):**

  ```bash
  .venv/bin/python -m network.pass1.cases > results/pass1/milestone1-cases/cases.txt
  ```

  - Runs every case of design §7 for the three robots and checks each against its expected answer (150 checks since R-041; exit code 1 if one fails).
  - Writes `results/pass1/milestone1-cases/cases.json`.
  - The report is the Claude Doc "Pass 1, milestone 1: test cases and results".
- **Data questions from milestone 1** (R-039). None blocks the model.
  - Simulated setup charges decide the small orders.
  - The humanoid's force-sensor grade (`cn-humanoid-ft`) is sold only by Chinese makers.
  - Simulated prices carry weight: Fictiv structure, Yijin frame, Cloom harness.
  - Chinese chip lead times are simulated at 8 weeks, with a written reason (LCSC stock snapshot; 8 weeks for volume).
  - The Hitbot hand price is the $420 launch price.
  - The NVIDIA module price is quoted per 1,000.
  - ~~Switzerland has no row for the forced-labor duty.~~ Fixed by D-044: a Swiss row at 12.5% all-in.
  - The Samsung cell table mixes sellers (`inputs/price_breaks.csv`: a 0.18 kWh point at $171.3/kWh from an out-of-stock EU listing).
- **Loose ends of milestone 1 (D-044, track `fx`, R-040).**
  - Every offered site has a researched or labeled minimum order and setup; the code no longer fills one silently.
  - Switzerland has its own tariff row.
  - Every simulated value the three plans use has a written reason in `provenance.csv` (A-008). The notes are in `docs/research/pass1-data2/fx.md`.

## Pass-2 world data (2026-12-03, D-049)

The data the pass-2 worlds are sampled from (formulation `docs/pass2-formulation.md` §10). Day 0 is 3 Dec 2026; days are counted from it. Four research tracks wrote `staging/pass2_worlds/*_w{t,l,q,x}.csv` (brief: `staging/pass2_worlds/BRIEF.md`; notes: `docs/research/pass2-data/`; R-047 to R-050). The merge checks them and writes `inputs/worlds/`:

```bash
.venv/bin/python network/merge_worlds.py
```

It gives the same result however often it is run. It stops and writes nothing if any of these is wrong:
- a label, confidence or source;
- a written reason on a simulated value;
- a part, region or family;
- a probability;
- the lane coverage;
- a link between events.

The rulings it applies are in `staging/pass2_worlds/RECONCILE.md`.

| File (`inputs/worlds/`) | One row is | Key columns |
|---|---|---|
| `tariff_states.csv` | A tariff state W0–W5 | `probability` (sums to 1), `event_rates` (`event:rate:day;…`) |
| `tariff_events.csv` | One new duty on a group of parts and origins | `origin`, `part_ids`, `rate_added` (over today's `inputs/tariffs.csv`, after stacking), `start_day`, `prob` |
| `lane_spread.csv` | One lane (`origin`, `dest`, `mode` as in `lanes.csv`; `*` patterns allowed) | door-to-door days at `p10_days` … `p99_days`; where `days_typ` and `days_bad` fall (`days_typ_pct`, `days_bad_pct`); `common_share`; `group` (the lane group in `correlations.csv`); the shifted-lognormal fit `fit_shift`, `fit_mu`, `fit_sigma` (days = shift + exp(μ + σZ), within 0.3 days of P10/P50/P90; the sampler draws through all four quantiles above `fit_shift`, D-055); `max_days`, the lane's worst case: max(P50 + the mode's worst real added days, P99), with ocean +60, air +14, truck to or from Mexico +7, other trucks +5, rail +15 (D-059, R20). Base days, and base days plus events, stop there |
| `lane_events.csv` | One dated disruption | `lanes`, `window_start_day`, `window_end_day` (departure days), `add_days_low/mode/high`. D-059 re-set five rows to the worst real cases found and split the border slowdown's rail lanes (`E16R_…`) and the Taiwan quarantine's air lanes (`E18A_…`) into rows of their own (R18, R19) |
| `quote_delay.csv` | One region × part family | `p_on_time`; `late_days_p50`, `late_days_p90` (days late when late; P90s of 100 days or more lowered to 90, D-059, R17); the caps `late_days_max`, `late_days_floor`, `late_days_quote_mult` (the ordinary slip) and `late_days_max_all`, `late_days_floor_all`, `late_days_quote_mult_all` (slip plus events): a site with a quote of Q days stops at min(max, max(floor, mult × Q)), where a real buyer has the part from elsewhere (D-059, R16); `late_share_of_quote_p50` |
| `quote_events.csv` | One supply event | `regions`, `part_ids_or_families`, `start_day`, `delay_days_low/mode/high`; the share of sites hit in `note`. D-059 split the Taiwan quarantine or blockade into a quarantine (`WQ-E08b`, 0.015) and an exclusive blockade (`WQ-E08d`, 0.005, whose days are re-source times), each with its spillover (`WQ-E08c`, `WQ-E08e`) (R18) |
| `expedite.csv` | One way to buy back days on a lane | `from_mode`, `to_service`, `days_saved_typ`, `price`, `price_unit`, `min_charge_usd`; the §2 switch rows and premium services |
| `lateness.csv` | One anchor for ψ, or for the late ceiling | `anchor`, `value`, `unit`, `basis`, `robot`. The ceiling (D-058, R21): `late_cap_share` (0.15 of the order's value) and `sale_price_per_robot` (HUM \$100,000, COB \$40,000, AMR \$35,000; simulated, inside public price ranges) |
| `quote_event_hits.csv` | Which sites a quote event hits (first matching row wins) | `event_id`, `regions`, `countries`, `targets` (part ids or families), `hit_share`, `due_day_low`, `due_day_high` |
| `correlations.csv` | One correlation or loading | `kind` (`lane_group`, `quote_family`, `quote_region`), `a`, `b`, `value` |
| `expedite_lanes.csv` | One expediting service on one lane, as the model uses it | `origin`, `dest`, `mode`, `service`, `days_saved_typ`, `extra_usd_per_kg` (over the option's own freight), `extra_usd_per_entry` |
| `expedite_surge.csv` | One surge rule for expediting prices (D-055) | `scope` (`route`: one multiplier per origin and destination regions and world), `trigger` (`ocean_over_days_bad`: an option pays it when the ocean option with its source and destination runs past its `days_bad` in that world), `applies_to` (`prem;sw`: premium and switch prices; destination levers keep theirs), `mult_low`, `mult_high`, `draw` (`uniform`) |

**Event links (both event tables):**
- `prob` is the event's marginal chance per world;
- `prob_track` is the research track's own value;
- `prob_by_state` gives the chance by tariff state;
- events in one `exclusive_group` never happen together;
- an event with a `trigger` can happen only after one of its triggers (`|` = any; possibly in the other table), then with `prob_given_trigger`;
- `ruling` names the ruling that changed the row.
- lane events: `known_before_departure` (R9: may a switch buy these days back);
- quote events: `start_day_high`, `start_lag_days`, `delay_draw` (`common` or `per_site`) and `occurrence` (`per_world`, `per_site`, `one_site`) (R10).

Every row is labeled as in pass 1 (`data_kind`, `confidence`, `source_ref`, `note`; D-031). The tracks' sources (`WT-`, `WL-`, `WQ-`, `WX-`) are in `sources.csv`.

- **Labels:**
  - tariff events: 10 sourced, 1 derived, 13 simulated;
  - expediting: 1 sourced, 85 derived, 21 simulated;
  - lateness: 19 sourced, 21 derived, 14 simulated;
  - everything else is a simulated best guess with its reason written down.
- **Pass-1 note (O-014, D-050):** ocean `days_typ` in `lanes.csv` are planned schedules, about P15–P21 of real transit (R-048). Pass 1 keeps them (your call).
- **P-017 accepted (D-051):** the formulation uses these data as its §1 ("How a world is drawn") and §2 (expediting segments) describe. R9 to R13 (D-052) put what the code needs from the tracks' notes into columns.
- **Real worst cases (D-058, D-059; R16 to R21, 2026-12-04):** before them a late quote could slip 2,551 days, because the slip was an uncapped lognormal. Now no supplier delay passes 270 days (chips with an event), and no lane runs past the worst real case for its mode. The research behind the caps is in `docs/research/pass2-reality/` (R-051 supplier delays, R-052 the late penalty, R-053 event worst cases).

## Pass-2 model code (2026-12-04, D-053)

The two-stage stochastic model of `docs/pass2-formulation.md`, in `network/pass2/` (plan `docs/superpowers/plans/2026-12-04-pass2-model.md`). It reuses `network/pass1/` for the first stage and reads `inputs/worlds/`.

- **Run one request** from the project root:

  ```bash
  .venv/bin/python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --psi 279.45 --saa --baselines
  ```

  - `--robot`, `--n` and `--deadline` are needed (without a deadline pass 2 reduces to pass 1 on average values, A-010). `--psi` is the first late day's cost per robot (default: the robot's middle anchor in `lateness.csv`); each later day costs `--growth` times the day before (default 1, linear, D-058; 1.65 is D-054's rising penalty, kept as a comparison). A world's late cost stops at a ceiling: by default 15% of the order's value (`lateness.csv`; D-058); `--late-cap-share` sets another share, `--late-cap` a dollar amount, `--no-late-cap` none.
  - Worlds: `--S` in sample (default 100), `--M` replications (10), `--S-out` fresh worlds for the out-of-sample cost (5,000), `--seed`.
  - Settings: `--deadline-mode` (penalty, hard, chance with `--eps`), `--duty-mode` (entry_date, every_import), `--risk cvar` with `--cvar-lambda` and `--cvar-alpha`, `--expedite` (segments, straight, off), `--no-surge`, `--method` (benders, ef), `--no-avg-blocks`, `--no-path-cuts`, `--time-limit`, `--mip-gap`, `--out`.
  - Extras: `--saa` (replications and the optimality gap), `--baselines` (average-world plan, perfect foresight, pass 1's plan, robust Γ), `--sweep` (ψ sweep), `--pilot` (both methods timed at S = 25, 50, 100, 200, with whether Benders matched the extensive form).
  - **Method:** Benders is the default, but when a sample's cuts would carry coefficients above 4 × 10⁸ (the dearest late day times the longest big-M, or the promise price times its big-M) the run solves the extensive form and says so in `summary.md`. 4 × 10⁸ is the largest scale at which Benders was checked against the extensive form (D-057). With the rising penalty that is every real request (A-015). With the linear penalty and its ceiling, HUM's and AMR's tight requests solve by Benders and COB's by the extensive form (its soft promise rows reach about 6 × 10¹⁰); HUM's order of 100 runs as the extensive form by choice (`--method ef`, D-063; A-017). Either way each in-sample world is priced as its own LP at the rounded plan (D-064).
  - **Exit codes:** 0, a plan was written; 1, a world's recompute found problems (files still written); 2, no plan fits, the data cannot give a model, or no deadline was given. When the budget breaks, the run prints each tariff state's cheapest cost; when the solve is infeasible with a budget, it names the states that need a promise and says a hard promise must hold in every sampled world.
- **Outputs:** one folder per run, `results/pass2/<robot>-N<n>-D<deadline>-B<budget>-psi<ψ>-<YYYYmmdd-HHMMSS>/`: `summary.md` (it states the solve's status and MIP gap, any SAA replication stopped by the time limit with its value and bound (D-061), and any tiny flow dropped because its binary was off (D-062)), `plan.json`, `worlds.csv` (each in-sample world's cost, lateness, whether it pays the ceiling, and expediting; the out-of-sample cost is summarized in `summary.md` and `comparisons.json`), `comparisons.json` (RP, EV, EEV, VSS, WS, EVPI, pass 1's plan, robust Γ with why a Γ has no plan; the robust model checks the budget at the mean duty, D-060), `saa.json`, `pilot.json`, `sweep.csv`, `flags.json` and the pictures `cost_vs_lateness.png` and `robust_curve.png`.
  - **SAA numbers:** both bounds price the new duty by the model's own rule (an entry without a promise pays it in every world of a duty state), so the gap is an optimality gap, except when the best plan broke promises out of sample: the summary then reads the gap as a comparison (D-060; A-016 finding 4). The best of the M plans is chosen on one set of S′ fresh worlds (`out_means`, seed + 1000) and its upper bound is priced on a second (seed + 2000), so the choice does not flatter it (`ub_worlds`, `ub_broken`; D-061, A-017). `saa.json`'s `ub_real` prices the same plan on that second set under the real step (the duty paid only when the goods arrive after its start day): that is the cost to plan around (D-057).
  - **Out-of-sample pricing:** a promise still held was kept and pays no new duty; any other entry pays the new duty if its goods arrive after the start day (beyond float noise), or on every import with `--duty-mode every_import`.
- **Evidence runs (A-017):** on the capped data with the linear penalty and its ceiling, on the final code. Their findings are in A-017.
  - `results/pass2/runs/`: milestone 1's three tight requests (`--saa --baselines`, S 100, M 10, S′ 5,000, `--time-limit 1200`), and HUM's order of 100 (deadline 270, no budget; the extensive form at S 50, stopped at a 1% MIP gap, D-063).
  - `results/pass2/sweeps/`: their ψ sweeps (HUM's order of 100 at S 25).
  - `results/pass2/sensitivity/`: the ceiling at 5%, 10% and 20% of the order's value and with none, and the rising penalty (growth 1.65, capped), for the three tight requests.
  - `superseded/` folders hold older runs, each with a README saying why, and should not be quoted: before the review's fixes and `before-D058-D059/` (A-016), `before-A017-ub/` (upper bound priced on the worlds that chose the plan), `time-limited/` (stopped at 300 s on a loaded machine), `leaked-flows/`, `before-D062/` and `before-D064/` (the extensive form's worlds read from its MILP copies; plans and out-of-sample costs unchanged), and `before-D065/` (HUM's order of 100 with each replication's value, not its proven bound, in the SAA lower bound; plans unchanged). The pilot is in `results/pass2/pilot/` (A-015), with the Benders-against-extensive-form check across cut scales in `benders_scale_check.jsonl` (D-057).
- **Pass 1 reproduced:** `.venv/bin/python -m network.pass2.repro` solves pass 2 with one typical world, today's duty, no expediting and a hard deadline on every milestone-1 case. 110 of 110 costs and ready days match (`results/pass2/repro/repro.json`).
- **Tests:** `.venv/bin/python -m pytest -q`. Toy networks are refereed by brute force; the `real` and `solve` tests read and solve the real data.
