"""Smoke test for the review changes: PN index categories, presumptive metronidazole under POC, SOC + X."""
import os, sys, importlib
os.environ.setdefault('OMP_NUM_THREADS', '1')
sys.path[:0] = ['.', 'calibration/artifacts/scripts']
import numpy as np, pandas as pd, sciris as sc

def run(task):
    os.environ['P_MTNZ_NEG'] = str(task['mtnz'])
    import run_scenarios as rs
    importlib.reload(rs)
    from _pipeline import row_to_sim_pars
    sim = rs.build_sim(task['cell'], task['seed'], row_to_sim_pars(task['row']))
    sim.run()
    yv = np.floor(np.array([float(t.years) for t in sim.t.timevec]) + 1e-9).astype(int)
    r = rs.extract(sim, task['cell'], task['row']['draw_idx'], 0, task['seed'])
    pn = sim.interventions.pn.results; m = yv >= 2027
    s = lambda k: float(np.asarray(pn[k].values)[m].sum())
    cats = sim.interventions.pn.INDEX_CATEGORIES
    out = dict(cell=task['cell']['label'], mtnz=task['mtnz'], draw=task['row']['draw_idx'],
               idx_cats=sum(s(f'new_index_{c}_{x}') for c in cats for x in 'fm'),
               idx_ngct_tx=s('new_index_total'), fp_old=s('new_index_no_sti'),
               fp_ngct_new=s('new_index_fp_ngct_f') + s('new_index_fp_ngct_m'),
               notified=s('new_notified'), notified_cats=sum(s(f'new_notified_by_{c}_{x}') for c in cats for x in 'fm'),
               fpshare_f=r['pn_new_index_no_sti_f'] / r['pn_new_index_total_f'],
               pres_prev=r['pres_ngct_care_f'] / r['pres_n_care_f'], pres_n=r['pres_n_care_f'],
               presumptive=float(np.asarray(sim.interventions.mtnz_presumptive.results['new_treated'].values)[m].sum()) if 'mtnz_presumptive' in sim.interventions else 0)
    for c in cats:
        out[f'notif_{c}'] = s(f'new_notified_by_{c}_f') + s(f'new_notified_by_{c}_m')
    return out

rows = pd.read_csv('experiments/13_2026-11-25_nonsti_vds/outputs/draws_used.csv').head(4).to_dict('records')
C = lambda lab, poc, c, p, b: dict(label=lab, poc=poc, care=c, pn=p, bp=b, spec=0.98 if poc else None)
cells = [(C('SOC', None, 'baseline', 'baseline', 'none'), 0), (C('SOC_c-high_p-high_b-high', None, 'high', 'high', 'high'), 0),
         (C('POC_alone', True, 'baseline', 'baseline', 'none'), 0), (C('POC_alone', True, 'baseline', 'baseline', 'none'), 0.8),
         (C('POC_c-high', True, 'high', 'baseline', 'none'), 0), (C('POC_c-high', True, 'high', 'baseline', 'none'), 0.8)]
tasks = [dict(cell=c, mtnz=mz, row=r, seed=int(r['draw_idx']) * 1000) for c, mz in cells for r in rows]
df = pd.DataFrame(sc.parallelize(run, tasks, ncpus=len(tasks)))
pd.set_option('display.width', 250)
print(df.groupby(['cell', 'mtnz'], sort=False).mean(numeric_only=True).drop(columns='draw').round(3).to_string())
df.to_csv('scratch/review_smoke.csv', index=False)
