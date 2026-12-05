# Learning-based, LLM-driven and metaheuristic methods for supply chain network design MILPs and two-stage stochastic MILPs, compared with exact solvers

*Research date: 3 December 2026. "RECENT" marks work first posted or published in the last 6 months (after about 3 June 2026). "Page-verified" means I opened the source page and took the fact from it. "Search-snippet only" means I saw it only in a search result and could not confirm it on the source page. Benchmark terms: EF = extensive form, the full scenario-expanded MILP solved directly; SAA = sample average approximation; NN-E / NN-P = Neur2SP's two network types, which predict the expected second-stage cost over a scenario set (NN-E) or the cost of one scenario (NN-P).*

## 1. Learning surrogates for two-stage stochastic and robust programs (Neur2SP, Neur2RO, and later work)

### Takeaway
Neur2SP trains a ReLU network to predict the expected second-stage cost and builds that network into a small surrogate MILP. It gives no optimality guarantee. It pays off when the extensive form (EF) cannot be solved within hours, which in the paper means hundreds to thousands of scenarios. On small instances, where EF solves in seconds or less, Neur2SP was both slower and worse: up to 13.8% worse than an EF that solved in 0.01–0.02 s. Work in 2025–2026 mainly makes the surrogate cheaper to optimize over. Input-convex neural networks (ICNNs) make it an LP. DCEmbed avoids the binary variables that the ReLU encoding adds. Lodi and co-authors add a Benders-style correction loop that certifies the solution. Three of these are RECENT: the IMA Journal closed-loop supply chain paper, Fusco–Lodi–Marla, and DCEmbed.

### Cited Findings
**Neur2SP (Dumouchelle, Patel, Khalil, Bodur; NeurIPS 2022), page-verified**
- **What it learns.** It approximates the expected value function of a two-stage stochastic program (2SP) with a neural network. The trained network is embedded in a surrogate MIP that an off-the-shelf solver handles. It assumes nothing about the second-stage structure. The authors make only empirical quality claims and state no optimality guarantee. — [arXiv abstract](https://arxiv.org/abs/2205.12006)
- **The two network types.**
  - NN-E maps a first-stage decision x and a scenario set to the expected second-stage cost. The scenarios are embedded DeepSets-style (each scenario encoded separately, then mean-pooled), so only one copy of the ReLU network goes into the MIP. The surrogate's size therefore does not depend on the number of scenarios K.
  - NN-P predicts the cost of one scenario and is embedded K times, so its MIP is K times larger.
  - Embedding a network with H hidden units adds H binary variables, 2H continuous variables and big-M constraints.
  - — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Test problems and setup.** Four classes: a two-stage capacitated facility location problem (CFLP), an investment problem (INVP), the stochastic server location problem (SSLP) and a pooling problem (PP). Baseline: EF solved by Gurobi 9.1.2 with a 3-hour limit. A linear-regression surrogate was also tried and gave poor quality. — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **First-stage sizes were small.** CFLP instances have 10–50 facilities (CFLP_10_10, 25_25, 50_50) and SSLP instances 5–15 servers. — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Data and training cost.**
  - Each NN-E sample is labelled by solving up to K₀ = 100 second-stage problems. Data were generated with 43 parallel processes.
  - Returns diminish beyond about 5,000 samples. Hyperparameters were chosen by random search over 100 configurations.
  - Data generation plus training took 1,595–10,875 s for NN-E and 139–1,004 s for NN-P per problem family. The authors summarize this as typically under the 3 hours given to EF.
  - Hardware: Xeon E5-2683 CPUs and a Tesla P100 GPU.
  - — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Overall results.** NN-E solve times ranged from 0.11 s to 1.66 s across all problems. The objective difference from EF was under 5% in most cases, with a range of −102% to +13.78%, where negative means better than EF's incumbent. — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Large instances, where EF hits its time limit.** In these rows the "wins" are against EF's 3-hour incumbent, not against a proven optimum.

  | Instance | NN-E result | NN-E time | EF result |
  |---|---|---|---|
  | CFLP_50_50, 1,000 scenarios | 16.62% better than EF | 1.44 s | Timed out at 10,800 s; never matched NN-E in 10/10 instances |
  | SSLP_10_50, 2,000 scenarios | 102.69% better than EF | 0.14 s | Timed out at 3 h |

  — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Small instances, the regime closest to a sub-second deterministic MILP.**

  | Instance | NN-E vs EF | NN-E time | EF time |
  |---|---|---|---|
  | INVP_B_E, 4 scenarios | 9.54% worse | 0.36 s | 0.02 s, optimal |
  | INVP_I_H, 4 scenarios | 13.78% worse | — | — |
  | SSLP_15_45, 5 scenarios | 3.10% worse | — | 2.54 s, optimal; matched NN-E's quality in 0.75 s |
  | CFLP_10_10, 100 scenarios | 2.58% worse | — | Matched NN-E's quality in 8.87 s; proved optimality in 4,411 s |

  — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **NN-P limitations.** NN-P's MIP grows with K and timed out on the largest INVP instances. It was about 40% worse than EF on pooling. — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Code.** The authors' Python repository has separate steps for data generation, training (LR / NN-P / NN-E), model selection and evaluation, and covers CFLP, SSLP, IP and PP. SSLP data must be downloaded from SIPLIB. The README lists no licence and no dependency versions. — [GitHub khalil-research/Neur2SP](https://github.com/khalil-research/Neur2SP)
- **Embedding trained models in Gurobi from Python.** Gurobi Machine Learning embeds trained regression models as constraints in gurobipy models. Supported models: linear, logistic, neural networks and decision trees. Supported libraries: scikit-learn, LightGBM, XGBoost, Keras, PyTorch and ONNX. — [Gurobi ML docs](https://gurobi-machinelearning.readthedocs.io/en/stable/)

**Neur2RO (Dumouchelle, Julien, Kurtz, Khalil; ICLR 2024), page-verified**
- **What it learns.** It estimates the value of the second-stage problem with a network designed to be easy to optimize over. The network is used inside column-and-constraint generation. — [ICLR 2024 proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/28fdc4c3fa25412b7a1f25e6602217c4-Abstract-Conference.html)
- **Results.**
  - Knapsack: within about 2% of best-known values in seconds, against 3 hours for the state-of-the-art exact branch-and-price algorithm.
  - Capital budgeting: beats three k-adaptability variants and cuts solution time 10–100×, with the largest gains on the biggest instances.
  - — [ICLR 2024 proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/28fdc4c3fa25412b7a1f25e6602217c4-Abstract-Conference.html)
- **Guarantees differ between versions.** The ICLR abstract states no guarantee. The later arXiv version (v3, Nov 2024, retitled "Deep Learning for Two-Stage Robust Integer Optimization") adds facility location and states approximation guarantees that depend on the network's prediction error. — [arXiv 2310.04345](https://arxiv.org/abs/2310.04345)

**Successors, 2025–2026**
- **ICNN-enhanced 2SP (Liu, Oliveira, Kronqvist).**
  - It replaces Neur2SP's ReLU-MIP surrogate with input convex neural networks. For convex 2SPs this removes the surrogate's integer variables and allows LP-based solving.
  - Training is only slightly slower and validation accuracy is comparable.
  - It reports up to 100× speedups on the hardest instances, with better solution quality than "MIP-based formulations". That baseline is presumably Neur2SP but is not named on the abstract page.
  - Published in EURO Journal on Computational Optimization 14 (2026) 100141. arXiv v1 is from May 2025; v4 is from 29 Sep 2026.
  - — [arXiv 2505.05261](https://arxiv.org/abs/2505.05261)
- **RECENT: Fusco, Lodi, Marla, "Learning to Solve Two-Stage Stochastic Unit Commitment Problems with Quality Guarantees" (16 Sep 2026).**
  - An ICNN learns a convex surrogate of the second-stage value function, and a "Neural-Benders correction loop" refines the first-stage solution.
  - The abstract claims the correction recovers the exact optimum whatever the surrogate's error, and reports zero optimality gap on the K-scenario instance in all test cases.
  - It reports up to 214× speedup over EF with integer recourse.
  - Setup: K ∈ {10, 50, 100} scenarios; IEEE test systems from case9 to case118.
  - I could not check the derivation from the abstract page.
  - — [arXiv 2609.18859](https://arxiv.org/abs/2609.18859)
- **RECENT: DCEmbed (Sreekumar, Christianson, Donti, Vitercik, Rajagopal; 27 Sep 2026).**
  - It optimizes over ReLU surrogates through a difference-of-convex reformulation, which avoids the binary variable per activation.
  - On a neural two-stage stochastic programming test it reached the global surrogate optimum about 5× faster than Gurobi ML.
  - It is a heuristic for the surrogate problem.
  - — [arXiv 2609.33879](https://arxiv.org/abs/2609.33879)
- **RECENT, supply-chain application: Seyedi and Messina, IMA Journal of Management Mathematics, published 15 Sep 2026.**
  - A neural-network surrogate of second-stage costs inside a 2SP for a sustainable closed-loop supply chain (additive manufacturing and recycling) under demand uncertainty.
  - Training data: sampled first-stage vectors, each evaluated under 100 Latin-hypercube demand scenarios within ±20%.
  - It ran faster than SAA on the tested instances. On the large instance SAA failed to converge, while the surrogate returned solutions within the time limit.
  - The authors say further validation on larger real-world instances is needed.
  - — [IMA J. Manag. Math. dpag036](https://academic.oup.com/imaman/advance-article/doi/10.1093/imaman/dpag036/8796025)

### Inferences
- **Neur2SP is most useful outside the regime pass 1 is in.** Neur2SP wins only when EF is too large to solve within the time limit. When EF solves in seconds, it loses on both time and quality (the INVP and SSLP small-instance rows). For the robot-parts model, if EF with S tariff and lead-time scenarios still solves in seconds to minutes in Gurobi, the surrogate will not beat it. The interesting exploratory experiment is to map where the two curves cross as S grows.
- **The project's first-stage dimension is far larger than anything tested.** If the ~2,300 sourcing binaries are first-stage decisions, the network input is two orders of magnitude larger than the 10–50 facility binaries in Neur2SP's CFLP benchmarks. Covering that space with about 5,000 labelled samples is untested, and training data coverage is the main risk.
- **The convex-surrogate line fits LP recourse.** If the second stage is a pure LP of flows under fixed sourcing decisions, the recourse function is convex in the first-stage variables. The ICNN line (Liu et al.; Fusco et al.) would then fit naturally, and Fusco et al.'s correction loop is the only route seen here to a certified gap.
- **Implementation effort in Python is moderate.**
  - Generate labels by solving second-stage LPs with gurobipy (parallel).
  - Train a small PyTorch MLP or DeepSets network.
  - Embed it with gurobi-ml.
  - Evaluate the chosen first-stage decision by solving the true second stage over all scenarios.
  - The Neur2SP repository provides a template.

### Gaps
- I did not open the Neur2RO GitHub repository (khalil-research/Neur2RO, named only in search results) or check its facility-location numbers.
- I could not find a 2024–2026 paper applying Neur2SP or a successor to a multi-tier supply chain network design with thousands of first-stage binaries.
- A Research Square preprint on two-stage stochastic service network design with a learned recourse could not be read (the page returned only its title).
- The quantile-network 2SP framework (arXiv 2403.11707) was seen only in search results.
- I could not confirm from the abstract pages how Neur2SP or the ICNN paper scored the "objective difference" of the surrogate's solution, that is, whether the chosen first-stage solution was re-evaluated with the true second stage. The Neur2SP table caption compares objective values with EF's.

## 2. Machine learning inside MILP solving (neural diving, predict-and-search, learning to branch and to cut)

### Takeaway
These methods target families of hard instances that are solved repeatedly. They are benchmarked mainly against SCIP and occasionally Gurobi, at fixed time limits measured in minutes, and they need many training instances from the same distribution. A 2025 survey reports that no commercial solver ships learned branching or cut selection in its official releases. Learned policies generalize only within narrow instance families, and model inference and cut scoring can cancel the gains. For a single MILP that Gurobi solves to optimality in 0.3 s there is nothing to accelerate. The 2026 trend is LLM-evolved solver components scored by SCIP runs: MILP-Evo is RECENT; several others were seen only in search results.

### Cited Findings
- **Neural Diving and Neural Branching (Nair et al., DeepMind, arXiv Dec 2020).**
  - Neural Diving has a network generate partial assignments of the integer variables, and SCIP solves the resulting sub-MIPs.
  - Neural Branching imitates a GPU-scaled variant of full strong branching.
  - A separate network was trained for each of six datasets, including two Google production datasets and MIPLIB. Instances had 10³–10⁶ variables after presolve.
  - The primal-dual gap was 2–10× better than SCIP on held-out instances at large time limits, and 10⁵× better on one dataset.
  - The baseline is SCIP, not a commercial solver.
  - — [arXiv 2012.13349](https://arxiv.org/abs/2012.13349)
- **Predict-and-search (Han et al.; arXiv lists it as ICLR 2023).**
  - A graph neural network (GNN) predicts the marginal probability of each variable, then the method searches for the best feasible solution in a ball around the prediction.
  - It is aimed at similar MILP instances, differing in coefficients, that are solved repeatedly.
  - Primal gaps improve by 51.1% over SCIP and 9.9% over Gurobi.
  - The abstract page gives no training-set size or time limits.
  - — [arXiv 2302.05636](https://arxiv.org/abs/2302.05636)
- **Survey of ML-augmented branch and bound (Scavuzzo, Aardal, Lodi, Yorke-Smith; arXiv Feb 2024).**
  - It covers primal heuristics, branching, cutting planes, node selection and solver configuration, with emphasis on methods that optimize a branch-and-bound efficiency metric.
  - It presents ML and mathematical optimization as complementary.
  - — [arXiv 2402.05501](https://arxiv.org/abs/2402.05501)
- **2025 survey (Kimiaei, Kungurtsev, Olimba; arXiv 2508.06906 v2, Oct 2025), section "Current Industry Adoption".**
  - As of 2025, none of CPLEX, Gurobi, SCIP or Xpress deploys end-to-end ML-based branching or cut selection in official releases.
  - FICO Xpress reports a limited data-driven heuristic at the root node. Other neural or RL integrations exist only in research interfaces.
  - Learned policies generalize reliably only within a narrow family of instances.
  - On some large instances, GNN inference cost can partly offset the reduction in tree size.
  - Scoring hundreds of candidate cuts can outweigh the benefit of faster convergence.
  - The reported gains come from research benchmarks.
  - — [arXiv 2508.06906v2](https://arxiv.org/html/2508.06906v2)
- **RECENT: MILP-Evo (arXiv 2607.18252, Jul 2026 by ID).**
  - An LLM generates executable PySCIPOpt callbacks that jointly implement a cut selector and a branching rule. Candidates are scored by end-to-end SCIP runs on four benchmark families.
  - The abstract claims only that the evolved policies are competitive and domain-specialized in several settings. It gives no numbers on the abstract page and no Gurobi comparison.
  - — [arXiv 2607.18252](https://arxiv.org/abs/2607.18252)

### Inferences
- **The deterministic pass-1 MILP has no room for acceleration.** Gurobi proves the optimum in about 0.3 s. One GNN forward pass plus the overhead of building a model is of the same order, and Gurobi is already the stronger baseline. Learned branching or diving would only be a learning exercise; at best it would tie.
- **What these methods need does not match a one-buyer, single-order project.** They need a distribution of similar instances (hundreds to thousands) and a hard-instance regime where solves take minutes. Generating synthetic instances, for example by perturbing tariffs, demands and lead times, could supply the distribution, but the instances would still be easy for Gurobi.
- **The most project-relevant use is the stochastic EF.** If an EF with many scenarios becomes slow, a predict-and-search-style warm start could be tried there. Gurobi's own heuristics are the baseline to beat.

### Gaps
- I did not open specific learning-to-cut papers (for example RL-based cut selection) or the Gasse et al. 2019 GNN branching paper. Evidence on cuts comes only from the Kimiaei survey.
- I found no independent study that re-benchmarks published ML-for-MILP methods against a tuned, current Gurobi under matched time limits on easy (sub-second) instances. The claim that learned methods cannot help on sub-second instances is my inference from the overhead argument and the Neur2SP small-instance rows, not a measured result.
- I did not open Evo-B&B (arXiv 2610.22861), BiFE (2609.36735), FormuEvo (2608.23353), DHEvo (2507.15615) or SAGE (2508.11850). They are search-snippet only: LLM-guided evolution of branching, node selection, diving, formulations and valid-inequality families scored by SCIP runs. Their numbers and dates are unverified.

## 3. LLM-driven methods: formulating models, and evolving heuristics

### Takeaway
- **LLMs that formulate models** (OptiMUS, ORLM and successors) are scored on small textbook-style problems. After benchmark cleaning, the best accuracy on the industrial benchmark IndustryOR is only 42.9%, and the benchmarks themselves had error rates of 8–54%.
- **A 2026 supply-chain study** (OptiRepair, Simchi-Levi group) found the best general-purpose model, accessed through a vendor API, could repair infeasible supply chain models to a feasible and rational state only 42.2% of the time. About one in four of the feasible repairs violated inventory theory.
- **LLM-evolved heuristics** (FunSearch, EoH, AlphaEvolve) are compared with hand-made heuristics, never with exact MILP optima. HeuriGym (ICLR 2026) finds the top models reach about 0.6 of expert quality.
- **Neither strand claims to beat Gurobi on a MILP that Gurobi solves.**

### Cited Findings
**Formulation by LLMs**
- **OptiMUS (AhmadiTeshnizi, Gao, Udell; arXiv Feb 2024).**
  - An LLM agent that formulates (MI)LPs from natural language, writes and debugs solver code, and checks its solutions.
  - It introduces the NLP4LP dataset.
  - It reports beating prior state of the art by more than 20% on easy datasets and more than 30% on hard ones.
  - The abstract gives no absolute accuracy or problem sizes.
  - — [arXiv 2402.10172](https://arxiv.org/abs/2402.10172)
- **ORLM (Huang et al.; Operations Research 2025).**
  - Open-source 7B-scale models trained on data from the OR-Instruct synthesis framework.
  - It introduces the IndustryOR benchmark and evaluates on NL4OPT, MAMO and IndustryOR.
  - — [arXiv 2405.17743](https://arxiv.org/abs/2405.17743)
- **Benchmark audit (Xiao et al., arXiv 2508.10047, Aug 2025).**
  - **Error rates found in the benchmarks:**

    | Benchmark | Error rate |
    |---|---|
    | IndustryOR | ≥54.0% |
    | NL4Opt | ≥26.4% |
    | ComplexOR | ≥24.3% |
    | MAMO ComplexLP | ≥23.7% |
    | NLP4LP | ≥21.7% |
    | ReSocratic | ≥16.0% |
    | MAMO EasyLP | ≥8.13% |

  - **Best accuracy after cleaning:**

    | Benchmark | Best accuracy | Method |
    |---|---|---|
    | IndustryOR | 42.9% | ORLM-LLaMA-3-8B |
    | NL4Opt | 73.8% | ORLM-LLaMA-3-8B |
    | ComplexLP | 59.5% | ORLM-LLaMA-3-8B |
    | EasyLP | 94.4% | Chain-of-Experts |
    | NLP4LP | 87.4% | Chain-of-Experts |
    | ComplexOR | 57.1% | Chain-of-Experts |

    Standard GPT-4o prompting reached 38.1% on IndustryOR.
  - The authors note a lack of truly complex cases in the benchmarks.
  - Search results describe it as an IJCAI 2025 survey; the arXiv page does not confirm the venue.
  - — [arXiv 2508.10047](https://arxiv.org/html/2508.10047)
- **OptiRepair (Ao, Simchi-Levi, Wang; arXiv Feb 2026).**
  - Tested 22 models accessed through vendor APIs on 976 multi-echelon supply chain problems that were infeasible because of modelling errors.
  - The best of these API models reached a "rational recovery rate" (feasible and passing five inventory-theory checks) of 42.2%; the average was 21.3%.
  - Two 8B models trained with solver-verified rewards reached 81.7%.
  - About one in four feasible repairs by the AI models violated supply chain theory.
  - — [arXiv 2602.19439](https://arxiv.org/abs/2602.19439)
- **Galande et al.'s systematic review** names OptiMUS as evidence of LLM potential for formulating supply chain models, but describes generative-AI applications in supply chain optimization as still limited. — [Galande et al. 2025, Optimization Online PDF](https://optimization-online.org/wp-content/uploads/2025/12/GalandeJozaniBuyuktahtakin2025_AISupplyChain_OptOnline.pdf)

**LLM-evolved heuristics**
- **FunSearch (DeepMind blog 14 Dec 2023; Nature paper).**
  - PaLM 2 proposes programs, an automated evaluator scores them, and the evolutionary loop keeps the best.
  - For online bin packing it found a heuristic that uses fewer bins than established heuristics; the figure compares against best-fit.
  - No exact-solver comparison.
  - — [DeepMind FunSearch blog](https://deepmind.google/discover/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)
- **Evolution of Heuristics, EoH (Liu et al.; arXiv Jan 2024, v3 Jun 2024).**
  - It co-evolves natural-language "thoughts" and code.
  - It reports beating FunSearch and hand-crafted heuristics, with online bin packing named, at a low LLM-query budget.
  - No exact-solver comparison.
  - The arXiv page names no venue; the commonly cited ICML 2024 is not confirmed there.
  - — [arXiv 2401.02051](https://arxiv.org/abs/2401.02051)
- **AlphaEvolve (DeepMind, 14 May 2025).**
  - An evolutionary coding agent combining Gemini Flash (breadth) and Gemini Pro (depth) with automated evaluators.
  - A heuristic it found for Borg, Google's data-centre scheduler, continuously recovers on average 0.7% of Google's worldwide compute.
  - It suits problems whose solutions can be checked automatically.
  - — [DeepMind AlphaEvolve blog](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)
- **AlphaEvolve impact post (7 May 2026; just outside the 6-month window).**
  - FM Logistic used it on TSP-style warehouse routing: a 10.4% routing-efficiency gain over earlier, heavily tuned solutions, saving over 15,000 km per year.
  - It improved lower bounds on TSP and Ramsey numbers.
  - It is offered to enterprises through Google Cloud.
  - No comparison with exact or MILP solvers.
  - — [DeepMind AlphaEvolve impact](https://deepmind.google/blog/alphaevolve-impact/)
- **HeuriGym (Chen et al.; ICLR 2026; arXiv v1 Jun 2025, v2 Jan 2026).**
  - An agentic benchmark: 9 models on 9 combinatorial problems spanning computer systems, logistics and biology.
  - Its Quality-Yield Index (QYI) combines pass rate and solution quality, with expert baseline = 1.
  - The top models reach only about 0.6.
  - It finds weaknesses in tool use, planning and adaptive reasoning.
  - — [arXiv 2506.07972](https://arxiv.org/abs/2506.07972)

### Inferences
- **For pass 2, an LLM is a weak "exploratory algorithm" by itself, but there are two defensible framings:**
  1. An LLM-evolved heuristic (EoH or FunSearch style) for the sourcing decisions, scored against Gurobi's proven optimum. This is a clean experiment because the ground truth is known.
  2. An LLM as a modelling assistant, with Gurobi verifying the model.
- **Expected result of framing 1:** the evolved heuristic stays strictly worse than Gurobi on this instance size. The evidence base (HeuriGym at about 0.6 of expert quality; FunSearch and EoH compared only with simple hand-made rules) supports that expectation.
- **Python effort.** EoH- or FunSearch-style loops are straightforward: an LLM API, a sandboxed evaluator that runs the candidate heuristic and an LP for the flows, and a population. The cost is API spend and evaluation time, not code complexity.

### Gaps
- I found no study comparing LLM-evolved heuristics with Gurobi or CPLEX optimal values on supply chain network design MILPs.
- COOPA (arXiv 2606.27611; reported to evaluate GPT-5.2 and Gemini-3-Flash on IndustryOR) and Bench4Opt/ORGEval (arXiv 2510.27610) were search-snippet only.
- I did not open the AlphaEvolve TSP lower-bound papers or the Google Cloud availability terms.

## 4. Classic metaheuristics for supply chain network design (GA, NSGA-II, SA, ALNS, matheuristics): gaps against exact MILP

### Takeaway
On supply chain network design and facility location instances small enough for CPLEX or Gurobi to solve to optimality, good problem-specific metaheuristics usually hit the optimum or come within about 0–2%. Plain GA and SA can be 5–17% off under tight evaluation budgets. Metaheuristics outperform exact solvers only when the solver hits its time limit: hundreds to thousands of facilities, or a one-hour limit. Matheuristics that repair destroyed solutions with an exact solver (LNS/ALNS) report the smallest gaps, 0.00–0.33%, against Gurobi bounds.

### Cited Findings
- **Cosma, Pop, Sabo (Mathematics 8(5):712, 2020): hybrid GA for two-stage supply chain network design with fixed costs on distribution centres and routes.**
  - CPLEX 12 solved all medium instances to optimality.
  - The hybrid GA found the optimum in all 10 runs of every small and medium instance, with much less computing time than CPLEX.
  - On 50 large instances it matched the optimum in all runs for 7 of them; for the rest its best solution beat CPLEX's 3,600-s incumbent.
  - The instance sizes in numbers of binaries were not extracted.
  - — [MDPI Mathematics 8(5):712](https://www.mdpi.com/2227-7390/8/5/712), read in Chrome because WebFetch got HTTP 403
- **Gjergji, Kletzander, Musliu, Schaerf, LNS for capacitated facility location with incompatible customers (arXiv 2605.28337, 27 May 2026).**
  - The repair phase uses an exact solver, with Gurobi limited to 20 s per repair.
  - Instances have up to 3,000 facilities and 8,000 customers.
  - Gurobi with a 7,200-s budget solved to optimality only instances up to about 150 facilities and found feasible solutions only up to 500 facilities.
  - LNS gaps to Gurobi bounds were 0.00–0.33%. It reached the optimum on two small instances and set new best solutions for all benchmark instances.
  - — [arXiv 2605.28337](https://arxiv.org/abs/2605.28337); [HTML](https://arxiv.org/html/2605.28337v1)
- **GA and SA gaps against exact optima on a Physical Internet three-echelon network** (Ardali and Knapp, arXiv 2608.10245, RECENT). Exact references come from HiGHS, under fixed budgets on the number of assignments evaluated.

  | Instances | SA gap | GA gap | GNN-GA gap |
  |---|---|---|---|
  | 3–9 | up to 4.91% | up to 1.61% | 0.00% |
  | 10 | 7.21% | 5.32% | 0.18% |
  | 12 | 16.55% | 13.88% | 1.75% |

  The largest instance has about 1,350 binary assignment variables. That count is derived from the stated maximum of 15 factories × 90 hubs at full density. — [arXiv 2608.10245 HTML](https://arxiv.org/html/2608.10245v1)
- **Learning-based ALNS (secondary citation).** Goodarzi et al. report that ALNS with Q-learning operator selection improved the objective over classic ALNS (19.34%) and variable neighbourhood search (3.51%) across 30 supply chain test cases. This is cited inside the SHG-MRLO paper's literature review; I did not verify it on the original. — [Sun 2026, Discover AI](https://link.springer.com/article/10.1007/s44163-026-01054-0)
- **The Galande et al. review excluded GA or PSO metaheuristic papers that had no data-driven learning component.** Its rationale is that many such papers use "AI" only superficially. — [Galande et al. 2025](https://optimization-online.org/wp-content/uploads/2025/12/GalandeJozaniBuyuktahtakin2025_AISupplyChain_OptOnline.pdf)
- **Python tooling.**
  - ALNS: an MIT-licensed package. The user supplies a state with `objective()` plus destroy and repair operators; operator selection and acceptance criteria are built in. Wouda and Lan, JOSS 8(81):5028, 2023. — [GitHub N-Wouda/ALNS](https://github.com/N-Wouda/ALNS)
  - pymoo NSGA-II handles binary variables with BinaryRandomSampling, TwoPointCrossover and BitflipMutation. — [pymoo NSGA-II](https://pymoo.org/algorithms/moo/nsga2.html)

### Inferences
- **At pass-1 scale, any metaheuristic will be slower than Gurobi's 0.3 s and at best match it.** The only informative result is the gap against Gurobi's proven optimum.
- **A matheuristic is the natural pass-2 candidate.** Search over first-stage sourcing binaries with GA or LNS, and evaluate each candidate by solving the flow LP in each scenario (parallelizable). This is the same structure as GNN-GA, which evaluates each assignment by solving an LP, and it scales with scenarios without growing one monolithic EF. Its quality can be checked against Gurobi's EF wherever EF still solves.
- **NSGA-II earns its place only for a multi-objective version** (cost vs. lead time vs. emissions or tariff risk). There, Gurobi can still produce exact Pareto points by the ε-constraint method for comparison.

### Gaps
- **Search-snippet only:** a steady-state GA reported to average a 0.61% gap over 620 instances, and a hybrid PSO-GA for closed-loop networks reported at 6% vs 15% (GA) distance from the optimum. I could not open their pages (academia.edu and ScienceDirect). They are not usable as cited evidence.
- I found no review that tabulates typical metaheuristic gaps for supply chain network design instances with "a few thousand binaries". The figures above come from individual papers with different models, solvers and time limits.

## 5. Verification of the earlier leads

### Takeaway
None of the four leads shows a learning or heuristic method beating an exact solver on a problem the solver can handle.
- **GNN-GA (arXiv 2608.10245):** a real and careful paper, but it uses min-max regret rather than stochastic scenarios. It trains on optimal labels produced by an exact MILP solver and benchmarks only against SA and GA under evaluation budgets.
- **SPORD (arXiv 2607.21354):** contains no LLM and no learning. Its 10–100× speedup is a simulation-vectorization speedup over serial loops, and it reports no optimality gap.
- **Springer 2026 meta-RL paper (SHG-MRLO):** an operational, policy-level deep RL paper on a graph dataset. It compares only against other ML models; the article contains no mention of an exact solver or MILP.
- **Galande et al.:** a real systematic review of 199 papers. Its search window ends in September 2024.

### Cited Findings
**arXiv 2608.10245, RECENT (Ardali and Knapp, submitted 10 Aug 2026, cs.NE), page-verified**
- **Title:** "A Graph Neural Network–Guided Genetic Algorithm for Physical Internet Supply Chain Optimization under Cost Uncertainty".
- **Problem:** inventory and distribution planning across factories, hubs and retailers. Factory–hub assignment is binary; flows, transshipment and shortages are continuous.
- **Uncertainty:** modelled with deterministic and min-max-regret formulations, not two-stage stochastic scenarios.
- **Method:** a GNN predicts hub-level factory-selection probabilities, which seed the GA population and set mutation rates. Each candidate assignment is evaluated by solving the remaining continuous-flow LP.
- **Baselines:** SA and a standard GA on 15 instances, with matched seeds and fixed budgets on the number of assignments evaluated.
- — [arXiv abstract](https://arxiv.org/abs/2608.10245)

Details from the full text:
- **Instances.** Sizes range from (1,3,2) to (15,90,700) factories, hubs and retailers, single period.
- **Exact references.** HiGHS via SciPy solved the complete MILPs exactly through Instance 13. Instances 14–15 use best-known incumbents.
- **Training data.** GNN labels are the optimal assignments from the complete MILPs for Instances 1–9. Instances 10–12 are used for validation. Validation hub-level accuracy is 75.56%.
- **Timing.** No absolute times are reported. Time ratios are T_SA/T_GNN ≈ 3.48 and T_GA/T_GNN ≈ 5.27, excluding training. GNN-GA can be slower than SA on small instances.
- **Ablations.** Learned initialization provides most of the gain.
- **Software.** Python, PyTorch, single-threaded HiGHS.
- — [arXiv HTML](https://arxiv.org/html/2608.10245v1)

**arXiv 2607.21354, RECENT, "SPORD: A Simulation-Propose-then-OR-Dispose Approach for Supply Chain Planning" (He, Pan, Yang, Kang, Qi, Zhang, Qi, Shen; submitted 23 Jul 2026, cs.AI), page-verified**
- **Method.** A simulation enumerates operationally valid candidate paths with business logic. A binary path-selection integer program then picks the optimal subset (warehouse opening, one path per demand node, capacity and service-level constraints).
- **Deployment and reported outcomes.** It is deployed as JD.com's NetSim. All of these are self-reported:
  - more than 20,000 suppliers served since 2025;
  - cross-regional fulfilment rate cut from 6.1% to 4.9%;
  - about 5,745 tCO2e of carbon reduction per month.
- — [arXiv abstract](https://arxiv.org/abs/2607.21354)

Details from the full text:
- **No learning component.** No LLM is part of the pipeline. LLMs appear only as motivation, as an example of producing plausible but infeasible outputs.
- **What the speedup measures.** The 10–100× figure is vectorized simulation (CPU and GPU) versus for-loops or pandas.apply, roughly 19–70× on CPU. It is not a speedup over a MILP.
- **Solver.** Unspecified; the paper says only that the model can be solved by commercial solvers such as Gurobi or CPLEX. It handled up to 80 million candidate paths before dimension reduction, in about 90 s.
- **No benchmark against an exact formulation.** There is no empirical comparison against the monolithic MILP and no optimality gap.
- — [arXiv HTML](https://arxiv.org/html/2607.21354v1)

**Springer 2026 meta-RL paper, page-verified in Chrome; matching it to the earlier lead is my inference from the name**
- **Citation and scope.** Feifei Sun, "Performance evaluation of sustainable supply chain management based on deep reinforcement learning", Discover Artificial Intelligence 6, article 339, published 10 March 2026, open access. It proposes SHG-MRLO (Sustainability-aware Hierarchical Graph-driven Meta Reinforcement Learning Optimizer): a GNN plus hierarchical meta-RL controlling production, shipping and inventory policies on a dynamic supply chain graph.
- **Data and reported results.** It uses the "Supply Graph" temporal dataset and reports a 7.5% gain in on-time delivery, a 28.6% cut in carbon emissions and 93.3% path coverage against the baselines.
- **Baselines are all ML methods:**
  - an RL-enhanced salp swarm method for the sustainable supply chain network design problem;
  - multi-agent RL with GNNs;
  - a federated-learning graph convolutional network;
  - RL with GNNs and self-attention.
- **No exact-solver comparison.** A text search of the article found zero mentions of Gurobi, CPLEX, MILP, mixed-integer, branch-and-bound or "exact solver".
- — [Springer Link](https://link.springer.com/article/10.1007/s44163-026-01054-0)

**Related meta-RL work, RECENT (Rachman et al., arXiv 2606.22146, 20 Jun 2026)**
- A population-based meta-RL with evolutionary search over scalarization weights for a multi-objective supply chain with economic, environmental and social goals.
- It reports up to 32% higher hypervolume than Meta-MORL.
- The abstract mentions no exact solver, MILP or NSGA-II baseline.
- — [arXiv 2606.22146](https://arxiv.org/abs/2606.22146)

**Galande, Jozani, Büyüktahtakın, "Artificial Intelligence in Supply Chain Optimization: A Systematic Review of Machine Learning Models, Methods, and Applications" (Virginia Tech; Optimization Online PDF dated 1 Dec 2025), page-verified from the PDF text**
- **Corpus.** 199 articles selected from 2,253 screened. Scopus search covering 2009 to September 2024; tangible (physical) supply chains only.
- **Taxonomy of ML roles:** Solution, Formulation, Parameter Estimation, Reformulation, and Review Paper. The abstract says ML is used mainly for parameter estimation and for generating solutions.
- **Counts:**
  - 134 papers use MIP formulations, 22 stochastic programming and 6 robust optimization.
  - About 92 papers use RL.
  - Transportation and logistics accounts for 117 papers.
  - MIP is paired most often with RL (42), neural networks (39) and deep RL (18).
  - Stochastic programming is paired most often with neural networks (12), mainly to forecast random variables.
- **Gaps and recommendations.**
  - Underexplored areas: ML-aided reformulation, and learned uncertainty sets for robust optimization and distributionally robust optimization (DRO).
  - It recommends evaluating integrated methods on solution quality against traditional solvers or heuristics, runtime, latency and feasibility.
  - It calls for open benchmarks.
- — [Optimization Online PDF](https://optimization-online.org/wp-content/uploads/2025/12/GalandeJozaniBuyuktahtakin2025_AISupplyChain_OptOnline.pdf)

### Inferences
- **The earlier scan's labels are partly misleading:**
  - SPORD is a simulation-plus-IP decomposition, not a learning or LLM method.
  - SHG-MRLO is not a network design method and has no exact baseline.
  - The GNN-GA paper's "cost uncertainty" is min-max regret, not scenario-based stochastic programming.
- **GNN-GA is the most reusable lead for the project.** Its structure (learned prior → GA over binary assignments → LP evaluation of flows) and its methodology (exact HiGHS optima as labels and as ground truth) transfer directly. It also shows that learning in this setting depends on an exact solver to produce training labels.

### Gaps
- I did not confirm the Optimization Online posting date. The PDF is dated 1 Dec 2025; a co-author's LinkedIn post, seen only in search results, says 8 Dec.
- I did not find a Springer 2026 paper titled as a "meta-RL optimizer for sustainable supply chain network design" other than SHG-MRLO. If the earlier lead meant a different paper, it remains unverified.
- I did not read SPORD beyond the first 100k characters of the HTML. Later sections may contain additional benchmarks.

## 6. Honest limitations: when learning or heuristic methods lose to exact solvers, and when they are worth it

### Takeaway
On problems a modern MIP solver handles within the time budget, learning and heuristic methods give no quality advantage. Their reported wins come from four conditions:
- the exact solver times out (very large EFs, thousands of facilities);
- many similar instances are solved repeatedly, so the training cost is amortized;
- latency or real-time constraints;
- comparisons against weak baselines (SCIP, simple heuristics or other ML models rather than Gurobi).

Several critical sources document overstated ML claims or flawed benchmarks.

### Cited Findings
- **Comment by Angelini and Ricci-Tersenghi (Nature Machine Intelligence; arXiv v2 Jan 2023).** On maximum independent set with a million variables, a simple greedy algorithm was about 10⁴ times faster than a physics-inspired GNN and found much better solutions. The authors argue that claims of neural superiority need hard benchmarks. — [arXiv 2206.13211](https://arxiv.org/abs/2206.13211)
- **Commercial solvers have not adopted learned branching or cut selection** (2025 survey). Learned policies generalize only within narrow instance families; inference and cut-scoring overheads can cancel the gains; the gains are measured on research benchmarks. — [arXiv 2508.06906v2](https://arxiv.org/html/2508.06906v2)
- **Neur2SP's own tables show the crossover.** It loses to EF when EF solves fast (INVP with 4 scenarios: EF optimal in 0.02 s, NN-E 9.5% worse). It wins only when EF times out at 3 h with hundreds or thousands of scenarios. Its offline cost (about 0.5–3 hours of data generation and training per problem family on 43 processes) is amortized only across many solves. — [Neur2SP PDF](https://arxiv.org/pdf/2205.12006)
- **Certification needs a correction loop.** In the RECENT Fusco–Lodi–Marla paper, the surrogate solves fast, but quality is certified only through a Benders-style correction loop. — [arXiv 2609.18859](https://arxiv.org/abs/2609.18859)
- **Repeated similar instances.** Predict-and-search is explicitly motivated by MILP instances that differ only in coefficients and are solved repeatedly. — [arXiv 2302.05636](https://arxiv.org/abs/2302.05636)
- **The distribution matters.** Bengio, Lodi and Prouvost frame ML for combinatorial optimization around identifying the relevant distribution of problem instances to learn from, and argue for deeper integration of ML and combinatorial optimization rather than replacement. The arXiv page lists no venue; the published EJOR version is not confirmed there. — [arXiv 1811.06128](https://arxiv.org/abs/1811.06128)
- **Contextual optimization survey (Sadana, Chenreddy, Delage, Forel, Frejinger, Vidal; EJOR 320(2):271–289, 2025).** It covers learning-and-optimization methods for single- and two-stage stochastic programming. It presents three frameworks for learning policies from data and discusses their strengths and limitations. The abstract page does not detail integer-specific limitations. — [arXiv 2306.10374](https://arxiv.org/abs/2306.10374)
- **Benchmarks for LLM modelling are unreliable** (IndustryOR error rate ≥54%), and the benchmark problems are simple. — [arXiv 2508.10047](https://arxiv.org/html/2508.10047)
- **LLM heuristics** reach about 0.6 of expert quality on HeuriGym. — [arXiv 2506.07972](https://arxiv.org/abs/2506.07972)
- **Supply chain ML papers often benchmark only against other ML methods** (SHG-MRLO) or against serial code (SPORD's speedup). — [Springer SHG-MRLO](https://link.springer.com/article/10.1007/s44163-026-01054-0); [SPORD HTML](https://arxiv.org/html/2607.21354v1)
- **The exact solver's scale limit is where metaheuristics take over.** In the CFLP study, Gurobi stopped proving optimality around 150 facilities and stopped finding feasible solutions beyond 500. LNS then reached gaps of 0.33% or less against Gurobi's bounds. — [arXiv 2605.28337 HTML](https://arxiv.org/html/2605.28337v1)

### Inferences
- **(a) Deterministic MILP solved in 0.3 s.** No learning-based, LLM or metaheuristic method can improve on Gurobi's certified optimum. All of them would be slower once training, inference or search time is counted. Their only legitimate pass-2 role is as an exploratory method benchmarked against the known optimum: report the optimality gap and the time.
- **(b) Two-stage stochastic MILP over tariff and lead-time scenarios.** These methods become competitive only if the EF's solve time grows past the project's time budget as scenarios are added. The honest experimental design:
  1. Measure how EF solve time in Gurobi grows with the number of scenarios S.
  2. Implement one non-exact method (a Neur2SP/ICNN surrogate, or a GA/LNS matheuristic with scenario LPs).
  3. Report the gap against the EF optimum where EF solves, and the time to reach equal quality where it does not.

  The literature reviewed here predicts that the exact EF wins at small S. A crossover can occur only at large S, and only if the first-stage space is learnable from the available samples.
- **Training data comes from the exact solver.** Both Neur2SP and GNN-GA label their training data by exact solves. Any learning approach in this project would use Gurobi as its data generator, so the learned method's value has to be judged net of that labelling cost.

### Gaps
- I found no independent, peer-reviewed benchmark that pits learning surrogates (Neur2SP family) against Gurobi EF specifically on supply chain network design with scenario counts around 10–1,000 and thousands of first-stage binaries.
- I did not check whether commercial solvers use learned components other than branching or cut selection (for example a learned choice to linearize MIQPs in CPLEX). The 2025 survey's claim covers only branching and cut selection.
