A run whose plan kept flows the solver left in big-M rows with their binary off (2026-12-05, A-017, D-062). Kept for
the record; not to be quoted.

HUM-N100-D270 stopped at the 300 s limit (Benders, MIP gap 18.8%, under load). Its incumbent bought 0.0002-0.005 units
at four makers it had not opened (FRAME Jabil, STRUCT Fictiv, Minth, Nemak). The model charged no setup for them; the
pricing (pass 1's recompute) charged each whole setup, about $972k, and put their quotes on the timeline, so its
"out of sample" $7.08M overstated the plan. Plans now drop a flow whose binary is off (D-062). HUM N100 was rerun on
the fixed code; that run is in results/pass2/runs/.
