# Building robots under uncertainty

Sourcing and shipping plans for the parts of three robots (a humanoid, a collaborative arm and a mobile robot)
assembled in the San Francisco Bay Area. A course project in optimization: two models, the data behind them,
and a paper that reports the plans they choose.

Authors: Zelin Zhao, Hanao Zheng, Hong Hang, Zexi Xie and Chenglin Yang.

- **Model 1** is a deterministic mixed-integer linear program. It picks the suppliers, quantities, lanes, modes
  and price tiers that deliver an order at the lowest cost by a deadline and within a budget, under today's
  tariffs, scheduled transit days and quoted lead times.
- **Model 2** is a two-stage stochastic program on the same network. The plan is fixed on day 0; tariffs,
  transit days and supplier delays then unfold, and in each scenario the planner may pay to expedite or pay
  for each day the order is late. It is solved on a sample of 100 scenarios by branch-and-Benders-cut and
  priced on 5,000 fresh scenarios.

The paper is [`report/latex/Building robots under uncertainty.pdf`](report/latex/Building%20robots%20under%20uncertainty.pdf).

- **Presentation website:** https://claude.ai/artifact/LccK7VytLJDjJodmiesgk6
- **Data files:** https://drive.google.com/drive/folders/13uGW528YM0rQn0Svs8Ymy7jCip8Qhgsa?usp=sharing (UC Berkeley accounts only; the same files are in this repository's `data/` and `results/`)
- **Code and results:** this repository, https://github.com/Asherzzz8688/building-robots-under-uncertainty

## Main results

Orders of ten robots, each plan priced on the same 5,000 sampled scenarios.

| Robot | Deadline, budget | Model 1 plan, expected cost | Model 2 plan, expected cost | Model 1 costs more by |
|---|---|---:|---:|---:|
| Humanoid | day 144, $800,000 | $877,268 | $772,404 | 13.6% |
| Collaborative arm | day 78, $250,000 | $181,125 | $179,818 | 0.7% |
| Mobile robot | day 100, $250,000 | $169,308 | $160,847 | 5.3% |

About 42% of the input values are simulated best guesses (see *Data*), so these figures show how the two models
differ on one consistent data set. They are not forecasts.

## What is where

| Folder | Contents |
|---|---|
| `network/pass1/` | Model 1: data loading, the MILP, checks, reports, test cases |
| `network/pass2/` | Model 2: scenario sampler, first stage, scenario LPs, Benders cuts, extensive form, sample-average replications, benchmarks, late-cost sweep |
| `network/*.py` | Scripts that merge, label and check the data tables |
| `data/network/` | The data tables (CSV) and their README; `data/robot-parts-network-data.xlsx` holds them all in one workbook |
| `data/maps/` | Natural Earth land outline for the route map (public domain) |
| `results/` | Saved runs of both models: plans, costs by scenario, comparisons |
| `docs/` | Formulations, model design, the research log and the decision log, research notes |
| `report/latex/` | The paper: `report.tex`, its figures, and the scripts that build it |
| `report/talk/` | The report as a website for presenting: one screen per part in the paper's order (`index.html`), built by `build_talk.py` from the run files, `results/pass2/talk-draws.json` and `results/pass2/talk-trees.json`; `draw_talk_data.py` makes the first (the per-future numbers the page's spreads, 4.2 and the results screens show; with `--robot COB` or `--robot AMR` it writes `talk-draws-COB.json` or `talk-draws-AMR.json` for the results screens' robot switch) and `draw_talk_trees.py` the second (each robot's assembly tree with Model 1's choices, and one part's landed cost); `script.md` is the speaker script |
| `report/` | An earlier HTML edition of the report (kept, no longer updated) |

In the code and the logs, Model 1 is called *pass 1*, Model 2 *pass 2*, and a scenario a *world*.

## Running it

Python 3.11 with the packages in `requirements.txt`. Gurobi needs a licence. Run from the project root.

Model 1, one request:

```bash
python -m network.pass1.run --robot HUM --n 10 --deadline 144 --budget 800000
```

Model 2, with replications and benchmarks:

```bash
python -m network.pass2.run --robot HUM --n 10 --deadline 144 --budget 800000 --saa --baselines
```

Tests (toy networks checked against brute force, then solves on the real data):

```bash
python -m pytest -q
```

The paper (needs [Tectonic](https://tectonic-typesetting.github.io) and Chrome for the figure export):

```bash
python report/latex/make_pdf.py
```

The web page (the first three commands re-solve Model 2 for each robot and redraw the 5,000 futures, a few minutes each; the fourth solves Model 1 for the three robots, about 15 seconds; run them only when the runs change):

```bash
python report/talk/draw_talk_data.py
```

```bash
python report/talk/draw_talk_data.py --robot COB
```

```bash
python report/talk/draw_talk_data.py --robot AMR
```

```bash
python report/talk/draw_talk_trees.py
```

```bash
python report/talk/build_talk.py
```

The data workbook:

```bash
python data/make_workbook.py
```

`data/network/README.md` lists every option of the two run commands and every column of every table.

## Data

Every value in the tables carries one of three labels.

| Label | Meaning |
|---|---|
| sourced | Read from a cited real-world source |
| derived | Calculated from sourced numbers by a stated method |
| simulated | A best guess where no source gives the number, with its reasoning written down |

`data/network/provenance.csv` has one row per value with its label, source and reason;
`data/network/sources.csv` lists the sources.

## Notes on licences

- The code and the project's own files are released under the MIT License (`LICENSE`), except as noted below.
- The map outline is from Natural Earth (public domain).
- `report/latex/fonts/` holds Libertinus Sans, licensed under the SIL Open Font License 1.1; the licence text
  is in `report/latex/fonts/OFL.txt`.
