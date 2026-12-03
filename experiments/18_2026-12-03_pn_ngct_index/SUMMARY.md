# Exp 18 — exp 17's retained sets under the NG/CT-only PN index rule

**Date:** 2026-12-03.

**Question.** With metronidazole alone no longer triggering partner notification under syndromic management
(`interventions.make_pn_eligibility`), do exp 17's 50 retained sets still meet every acceptance target? See `README.md`.

**Result.** 49 of 50 remain acceptable. Same seeds as exp 17, so the comparison is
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
(tolerance 0). Robyn chose to keep it, so all 50 sets go forward: `outputs/draws_used.csv` holds all 50 ranked by
exp 18 fit (11761 last); `outputs/draws_acceptable_49.csv` is the strictly acceptable subset.

**Decision.** Robyn expected little change to the baseline and agreed to rerun on the existing sets rather than recalibrate.
The downstream scenarios, analyses, figures and builds (`downstream.sh`) ran on all 50 sets (finished 2026-12-03 12:35, no errors).

**Downstream results** (current patient referral, 2027–40, medians across the 50 sets; exp 17 in brackets).

| | SOC | POC (98% specificity) |
|---|---|---|
| Infections averted | 2.6% (2.8%) | 5.9% (5.9%) |
| Notifications by women per year | 66 700 (96 200) | 52 800 (52 900) |
| Unwarranted share | 53.3% (57.8%) | 8.2% (8.2%) |
| Unwarranted per 100 infections averted | 35 (55) | 2.1 (2.1) |

Removing metronidazole-alone notification cuts SOC notifications by women by about 30% and barely changes infections
averted, so the SOC harm-benefit ratio falls from about one unwarranted notification per two infections averted to about one
per three (sensitivity range 17–54 per 100, was 25–84). Under SOC EPT, it is 25 per 100 (was 39). POC results are unchanged. The reach needed to avert 10% is 0.48 under SOC (was 0.45) and 0.22 under POC (was 0.23).

**Text changes.** Results paragraph on index cases no longer splits SOC unwarranted notifications by NG/CT vs metronidazole;
Discussion and cover letter 'one for every two' → 'one for every three' (sensitivity 'one for every six to one for every two');
Cape Town extrapolation 500/1800 → 300/1200 (0.9% and 3.3% of 35 700); Fig 2B category 'metronidazole only' relabelled
'treated for TV' (under POC it is a false-positive TV test).
