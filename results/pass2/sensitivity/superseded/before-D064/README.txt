Superseded on 2026-12-05 by D-064 (A-017). Do not quote these runs.

They were made on the code before D-064's two fixes:
1. The extensive form read each world's timeline from its own copy in the MILP, where a first-stage binary may sit
   inside the solver's integrality tolerance (1 - 1e-6) and loosen a big-M row of about 1,000 days by about 0.001
   days. Each world's solution is now the plan's own LP at the rounded first stage, as Benders' always was.
2. The recompute's timeline walk counted a promise missed by 1e-13 days (floating-point noise) as broken; misses
   below 1e-9 days are now noise, as in the out-of-sample pricing.

Neither fix changes a plan or an out-of-sample cost: only in-sample world values (by cents) and the recompute check,
which flagged two COB sensitivities (ceiling 5% and 20%) with exit code 1. Every quoted run was rerun on the final
code; the reruns are in the parent folder.
