Superseded by D-065 (2026-12-05, A-017 finding 11). Do not quote.

HUM's order of 100, run before D-065. Every replication stopped at the 1% MIP gap (--mip-gap 0.01), which Gurobi
reports as optimal, so the SAA lower bound averaged the replications' found values ($5,207,803) instead of their
proven bounds. A found value can sit up to the gap above its sample's optimum, so that mean is no lower bound.

The rerun (../../HUM-N100-D270-Bnone-psi279.45-20261205-062449) has the same plans, the same out-of-sample costs and
the same upper bound to the dollar; its lower bound is $5,162,464 +- $40,081 and its gap $95,516 (1.8%).
