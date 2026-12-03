# Exp 17 — recalibration with a whole-population CT band

**Question.** Exp 16 ([SUMMARY](../16_2026-12-02_network_levers_coverage/SUMMARY.md)) showed that, in this model,
CT in women 18-24 is about 1.8 times whole-population CT whatever the network levers, so fitting STICH (16%) puts CT
at 9-10% overall, against IHME's 2.6-2.9%. Robyn chose (2 Dec) to fit a loose whole-population CT band (2-8%) as an
acceptance criterion, keep STICH CT in the goodness-of-fit only (weight 1), and keep the option 1 network
(exp 15, in `model.py`). This reruns exp 14's mix-and-match calibration with those changes (`targets.py`,
`config.yaml`).

**Expectation.** The score pushes CT towards the top of the band (about 8% overall), which by exp 16's ratio puts
STICH-window CT at about 13-15%, at or just below STICH's band. Option 1 raised prior predictive HIV prevalence, so
the HIV pool may be smaller than in exp 14.

**Run.** `setsid nohup bash experiments/17_2026-12-02_ct_adult_band/chain.sh` (screen 3000 x 1 seed to 2026, then 2000
combinations x 5 seeds to 2030, then `retain.py`). Logs `run_*.log`; done flag `chain.done`.

**Success criteria.** At least 50 acceptable combinations (so the best 2.5% are all acceptable); retained sets meet
every acceptance target, with CT age shape and levels checked against the stisim_vddx_zim fit before the PN
scenarios are rerun.
