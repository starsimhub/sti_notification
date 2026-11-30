"""Benefit and harm of partner notification (PN) strategies under SOC and POC (DESIGN=pn run).

Reads results/scenarios_pn.kavg.csv (seed-averaged, per draw; outcomes summed over 2027-40 and
scaled to the population) and writes:
  results/pn_strategies.csv   per arm x strategy: median (IQR) across draws of
                              - infections averted (NG + CT + TV) relative to no PN, %
                              - notifications by women (male partners notified by female index cases) per year
                              - unwarranted notifications by women per year: by an index case with no STI at
                                treatment (index categories fp_ngct and fp_mtnz in pn.py)
                              - unwarranted share, and unwarranted notifications per 100 infections averted
  results/pn_thresholds.csv   reach of current stable partners needed to avert 5% and 10% of infections
  figures/fig_pn_reach.{png,pdf,svg}
                              infections averted and unwarranted notifications against reach, with the
                              named strategies marked

    python analysis/pn_harms.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parents[1]
RES, FIG = REPO / 'results', REPO / 'figures'
YEARS = 14  # 2027-40
CATS = ('ngct', 'tv', 'fp_ngct', 'fp_mtnz')
UNWARRANTED = ('fp_ngct', 'fp_mtnz')
# Stable male partner of a female index, end to end (notify x attend), for placing named strategies on the curve
NAMED_REACH = {'current': 0.10, 'ipsaz': 0.25, 'enhanced': 0.10, 'ept': 0.675}
NAMED_LABEL = {'none': 'No PN', 'current': 'Patient referral (current)', 'ipsaz': 'Patient referral, IPSAZ-like',
               'enhanced': 'Enhanced counselling', 'ept': 'EPT (hypothetical)',
               'current_past': 'Patient referral + past partners', 'ept_past': 'EPT + past partners'}


def load():
    d = pd.read_csv(RES / 'scenarios_pn.kavg.csv')
    d['arm'] = np.where(d.cell.str.startswith('SOC'), 'SOC', 'POC')
    d['spec'] = d.spec.round(4)
    d['new_inf'] = d.ng_new_inf + d.ct_new_inf + d.tv_new_inf
    d['by_women'] = sum(d[f'pn_new_notified_by_{c}_m'] for c in CATS)
    d['unwarranted_by_women'] = sum(d[f'pn_new_notified_by_{c}_m'] for c in UNWARRANTED)
    d['unwarranted_all'] = sum(d[f'pn_new_notified_by_{c}_{s}'] for c in UNWARRANTED for s in 'fm')
    # Reference: no PN in the same arm (POC at the base specificity, also for the specificity sweep)
    base = d[d.pn == 'none'].set_index(['arm', 'draw']).new_inf
    soc_base = d[(d.arm == 'SOC') & (d.pn == 'none')].set_index('draw').new_inf
    ref = base.reindex(list(zip(d.arm, d.draw))).values
    d['averted'] = ref - d.new_inf.values
    d['averted_pct'] = 100 * d.averted / ref
    d['averted_vs_soc_none_pct'] = 100 * (1 - d.new_inf / soc_base.reindex(d.draw).values)
    d['unwarranted_share'] = 100 * d.unwarranted_by_women / d.by_women
    d['unwarranted_per_100_averted'] = 100 * d.unwarranted_all / d.averted.where(d.averted > 0)
    return d


def q(s):
    return pd.Series({'med': s.median(), 'p25': s.quantile(0.25), 'p75': s.quantile(0.75)})


def main():
    d = load()
    base_spec = d[(d.arm == 'SOC') | (d.spec == 0.98)]
    out = []
    for (arm, pn), g in base_spec.groupby(['arm', 'pn'], sort=False):
        row = dict(arm=arm, strategy=pn)
        for col, scale in (('averted_pct', 1), ('by_women', 1 / YEARS), ('unwarranted_by_women', 1 / YEARS),
                           ('unwarranted_share', 1), ('unwarranted_per_100_averted', 1), ('averted_vs_soc_none_pct', 1)):
            for k, v in q(g[col] * scale).items():
                row[f'{col}_{k}'] = v
        out.append(row)
    t = pd.DataFrame(out)
    t.to_csv(RES / 'pn_strategies.csv', index=False)
    named = t[~t.strategy.str.startswith('reach')]
    cols = ['arm', 'strategy', 'averted_pct_med', 'by_women_med', 'unwarranted_by_women_med',
            'unwarranted_share_med', 'unwarranted_per_100_averted_med']
    print(named[cols].round(1).to_string(index=False))

    # Reach needed to avert 5% and 10% of infections (linear interpolation of medians)
    rows = []
    for arm in ('SOC', 'POC'):
        s = t[(t.arm == arm) & (t.strategy.str.startswith('reach') | (t.strategy == 'none'))].copy()
        s['reach'] = s.strategy.map(lambda x: 0.0 if x == 'none' else float(x.split('-')[1]))
        s = s.sort_values('reach')
        for target in (5, 10):
            r = np.interp(target, s.averted_pct_med, s.reach) if s.averted_pct_med.max() >= target else np.nan
            u = np.interp(r, s.reach, s.unwarranted_by_women_med) if np.isfinite(r) else np.nan
            rows.append(dict(arm=arm, averted_target_pct=target, reach_needed=r, unwarranted_by_women_per_year=u))
    th = pd.DataFrame(rows)
    th.to_csv(RES / 'pn_thresholds.csv', index=False)
    print(th.round(3).to_string(index=False))

    # Figure: benefit and harm against reach
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    colors = {'SOC': '#7a7a7a', 'POC': '#e07b2a'}
    for arm in ('SOC', 'POC'):
        s = t[(t.arm == arm) & (t.strategy.str.startswith('reach') | (t.strategy == 'none'))].copy()
        s['reach'] = s.strategy.map(lambda x: 0.0 if x == 'none' else float(x.split('-')[1]))
        s = s.sort_values('reach')
        for ax, col in zip(axes, ('averted_pct', 'unwarranted_by_women')):
            div = 1e3 if col == 'unwarranted_by_women' else 1
            ax.plot(s.reach, s[f'{col}_med'] / div, color=colors[arm], label=arm, lw=1.8)
            ax.fill_between(s.reach, s[f'{col}_p25'] / div, s[f'{col}_p75'] / div, color=colors[arm], alpha=0.2, lw=0)
            for strat, r in NAMED_REACH.items():
                v = t[(t.arm == arm) & (t.strategy == strat)][f'{col}_med']
                if len(v):
                    ax.plot(r, v.iloc[0] / div, 'o', color=colors[arm], ms=5, mec='white')
                    if arm == 'POC':
                        ax.annotate(NAMED_LABEL[strat], (r, v.iloc[0] / div), fontsize=7, xytext=(4, 4), textcoords='offset points')
    axes[0].set_ylabel('Infections averted vs no PN, 2027–40 (%)')
    axes[1].set_ylabel('Unwarranted notifications by women\n(thousands per year)')
    for ax in axes:
        ax.set_xlabel('Share of current stable partners reached (notified and treated)')
        ax.spines[['top', 'right']].set_visible(False)
        ax.set_xlim(0, 0.92)
        ax.set_ylim(bottom=0)
    axes[0].legend(frameon=False)
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(FIG / f'fig_pn_reach.{ext}', dpi=200)
    print('wrote', FIG / 'fig_pn_reach.png')


if __name__ == '__main__':
    main()
