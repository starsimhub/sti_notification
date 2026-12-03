# Exp 17 — recalibration with a whole-population CT band

**Date:** 2026-12-02 (downstream finished 23:12; summary 2026-12-03).

**Question.** Exp 16 ([SUMMARY](../16_2026-12-02_network_levers_coverage/SUMMARY.md)) found that CT in women 18-24 is
about 1.8 times whole-population CT whatever the network levers, so fitting STICH puts adult CT at 9-10%. Robyn chose
(2 Dec) a whole-population CT band of 2-8% as an acceptance target (tol 0), STICH CT in the goodness of fit only
(weight 1), and the option 1 network from exp 15. Does exp 14's mix-and-match chain give an acceptable ensemble
under those targets? See `README.md`.

**Result.**
- **Acceptance:** 443 of 2000 combinations (22%) met every acceptance criterion (exp 14: 582, 29%).
- **Retention:** the best 50 acceptable sets (2.5% of 2000) by goodness of fit, excluding CT incidence. Score
  0.007-0.048; worst target 0.82 band-widths from its band (exp 14: 0.48).
- **CT:** adult prevalence 7.2% (5.7-8.0), at the top of the band and still about 2.5 times IHME's 2.6-2.9%.
  STICH-window CT 13.2% (10.8-15.1), below STICH's 16.1% band (13.7-18.5) in most sets. This is the trade-off Robyn
  chose.

![The retained 50 sets against data and target bands, with the envelope of all 2000 combinations](figures/fig_ensemble.png)

## Observations

1. **Pools.** From the 3000 screen draws: HIV 82, NG 396, CT 709, TV 337 (exp 14: 159, 425, 593, 414). The HIV pool
   halved, as expected after option 1 raised prior predictive HIV.
2. **Why retention ranks acceptable sets only.** Exp 14 ranked all sustained sets, and its best 50 were all
   acceptable. Here the best-scoring sets sat just above the 8% CT ceiling: the first `retain.py` run failed its
   assertion that every kept set is acceptable. `retain.py` now ranks the 443 acceptable sets only. Re-running it on
   3 Dec gives a byte-identical `outputs/draws_used.csv`, and the local `run_retain.log` (not committed) now holds that clean run.
3. **Fit of the retained 50 (median, range).**

   | Target | Retained | Band |
   |---|---|---|
   | HIV 15-49, 2010-20 | 14.0% (12.4-15.7) | 11.5-15.5% |
   | NG adults | 1.2% (0.8-2.1) | 1.0-2.5% |
   | CT adults | 7.2% (5.7-8.0) | 2-8% |
   | TV adults | 11.8% (9.4-13.9) | 7-14% |
   | NG women 18-24 (STICH) | 3.4% (1.7-5.1) | 2.2-4.6% |
   | CT women 18-24 (STICH, GoF only) | 13.2% (10.8-15.1) | 13.7-18.5% |
   | TV women 18-24 (STICH) | 9.9% (7.0-12.3) | 7.6-11.5% |
   | No NG/CT/TV among VDS presenters | 53.0% (49.6-58.7) | 50.6-64.4% (data about 57%) |
   | NG new infections per year | 422 000 (177 000-654 000) | 200 000-450 000 |
   | CT new infections per year (not scored) | 1.18 M (0.93-1.34 M) | 200 000-450 000 |

   CT incidence stays about 2.6 times the top of the IHME band. TV incidence runs at or above the top of its band after 2020.
4. **CT age shape (women, `results/network_age_profile.csv`).** 15-19 2.8%, 20-24 17.3%, 25-29 25.9%, 30-34 23.0%,
   35-39 19.0%, 40-49 12.7%. Exp 14 (old network): 2.7, 22.0, 33.0, 29.1, 27.0, 21.5%. The peak is still at 25-29,
   as in the stisim_vddx_zim fit (2.0, 7.0, 13.5, 10.5, 8.4%), and the level is now about 2 times vddx rather than
   2.5. The older ages fell most. The share of women 15-19 who have debuted is 34%, against 22% before, from the option 1 debut distribution.
5. **Validation (not targeted).** STICH any STI in women 18-24: 21% (data 25%). NG or CT among VDS presenters: 32%
   (data about 33%). PROMISE any STI in pregnancy: 34% (data 27%).
6. **Downstream (`downstream.sh`).** PN scenarios ran 10 500/10 500 sims and sensitivity 6000/6000, with no errors.
   Partner notification averts more on exp 17 than on exp 14. Under syndromic management, current referral averts
   2.8% (2.2-3.3) against 2.1%, and EPT 15.4% against 11.5%. Under POC at 98% specificity, current referral averts
   5.9% against 4.9%. Unwarranted notifications per 100 averted fell under SOC from 66 to 55, and are unchanged under
   POC at about 2. Reaching 10% averted under POC needs 23% of stable partners (exp 14: 27%). Among VDS presenters,
   CT fell from 36% to 29%, so the share with NG or CT fell from 38% to 32%.

## Acceptance

Usable downstream: every retained set meets every acceptance target. The manuscript, appendix, figures and
`results/headlines_pn.md` are on this ensemble. Two misfits are accepted, and the manuscript states them: CT above
IHME, and STICH CT below its band.

## Next

- Structural: an age-dependent risk or partner-turnover change in stisim would let young-women CT reach STICH
  without raising adult CT. That would be a new experiment, and only if a reviewer pushes on the CT age shape.
