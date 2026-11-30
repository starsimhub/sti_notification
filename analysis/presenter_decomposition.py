"""Decompose the change in NG/CT prevalence among women presenting with discharge (care channel).

Presenter prevalence is p = I / (I + U): I = NG/CT-positive presenters, U = presenters without NG/CT.
Relative to POC alone, the change in p is split (two-factor Shapley, so the parts sum to the total) into
  * infected: the change in I (fewer infected women presenting, e.g. as STIs decline), and
  * case mix: the change in U (more or fewer women without NG/CT presenting, e.g. from demand generation).
Per draw (seed-averaged counts, 2027-40), then median and IQR across draws.

    python analysis/presenter_decomposition.py      # writes results/presenter_decomposition.csv
"""
from pathlib import Path
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
d = pd.read_csv(REPO / 'results' / 'scenarios.kavg.csv')
d = d[d.spec.round(3).eq(0.98) | d.cell.eq('SOC')].copy()
d['I'] = d.pres_ngct_care_f
d['U'] = d.pres_n_care_f - d.pres_ngct_care_f
ref = d[d.cell == 'POC_c-baseline_p-baseline_b-none'].set_index('draw')[['I', 'U']]
p = lambda i, u: i / (i + u)
rows = []
for cell, g in d.groupby('cell'):
    g = g.set_index('draw')
    I0, U0, I1, U1 = ref.I, ref.U, g.I, g.U
    total = p(I1, U1) - p(I0, U0)
    infected = 0.5 * ((p(I1, U0) - p(I0, U0)) + (p(I1, U1) - p(I0, U1)))
    casemix = total - infected
    rows.append(pd.DataFrame(dict(cell=cell, p_ref=p(I0, U0), p=p(I1, U1), total=total, infected=infected,
                                  casemix=casemix, I_ratio=I1 / I0, U_ratio=U1 / U0)))
r = pd.concat(rows)
summ = r.groupby('cell').quantile([0.25, 0.5, 0.75]).unstack()
summ.columns = [f'{a}_{ {0.25: "p25", 0.5: "med", 0.75: "p75"}[b]}' for a, b in summ.columns]
summ.to_csv(REPO / 'results' / 'presenter_decomposition.csv')
show = ['POC_c-high_p-baseline_b-none', 'POC_c-baseline_p-high_b-none', 'POC_c-baseline_p-baseline_b-high',
        'POC_c-moderate_p-moderate_b-moderate', 'POC_c-high_p-high_b-high', 'POC_c-baseline_p-high_b-high', 'SOC']
cols = ['p_med', 'total_med', 'infected_med', 'casemix_med', 'I_ratio_med', 'U_ratio_med']
print((summ.loc[show, cols] * [100, 100, 100, 100, 1, 1]).round(2).to_string())
