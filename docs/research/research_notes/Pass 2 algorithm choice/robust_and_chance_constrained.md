# Robust, adaptive-robust, chance-constrained and distributionally robust optimization as Pass 2 alternatives to two-stage stochastic programming

Researched 3 Dec 2026. Scope: robust optimization (RO), two-stage adaptive robust optimization (ARO), chance-constrained programming (CCP) and distributionally robust optimization (DRO). Out of scope here: solution algorithms for two-stage stochastic programming (Benders, progressive hedging, SAA), learning methods and metaheuristics. Other researchers cover those.

Source-access legend. **[opened]**: I opened the page or PDF and took the fact from its text. **[snippet]**: the fact comes only from a search-result summary; I did not open the source, so it is unconfirmed. Items marked **RECENT** date from the last 6 months (June to December 2026).

---

## Q1. Static robust optimization with budgeted uncertainty (Bertsimas and Sim 2004), and deadline or longest-path constraints

### Takeaway
Bertsimas and Sim's Γ-budget lets a constraint be protected against any Γ of its uncertain coefficients deviating at once. The robust counterpart stays linear: each protected row gets one extra variable z plus one p per uncertain coefficient, so a robust MILP is still a MILP. But **applying it row by row to ready-time (precedence) constraints is a known trap.** Each such row has only one uncertain duration, so any Γ ≥ 1 gives the same result as box (all-worst-case) protection. To make Γ mean "at most Γ lanes are late along the critical path", the ready times must be treated as adjustable, or the deadline must be written path by path. Either version can be built as a compact MILP; the adjustable version is a layered graph with Γ+1 copies.

### Cited Findings
- **Paper and claims.** Bertsimas and Sim, "The Price of Robustness", *Operations Research* 52(1):35–53, 2004. The authors "flexibly adjust the level of conservatism of the robust solutions in terms of probabilistic bounds of constraint violations". The new robust formulation "is also a linear optimization problem", so "we naturally extend our methods to discrete optimization problems in a tractable way". [opened] — [MIT PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf); bibliographic record at [IDEAS](https://ideas.repec.Org/a/inm/oropre/v52y2004i1p35-53.html)
- **How Γ works.** Constraint i is protected deterministically "when only a prespecified number Γ_i of the coefficients changes". There is also a probabilistic guarantee that the robust solution stays feasible with high probability even if more than Γ_i coefficients change. Γ_i = 0 gives the nominal problem and Γ_i = |J_i| gives Soyster's (box) method. A fractional Γ_i lets one more coefficient deviate by the fraction (Γ_i − ⌊Γ_i⌋) (Proposition 1). [opened] — [MIT PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf)
- **Dualized reformulation (Theorem 1, p. 38).**
  - Each row becomes Σ_j a_ij x_j + z_i Γ_i + Σ_{j∈J_i} p_ij ≤ b_i, with z_i + p_ij ≥ â_ij y_j, −y_j ≤ x_j ≤ y_j, and p, y, z ≥ 0.
  - It is derived by LP strong duality on the inner "protection function" maximization.
  - The model has n + k + 1 variables and m + k + n constraints, where k = Σ_i |J_i| is the number of uncertain data. It "preserves the sparsity of the matrix A".
  - [opened] — [MIT PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf)
- **Probability bound and the Γ it requires.**
  - The violation probability is bounded by exp(−Γ²/(2n)) for independent, symmetrically distributed deviations.
  - For |J_i| = 200, a violation probability below 1% needs only Γ = 33.9, i.e. 17% of the uncertain data.
  - But "for constraints with a lower number of uncertain data, such as |J_i| = 5, it is necessary to ensure full protection, which is equivalent to Soyster's method".
  - [opened] — [MIT PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf)
- **Measured price of robustness (robust knapsack, 200 items, CPLEX 6.0, 0.05–50 s).** Full Soyster protection cuts the optimum by 5.5% (5,592 → 5,283). A probability bound of 0.57% costs only 1.54% (Γ ≈ 36.85; Table 2, p. 46). Theorem 4 gives the marginal objective change with respect to Γ_i as −z_i* q_i*. [opened] — [MIT PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf)
- **Static robust scheduling ignores Γ (Proposition 1).** Pass-Lanneau, Bendotti and Brunod-Indrigo prove that, for every Γ ∈ {1,…,|J|}, static-robust schedules under budgeted uncertainty are the same as under box uncertainty. Their wording: "for project scheduling, the uncertainty budget has no impact on the price of robustness". The proof: each precedence constraint x_j − x_i ≥ p_i + δ_i involves one deviation, and the realization δ_i = δ̂_i is always in the set for Γ ≥ 1. [opened] — [arXiv 2011.02020, "Exact and heuristic methods for Anchor-Robust and Adjustable-Robust RCPSP", v1 3 Nov 2020](https://arxiv.org/pdf/2011.02020)
- **PERT baseline.** With precedence constraints only (PERT scheduling), the minimum makespan equals the longest s–t path. [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)
- **Worst-case makespan under budget Γ is a longest path in a layered graph.**
  - The graph has Γ+1 layers. "Horizontal" arcs carry nominal p_i; "transversal" arcs (from layer γ+1 to layer γ) carry p_i + δ̂_i.
  - The worst-case makespan Q_Γ equals the longest s^Γ–t^Γ path in this graph (Corollary 1). The graph model is from Bendotti et al. 2019.
  - Dynamic programming computes it in O((|J|+|A|)Γ).
  - Bruni et al. had shown Q_Γ is polynomial by DP, which "is the same problem solved in [Minoux, 2007]".
  - [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)
- **Adjustable vs static.** With adjustable (two-stage) decisions, "the price of robustness is decreased [Ben-Tal et al., 2004]". The anchor-robust variant fixes a maximum-size subset of jobs to keep their baseline start times; the rest adjust. [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)
- **Compact adjustable-robust MIP (F_adj) results.**
  - Test set: 30-job resource-constrained (RCPSP) instances, Γ ∈ {3,5,7}, δ̂ = 0.5p; CPLEX 12.8, 1,200 s limit.
  - F_adj solved 1,026 of 1,440 instances (average 45 s; average gap 19% on the rest).
  - The best literature decomposition (Bruni et al.'s Primal Method) solved 767.
  - Raising Γ only "smoothly" worsens solve time.
  - The authors note a compact MIP "is much easier" to implement than decomposition, "where convergence issues may arise".
  - [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)
- **Bold and Goerigk (arXiv, April 2020).** A compact reformulation of the two-stage robust RCPSP: resource-conflict decisions come first, start times are set after durations are known. Off-the-shelf solvers handle it "significantly faster" than the previous state of the art, solving "almost 50% more instances". [opened] — [arXiv 2004.06547](https://arxiv.org/abs/2004.06547)
- **Robust discrete optimization (Bertsimas and Sim 2003).** I could not open the source page (Springer redirect; the MIT PDF URL returned 404). The known result is that robust 0-1 problems with Γ-budgeted cost uncertainty reduce to n+1 nominal problems. **Unconfirmed on source page.** — DOI [10.1007/s10107-003-0396-4](https://www.doi.org/10.1007/S10107-003-0396-4)

### Inferences
- **Mapping to Pass 1.** If Pass 1's big-M ready-time constraints (t_j ≥ t_i + Σ_lanes d_ℓ·x_ℓ − M(…)) are robustified row by row, Proposition 1 applies. Only one lane per arc is selected, so each row has effectively one uncertain duration, and any Γ ≥ 1 collapses to "every chosen lane at its high-end lead time". That is the most conservative plan, and it carries no tunable price of robustness.
- **Two exact fixes, both compact MILPs that Gurobi can solve directly.**
  - **(a) Layered ready times (adjustable-robust).** Replicate the continuous ready-time variables Γ+1 times: t_j^γ ≥ t_i^γ + d_ij and t_j^γ ≥ t_i^{γ+1} + d_ij + δ̂_ij, both under the same big-M selection logic. Then add zero-weight "vertical" links t_root^γ ≤ t_root^Γ and impose the deadline on t_root^Γ. This mirrors the H = {t} construction of Corollary 1. Binaries are unchanged; the continuous ready-time block and its constraints grow by a factor of about Γ+1. This is the "min cost s.t. worst-case ready day ≤ D" analogue of F_adj, without the resource-sequencing binaries that make the RCPSP hard.
  - **(b) Path-wise Bertsimas–Sim.** In an assembly in-tree, each leaf-to-root path is unique. So the deadline is equivalent to one linear constraint per leaf path, Σ_{arcs on path} d_a x_a ≤ D. Each can be protected with its own (z, p) dual block (Theorem 1).
  - Because the makespan is a maximum over paths, a global budget "at most Γ lanes late anywhere" and a per-path budget give the same worst-case ready day.
- **Γ is best presented as a deterministic guarantee, not a probability.** A Pass 1 path crosses about 5 tiers, so a path has only about 5–15 uncertain lead-time/transit/customs terms. Solving exp(−Γ²/2n) ≤ 1% gives Γ ≥ 6.8 for n = 5, 9.6 for n = 10, and 13.6 for n = 20. That is full or near-full protection, consistent with the paper's |J_i| = 5 remark. The honest claim is therefore "the plan meets the deadline whenever at most Γ of its lanes hit their high-end delay".
- **Data fit.** Budgeted RO needs only a nominal value and a maximum deviation per uncertain parameter. That matches the available lead-time data (typical values plus low–high ranges) exactly.
- **Natural deliverable.** A "price of robustness" curve: plan cost versus Γ = 0, 1, 2, …. Theorem 4's −z*q* gives local sensitivities in the LP case.

### Gaps
- I could not open Minoux's own robust PERT paper (2007/2009). The DP result is cited second-hand via arXiv 2011.02020.
- I did not confirm the journal version of arXiv 2011.02020. I believe it appeared in a journal, but have not verified it.
- I did not open Bertsimas and Sim 2003 (n+1 nominal problems) on its source page.

---

## Q2. Two-stage adaptive robust optimization and column-and-constraint generation (Zeng and Zhao 2013)

### Takeaway
Two-stage ARO solves min_y [c y + max_{u∈U} min_{x∈F(y,u)} b x]. Here-and-now decisions y are fixed, and recourse x adapts after the worst-case u is revealed. Column-and-constraint generation (C&CG) solves it exactly. A MILP master holds y plus one copy of the recourse variables and constraints for each "significant" scenario found so far. A subproblem finds the next worst-case scenario.
- Convergence takes at most O(p) iterations, where p is the number of extreme points (polyhedral U) or scenarios (finite U).
- In practice it needs only a handful of iterations and is an order of magnitude faster than Benders-dual cutting planes.
- It requires a genuine recourse stage. Under a finite discrete U (e.g. a few tariff events), the extensive form is simply a scenario-indexed MILP.

### Cited Findings
- **Bibliography.** Zeng and Zhao, *Operations Research Letters* 41(5):457–461, 2013, DOI 10.1016/j.orl.2013.05.003 [snippet, DBLP record] — [dblp](https://dblp.uni-trier.de/rec/journals/orl/ZengZ13.html). The ScienceDirect page returned HTTP 403. The 2011 preprint (listed author: Bo Zeng) is titled "Solving Two-stage Robust Optimization Problems by A Constraint-and-Column Generation Method". [opened] — [Optimization Online](https://optimization-online.org/2011/06/3065/); [PDF](https://optimization-online.org/wp-content/uploads/2011/06/3065.pdf)
- **Problem form.** min_y c y + max_{u∈U} min_{x∈F(y,u)} b x, s.t. Ay ≥ d, y ∈ S_y, where F(y,u) = {x ∈ S_x : Gx ≥ h − Ey − Mu}.
  - U is "either a finite discrete set or a polyhedron".
  - First- and second-stage variables "can take either discrete or continuous values" in the general form.
  - The Benders-dual comparison method assumes relatively complete recourse and an LP second stage.
  - [opened] — [preprint PDF](https://optimization-online.org/wp-content/uploads/2011/06/3065.pdf)
- **Master problem and the link to stochastic programming.**
  - Master: min c y + η, s.t. Ay ≥ d, η ≥ b x^l, Ey + Gx^l ≥ h − Mu^l for l = 1..r. New recourse variables x^l (columns) and constraints are added per scenario.
  - Enumerating all scenarios gives a large MIP "very close to a 2-stage stochastic programming (SP) model".
  - In RO, "only a few important scenarios … play the significant role", whereas in SP every scenario contributes through its probability.
  - [opened] — [preprint PDF](https://optimization-online.org/wp-content/uploads/2011/06/3065.pdf)
- **Subproblem and convergence.**
  - The subproblem max_u min_x is bilinear and NP-hard in general.
  - For cardinality (Γ-budget) or polyhedral sets, it is linearized into a MILP via KKT/complementarity with big-M (their constraint with M′).
  - Proposition 2: C&CG terminates in O(p) iterations, where p is the number of extreme points of U (or |U| if finite). Benders-dual needs O(pq) (Proposition 1).
  - C&CG "is indifferent to the variable types in the second stage" for the master. Benders-dual requires an LP second stage.
  - [opened] — [preprint PDF](https://optimization-online.org/wp-content/uploads/2011/06/3065.pdf)
- **Computational evidence (robust location-transportation, CPLEX 12.1).**
  - Instances: 30×30 and 70×70 facilities×customers, with Γ from 10% to 100% of m.
  - C&CG "performs an order of magnitude faster than Benders-dual algorithm in all experiments". The gap grows with size.
  - It "can complete within a small number of iterations", versus "hundreds" for Benders. Its iteration count is "insensitive to the problem sizes".
  - The master "largely keeps the network structure of the nominal model", which the solver can exploit.
  - [opened] — [preprint PDF](https://optimization-online.org/wp-content/uploads/2011/06/3065.pdf)
- **Limitation.** C&CG may need a feasibility oracle when first-stage feasibility does not hold; Bertsimas and Shtern extend it. [snippet] — [arXiv 1807.02812](https://arxiv.org/pdf/1807.02812)
- **Supply-chain use of the full recipe (RECENT, 27 Oct 2026).** Chandra, "Robust global supply chain reconfiguration under tariff and geopolitical uncertainty".
  - First stage: supplier qualification and transportation arc activation. Recourse: operational flows.
  - Uncertainty: country-level shocks that jointly trigger tariff escalation, cross-border capacity restrictions, facility disruptions and transport failures.
  - Method: the min-max-min problem is reformulated by dualizing the recourse, giving "a nonconvex mixed-integer bilinear adversarial problem", which is solved by C&CG. Small instances are validated by complete enumeration; 60 synthetic networks are tested.
  - Findings: omitting geopolitical channels "substantially worsen[s]" cost and service under stress. Protection comes mainly from changing transport network configuration, not from qualifying more suppliers. Cross-border capacity restrictions have a stronger effect than comparable proportional tariff changes. The abstract gives no solve times or price-of-robustness numbers.
  - [opened abstract] — [arXiv 2610.36977](https://arxiv.org/abs/2610.36977)
- **Practical guidance on adjustable variables (Gorissen, Yanıkoğlu, den Hertog).**
  - Their procedure explicitly includes "Determine the adjustable variables" and "Determine the type of decision rules".
  - Parametric (e.g. affine) decision rules "cannot be used for integer adjustable variables". They propose splitting the uncertainty set for adjustable integers. In their example this improves the objective by 7% over non-adjustable RC, but becomes intractable when the number of subsets is large (say a few hundred).
  - They also show RO in a "folding horizon" (re-solve as information arrives) "may yield better solutions than adjustable RO".
  - [opened] — [arXiv 1501.02634, *Omega* 53 (2015) 124–137](https://arxiv.org/abs/1501.02634)
- **Pyomo PyROS.** PyROS is "a Pyomo-based meta-solver for non-convex, two-stage adjustable robust optimization problems". I could not confirm its supported uncertainty-set list or decision-rule details on the opened page. [opened] — [Pyomo docs](https://pyomo.readthedocs.io/en/stable/explanation/solvers/pyros/index.html)

### Inferences
- **What recourse means here.** Two-stage ARO adds value only if something can actually be changed after uncertainty is revealed. Candidate recourse for this network:
  - (i) expedite (ocean → air, premium customs broker) after a delay is observed;
  - (ii) re-source a tier after a tariff announcement;
  - (iii) ready times themselves, which are pure "wait-and-see" bookkeeping.
- **Case (iii) needs no C&CG.** It is the layered-graph MILP of Q1, and the adversarial subproblem is a polynomial longest-path DP.
- **Case (i) needs C&CG.** Recourse costs depend on the realized delays. The master stays a Pass-1-like MILP with scenario copies of the recourse block. Binary expedite choices put integers in the recourse, so the max-min subproblem is no longer dualizable. That would need a nested C&CG variant for mixed-integer recourse, which I did not open or verify (see Gaps).
- **Timing of the tariff events.** The Section 232 decision (due by 26 Apr 2027) and the rare-earth controls (10 Jan 2027) are a finite discrete U. A few rates × on/off gives p of perhaps 4–10 scenarios, so C&CG converges in ≤ p iterations, or the extensive form can be written outright. But recourse is real only for orders not yet placed (or not yet cleared through customs) when the event resolves. Each first-stage variable needs a decided timing relative to these dates; that is a modeling step, not an algorithm choice.
- **Scaling.** The C&CG master grows by one recourse copy per iteration. With about 2,300 binaries in the first stage and an LP or longest-path recourse, a few iterations should stay small for Gurobi. Pass 1 solves in 0.3 s; this is inference, not tested.

### Gaps
- I did not open Zhao and Zeng's nested C&CG for mixed-integer recourse, or later ARO supply-chain studies that report run times for integer recourse.
- I could not confirm PyROS's uncertainty-set list or decision-rule options on its subpages.
- I did not check whether Gurobi offers any native robust or chance-constrained modeling layer.

---

## Q3. Chance-constrained programming: meeting the deadline with probability ≥ 1−ε

### Takeaway
P(ready day ≤ D) ≥ 1−ε is a **joint** chance constraint, because the ready day is a maximum over paths. The standard exact approach under a sampled (SAA) distribution is a big-M MILP:
- one binary z_s per scenario;
- a cardinality constraint Σ z_s ≤ ⌊εN⌋;
- one copy of the ready-time constraints per scenario.

It is NP-hard, and its big-M LP relaxation is weak. Strengthening (mixing/star inequalities, quantile-based big-M tightening, quantile cuts, decomposition) is the main research line, with 2023–2026 work on adaptive partitioning, intersection cuts and better convex approximations.

The **scenario approach** (Calafiore and Campi) gives a distribution-free sample-size guarantee, but it needs convexity. With d ≈ 2,300 decision variables, its bound would demand hundreds of thousands of samples. CCP also needs a probability distribution, which the project lacks for lead times.

### Cited Findings
- **Survey.** Küçükyavuz and Jiang, "Chance-constrained optimization under limited distributional information: a review of reformulations based on sampling and distributional robustness", *EURO J. Computational Optimization* 10 (2022) 100030. It focuses on "scalable formulations that can be readily implemented with state-of-the-art optimization software". [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746); journal details [snippet] via [NSF PAR](https://par.nsf.gov/biblio/10332321)
- **Big-M SAA formulation (right-hand-side uncertainty).**
  - min c⊤x s.t. Tx = r̄ + t, t_j ≥ r_ij(1 − z_i), (1/N)Σ z_i ≤ ε, z ∈ {0,1}^N.
  - The ε constraint is "equivalent to a cardinality constraint … Σ z_i ≤ ⌊εN⌋". With unequal scenario probabilities it becomes a knapsack constraint.
  - Luedtke et al. "show that problem (4) is NP-hard for m > 1". "Formulations with big-M constraints result in weak LP relaxation bounds, which hinder the convergence of the branch-and-bound".
  - [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **Strengthening.**
  - For fixed j the structure is a mixing set. The (Günlük–Pochet) mixing / star inequalities are added in branch-and-cut.
  - Quantile-based big-M tightening reduces the coefficient of z_i from r_i to r_i − r_{σ_{k+1}}, which "can be readily incorporated into the MIP".
  - Other tools: strong mixing inequalities (Luedtke et al.); extensions to unequal probabilities (Küçükyavuz); aggregated mixing inequalities for joint constraints; quantile cuts for left-hand-side uncertainty; decomposition for two-stage CCPs that "replaces the weak big-M constraints … with stronger optimality and feasibility cuts, using the mixing structure".
  - [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **Safe convex approximations.**
  - Ben-Tal–Nemirovski, Calafiore–Campi and Nemirovski–Shapiro approximations "could yield highly conservative solutions".
  - The CVaR approximation is the tightest of the Nemirovski–Shapiro generator-based family, but "is also conservative in some cases".
  - For joint chance constraints "there is no unified definition of multivariate CVaR". The Bonferroni split ε_j = ε/m "is also known to be a conservative approach".
  - [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **Choosing a method.** "The particular choice of a solution method … will depend on the decision-maker's risk preferences, available computational budget, and available resources for implementation of special-purpose methods". Supply chain, logistics and scheduling are listed as active CCP application areas, e.g. logistics network design (Song and Luedtke, Elçi and Noyan). [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **Luedtke and Ahmed (SIAM J. Optim. 2008; preprint Sept 2007, updated May 2008).** The original distribution is replaced by an empirical sample.
  - (1) Solving the sample problem with a **larger** risk level gives a lower bound on the true optimum, with probability approaching one exponentially fast, plus an a priori sample-size estimate.
  - (2) Solving it with a **smaller** risk level gives solutions feasible for the true problem with high probability, again with a priori sample-size estimates.
  - [opened] — [Optimization Online](https://optimization-online.org/2007/09/1779/)
- **Scenario approach (Calafiore and Campi 2006, Theorem 1, restated by Campi, Garatti and Prandini).**
  - Statement: if N ≥ (2/ε) ln(1/β) + 2d + (2d/ε) ln(2/ε), then with probability ≥ 1−β the scenario solution violates at most an ε-fraction of constraints. Here d is the number of decision variables.
  - "The only structure required in Theorem 1 is convexity."
  - Campi and Garatti's tighter condition, Σ_{i=0}^{d−1} C(N,i) ε^i (1−ε)^{N−i} ≤ β, "is also the best possible one".
  - The original paper is *IEEE TAC* 51(5):742–753, 2006 [snippet; the IEEE page was not opened].
  - [opened] — [Campi, Garatti, Prandini, IFAC 2008 tutorial](https://marco-campi.unibs.it/pdf-pszip/IFAC08-scenario.pdf)
- **Scenario approach vs SAA, per the survey.** The scenario approach's "required sample size is typically large and the resulting solution is overly conservative". SAA reduces this conservatism by enforcing the constraint with a smaller risk level, "albeit as a MIP as opposed to an LP". [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **Recent strengthening work (2023–2026).**
  - **Jiang and Xie, ALSO-X# (Feb 2023).** A bilevel convex inner approximation for Wasserstein DR chance constraints. It "can always be better than the CVaR approximation" and removes ALSO-X's convex-deterministic-set requirement. [opened abstract] — [arXiv 2302.01737](https://arxiv.org/abs/2302.01737)
  - **Roland, Forel and Vidal, adaptive partitioning for finite-support CCPs (revised Aug 2024).** Iteratively solves reduced models over scenario partitions with a strictly increasing lower bound; big-M coefficients are reused and tightened. [snippet] — [arXiv 2312.13180](https://arxiv.org/abs/2312.13180)
  - **Pathy and Rahimian, intersection cutting planes for finite-support CCPs (arXiv ID 2609 → Sept 2026, RECENT).** Targets weak big-M relaxations via S-free-set intersection cuts and decomposition branch-and-cut. [snippet] — [arXiv 2609.33946](https://arxiv.org/pdf/2609.33946)
  - **Porras et al. (2023).** Valid inequalities plus coefficient strengthening and constraint screening improve big-Ms for SAA joint chance constraints (DC optimal power flow). [snippet] — listed among results for [arXiv 2312.13180](https://arxiv.org/abs/2312.13180) search; not opened

### Inferences
- **Structure here.** The deadline CCP is a joint chance constraint over leaf paths. With scenario-indexed ready times, the SAA MILP has N copies of the ready-time block, N binaries z_s, and big-M constraints t_root^s ≤ D + M z_s.
  - On top of Pass 1's own big-M selection logic, this stacks big-M on big-M, which the survey flags as weak.
  - The quantile-based big-M tightening is a cheap first fix; it is an easy, documented strengthening.
- **Scenario approach is a poor fit.**
  - (a) Theorem 1 assumes convexity, and the Pass 1 model is a MILP.
  - (b) Even ignoring that, d ≈ 2,300 binaries with ε = 0.05 and β = 0.001 gives N ≥ 276 + 4,600 + 339,377 ≈ 344,000 sampled scenarios. That is my arithmetic on the opened formula.
- **Data assumption.** CCP needs a lead-time distribution to sample from. With only typical values and ranges, the team would have to assume one (e.g. triangular on [low, high] with mode = typical). The ε-guarantee is then only as good as that assumed shape.
- **Interpretability.** "On time with ≥ 95% probability" is a business-friendly statement, but its credibility rests on the assumed distribution.

### Gaps
- I did not open the original Luedtke, Ahmed and Nemhauser mixing paper or the SIAM page of Luedtke–Ahmed.
- I could not confirm the published versions or results of the 2024–2026 CCP strengthening papers beyond snippets and abstracts.
- I found no source on mixed-integer extensions of the scenario approach, where sample bounds grow with integer dimension. I did not verify any such result, so none is claimed.

---

## Q4. Distributionally robust optimization: Wasserstein and moment ambiguity sets

### Takeaway
Wasserstein DRO optimizes against the worst distribution within a ball around the empirical distribution of **training samples**. It offers finite-sample out-of-sample guarantees, asymptotic consistency, and convex (often LP) reformulations for piecewise-affine losses. Its edge over SAA is precisely the small-N regime. But it presumes samples exist, and the a priori radius is over-conservative, so in practice the radius is tuned by cross-validation or bootstrap.

Moment-based sets need only moments or support, but they are more conservative when data exist. Two-stage DRO with integers is solvable by decomposition when the first stage is binary (Bansal–Huang–Mehrotra). Wasserstein DR chance constraints have MIP reformulations but are not polynomially solvable in general.

### Cited Findings
- **Paper.** Mohajerin Esfahani and Kuhn, "Data-driven distributionally robust optimization using the Wasserstein metric: performance guarantees and tractable reformulations" (arXiv v1 May 2015, v3 June 2017; the user brief gives *Math. Programming* 2018; the journal version is not confirmed on the arXiv page). The ball is "centered at the uniform distribution on the training samples". [opened] — [arXiv 1505.05116](https://arxiv.org/abs/1505.05116)
- **Why not SAA.** "The optimal solutions of the SAA problem tend to display a poor out-of-sample performance in situations where N is small and where the acquisition of additional samples would be costly". SAA "has been conceived primarily for situations where the distribution P is known and additional samples can be acquired cheaply". [opened] — [arXiv 1505.05116 PDF](https://arxiv.org/pdf/1505.05116)
- **Guarantees.**
  - (i) Finite-sample guarantee: with radius ε_N(β) = (log(c₁β⁻¹)/(c₂N))^{1/max{m,2}}, the ball contains the true distribution with confidence 1−β. (ii) Asymptotic consistency (Theorem 3.6).
  - Caveat: setting the radius to ε_N(β) "yields over-conservative solutions". "It is prudent to calibrate the Wasserstein radius via bootstrapping or cross-validation".
  - The DRO problem "is not significantly harder to solve than the corresponding SAA problem".
  - The convex reduction (Theorem 4.2) requires Assumption 4.1 (convex closed support; the loss a maximum of concave functions in ξ). Corollary 5.1 covers piecewise-affine losses on polytopes.
  - [opened] — [arXiv 1505.05116 PDF](https://arxiv.org/pdf/1505.05116)
- **Two-stage DR mixed-binary programs (Bansal, Huang, Mehrotra, SIAM J. Optim. 28(3):2360–2383, 2018).**
  - Algorithm: the "DRI L-shaped" algorithm (distribution separation plus parametric cuts inside Benders/L-shaped), with binary first stage and mixed-binary second stage.
  - Finite convergence holds for moment-matching and Kantorovich–Rubinstein (Wasserstein) ambiguity sets.
  - Tested on DR versions of SIPLIB server-location and multiple-binary-knapsack instances.
  - [opened] — [Optimization Online](https://optimization-online.org/2017/02/5849/)
- **Limit of that class.** The two-stage DR mixed-integer programs addressed earlier are "limited to having pure-binary variables in the first stage". Kim's dual decomposition targets mixed-integer variables in both stages. [snippet] — [Kim, DD-DRMIP preprint](https://optimization-online.org/wp-content/uploads/2020/04/DD-DRMIP-08042022-3.pdf)
- **DR chance constraints.**
  - Moment-based sets "are known to be more conservative than … Wasserstein … when more data samples are available".
  - "DRCCP with a Wasserstein ambiguity set is not polynomially solvable in general". The exact reformulation (Chen et al.; Xie) is non-convex, but "for certain safety sets … MIP reformulations are possible".
  - [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **Surveys.**
  - Rahimian and Mehrotra, "Distributionally Robust Optimization: A Review", *Open J. Math. Optim.* 3 (2022) art. 4. It relates DRO to RO, risk aversion, chance constraints and regularization. [opened abstract] — [arXiv 1908.05659](https://arxiv.org/abs/1908.05659)
  - Kuhn, Shafiee and Wiesemann, "Distributionally Robust Optimization", *Acta Numerica* 34 (2025) 579–804. Its key component is an ambiguity set of distributions "consistent with the available structural or statistical information". [opened abstract] — [arXiv 2411.02549](https://arxiv.org/abs/2411.02549)
- **Relationship to RO (Gorissen et al.).** RO sets can serve as "a tractable safe approximation of the chance constraint" when "the underlying probability distribution is not known, and one seeks a distributionally robust solution". With ε = 0, "a chance constraint is a traditional robust constraint". [opened] — [arXiv 1501.02634](https://arxiv.org/abs/1501.02634)

### Inferences
- **Lead times.** There are no samples, only typical values and ranges, so a Wasserstein ball has no meaningful center and no data to cross-validate the radius. The cited strength of Wasserstein DRO, small-but-nonzero N, does not apply.
- **Support/moment sets.** A support-plus-mean set (lead time in [low, high] with mean ≈ typical) is the DRO variant matching the data, at the cost of more conservatism. Combined with a linear deadline constraint, it essentially reduces to a robust or safe-approximation constraint. In other words, it collapses toward the budgeted RO of Q1.
- **Tariffs.** The tariff events are a handful of discrete scenarios with unknown probabilities. DRO over the scenario-probability simplex is the conceptually clean version: e.g. worst-case expected cost over probabilities within bounds the team can defend. With a finite scenario set this becomes a small LP/MILP via duality. That is my inference; I did not find a source applying it to tariffs.
- **Computational load.** Two-stage DRO with integers is the heaviest of the four options to implement (Bansal et al. decomposition). For a course project whose Pass 1 solves in 0.3 s, it is the least justified by the data at hand.

### Gaps
- I did not open Hanasusanto and Kuhn's two-stage Wasserstein DRO conic reformulations, or any DRO paper using ambiguity sets built from ranges only (support plus mean or mode).
- I found no source that measures when DRO beats SAA for sample sizes as small as zero to five per parameter.

---

## Q5. Applications 2023–2026 (supply-chain design, sourcing, lead-time risk, tariff and trade policy), the "beyond robust" query, and the 2025–2026 window

### Takeaway
Tariff-uncertainty optimization is a live 2025–2026 topic. The one method-transparent recent paper (arXiv, Oct 2026, RECENT) uses two-stage robust optimization with C&CG. It finds that protection comes from transport-network configuration more than from extra suppliers. Most other 2025–2026 tariff papers are preprints (ResearchGate, Research Square, regional journals) that claim hybrid robust–stochastic or multi-stage stochastic models are best; I could not verify them. Explicit lead-time-uncertainty DRO papers did not surface: DRO supply-chain work focuses on demand and disruption. The main "beyond robust optimization" direction found is **robust satisficing** (Long, Sim, Zhou, OR 2023): set a target, then maximize robustness.

### Cited Findings
- **Chandra (27 Oct 2026, RECENT).** Two-stage robust; first stage is supplier qualification and arc activation; recourse flows; country-level shocks joint across tariff, capacity restriction, facility and transport; dualized recourse plus C&CG; 60 synthetic networks. Protection mainly from transport configuration; capacity restrictions matter more than comparable tariff changes. [opened abstract] — [arXiv 2610.36977](https://arxiv.org/abs/2610.36977)
- **Hybrid multi-echelon robust–stochastic model with ML tariff forecasts (electronics/semiconductors).** Claims superior resilience versus deterministic, purely robust or purely stochastic models; solved by Benders decomposition. [snippet, not peer-review-verified] — [Research Square rs-8247247](https://www.researchsquare.com/article/rs-8247247/v1); [ResearchGate](https://www.researchgate.net/publication/398230527_Reconfiguring_Global_Electronics_and_Semiconductor_Supply_Chains_under_Escalating_Tariff_Risks_A_Multi-Echelon_Robust-Stochastic_Optimization_and_Hybrid_Machine_Learning_Approach)
- **Adaptive multi-stage stochastic sourcing under dynamic tariff regimes.** Benchmarks against deterministic, robust and single-stage stochastic models. The robust model protects against worst-case tariff scenarios; single-stage SP "allows only one recourse step". [snippet] — [ResearchGate 410474331](https://www.researchgate.net/publication/410474331_Adaptive_Multi-Stage_Stochastic_Decision_Modeling_for_Strategic_Component_and_Finished-Product_Sourcing_Under_Dynamic_Tariff_Regimes)
- **Scenario-based component-vs-finished-goods import configuration (2026).** Configuration and sourcing mode are first-stage decisions made before trade policy resolves; quantities adjust later. [snippet] — [ResearchGate 408468214](https://www.researchgate.net/publication/408468214_Scenario-Based_Optimization_of_Supply_Chain_Configuration_Balancing_Component_Imports_and_Finished-Goods_Sourcing_in_Uncertain_Trade_Policy_Environments)
- **Scenario-based CVaR stress-testing for supply-network design under tariff and sanction uncertainty (about June 2026, RECENT).** The optimal hub footprint and activated lanes stayed unchanged across the tested risk settings. [snippet] — [ResearchGate 406207121](https://www.researchgate.net/publication/406207121_Scenario-Based_CVaR_Stress-Testing_for_Supply_Network_Design_under_Tariff_and_Sanction_Uncertainty)
- **Strategic alliances in a location-transportation model with tariff and non-tariff measures as uncertainty sources** (*Transportation Research Part E*, 2025). [snippet] — [ScienceDirect](https://sciencedirect.com/science/article/abs/pii/S1366554525004892)
- **DRO supply-chain papers (demand/disruption, not lead time).**
  - Wasserstein-plus-moment DR joint chance-constrained program reformulated as a mixed 0–1 conic program, with a supply-disruption application (*Omega* 2023). [snippet] — [ScienceDirect S030505482300014X](https://www.sciencedirect.com/science/article/abs/pii/S030505482300014X)
  - Wasserstein DR dual-sourcing (fast/short-lead-time vs slow/long-lead-time source) under demand uncertainty (*Omega* 2024). [snippet] — [ScienceDirect S0305048324000781](https://www.sciencedirect.com/science/article/abs/pii/S0305048324000781)
  - Multi-objective data-driven DRO resilient network design with a Wasserstein-moment set (2024). [snippet] — [ScienceDirect S030505482400340X](https://www.sciencedirect.com/science/article/abs/pii/S030505482400340X)
  - Wasserstein DRO disruption mitigation and recovery, with the radius set by a VaR rule (*TRE* 2022). [snippet] — [ScienceDirect S1366554522001429](https://www.sciencedirect.com/science/article/abs/pii/S1366554522001429)
- **"Beyond robust optimization": robust satisficing.**
  - Long, Sim and Zhou, "Robust Satisficing", *Operations Research* 71(1):61–82, 2023.
  - The decision maker sets a target (an acceptable loss versus the empirical model) and then minimizes a "fragility measure" (Wasserstein-based) rather than fixing an ambiguity-set size.
  - Tractable for linear optimization with recourse and for combinatorial problems; claims better out-of-sample performance.
  - Follow-up: "The Analytics of Robust Satisficing" (*OR* 73(5), 2025).
  - [snippet] — [IDEAS](https://ideas.repec.org/a/inm/oropre/v71y2023i1p61-82.html); [EconPapers 2025](https://econpapers.repec.org/RePEc:inm:oropre:v:73:y:2025:i:5:p:2708-2728)
- **Anchor-robust scheduling as a newer alternative to adjustable robustness.** It guarantees baseline start dates for a maximum-size subset of jobs. [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)
- **Review baseline.** Govindan, Fattahi and Keyvanshokooh (*EJOR* 263(1):108–141, 2017) review supply-chain network design under uncertainty. Their methods part covers recourse-based stochastic programming, risk-averse stochastic programming, robust optimization and fuzzy programming. [snippet] — [Northumbria portal](https://researchportal.northumbria.ac.uk/en/publications/supply-chain-network-design-under-uncertainty-a-comprehensive-rev/)

### Inferences
- **Literature as a whole.** Tariff-uncertainty network design leans toward scenario-based models: two-stage robust with C&CG, stochastic or multi-stage stochastic, or CVaR stress tests. That is because tariff events are naturally discrete and dated. This supports treating tariffs as a small scenario set rather than a continuous uncertainty set.
- **Chandra's finding** (protection via network/transport configuration, not supplier count) is directly relevant to the Pass 1 lane/mode choices. Robust plans may differ mostly in lanes and modes, not in suppliers.
- **"Hybrid is best" claims.** The recurring claim of the 2025–2026 preprints should be treated as unverified author claims.
- **Robust satisficing fits the brief** ("cheapest plan that still meets the deadline"). The deadline is a target, and one could maximize the number of tolerated late lanes (or the delay tolerance) subject to a budget cap. In Q1 terms: choose the largest Γ whose robust plan stays within budget. That is my inference.

### Gaps
- I found no 2023–2026 paper that applies budgeted RO, CCP or DRO specifically to **lead-time** uncertainty in multi-tier assembly networks with a deadline. Closest: robust project scheduling (Q1) and lead-time-differentiated dual sourcing (demand-side DRO).
- No source compares RO, CCP, DRO and SP head-to-head on the same tariff instance with verified numbers.
- The ResearchGate and Research Square items were not opened, and their peer-review status is unknown.

---

## Q6. Practical criteria from the literature for choosing robust, stochastic or chance-constrained models

### Takeaway
The literature's decision rule is data-first:
- **Stochastic optimization** when the distribution is known or reliably estimable and the model is tractable.
- **Robust optimization** when only ranges are known and constraints are "hard".
- **Chance constraints** when a stated violation tolerance is acceptable and a distribution exists or can be sampled.
- **DRO** when samples exist but are too few to trust SAA.

Robust two-stage models concentrate on a few worst-case scenarios; stochastic programming weighs all scenarios by probability. The price of robustness should be measured, by simulation against the nominal plan, not assumed.

### Cited Findings
- **Gorissen et al.**
  - Stochastic optimization assumes "the true probability distribution of uncertain data has to be known or estimated". If so and the problem is tractable, "SO is the methodology". RO assumes an uncertainty set and "hard" constraints.
  - Recommended procedure: solve the nominal problem; check the nominal solution's robustness, and stop if it is robust enough; determine the adjustable variables; solve the robust counterpart; check quality by simulation; if "too conservative", revisit the uncertainty set.
  - [opened] — [arXiv 1501.02634](https://arxiv.org/abs/1501.02634)
- **Box sets vs smaller sets.** A box set "is the most robust choice", but "there is only a small chance that all uncertain parameters take their worst case values". This motivates smaller (e.g. budget) sets with chance-constraint-style guarantees. [opened] — [arXiv 1501.02634](https://arxiv.org/abs/1501.02634)
- **Robust vs stochastic two-stage (Zeng and Zhao).** In two-stage RO, "only a few important scenarios … play the significant role". In two-stage SP, "every single scenario … contributes to the optimal value through its realization probability". [opened] — [preprint PDF](https://optimization-online.org/wp-content/uploads/2011/06/3065.pdf)
- **Choice factors for CCP methods (Küçükyavuz and Jiang).** Risk preferences, computational budget and implementation resources. Trade-offs: "tractability, conservatism of solutions from approximations, and ease of implementation". [opened] — [arXiv 2101.08746](https://arxiv.org/pdf/2101.08746)
- **SAA vs DRO (Mohajerin Esfahani and Kuhn).** SAA suits a known distribution with cheap samples. With small N and costly samples, SAA "tend[s] to display a poor out-of-sample performance", which motivates DRO. [opened] — [arXiv 1505.05116 PDF](https://arxiv.org/pdf/1505.05116)
- **Price of robustness can be small.** In the knapsack study, a 0.57% violation bound cost 1.54% of the objective, versus 5.5% for full protection. [opened] — [MIT PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf)
- **Adjustability lowers the price of robustness**, while static RO on scheduling constraints is as conservative as box. [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)
- **Implementation effort favors compact reformulations.** In robust scheduling, compact MIPs are "much easier" than decomposition, "where convergence issues may arise". [opened] — [arXiv 2011.02020](https://arxiv.org/pdf/2011.02020)

### Inferences
Comparison for this project (inference, built from the cited findings above):

| Method | Guarantee | Data it needs | How solved | Fit for the 2,300-binary MILP | When preferable to two-stage SP |
|---|---|---|---|---|---|
| Static RO, Γ-budget (row-wise) | Feasible if ≤ Γ coefficients per row deviate | Nominal + max deviation | Dualize: +1 z per row, +1 p per uncertain coefficient → MILP | Trivial to add, but **Γ has no effect on ready-time rows** (= box, all lanes late) | Never for this deadline structure, unless written path-wise |
| Budgeted RO with adjustable ready times (layered graph) or path-wise B&S | Deadline met whenever ≤ Γ lanes/legs hit their high value | Nominal + range per lane (available) | Compact MILP: (Γ+1) copies of the continuous ready-time block, or per-path dual blocks | Good: binaries unchanged, Gurobi-direct, Γ sweep gives a price-of-robustness curve | When only ranges are known and the deadline is a hard promise |
| Two-stage ARO + C&CG | Worst case over U with optimal recourse | Uncertainty set U (budgeted delays and/or discrete tariff scenarios) | C&CG: MILP master + adversarial subproblem (KKT/big-M or dualization; DP for longest path) | Good if real recourse exists (expedite, re-source after tariff); converges in ≤ p iterations for few tariff scenarios | When decisions can wait for information and probabilities are unknown |
| CCP (SAA big-M) | P(on time) ≥ 1−ε under the sampled distribution | A distribution to sample (must be assumed here) | Big-M MILP with N scenario binaries; mixing/quantile strengthening | Heavier (N copies of the ready-time block, weak big-M on big-M) | When a violation tolerance is acceptable and the distribution is trusted |
| Scenario approach | P(violation) ≤ ε with confidence 1−β | i.i.d. samples | Solve a convex problem with N sampled constraints | Theory assumes convexity; N ≈ 344k for d = 2,300 | Rarely, for MILPs |
| DRO (Wasserstein / moment) | Worst-case expectation or probability over an ambiguity set | Samples (Wasserstein) or moments/support | Convex/LP reformulations; DR L-shaped for binary first stage | Heaviest; Wasserstein has no data to center on for lead times | When some data exist but too few for SAA |

- **Best-supported fit for "cheapest plan that still meets the deadline" with this data:** budgeted RO on the deadline with adjustable ready times, which is a compact MILP. Tariff events then go in as a small discrete scenario set, handled one of three ways:
  - robust min-max over scenarios (a two-stage ARO/C&CG extensive form);
  - expected cost under stated probabilities (an SP, covered by other researchers);
  - a DRO over the scenario probabilities.
- **What makes this a defensible exploratory method beyond the course.** Γ-budget duality, adjustable robustness and C&CG are all outside LP/MILP/branch-and-bound teaching, yet run directly on Pass 1's Gurobi model.
- **Validation step from the literature.** Simulate the robust and nominal plans against sampled lead times (e.g. uniform or triangular on the ranges) to report on-time rate versus cost, rather than relying on the exp(−Γ²/2n) bound. That bound is uninformative for paths of 5–15 legs.

### Gaps
- I did not open Bertsimas, Brown and Caramanis 2011 (SIAM Review) or the full Govindan et al. 2017 review, so I have no direct quotes from them on selection criteria.
- I found no published study with numbers on the price of robustness for deadline-constrained multi-tier assembly sourcing. The project would have to generate its own Γ-sweep evidence.
