Superseded evidence runs (2026-12-04). Kept for the record; do not quote their numbers.

They were written before the final review's fix pass (ledger .superpowers/sdd/2026-12-04-pass2-model/progress.md,
"Final:" lines; A-016):
- out-of-sample pricing charged the new duty on promises that were kept, when the goods arrived on the duty's start
  day itself (a strict float comparison; finding 1);
- the SAA upper bound was priced under the real duty step while the lower bound is the model's optimum under its
  cautious rule, so the "gap" mixed two cost rules (finding 5; HUM growth 1 read lower bound $808,346 > upper $786,201);
- the COB and AMR runs (both growths) and HUM growth 1.65 also predate the in-sample EEV/VSS fix (Task 15 ruling),
  so their EEV_in, VSS_in and vss_large flag carry the psi_p artifact.

The reruns on the final code are in results/pass2/runs/ (same requests: S 100, M 10, S' 5,000, seed 20261203).
