# Exp 14 — a larger mix-and-match calibration

**Question.** Exp 13's ensemble came from 200 combinations of per-pathogen fits, which were drawn from exp 11's
500-draw screen: 66 were acceptable, and the best 30 were kept. That is a small search to report. This experiment
scales up the same method, in two stages, on the current model (SimpleBV with `p_clear=1`, Starsim 4). It asks
whether a larger search gives a ensemble at least as good, and how many candidates it took.

**Plan.**
1. **Screen.** 3000 Latin-hypercube draws from the exp 10 priors, one seed each, to 2026. For each pathogen, the
   pool is the draws that sustain that infection and have all of its own targets within their acceptance tolerance
   (as in exp 12).
2. **Combinations.** 2000 combinations, sampling one pool member per pathogen (the network parameters travel with the
   HIV draw), each run at five seeds to 2030 with exp 10's scoring and acceptance, including the VDS presenter target
   (exp 13). Keep the 30 acceptable combinations with the lowest goodness-of-fit score.

About 3000 + 10 000 sims on 150 workers: roughly 25 min for the screen and 1·5–2 h for the combinations.

**Success criteria.** At least 30 acceptable combinations, with the retained 30 fitting at least as well as exp 13's
(goodness-of-fit score, and each target's band). If so, the scenarios and sensitivity analysis are rerun on the new
ensemble. If far fewer than 30 are acceptable, the pools are too loose, and the acceptance criteria or pool rule
need revisiting before rerunning anything.
