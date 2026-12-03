"""Effect of not notifying back the referring index case, on notifications and STI prevalence in 2015-25 (SOC; exp 17 sets, 2 seeds each; appendix 2.1).

    PYTHONPATH=. conda run -n stinotif4 python diagnostics/back_notification_check.py
"""
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '1')
sys.path[:0] = ['.', 'calibration/artifacts/scripts']
import numpy as np, pandas as pd, sciris as sc
from _pipeline import row_to_sim_pars, build_sim

def run(t):
    sim = build_sim(seed=t['seed'], sim_pars=row_to_sim_pars(t['row']), stop=2026)
    sim.init(); sim.interventions.pn.block_back_notification = t['block']
    sim.run()
    yv = np.floor(np.array([float(x.years) for x in sim.t.timevec]) + 1e-9).astype(int); m = (yv >= 2015) & (yv <= 2025)
    out = dict(block=t['block'], draw=t['row']['draw_idx'], notified=float(np.asarray(sim.interventions.pn.results.new_notified.values)[m].sum()))
    for d in ('ng', 'ct', 'tv', 'hiv'):
        out[f'{d}_prev'] = 100 * float(np.mean(np.asarray(sim.results[d].prevalence.values)[m]))
    return out

rows = pd.read_csv('experiments/17_2026-12-02_ct_adult_band/outputs/draws_used.csv').to_dict('records')
tasks = [dict(row=r, seed=int(r['draw_idx']) * 1000 + k, block=b) for r in rows for k in range(2) for b in (False, True)]
df = pd.DataFrame(sc.parallelize(run, tasks, ncpus=150))
print(df.groupby('block').mean(numeric_only=True).drop(columns='draw').round(3).to_string())
w = df.groupby(['draw', 'block']).mean(numeric_only=True).unstack('block')
print('notifications change %:', (100 * (w['notified'][True] / w['notified'][False] - 1)).describe().round(2).to_dict())
for d in ('ng', 'ct', 'tv', 'hiv'):
    print(d, 'prev change (pp):', (w[f'{d}_prev'][True] - w[f'{d}_prev'][False]).abs().describe().round(4).to_dict())
