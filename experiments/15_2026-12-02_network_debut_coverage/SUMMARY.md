# Exp 15 — summary

**Answer: no.** The option 1 network (DHS 2015 debut; low-risk stable partnerships formed before 20 last 2 years, at
20-24 4 years) barely changes CT's age shape. The model still can't reach STICH's young-women CT without CT far above
IHME/vddx levels in older women.

Same 500 LHS draws as exp 11, 1 seed, to 2026; CT means over 2015-25 (`outputs/timeseries.parquet`).

| | Exp 11 (old network) | Exp 15 (option 1) |
|---|---|---|
| CT ratio, women 18-24 (STICH window) : 25-30, median (5-95%) | 0.51 (0.27-0.62) | 0.54 (0.29-0.66) |
| Draws with STICH CT in band (13.7-18.5%) | 42 | 46 |
| Their CT `prevalence` (whole-population measure used for the IHME targets) | 9.2% (7.9-10.5) | 9.2% (7.8-11.0) |
| Draws with CT `prevalence` 2-8%: their STICH CT | 7.3% (3.2-12.7) | 8.3% (3.7-14.3) |

IHME CT prevalence on the same measure is 2.6-2.9%. Reaching STICH puts CT at about 3× IHME.

**Why** (with `results/network_age_profile.csv`, old network): CT in women whose only partner is stable falls with
age, which is right. The excess in older women is in women with non-stable partners (44-50% CT) or none (27-42%).
Adult women's turnover stays at about one new partner a year through 20-39, because risk group is fixed for life and
prop_f2 = 0.10 (10× the stisim default), with all of that group's partnerships casual or one-off. Young men are
largely shut out by the 6-7-year age gap (men 20-24: 22% with any partner).

**Next** (decision for Robyn): make higher-risk behaviour concentrated in youth (age-dependent risk group or turnover,
which needs a stisim change), reduce prop_f2, and/or narrow the age gaps for the young, then rerun this coverage check.
Option 1 can stay (it's DHS-consistent and harmless) but isn't the fix.
