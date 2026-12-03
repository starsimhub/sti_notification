# Exp 16 — summary

**Date:** 2026-12-02.

**Question.** Exp 15 ([SUMMARY](../15_2026-12-02_network_debut_coverage/SUMMARY.md)) found that the option 1 network doesn't
change CT's age shape. Do the next network levers help, on top of option 1: (A) prop_f2 0.10 → 0.02, (B) smaller age
gaps for women under 25, or (C) both? See `README.md` for the variant settings.

**Answer: no.** None of the three variants moves the relation between CT in young women and CT overall. Across all 200
draws in every variant, CT in women 18-24 (the STICH window) stays at about 1.7-1.9 times whole-population CT `prevalence`.
Draws that meet STICH (13.7-18.5%) therefore have whole-population CT of 9-10%. IHME has 2.6-2.9%. Meeting both would need
a ratio of about 6.

![CT in women 18-24 against whole-population CT, 2015-25 means, 200 draws per variant. Grey bands: STICH 18-24 (horizontal) and IHME all-adult (vertical).](figures/stich_vs_adult_ct.png)

Same first 200 LHS draws as exps 11 and 15, 1 seed, to 2026; CT means over 2015-25. Medians (5-95%) from `compare.txt`,
plus the ratio over draws with CT `prevalence` > 1%:

| | Exp 11 old | Exp 15 option 1 | A prop_f2 0.02 | B young gaps | C both |
|---|---|---|---|---|---|
| CT ratio 18-24 : 25-30 | 0.50 | 0.52 | 0.53 | 0.51 | 0.50 |
| CT ratio 18-24 : whole population | 1.77 (1.23-1.97) | 1.86 (1.42-2.09) | 1.84 (1.29-2.04) | 1.69 (1.17-1.95) | 1.68 (1.18-2.01) |
| Draws with STICH CT in band | 15 | 18 | 18 | 14 | 17 |
| Their whole-population CT | 9.2% | 9.1% | 9.4% | 10.0% | 9.6% |
| Their CT, women 25-30 | 33% | 32% | 33% | 32% | 31% |
| HIV prevalence 15-49, median | 21% | 31% | 31% | 28% | 28% |

## Observations

1. The points lie on one line in every panel (figure). The betas move draws along the line, and the network levers
   don't move the line itself. Variant B lowers the ratio slightly (1.69 vs 1.86), which is the wrong direction.
2. Cutting prop_f2 to 0.02 changes almost nothing for CT, NG, TV or HIV. Turnover in adult women therefore isn't coming
   mainly from the f2 group. Exp 15's network profile blamed f2. That diagnosis was probably wrong, or only part of the answer.
3. Smaller age gaps for the young (B) lower NG and TV in STICH-age women (NG median 9.5% → 7.5%, TV 9.7% → 6.5%) but
   leave CT's shape unchanged.
4. Option 1 raised HIV prevalence 15-49 a lot (median 21% → 31%). B/C pull it back slightly (28%). This is a prior
   predictive, so recalibration would absorb some of it, but it's a cost of option 1 that wasn't visible before.

## Acceptance

Blocks recalibration as planned. Within this network, the levers tried so far can't reconcile STICH 18-24 with an
all-adult CT level near IHME. The gap is about 3×, so tuning won't close it.

## Next (decision for Robyn)

- **Targets:** accept that STICH and IHME CT are inconsistent for this model. Either fit STICH and report all-adult CT
  of about 9% as a limitation, or fit an all-adult band (for example 2-8%) and let young women's CT fall below STICH
  (about 5-8%, close to the vddx fit's 20-24 level of 7%).
- **Structure:** a ratio of about 6 would need risk that is strongly concentrated in youth: age-dependent risk group
  or concurrency (a stisim change, upstream PR), or faster CT clearance in older women. Untested, and a bigger job.
- **Option 1:** keep it or revert it, given the rise in HIV.
