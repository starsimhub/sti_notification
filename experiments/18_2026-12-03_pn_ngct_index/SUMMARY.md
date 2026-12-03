# Exp 18 — exp 17's retained sets under the NG/CT-only PN index rule

**Date:** 2026-12-03.

**Question.** With metronidazole alone no longer triggering partner notification under syndromic management
(`interventions.make_pn_eligibility`), do exp 17's 50 retained sets still meet every acceptance target? See `README.md`.

**Result.** 49 of 50 remain acceptable (`outputs/draws_used.csv`). Same seeds as exp 17, so the comparison is
paired. Median change across the 50 sets is under 1% for every target, and HIV doesn't change at all:

| Target | Exp 17 | Exp 18 |
|---|---|---|
| NG adults | 1.22% | 1.23% |
| TV adults | 11.84% | 11.83% |
| CT adults | 7.19% | 7.21% |
| NG women 18-24 (STICH) | 3.36% | 3.30% |
| TV women 18-24 (STICH) | 9.91% | 9.91% |
| No NG/CT/TV among VDS presenters | 53.0% | 52.9% |
| NG new infections per year | 422 000 | 428 000 |

The one failing set (11761) had whole-population CT at 7.94% in exp 17 and 8.03% here, just above the 8% ceiling
(tolerance 0). It is dropped rather than refitted.

**Decision.** Robyn expected little change to the baseline and agreed to rerun on the existing sets rather than recalibrate.
The downstream scenarios (`downstream.sh`) run on the 49 sets; their results are to be added here.
