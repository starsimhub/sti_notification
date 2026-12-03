"""Coinfection among women 15-49, 2027-40 (SOC, one seed per retained parameter set): the share of women with each
infection who also have another (any of NG/CT/TV/BV, or another STI), against the share expected if infections were
independent (the population prevalence of the others). Writes results/coinfection.csv (medians over parameter sets).

    PYTHONPATH=. NCPUS=150 conda run -n stinotif4 python diagnostics/coinfection.py
"""
import os, sys
os.environ.setdefault('OMP_NUM_THREADS','1')
from pathlib import Path
import numpy as np, pandas as pd, starsim as ss, sciris as sc
REPO = Path.home()/'sti_notification'
sys.path[:0] = [str(REPO), str(REPO/'calibration'/'artifacts'/'scripts')]
os.chdir(REPO)
from _pipeline import row_to_sim_pars, build_sim
P = ('ng','ct','tv','bv')

class Co(ss.Analyzer):
    def __init__(self): super().__init__(name='co'); self.acc=[]
    def step(self):
        sim=self.sim; y=float(sim.t.timevec[self.ti].years)
        if not (2027 <= y < 2041): return
        ppl=sim.people; d=sim.diseases
        w = np.asarray((ppl.female & (ppl.age>=15) & (ppl.age<50)).values, bool) & np.asarray(ppl.alive.values,bool)
        inf = {p: np.asarray(d[p].infected.values,bool)[w] for p in P}
        new = {p: np.isin(np.asarray(ppl.uid.values)[w], (d[p].infection.uids if hasattr(d[p],'infection') else d[p].onset.uids)) for p in P}
        self.acc.append(dict(n=w.sum(), inf=inf, new=new))

def run(task):
    sim = build_sim(seed=task['seed'], sim_pars=task['sp'], stop=2041, n_agents=10_000)
    sim.pars['analyzers'] = list(sim.pars['analyzers']) + [Co()]
    sim.run()
    out = {}
    acc = sim.analyzers['co'].acc
    for p in P:
        others = [q for q in P if q!=p]; ostis=[q for q in ('ng','ct','tv') if q!=p]
        # prevalent: women-steps infected with p
        np_ = sum(a['inf'][p].sum() for a in acc)
        co_any = sum((a['inf'][p] & np.logical_or.reduce([a['inf'][q] for q in others])).sum() for a in acc)
        co_sti = sum((a['inf'][p] & np.logical_or.reduce([a['inf'][q] for q in ostis])).sum() for a in acc)
        # independence: mean over steps of P(any other) in the population
        ind_any = np.mean([np.logical_or.reduce([a['inf'][q] for q in others]).mean() for a in acc])
        ind_sti = np.mean([np.logical_or.reduce([a['inf'][q] for q in ostis]).mean() for a in acc])
        prev = np.mean([a['inf'][p].mean() for a in acc])
        out[p] = dict(prev=prev, co_any=co_any/np_, indep_any=ind_any, co_sti=co_sti/np_, indep_sti=ind_sti)
    return pd.DataFrame(out).T.assign(draw=task['draw'])

import run_scenarios as rs  # noqa: E402
used = pd.read_csv(rs.DRAWS_CSV)
tasks = [dict(draw=int(r['draw_idx']), seed=int(r['draw_idx'])*1000, sp=row_to_sim_pars(r.to_dict())) for _,r in used.iterrows()]
res = pd.concat(sc.parallelize(run, iterarg=tasks, ncpus=int(os.environ.get('NCPUS', 50))))
res.index.name='inf'
pd.set_option('display.width',200)
med = res.groupby(level=0).median().drop(columns='draw')
med.round(4).to_csv(REPO/'results'/'coinfection.csv')
print(med.round(3))
