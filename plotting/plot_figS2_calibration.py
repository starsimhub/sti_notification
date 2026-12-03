"""Appendix figure S2: the retained parameter sets (experiment 17), 3 x 3.

Rows 1-2: NG, CT, and TV prevalence and incidence (per 100 person-years at risk) by sex and age over 2015-25, median
and 5-95% range across the retained sets (results/age_sex_epi.csv, from diagnostics/age_sex_epi.py). Row 3: HIV
prevalence, new infections, and deaths from 2000, with the calibration target bands and data. Writes
figures/supplementary/figS2_calibration.{png,pdf,svg}. The full calibration diagnostic, with every target, is
experiments/17_2026-12-02_ct_adult_band/figures/fig_ensemble.png (plot_ensemble below, kept for that).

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
EXP = REPO / 'experiments' / '17_2026-12-02_ct_adult_band'
spec = importlib.util.spec_from_file_location('exp10', REPO / 'experiments' / '10_2026-11-25_v4_calibration' / 'run.py')
exp10 = sys.modules['exp10'] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exp10)
sys.path.insert(0, str(EXP))
import targets as t17  # noqa: E402
t17.patch_exp10(exp10)
T = exp10.TARGETS

ts = pd.read_parquet(EXP / 'outputs' / 'timeseries.parquet')
m = pd.read_csv(EXP / 'outputs' / 'priors.csv').merge(pd.read_csv(EXP / 'outputs' / 'per_draw_means.csv'), on='draw_idx')
keep = pd.read_csv(EXP / 'outputs' / 'draws_used.csv').draw_idx.tolist()
sti = pd.read_csv(REPO / 'data' / 'zimbabwe_sti_data.csv')
hiv = pd.read_csv(REPO / 'data' / 'zimbabwe_hiv_calib.csv')
ihme_ct = pd.read_csv(REPO / 'data' / 'zimbabwe_ihme_ct_prevalence.csv')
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
    ('CT prevalence, adults (%)', 'ct', 'prevalence', 100, ['ct_prev'], (ihme_ct, 'ct_prevalence')),
    ('TV prevalence, adults (%)', 'tv', 'prevalence', 100, ['tv_prev'], (sti, 'tv_prevalence')),
    ('NG prevalence, women 18–24 years (%)', 'ng', exp10.YOUNG, 100, ['ng_prev_f_18_24_stich'], None),
    ('CT prevalence, women 18–24 years (%)', 'ct', exp10.YOUNG, 100, ['ct_prev_f_18_24_stich'], None),
    ('TV prevalence, women 18–24 years (%)', 'tv', exp10.YOUNG, 100, ['tv_prev_f_18_24_stich'], None),
    ('NG new infections (thousands per year)', 'ng', 'new_infections', 1e-3, ['ng_new_inf_per_yr'], (sti, 'ng_new_infections')),
    ('CT new infections (thousands per year)', 'ct', 'new_infections', 1e-3, ['ct_new_inf_per_yr'], (sti, 'ct_new_infections')),
    ('TV new infections (thousands per year)', 'tv', 'new_infections', 1e-3, ['tv_new_inf_per_yr'], (sti, 'tv_new_infections')),
]

from style import set_style  # noqa: E402

F_COL, M_COL = '#ee7989', '#4682b4'
AGES = ['15_20', '20_25', '25_30', '30_35', '35_50', '50_65']
AGE_LAB = ['15–19', '20–24', '25–29', '30–34', '35–49', '50–64']
NAMES = {'ng': 'NG', 'ct': 'CT', 'tv': 'TV'}


def age_bars(ax, epi, d, col, scale, title):
    x = np.arange(len(AGES))
    for j, (sex, colr, lab) in enumerate((('f', F_COL, 'Women'), ('m', M_COL, 'Men'))):
        sub = epi[(epi.disease == d) & (epi.sex == sex)]
        q = sub.groupby('age')[col].quantile([0.05, 0.5, 0.95]).unstack().reindex(AGES) * scale
        ax.bar(x + (j - 0.5) * 0.4, q[0.5], 0.4, color=colr, label=lab)
        ax.errorbar(x + (j - 0.5) * 0.4, q[0.5], yerr=[q[0.5] - q[0.05], q[0.95] - q[0.5]], fmt='none',
                    ecolor=INK, elinewidth=0.8, capsize=2)
    ax.set_xticks(x, AGE_LAB)
    ax.set_ylim(bottom=0)
    ax.set_title(title, fontsize=11)
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='x', visible=False)


def hiv_panel(ax, title, d, key, s, tgts, data):
    wide = series(d, key) * s
    wide = wide[wide.index >= 2000]
    q = wide.quantile([0.05, 0.95], axis=1).T
    ax.fill_between(q.index, q[0.05], q[0.95], color=ENV, lw=0, label=f'All {wide.shape[1]} candidate sets, 5–95%')
    for di in keep:
        if di in wide:
            ax.plot(wide.index, wide[di], color=STRONG, lw=0.8, alpha=0.6)
    for t in tgts:
        (lo, hi), (_d, _k, win, _h) = T[t]
        ax.fill_between([win[0], win[1] + 0.99], lo * s, hi * s, color=BAND, alpha=0.3, lw=0)
    df, col = data
    df = df[df.time >= 2000]
    ax.plot(df.time, df[col] * s, 'o', color=INK, ms=2.5)
    top = np.nanmax(wide[[k for k in keep if k in wide]].values)
    ax.set_ylim(0, max(top, max(T[t][0][1] for t in tgts) * s) * 1.2)
    ax.set_xlim(2000, 2029)
    ax.set_title(title, fontsize=11)
    ax.spines[['top', 'right']].set_visible(False)


def plot_figS2():
    epi = pd.read_csv(REPO / 'results' / 'age_sex_epi.csv')
    set_style(9)
    fig, axes = plt.subplots(3, 3, figsize=(13, 10), constrained_layout=True)
    for c, d in enumerate(('ng', 'ct', 'tv')):
        age_bars(axes[0, c], epi, d, 'prevalence', 100, f'{NAMES[d]} prevalence, 2015–25 (%)')
        age_bars(axes[1, c], epi, d, 'incidence_100py', 1, f'{NAMES[d]} incidence, 2015–25 (per 100 person-years)')
    axes[0, 0].legend(frameon=False, fontsize=9, loc='upper left')
    for c, p in enumerate(PANELS[1:4]):  # HIV all ages, new infections, deaths
        hiv_panel(axes[2, c], *p)
    ax = axes[2, 0]
    ax.plot([], [], color=STRONG, lw=1, label=f'Retained {len(keep)} sets (mean of 5 seeds)')
    ax.fill_between([], [], [], color=BAND, alpha=0.3, lw=0, label='Target band and window')
    ax.plot([], [], 'o', color=INK, ms=2.5, label='Data')
    ax.legend(fontsize=8, frameon=False, loc='lower left')
    out = REPO / 'figures' / 'supplementary' / 'figS2_calibration'
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(out.with_suffix(f'.{ext}'))
    print('wrote', out.with_suffix('.png'))


def plot_ensemble():
    """Every calibration target against the retained and candidate sets (the experiment's diagnostic figure)."""
    set_style(9)
    fig, axes = plt.subplots(4, 4, figsize=(16, 13), constrained_layout=True)
    slots = list(axes[0]) + [axes[r, c] for r in (1, 2, 3) for c in range(3)]  # rows: HIV; adult prevalence; women 18-24; incidence
    for r in (1, 2, 3):
        axes[r, 3].axis('off')
    for ax, (title, d, key, s, tgts, data) in zip(slots, PANELS):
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
    (EXP / 'figures').mkdir(exist_ok=True)
    fig.savefig(EXP / 'figures' / 'fig_ensemble.png')
    print('wrote', EXP / 'figures' / 'fig_ensemble.png')


if __name__ == '__main__':
    plot_figS2()
    plot_ensemble()
