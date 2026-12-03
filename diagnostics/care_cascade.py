"""Care cascade for NG, CT, and TV in women under standard of care with current patient referral, 2027-40.

For each retained parameter set (run_scenarios.DRAWS_CSV) and seed (draw_idx*1000 + k, k < N_SEEDS, as in
run_scenarios.py), runs the SOC current-referral cell and sums, over 2027-40, women's new infections, new
symptomatic infections, care-seeking, and successful treatments, with the treatments split by the route that brought
the woman to treatment (analyzers.CureRoutes).
Per parameter set the steps are pooled over seeds and expressed per 100 new infections; the output gives the
median and range across parameter sets.

    PYTHONPATH=. conda run -n stinotif4 python diagnostics/care_cascade.py

Writes results/care_cascade.csv (disease, step, median, lo, hi). Env: N_SEEDS (5), NCPUS (150).
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import sciris as sc

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO), str(REPO / 'calibration' / 'artifacts' / 'scripts')]
os.chdir(REPO)
import run_scenarios as rs  # noqa: E402
from _pipeline import row_to_sim_pars  # noqa: E402
from analyzers import CureRoutes  # noqa: E402

STEPS = {'infected': 'new_infections_f', 'symptomatic': 'new_symptomatic_f', 'sought_care': 'new_care_seekers_f',
         'treated': 'new_treated_success_f'}
OUT = REPO / 'results' / 'care_cascade.csv'


def run_one(task):
    sim = rs.build_sim(task['cell'], task['seed'], row_to_sim_pars(task['row']))
    sim.pars['analyzers'] = list(sim.pars['analyzers'] or []) + [CureRoutes()]
    sim.run()
    yv = np.floor(np.array([float(t.years) for t in sim.t.timevec]) + 1e-9).astype(int)
    m = (yv >= rs.INTV_YEAR) & (yv <= rs.END_YEAR)
    out = dict(draw=int(task['row']['draw_idx']), seed=task['seed'])
    for d in ('ng', 'ct', 'tv'):
        res = sim.results[d]
        for step, key in STEPS.items():
            out[f'{d}_{step}'] = float(np.sum(np.asarray(res[key].values)[m]))
        for r in CureRoutes.ROUTES + ('other_discharge_symp',):
            out[f'{d}_cured_{r}'] = float(np.sum(np.asarray(sim.results.cure_routes[f'{r}_{d}_f'].values)[m]))
    return out


def main():
    cell = next(c for c in rs.build_pn_cells() if c['label'] == 'SOC_pn-current')
    rows = pd.read_csv(rs.DRAWS_CSV).head(int(os.environ.get('N_DRAWS', 10**6))).to_dict('records')
    n_seeds = int(os.environ.get('N_SEEDS', 5))
    tasks = [dict(cell=cell, row=r, seed=int(r['draw_idx']) * 1000 + k) for r in rows for k in range(n_seeds)]
    df = pd.DataFrame(sc.parallelize(run_one, tasks, ncpus=int(os.environ.get('NCPUS', 150))))
    per_draw = df.groupby('draw').sum(numeric_only=True)
    out = []
    for d in ('ng', 'ct', 'tv'):
        for step in list(STEPS) + [f'cured_{r}' for r in CureRoutes.ROUTES + ('other_discharge_symp',)]:
            v = 100 * per_draw[f'{d}_{step}'] / per_draw[f'{d}_infected']
            out.append(dict(disease=d, step=step, median=v.median(), lo=v.min(), hi=v.max()))
    pd.DataFrame(out).to_csv(OUT, index=False)
    print(pd.DataFrame(out).round(1).to_string(index=False))


if __name__ == '__main__':
    main()
