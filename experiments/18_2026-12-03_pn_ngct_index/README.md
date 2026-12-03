# Exp 18 — exp 17's retained sets under the NG/CT-only PN index rule

**Question.** Under syndromic management, women treated with metronidazole alone (vaginitis, managed as BV/TV)
are not asked to notify partners (co-author review, 3 Dec). `interventions.make_pn_eligibility` now makes NG or CT
treatment the only PN trigger under syndromic management; under POC from 2027, metronidazole follows a positive TV
test and still triggers PN. Baseline PN runs throughout the calibration period, so this changes the calibrated
model. Do exp 17's 50 retained sets still meet every acceptance target?

**Run.** `setsid nohup bash experiments/18_2026-12-03_pn_ngct_index/chain.sh` (50 sets x 5 seeds to 2030, exp 17's
targets and seeds). Log `run.log`; done flag `chain.done`.

**Expectation.** Fewer PN-treated partners before 2027, so TV (and to a lesser extent NG/CT) prevalence rises
slightly. Exp 17's care cascade has PN curing about 5.6 of every 100 new TV infections in women, much of it from
metronidazole-only index cases.

**Success criteria.** If all (or nearly all) 50 sets stay acceptable, keep them and rerun the downstream scenarios
on them. If many fail, rerun exp 17's full chain under the new rule.
