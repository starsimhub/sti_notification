"""Effect of blocking back-notification on the calibration-window fit (SOC, 2015-25)."""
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

rows = pd.read_csv('experiments/13_2026-11-25_nonsti_vds/outputs/draws_used.csv').head(10).to_dict('records')
tasks = [dict(row=r, seed=int(r['draw_idx']) * 1000 + k, block=b) for r in rows for k in range(2) for b in (False, True)]
df = pd.DataFrame(sc.parallelize(run, tasks, ncpus=len(tasks)))
print(df.groupby('block').mean(numeric_only=True).drop(columns='draw').round(3).to_string())
