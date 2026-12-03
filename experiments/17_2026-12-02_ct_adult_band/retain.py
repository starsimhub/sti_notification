"""Exp 17 retention (exp 14's rule, with the targets in targets.py, ranking acceptable sets only): the best 2.5% of the 2000 combinations by goodness of fit, excluding CT incidence.

CT incidence (IHME) is about four band-widths from every combination and is not an acceptance target; in exp 10's
score it carried about two-thirds of the total, so ranking by that score selected the lowest CT incidence rather than
the best fit to the other 15 targets. This ranks by the same weighted mean band distance over the other targets, and
keeps the best 2.5% (50 sets), all of which meet exp 10's acceptance criteria. Writes outputs/draws_used.csv (the
exp 10 ranking is kept as outputs/draws_used_exp10_score.csv).

    conda run -n stinotif4 python experiments/17_2026-12-02_ct_adult_band/retain.py
"""
import importlib.util
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
SHARE = 0.025
spec = importlib.util.spec_from_file_location('exp10', HERE.parent / '10_2026-11-25_v4_calibration' / 'run.py')
exp10 = sys.modules['exp10'] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exp10)
sys.path.insert(0, str(HERE))
import targets as t17  # noqa: E402
t17.patch_exp10(exp10)

out = HERE / 'outputs'
per_draw = pd.read_csv(out / 'per_draw_means.csv').set_index('draw_idx')
targets = [t for t in exp10.TARGETS if t != 'ct_new_inf_per_yr']
w = pd.Series({t: exp10.WEIGHTS.get(t, 1.0) for t in targets})
per_draw['score'] = sum(w[t] * per_draw[f'dist_{t}'] for t in targets) / w.sum()
per_draw['max_dist'] = per_draw[[f'dist_{t}' for t in targets]].max(axis=1)
eligible = per_draw[per_draw.acceptable]  # exp 14 ranked all sustained sets; here the best-scoring ones sit just above the CT band
n_keep = round(SHARE * len(per_draw))
keep = eligible.nsmallest(n_keep, 'score')
assert keep.acceptable.all(), 'a retained set fails the acceptance criteria'

if not (out / 'draws_used_exp10_score.csv').exists():
    (out / 'draws_used.csv').rename(out / 'draws_used_exp10_score.csv')
priors = pd.read_csv(out / 'priors.csv')
used = priors.merge(keep[['score', 'max_dist']].reset_index(), on='draw_idx').sort_values('score')
used['retention_rank'] = range(1, len(used) + 1)
used.to_csv(out / 'draws_used.csv', index=False)
print(f'{len(per_draw)} combinations, {int(per_draw.acceptable.sum())} acceptable; kept {len(used)} '
      f'(score {used.score.min():.3f}-{used.score.max():.3f}; worst target {used.max_dist.max():.2f} band-widths)')
