"""How much of each pathogen's adult prevalence its own parameters explain, across exp 17's 3000 screening draws (appendix 2.2).

Cross-validated (5-fold) R-squared of a cubic polynomial regression (all terms to degree 3, standardised inputs) of
each prevalence target on that pathogen's own parameters, and on those plus the three network parameters. Draws
where the infection died out (prevalence <= 0.1%) are excluded.

    conda run -n stinotif4 python diagnostics/screen_r2.py
"""
import itertools
from pathlib import Path
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parents[1] / 'experiments' / '17_2026-12-02_ct_adult_band' / 'outputs' / 'screen'
NET = ['structuredsexual.prop_f0', 'structuredsexual.m2_conc', 'structuredsexual.dur_sw']
OWN = {'hiv_prev_2010s': ['hiv.beta_m2f', 'hiv.rel_init_prev', 'log_hiv.rel_death'],
       'ng_prev': ['log_ng.beta_m2f', 'log_ng.dur_asymp2clear'], 'ct_prev': ['log_ct.beta_m2f'], 'tv_prev': ['log_tv.beta_m2f']}


def design(X, deg=3):
    X = (X - X.mean(0)) / X.std(0)
    cols = [np.ones(len(X))]
    for k in range(1, deg + 1):
        for c in itertools.combinations_with_replacement(range(X.shape[1]), k):
            cols.append(np.prod(X[:, c], axis=1))
    return np.column_stack(cols)


def cv_r2(X, y, k=5):
    A = design(X)
    idx = np.random.default_rng(0).permutation(len(y))
    sse = 0.0
    for te in np.array_split(idx, k):
        tr = np.setdiff1d(idx, te)
        b = np.linalg.lstsq(A[tr], y[tr], rcond=None)[0]
        sse += ((y[te] - A[te] @ b) ** 2).sum()
    return 1 - sse / ((y - y.mean()) ** 2).sum()


x = pd.read_csv(D / 'priors.csv').merge(pd.read_csv(D / 'per_draw_means.csv'), on='draw_idx')
for y, own in OWN.items():
    s = x[x[y] > 0.001].dropna(subset=[y] + own + NET)
    a, b = cv_r2(s[own].values, s[y].values), cv_r2(s[own + NET].values, s[y].values)
    print(f'{y:15s} n={len(s)}  own R2 {a:.3f}  with network {b:.3f}  gain {b - a:+.3f}')
