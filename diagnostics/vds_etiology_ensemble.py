"""Aetiology of women presenting with vaginal discharge, across the calibrated ensemble.

Runs every retained draw of the active calibration with the calibration's seeds
(draw_idx*1000 + k, k < N_SEEDS) under standard of care, with the VDSPresenters
analyzer, and pools presentations among women of all ages over WINDOW (default
2014-2016, the Zimbabwe STI Etiology Study period). All ages matches the
calibration target (PresenterEtiology counts every female care-seeker); VDSPresenters'
default 15-49 restriction gives a non-STI share about 5 points lower. For each draw, shares are
pooled over seeds; the output gives the median and range across draws.

    PYTHONPATH=. conda run -n stinotif4 python diagnostics/vds_etiology_ensemble.py

Writes results/vds_etiology_presenters_ensemble.csv (metric, median, lo, hi).
Env: N_SEEDS (5), WINDOW ("2014-2016"), N_AGENTS (10000), NCPUS (100).
"""
from __future__ import annotations

import os
os.environ.setdefault('OMP_NUM_THREADS', '1')

import sys
from pathlib import Path
import numpy as np
import pandas as pd
import sciris as sc

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / 'calibration' / 'artifacts' / 'scripts'
for p in (str(REPO), str(SCRIPTS)):
    sys.path.insert(0, p)
os.chdir(REPO)

from _pipeline import row_to_sim_pars, build_sim  # noqa
from analyzers import VDSPresenters                # noqa

DRAWS = REPO / 'experiments' / '14_2026-12-01_larger_mix_and_match' / 'outputs' / 'draws_used.csv'
OUT = REPO / 'results' / 'vds_etiology_presenters_ensemble.csv'
MARGINALS = VDSPresenters.MARGINALS
COMBOS = VDSPresenters.COMBOS
LO, HI = (int(x) for x in os.environ.get('WINDOW', '2014-2016').split('-'))


def run_one(task):
    sim = build_sim(seed=task['seed'], sim_pars=task['sim_pars'], stop=HI + 1,
                    n_agents=int(os.environ.get('N_AGENTS', 10_000)))
    sim.pars['analyzers'] = list(sim.pars['analyzers']) + [VDSPresenters(age_range=(0, 200))]
    sim.run()
    pr = sim.results['vds_presenters']
    yv = np.floor(np.array([float(t.years) for t in sim.t.timevec]) + 1e-9).astype(int)
    m = (yv >= LO) & (yv <= HI)
    keys = ['n_pres', 'none'] + [f'marg_{p}' for p in MARGINALS] + list(COMBOS)
    row = {k: float(np.nansum(np.asarray(pr[k].values)[m])) for k in keys}
    row.update(draw_idx=task['draw_idx'], seed=task['seed'])
    return row


def main():
    n_seeds = int(os.environ.get('N_SEEDS', 5))
    used = pd.read_csv(DRAWS)
    tasks = [dict(draw_idx=int(r['draw_idx']), seed=int(r['draw_idx']) * 1000 + k,
                  sim_pars=row_to_sim_pars(r.to_dict()))
             for _, r in used.iterrows() for k in range(n_seeds)]
    print(f'[vds-ens] {len(used)} draws x {n_seeds} seeds, window {LO}-{HI}', flush=True)
    T = sc.timer()
    rows = sc.parallelize(run_one, iterarg=tasks, ncpus=int(os.environ.get('NCPUS', 100)))
    T.toc('[vds-ens] sims')

    # Pool over seeds within each draw, then summarise across draws
    df = pd.DataFrame(rows).drop(columns='seed').groupby('draw_idx').sum()
    shares = df.drop(columns='n_pres').div(df['n_pres'], axis=0)
    shares['no_ngcttv'] = shares['bv_only'] + shares['none']
    shares['ngct'] = sum(shares[c] for c in COMBOS if 'ng' in c.split('_') or 'ct' in c.split('_'))
    summ = pd.DataFrame({'median': shares.median(), 'lo': shares.min(), 'hi': shares.max()})
    summ.index.name = 'metric'
    OUT.parent.mkdir(exist_ok=True)
    summ.to_csv(OUT)
    print(summ.loc[['no_ngcttv', 'ngct', 'bv_only', 'none'] + [f'marg_{p}' for p in MARGINALS]].round(3))
    print('wrote', OUT)


if __name__ == '__main__':
    main()
