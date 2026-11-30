"""Smoke test for the PN design: EPT, past partners, reach sweep, back-notification fix."""
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ['P_MTNZ_NEG'] = '0.8'
sys.path[:0] = ['.', 'calibration/artifacts/scripts']
import numpy as np, pandas as pd, sciris as sc
import run_scenarios as rs
from _pipeline import row_to_sim_pars

KEEP = ['SOC_pn-none', 'SOC_pn-current', 'SOC_pn-ept', 'POC_pn-none', 'POC_pn-current', 'POC_pn-enhanced',
        'POC_pn-ept', 'POC_pn-ept_past', 'POC_pn-current_past', 'POC_pn-reach-0.9']

def run(task):
    sim = rs.build_sim(task['cell'], task['seed'], row_to_sim_pars(task['row']))
    sim.run()
    r = rs.extract(sim, task['cell'], task['row']['draw_idx'], 0, task['seed'])
    pn = sim.interventions.pn
    yv = np.floor(np.array([float(t.years) for t in sim.t.timevec]) + 1e-9).astype(int); m = yv >= 2027
    s = lambda k: float(np.asarray(pn.results[k].values)[m].sum())
    cats = pn.INDEX_CATEGORIES
    newinf = sum(r[f'{d}_new_inf'] for d in ('ng', 'ct', 'tv'))
    out = dict(cell=task['cell']['label'], draw=task['row']['draw_idx'], new_inf=newinf,
               notified=s('new_notified'), notified_prev=s('new_notified_previous'),
               notified_by_women=sum(s(f'new_notified_by_{c}_m') for c in cats),
               unwarranted_by_women=s('new_notified_by_fp_ngct_m') + s('new_notified_by_fp_mtnz_m'),
               attending=s('new_attending'), ept_given=float(np.sum(np.asarray(pn.ti_ept) >= 0)))
    return out

rows = pd.read_csv('experiments/13_2026-11-25_nonsti_vds/outputs/draws_used.csv').head(4).to_dict('records')
cells = [c for c in rs.build_pn_cells() if c['label'] in KEEP]
tasks = [dict(cell=c, row=r, seed=int(r['draw_idx']) * 1000) for c in cells for r in rows]
df = pd.DataFrame(sc.parallelize(run, tasks, ncpus=len(tasks)))
none = df[df.cell.str.endswith('pn-none')].assign(arm=lambda x: x.cell.str[:3]).set_index(['arm', 'draw']).new_inf
df['arm'] = df.cell.str[:3]
df['averted_pct'] = 100 * (1 - df.new_inf.values / none.loc[list(zip(df.arm, df.draw))].values)
pd.set_option('display.width', 250)
print(df.groupby('cell', sort=False).mean(numeric_only=True).drop(columns='draw').round(1).to_string())
df.to_csv('scratch/pn_smoke.csv', index=False)
