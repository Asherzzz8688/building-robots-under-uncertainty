Runs stopped by the solver's time limit under load (2026-12-05, A-017). Kept for the record; not to be quoted.

COB-N10-D78-B250000 ran with eight solves sharing the machine. Its main solve and 5 of its 10 SAA replications stopped
at the 300 s limit with the same plans as the proven run, so their proven bounds (up to $2,397 below the optimum)
entered the SAA lower bound: valid, but looser (lower bound $179,519 against $180,414). It was rerun alone with
--time-limit 1200; that run is in results/pass2/runs/.
