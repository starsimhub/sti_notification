# Exp 16 — network levers for CT's age shape (coverage check, 2 Dec 2026)

**Question.** On top of exp 15's option 1 network (in model.py), which levers make CT fall after the mid-20s, so that
STICH's young-women CT (16.1%) can coexist with a CT level near IHME (2.6-2.9%) and the stisim_vddx_zim fit?

**Variants** (fixed for every draw; the exp 10 priors otherwise, first 200 LHS draws x 1 seed to 2026):
- `A_prop_f2`: prop_f2 0.10 → 0.02 (fewer lifelong core-group women; FSW are separate and unchanged)
- `B_young_gaps`: smaller desired age gaps for women under 25: teens (3,2)/(3,2)/(3,1), young (4,3)/(4,3)/(4,2) by
  risk group (were (7,3)/(6,3)/(5,1) and (8,3)/(7,3)/(5,2)); adult unchanged
- `C_both`: A + B

**Run.** `bash experiments/16_2026-12-02_network_levers_coverage/chain.sh` (detached). Logs `run_<variant>.log`,
outputs `outputs_<variant>/`, comparison `compare.txt` (from `compare.py`, also covering exps 11 and 15 on the same
200 draws).

**Not tested here:** age-dependent risk group or turnover (needs a stisim change). Caveat: these are prior-predictive
checks with betas spanning their priors, so they show what's reachable, not the fitted result.
