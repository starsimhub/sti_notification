# Exp 15 — coverage check of the revised network (2 Dec 2026)

**Question.** With sexual debut fitted to DHS 2015 and short premarital low-risk partnerships before 25 (option 1),
can the prior reach STICH's young-women CT (16.1%, 18-24) together with a CT age shape that falls after the mid-20s and
an adult CT prevalence in the ballpark of IHME (about 2.6-2.9%, all adults) and the stisim_vddx_zim fit (women
20-24 7%, 25-29 13.5%, 30-34 10.5%, 35-49 8.4%)?

**Why.** Exps 11 and 14: CT rises with age in the model. Fitting CT to STICH alone leaves women 25-34 at about 30-37%
and women 15-49 at 23% in 2027-40, which drives the coinfection pattern in the paper (see docs/status_2026-12-02.md).

**Change (model.py, make_networks).** debut_f lognormal(19.1, 3.3), debut_m lognormal(21.0, 4.0) (DHS 2015: women 40%
by 18, 66% by 20, 82% by 22; men 24% by 18, 44% by 20). Low-risk stable partnerships: formed before 20, mean 2 years
(SD 1); at 20-24, 4 years (SD 2); from 25, lifelong as before. Medium and high risk unchanged.

**Run.** exp 10 machinery (priors, targets, scoring), 500 LHS draws x 1 seed to 2026, 10k agents, as exp 11:
`PYTHONPATH=. conda run -n stinotif4 python experiments/15_2026-12-02_network_debut_coverage/run.py`

**Compare with exp 11** (same draws, old network): CT 18-24 vs 25-30 ratio (exp 11: 0.51, 5-95% 0.29-0.62),
joint CT coverage, adult CT prevalence.
