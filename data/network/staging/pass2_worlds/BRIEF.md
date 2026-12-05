# Pass-2 world data: brief for every track

**Date:** 2026-12-03. **Day 0** of every plan is 3 Dec 2026 (the day all orders are placed). Give every date both as a date and as a day number: 10 Jan 2027 is day 38, 26 Apr 2027 is day 144, 3 Dec 2027 is day 365.

## Context

Pass 2 plans one order of N robots (humanoid HUM, cobot arm COB, or mobile robot AMR), built at a Bay Area plant, with a deadline and a budget. It plans now, before it is known how tariffs and lead times will turn out. The model and its data needs:
- the formulation: `docs/pass2-formulation.md`, especially §2 (parameters) and §10 (the data checklist this research fills);
- the network: `data/network/parts.csv` (parts, with a `family` column), `suppliers.csv` (maker sites, with `region`, `country` and `lead_time_weeks`), `lanes.csv` (157 region-to-region lanes by mode, with typical and bad-case door-to-door days), `inputs/tariffs.csv` (the duties in force today);
- earlier research: `docs/research/network/lanes.md` (how the typical and bad-case lane days were set), `docs/research-log.md` (R-021 for tariffs; A-010 for the first scenario test).

A **world** is one way the year can turn out: a tariff state, the days each lane takes, and the delay on each maker's quote. The model samples hundreds of worlds from the distributions you research. So the target is **distributions and odds, not single numbers**: for each quantity, a middle value, a spread, and the chance of rare large events, plus how things move together.

The user's standing instruction: collect real data; where none exists, make the best guess; label every value.

## Labels (D-031; the same as pass 1)

| `data_kind` | Meaning | `confidence` | `source_ref` |
|---|---|---|---|
| `sourced` | read from a cited source, as published. Trivial steps keep the label: unit conversion, the midpoint of a published range | `high` (government, maker, primary filing), `medium` (reputable secondary, trade press, carrier or forwarder), `low` (search snippet, forum, undated) | required |
| `derived` | calculated from sourced numbers by a stated, repeatable method (e.g. a percentile read off a sourced distribution, a ratio applied to a sourced base) | `estimate` | required: the inputs. The method goes in `note` |
| `simulated` | your best guess where no source gives the number | `synthetic` | optional. `note` must give the reasoning: what you anchored on, and why this number |

- Never call a value a "placeholder". A guess is a "simulated best guess", and its reason is written in `note`.
- Anchor guesses on the closest sourced numbers and say so.
- Probabilities are guesses more often than not. Label them honestly; give the reasoning (base rates, deadlines, what officials have said).

## Rules

- **Write only your own files:** `data/network/staging/pass2_worlds/*_<track>.csv` and `docs/research/pass2-data/<track>.md`. Do not edit any other file.
- **No downloads.** Don't save files, don't use curl or wget, and don't open links to PDFs (a PDF fetch saves the file). If a source is only a PDF, record its URL and what the search result says about it.
- **No browser.** Don't use the Chrome or in-app browser tools. If a page blocks automated reading, list it in `blocked_<track>.csv` (`url,why,what_it_would_give`); a Chrome pass may follow.
- **Current facts:** tariffs, export controls and shipping conditions change monthly. Your own knowledge may be months out of date. Search for the latest status (Nov and Dec 2026), and check whether anything has replaced what older sources describe.
- **Budget:** about 30 searches and page reads. Use the `standard` search mode by default, and `extended` for fresh or hard-to-find facts.
- **Sources:** one row per source in `sources_<track>.csv`, with columns `source_ref,title,publisher,url,date,file`. Codes are `<PREFIX>-1`, `<PREFIX>-2`, and so on; `file` is your notes file.
- **Notes** (`docs/research/pass2-data/<track>.md`), plain and short:
  - what was asked;
  - what was found, with dates;
  - the values chosen and why;
  - how things move together (correlation);
  - open issues and confidence.

## Tracks

| Track | Prefix | Covers |
|---|---|---|
| `wt` | WT | tariff states: duty changes pending in the next 12 months on our parts and countries |
| `wl` | WL | lane days: the spread of door-to-door transit, disruption events, and how lanes move together |
| `wq` | WQ | quote delays: how late makers deliver against their quoted lead times, and supply events |
| `wx` | WX | expediting options and prices, and anchors for the cost of a day late |

Each track's own task is in its prompt.

## Final message to the coordinator

No more than 300 words:
- the files written;
- the key values;
- what is sourced and what is simulated;
- open issues;
- your confidence.
