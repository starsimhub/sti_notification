"""CT age shape and levels, with HIV/NG/TV coverage, for exps 11, 15 and 16's variants (first 200 draws for comparability)."""
from pathlib import Path
import pandas as pd
EXP = Path(__file__).resolve().parents[1]
RUNS = {'exp11 old network': EXP / '11_2026-11-25_v4_coverage/outputs',
        'exp15 option 1': EXP / '15_2026-12-02_network_debut_coverage/outputs'}
for v in ('A_prop_f2', 'B_young_gaps', 'C_both'):
    RUNS[f'exp16 {v}'] = EXP / f'16_2026-12-02_network_levers_coverage/outputs_{v}'
q = lambda s: f'{s.quantile(.05):.3f} / {s.median():.3f} / {s.quantile(.95):.3f}' if len(s) else '-'
for name, d in RUNS.items():
    if not (d / 'timeseries.parquet').exists():
        print('==', name, 'missing'); continue
    t = pd.read_parquet(d / 'timeseries.parquet')
    t = t[t.draw_idx < 200]
    ct = t[(t.disease == 'ct') & t.year.between(2015, 2025)].pivot_table(index='draw_idx', columns='result_name', values='value')
    p = pd.read_csv(d / 'per_draw_means.csv').set_index('draw_idx')
    p = p[p.index < 200]
    w = ct.join(p, how='inner')
    print(f'== {name} (n={len(w)})')
    for k in ['prevalence_f_15_20', 'prevalence_f_20_25', 'ct_prev_f_18_24_stich', 'prevalence_f_25_30', 'prevalence']:
        print(f'  CT {k:24s}', q(w[k]))
    print('  CT ratio 18-24/25-30       ', q(w.ct_prev_f_18_24_stich / w.prevalence_f_25_30))
    m = w.ct_prev_f_18_24_stich.between(0.137, 0.185)
    print(f'  STICH CT in band: {m.sum()} | their CT prevalence {q(w.prevalence[m])} | their f25-30 {q(w.prevalence_f_25_30[m])}')
    for k in ['ng_prev', 'tv_prev', 'ng_prev_f_18_24_stich', 'tv_prev_f_18_24_stich', 'nonsti_share_vds_f']:
        if k in w: print(f'  {k:28s}', q(w[k]))
    hiv = [c for c in p.columns if c.startswith('hiv') and not c.startswith('dist')][:3]
    for k in hiv: print(f'  {k:28s}', q(w[k]))
