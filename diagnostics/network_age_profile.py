"""Sexual network and CT by age and sex, across the calibrated ensemble.

For each retained parameter set (one seed, draw_idx*1000), runs to 2023 under standard of care and records, by sex and
five-year age group over 2021-22: the share past sexual debut, with any current partner, and with a stable partner;
new partners over 2021 (from lifetime_partners); the mean age gap to current partners (women); and NG/CT/TV
prevalence. For women it also records CT prevalence by current partnership (none, stable only, any casual or one-off)
and, in stable couples, how often both partners have CT. Medians across parameter sets are printed and written to
results/network_age_profile.csv.

    PYTHONPATH=. conda run -n stinotif4 python diagnostics/network_age_profile.py

Env: NCPUS (50).
"""
from __future__ import annotations

import os
os.environ.setdefault('OMP_NUM_THREADS', '1')

import sys
from pathlib import Path
import numpy as np
import pandas as pd
import sciris as sc
import starsim as ss

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO), str(REPO / 'calibration' / 'artifacts' / 'scripts')]
os.chdir(REPO)
from _pipeline import row_to_sim_pars, build_sim  # noqa

DRAWS = REPO / 'experiments' / '14_2026-12-01_larger_mix_and_match' / 'outputs' / 'draws_used.csv'
OUT = REPO / 'results' / 'network_age_profile.csv'
BINS = [15, 20, 25, 30, 35, 40, 50]
P = ('ng', 'ct', 'tv')


class NetProfile(ss.Analyzer):
    def __init__(self):
        super().__init__(name='netprof')
        self.rows = []
        self.lt0 = None
        return

    def step(self):
        sim = self.sim
        y = float(sim.t.timevec[self.ti].years)
        net = sim.networks.structuredsexual
        ppl = sim.people
        if self.lt0 is None and y >= 2021:
            self.lt0 = np.asarray(net.lifetime_partners.raw).copy()
        if not (2021 <= y < 2023):
            return
        n = len(ppl.age.raw)
        age = np.asarray(ppl.age.raw)
        fem = np.asarray(ppl.female.raw, bool)
        alive = np.asarray(ppl.alive.raw, bool)
        debuted = age > np.asarray(net.debut.raw)
        inf = {p: np.asarray(sim.diseases[p].infected.raw, bool) for p in P}

        # Current partnerships from the edge list
        e = net.edges
        p1, p2 = np.asarray(e.p1), np.asarray(e.p2)
        et = np.asarray(e.edge_type)
        stable_id = net.edge_types['stable']
        anyp = np.zeros(n, bool); anyp[p1] = True; anyp[p2] = True
        stab = np.zeros(n, bool); stab[p1[et == stable_id]] = True; stab[p2[et == stable_id]] = True
        nonstab = np.zeros(n, bool); nonstab[p1[et != stable_id]] = True; nonstab[p2[et != stable_id]] = True
        # Age gap to partner (partner age minus own age), women's view, summed per woman
        gap_sum = np.zeros(n); gap_n = np.zeros(n)
        for a, b in ((p1, p2), (p2, p1)):
            m = fem[a] & ~fem[b]
            np.add.at(gap_sum, a[m], age[b[m]] - age[a[m]])
            np.add.at(gap_n, a[m], 1)
        # Stable couples: woman and man
        sm = et == stable_id
        sa, sb = p1[sm], p2[sm]
        w = np.where(fem[sa], sa, sb); m_ = np.where(fem[sa], sb, sa)
        new_yr = None
        if 2022 <= y < 2022 + 1/24:
            lt = np.asarray(net.lifetime_partners.raw)
            new_yr = lt - np.pad(self.lt0, (0, len(lt) - len(self.lt0)))  # People born since 2021 start at 0

        for sex, sx in (('f', fem), ('m', ~fem)):
            for lo, hi in zip(BINS[:-1], BINS[1:]):
                grp = alive & sx & (age >= lo) & (age < hi)
                r = dict(y=y, sex=sex, age=f'{lo}-{hi - 1}', n=grp.sum(), debuted=(grp & debuted).sum(),
                         any_partner=(grp & anyp).sum(), stable=(grp & stab).sum(),
                         gap_sum=gap_sum[grp].sum(), gap_n=gap_n[grp].sum())
                for p in P:
                    r[p] = (grp & inf[p]).sum()
                if new_yr is not None:
                    r['new_partners_2021'] = new_yr[grp].sum(); r['n_new'] = grp.sum()
                if sex == 'f':
                    ct = inf['ct']
                    for lab, mk in (('none', ~anyp), ('stable_only', stab & ~nonstab), ('any_nonstable', nonstab)):
                        r[f'n_{lab}'] = (grp & mk).sum(); r[f'ct_{lab}'] = (grp & mk & ct).sum()
                    wg = grp[w]
                    r['couples'] = wg.sum()
                    r['couples_w_ct'] = (wg & ct[w]).sum()
                    r['couples_m_ct'] = (wg & ct[m_]).sum()
                    r['couples_both_ct'] = (wg & ct[w] & ct[m_]).sum()
                self.rows.append(r)
        return


def run_one(task):
    sim = build_sim(seed=task['seed'], sim_pars=task['sim_pars'], stop=2023, n_agents=10_000)
    sim.pars['analyzers'] = list(sim.pars['analyzers']) + [NetProfile()]
    sim.run()
    df = pd.DataFrame(sim.analyzers['netprof'].rows).fillna(0).groupby(['sex', 'age']).sum(numeric_only=True)
    out = pd.DataFrame(index=df.index)
    out['debuted'] = df.debuted / df.n
    out['any_partner'] = df.any_partner / df.n
    out['stable'] = df.stable / df.n
    out['new_partners_2021'] = df.new_partners_2021 / df.n_new
    out['age_gap'] = df.gap_sum / df.gap_n
    for p in P:
        out[p] = df[p] / df.n
    for lab in ('none', 'stable_only', 'any_nonstable'):
        out[f'ct_{lab}'] = df[f'ct_{lab}'] / df[f'n_{lab}']
    out['p_w_ct_if_m_ct'] = df.couples_both_ct / df.couples_m_ct
    out['p_m_ct_if_w_ct'] = df.couples_both_ct / df.couples_w_ct
    out['draw'] = task['draw_idx']
    return out


def main():
    used = pd.read_csv(DRAWS)
    tasks = [dict(draw_idx=int(r['draw_idx']), seed=int(r['draw_idx']) * 1000, sim_pars=row_to_sim_pars(r.to_dict()))
             for _, r in used.iterrows()]
    res = pd.concat(sc.parallelize(run_one, iterarg=tasks, ncpus=int(os.environ.get('NCPUS', 50))))
    med = res.groupby(level=[0, 1]).median(numeric_only=True).drop(columns='draw')
    med.to_csv(OUT)
    pd.set_option('display.width', 250)
    print(med.round(3).to_string())


if __name__ == '__main__':
    main()
