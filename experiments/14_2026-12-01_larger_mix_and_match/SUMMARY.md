# Exp 14 — a larger mix-and-match calibration

**Date:** 2026-12-01.

**Question.** Exp 13's ensemble came from 200 combinations of per-pathogen fits drawn from exp 11's 500-draw screen.
Scaled up on the current model, does the same method give an ensemble at least as good? See `README.md`.

**Result.**
- **Scale:** 3000 prior draws were screened, and 2000 combinations were run at five seeds. 582 combinations (29%)
  met the acceptance criteria.
- **Retention:** the best 2.5% (50 sets) by goodness of fit, excluding CT incidence (`retain.py`). All 50 are
  acceptable, and every target lies within 0.48 band-widths of its band.
- **Fit:** the retained median score, excluding CT incidence, is 0.019 (0.005–0.024), against 0.055 for exp 13's
  retained 30.

![The retained 50 sets against data and target bands, with the envelope of all 2000 combinations](figures/fig_ensemble.png)

## Observations

1. **Runs.** The screen ran 2999/3000 sims ok in 1493 s, and the combinations 10 000/10 000 in 5719 s, both on 150
   workers.
2. **Pools.** From the 3000 screen draws, the pools held 159 draws for HIV, 425 for NG, 593 for CT, and 414 for TV.
   Exp 11's 500 draws gave 26, 84, 102, and 67.
3. **Why the retention rule changed.** Exp 10's score includes CT incidence (IHME) at half weight.
   - Every combination is about 4.4 band-widths above it, so CT incidence carried about two-thirds of the score.
   - Ranking by that score kept the lowest-CT-incidence sets rather than the best fit to the other 15 targets.
   - With CT incidence in the score, exp 14's best 30 scored 0.061 on the other targets, worse than exp 13's 0.055.
   - Robyn agreed to rank without it (IHME estimates, not a target to replicate). That ranking is in `retain.py`.
   - The exp 10 ranking is kept as `outputs/draws_used_exp10_score.csv`.
4. **Why 50.** Exp 10's `N_KEEP=30` had no basis beyond run time. Robyn chose the best 2.5% of combinations:
   - The best 1% (20 sets) would have given a 95% interval that is effectively the range.
   - The best 5% (100 sets) includes sets that fail acceptance (up to 0.83 band-widths).
5. **Retained 50, min / median / max:**

   | Measure | Min / median / max | Target or data |
   |---|---|---|
   | HIV prevalence, 2010s | 9.5 / 10.8 / 11.5% | band 7.9–10.6 |
   | NG prevalence, adults | 0.8 / 1.3 / 2.1% | IHME |
   | TV prevalence, adults | 9.1 / 10.4 / 12.5% | IHME |
   | CT prevalence, women 18–24 | 13.6 / 16.1 / 18.9% | STICH 16.1 |
   | No NG/CT/TV among female VDS presenters | 49.4 / 51.8 / 56.3% | Chirenje about 57% (band 50.6–64.4) |

6. **Validation, retained 50 medians:**
   - NG or CT among VDS presenters: 37.5%, against Chirenje's about 33%.
   - CT, NG, or TV among pregnant women: 34.9%, against PROMISE's about 27%.
   - Symptomatic share among pregnant women: 21%, against PROMISE's under 10%.
   - Any STI among STICH young women: 21.8%, against 25.0%.
7. **The ensemble draws on** 32 different HIV source draws, and 42–46 for each STI.

## Next

The PN scenarios and the one-way sensitivity analysis are rerun on these 50 sets, and `run_scenarios.py` now defaults
to `outputs/draws_used.csv`. The manuscript and appendix describe this procedure.
