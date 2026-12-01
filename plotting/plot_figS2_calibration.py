"""Appendix figure S2: calibration fit of the retained parameter sets (experiment 14).

Same data as experiments/14_2026-12-01_larger_mix_and_match/plot_ensemble.py, without the
working title, the validation table (in the appendix text instead), and the
unfitted CT 25-30 panel. Writes figures/supplementary/figS2_calibration.{png,pdf,svg}, and a copy in the experiment's figures/.

    conda run -n stinotif4 python plotting/plot_figS2_calibration.py
"""
import importlib.util
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parent.parent
EXP = REPO / 'experiments' / '14_2026-12-01_larger_mix_and_match'
spec = importlib.util.spec_from_file_location('exp10', REPO / 'experiments' / '10_2026-11-25_v4_calibration' / 'run.py')
exp10 = sys.modules['exp10'] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exp10)
T = exp10.TARGETS

ts = pd.read_parquet(EXP / 'outputs' / 'timeseries.parquet')
m = pd.read_csv(EXP / 'outputs' / 'priors.csv').merge(pd.read_csv(EXP / 'outputs' / 'per_draw_means.csv'), on='draw_idx')
keep = pd.read_csv(EXP / 'outputs' / 'draws_used.csv').draw_idx.tolist()
sti = pd.read_csv(REPO / 'data' / 'zimbabwe_sti_data.csv')
hiv = pd.read_csv(REPO / 'data' / 'zimbabwe_hiv_calib.csv')
INK, ENV, BAND, STRONG = '#1f1f1f', '#d9d9d9', '#2a6fdb', '#1f4fa8'


def series(d, key):
    sub = ts[(ts.disease == d) & ts.year.between(1990, 2029)]
    if isinstance(key, list):  # weighted young-women series
        return sum(w * sub[sub.result_name == k].pivot(index='year', columns='draw_idx', values='value') for k, w in key)
    return sub[sub.result_name == key].pivot(index='year', columns='draw_idx', values='value')


PANELS = [
    ('HIV prevalence, 15–49 years (%)', 'hiv', 'prevalence_15_49', 100, ['hiv_prev_15_49'], None),
    ('HIV prevalence, all ages (%)', 'hiv', 'prevalence', 100, ['hiv_prev_2000s', 'hiv_prev_2010s'], (hiv, 'hiv_prevalence')),
    ('HIV new infections (thousands per year)', 'hiv', 'new_infections', 1e-3, ['hiv_inf_2000s', 'hiv_inf_2010s'], (hiv, 'hiv_new_infections')),
    ('HIV deaths (thousands per year)', 'hiv', 'new_deaths', 1e-3, ['hiv_deaths_2000s', 'hiv_deaths_2010s'], (hiv, 'hiv_new_deaths')),
    ('NG prevalence, adults (%)', 'ng', 'prevalence', 100, ['ng_prev'], (sti, 'ng_prevalence')),
    ('TV prevalence, adults (%)', 'tv', 'prevalence', 100, ['tv_prev'], (sti, 'tv_prevalence')),
    ('NG prevalence, women 18–24 years (%)', 'ng', exp10.YOUNG, 100, ['ng_prev_f_18_24_stich'], None),
    ('CT prevalence, women 18–24 years (%)', 'ct', exp10.YOUNG, 100, ['ct_prev_f_18_24_stich'], None),
    ('TV prevalence, women 18–24 years (%)', 'tv', exp10.YOUNG, 100, ['tv_prev_f_18_24_stich'], None),
    ('NG new infections (thousands per year)', 'ng', 'new_infections', 1e-3, ['ng_new_inf_per_yr'], (sti, 'ng_new_infections')),
    ('CT new infections (thousands per year)', 'ct', 'new_infections', 1e-3, ['ct_new_inf_per_yr'], (sti, 'ct_new_infections')),
    ('TV new infections (thousands per year)', 'tv', 'new_infections', 1e-3, ['tv_new_inf_per_yr'], (sti, 'tv_new_infections')),
]

from style import set_style  # noqa: E402
set_style(9)
fig, axes = plt.subplots(3, 4, figsize=(16, 10), constrained_layout=True)
for ax, (title, d, key, s, tgts, data) in zip(axes.flat, PANELS):
    wide = series(d, key) * s
    q = wide.quantile([0.05, 0.95], axis=1).T
    ax.fill_between(q.index, q[0.05], q[0.95], color=ENV, lw=0, label=f'All {wide.shape[1]} candidate sets, 5–95%')
    for di in keep:
        if di in wide:
            ax.plot(wide.index, wide[di], color=STRONG, lw=0.8, alpha=0.6)
    for t in tgts:
        (lo, hi), (_d, _k, win, _h) = T[t]
        ax.fill_between([win[0], win[1] + 0.99], lo * s, hi * s, color=BAND, alpha=0.3, lw=0)
    if data is not None:
        df, col = data
        ax.plot(df.time, df[col] * s, 'o', color=INK, ms=2.5, label='Data')
    top = np.nanmax(wide[[k for k in keep if k in wide]].values)
    ax.set_ylim(0, max(top, max([T[t][0][1] for t in tgts] or [0]) * s) * 1.2)
    ax.set_xlim(1990, 2029)
    ax.set_title(title, fontsize=11)
    ax.spines[['top', 'right']].set_visible(False)
axes.flat[0].plot([], [], color=STRONG, lw=1, label=f'Retained {len(keep)} sets (mean of 5 seeds)')
axes.flat[0].fill_between([], [], [], color=BAND, alpha=0.3, lw=0, label='Target band and window')
axes.flat[0].plot([], [], 'o', color=INK, ms=2.5, label='Data')
axes.flat[0].legend(fontsize=8, frameon=False, loc='lower center')
out = REPO / 'figures' / 'supplementary' / 'figS2_calibration'
for ext in ('png', 'pdf', 'svg'):
    fig.savefig(out.with_suffix(f'.{ext}'))
(EXP / 'figures').mkdir(exist_ok=True)
fig.savefig(EXP / 'figures' / 'fig_ensemble.png')
print('wrote', out.with_suffix('.png'))
