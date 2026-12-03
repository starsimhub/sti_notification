"""NG, CT, and TV prevalence and incidence by sex and age over 2015-25, across the calibrated ensemble (appendix figure S2).

Runs each retained parameter set with the calibration's five seeds (draw_idx*1000 + k) to 2026 under standard of care,
and from stisim's age-by-sex results takes, over 2015-25, the mean prevalence and the incidence per 100 person-years
at risk (new infections over susceptible person-time). Seeds are averaged within each set. Writes one row per
parameter set, sex, age group and pathogen to results/age_sex_epi.csv.

    PYTHONPATH=. conda run -n stinotif4 python diagnostics/age_sex_epi.py

Env: NCPUS (150).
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
from _pipeline import row_to_sim_pars, build_sim  # noqa: E402

DRAWS = REPO / 'experiments' / '18_2026-12-03_pn_ngct_index' / 'outputs' / 'draws_used.csv'
OUT = REPO / 'results' / 'age_sex_epi.csv'
AGES = ['15_20', '20_25', '25_30', '30_35', '35_50', '50_65']
P = ('ng', 'ct', 'tv')
N_SEEDS = 5
WIN = (2015, 2026)  # 2015-25 inclusive


def run_one(task):
    sim = build_sim(seed=task['seed'], sim_pars=task['sim_pars'], stop=WIN[1], n_agents=10_000)
    sim.run()
    years = np.array([float(t.years) for t in sim.t.timevec])
    w = (years >= WIN[0]) & (years < WIN[1])
    dt = float(sim.t.dt.years) if hasattr(sim.t.dt, 'years') else float(sim.t.dt)
    rows = []
    for p in P:
        res = sim.results[p]
        for sex in ('f', 'm'):
            for a in AGES:
                k = f'{sex}_{a}'
                prev = np.asarray(res[f'prevalence_{k}'])[w]
                inf = np.asarray(res[f'infected_{k}'])[w]
                new = np.asarray(res[f'new_infections_{k}'])[w]
                n = np.divide(inf, prev, out=np.zeros_like(prev, dtype=float), where=prev > 0)
                sus_py = ((n - inf) * dt).sum()
                rows.append(dict(draw=task['draw_idx'], seed=task['seed'], disease=p, sex=sex, age=a,
                                 prevalence=prev.mean(), incidence_100py=100 * new.sum() / sus_py if sus_py > 0 else np.nan))
    return pd.DataFrame(rows)


def main():
    used = pd.read_csv(DRAWS)
    tasks = [dict(draw_idx=int(r['draw_idx']), seed=int(r['draw_idx']) * 1000 + k, sim_pars=row_to_sim_pars(r.to_dict()))
             for _, r in used.iterrows() for k in range(N_SEEDS)]
    res = pd.concat(sc.parallelize(run_one, iterarg=tasks, ncpus=int(os.environ.get('NCPUS', 150))))
    per_draw = res.groupby(['draw', 'disease', 'sex', 'age'], as_index=False)[['prevalence', 'incidence_100py']].mean()
    per_draw.to_csv(OUT, index=False)
    med = per_draw.groupby(['disease', 'sex', 'age'])[['prevalence', 'incidence_100py']].median()
    print(med.round(4).to_string())


if __name__ == '__main__':
    main()
