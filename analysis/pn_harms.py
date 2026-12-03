"""Benefits and harms of partner notification (PN) strategies under SOC and POC (DESIGN=pn runs).

Reads results/scenarios_pn.kavg.csv (including the WHO target-product-profile specificity cells):
seed-averaged per draw, outcomes summed over 2027-40 and scaled to the
population. Uncertainty is the median and 95% uncertainty interval (2.5th-97.5th percentiles) across the
calibrated parameter sets.

Definitions (index categories from pn.py):
  * infections averted: NG + CT + TV infections relative to no PN in the same arm (POC: at 98% specificity)
  * notifications by women: male partners notified by female index cases (the network is heterosexual)
  * unwarranted notification: by an index case with no STI at the time of the treatment that triggered PN
    (categories fp_ngct and fp_mtnz)

Writes:
  results/pn_strategies.csv, results/pn_specificity.csv, results/pn_thresholds.csv
  results/headlines_pn.md     every number quoted in the manuscript, formatted
  figures/fig3_pn_benefit_harm.{png,pdf,svg}  (A) benefit against reach, with the named strategies; (B) benefit vs harm
  figures/supplementary/figS3_pn_reach.{png,pdf,svg}  benefit and harm against reach

    python analysis/pn_harms.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'plotting'))
from style import set_style  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
RES, FIG = REPO / 'results', REPO / 'figures'
YEARS = 14  # 2027-40
CATS = ('ngct', 'tv', 'fp_ngct', 'fp_mtnz')
UNWARRANTED = ('fp_ngct', 'fp_mtnz')
NAMED = ['current', 'enhanced', 'ipsaz', 'current_past', 'ept', 'ept_past']
LABEL = {'none': 'No PN', 'current': 'Patient referral (current)', 'ipsaz': 'Patient referral, IPSAZ-like',
         'enhanced': 'Enhanced counselling', 'ept': 'EPT', 'current_past': 'Patient referral + past partners',
         'ept_past': 'EPT + past partners'}
COLORS = {'SOC': '#6f6f6f', 'POC': '#d9661f'}
ARM_LABEL = {'SOC': 'Syndromic management', 'POC': 'Point-of-care testing'}
MUTED_INK = '#3d434a'
STRATEGY_REACH = {'current': 0.10, 'enhanced': 0.10, 'ipsaz': 0.25, 'ept': 0.675}  # Stable male partner of a female index case (table 1)
REACH_LABEL_OFFSET = {'current': (7, -6, 'left'), 'enhanced': (7, 1, 'left'), 'ipsaz': (7, -2, 'left'), 'ept': (7, -2, 'left')}
LABEL_OFFSET = {  # (dx, dy, ha) in points, so the labels of nearby strategies don't overlap
    'SOC': {'current': (4, -12, 'left'), 'enhanced': (17, -4, 'left'), 'current_past': (6, 5, 'left')},
    'POC': {'current': (-6, -10, 'right'), 'enhanced': (6, -11, 'left'), 'current_past': (2, 8, 'left')},
}
METRICS = ['averted_pct', 'averted_per_yr', 'by_women', 'unwarranted_by_women', 'unwarranted_share',
           'unwarranted_per_100_averted', 'by_women_per_100_averted',
           'ng_averted_pct', 'ct_averted_pct', 'tv_averted_pct', 'unwarranted_share_men',
           'index_f', 'index_f_ngct', 'index_f_unwarranted', 'by_women_fp_ngct', 'by_women_fp_mtnz']


def load(src=RES / 'scenarios_pn.kavg.csv', ref_keys=()):
    """ Per-draw outcomes from a kavg CSV path or DataFrame; infections averted are relative to no PN in the same
    arm (and the same ref_keys) """
    d = src.copy() if isinstance(src, pd.DataFrame) else pd.read_csv(src)
    d['arm'] = np.where(d.cell.str.startswith('SOC'), 'SOC', 'POC')
    d['spec_label'] = np.where(d.arm == 'SOC', 'SOC', d.cell.str.extract(r'_s-([\w.]+)$')[0].fillna('0.98'))
    d['new_inf'] = d.ng_new_inf + d.ct_new_inf + d.tv_new_inf
    d['by_women'] = sum(d[f'pn_new_notified_by_{c}_m'] for c in CATS) / YEARS
    d['unwarranted_by_women'] = sum(d[f'pn_new_notified_by_{c}_m'] for c in UNWARRANTED) / YEARS
    keys = ['arm', *ref_keys, 'draw']
    ref = d[(d.pn == 'none') & d.spec_label.isin(['SOC', '0.98'])].set_index(keys).new_inf
    r = ref.reindex(pd.MultiIndex.from_frame(d[keys])).values
    d['averted_per_yr'] = (r - d.new_inf.values) / YEARS
    d['averted_pct'] = 100 * (r - d.new_inf.values) / r
    for dis in ('ng', 'ct', 'tv'):  # Infections averted by pathogen
        rd = d[(d.pn == 'none') & d.spec_label.isin(['SOC', '0.98'])].set_index(keys)[f'{dis}_new_inf']
        rd = rd.reindex(pd.MultiIndex.from_frame(d[keys])).values
        d[f'{dis}_averted_pct'] = 100 * (rd - d[f'{dis}_new_inf'].values) / rd
    d['index_f'] = sum(d[f'pn_new_index_{c}_f'] for c in CATS) / YEARS  # Female index cases per year
    d['index_f_ngct'] = d.pn_new_index_ngct_f / YEARS
    d['index_f_unwarranted'] = sum(d[f'pn_new_index_{c}_f'] for c in UNWARRANTED) / YEARS
    for c in UNWARRANTED:
        d[f'by_women_{c}'] = d[f'pn_new_notified_by_{c}_m'] / YEARS
    by_men = sum(d[f'pn_new_notified_by_{c}_f'] for c in CATS)  # Female partners notified by male index cases
    d['unwarranted_share_men'] = 100 * sum(d[f'pn_new_notified_by_{c}_f'] for c in UNWARRANTED) / by_men
    pos = d.averted_per_yr.where(d.averted_per_yr > 0)
    d['unwarranted_share'] = 100 * d.unwarranted_by_women / d.by_women
    d['unwarranted_per_100_averted'] = 100 * d.unwarranted_by_women / pos
    d['by_women_per_100_averted'] = 100 * d.by_women / pos
    return d


def summarise(d, keys):
    rows = []
    for k, g in d.groupby(keys, sort=False):
        row = dict(zip(keys, k if isinstance(k, tuple) else (k,)))
        for m in METRICS:
            row[f'{m}_med'] = g[m].median()
            row[f'{m}_lo'] = g[m].quantile(0.025)
            row[f'{m}_hi'] = g[m].quantile(0.975)
        rows.append(row)
    return pd.DataFrame(rows)


def fmt(x, nd=1):
    if pd.isna(x):
        return 'NA'
    if abs(x) >= 1000:
        v = int(round(x, -2))
        return f'{v:,}'.replace(',', ' ') if v >= 10_000 else str(v)
    return f'{x:.{nd}f}'.replace('.', '·')


def ui(row, m, nd=1):
    return f"{fmt(row[f'{m}_med'], nd)} ({fmt(row[f'{m}_lo'], nd)}–{fmt(row[f'{m}_hi'], nd)})"


def reach_frame(t, arm):
    s = t[(t.arm == arm) & (t.pn.str.startswith('reach') | (t.pn == 'none'))].copy()
    s['reach'] = s.pn.map(lambda x: 0.0 if x == 'none' else float(x.split('-')[1]))
    return s.sort_values('reach')


def main():
    d = load()
    base = d[d.spec_label.isin(['SOC', '0.98'])]
    t = summarise(base, ['arm', 'pn'])
    t.to_csv(RES / 'pn_strategies.csv', index=False)
    sp = summarise(d[(d.arm == 'POC')], ['spec_label', 'pn'])
    sp.to_csv(RES / 'pn_specificity.csv', index=False)

    # Reach needed to avert 5% and 10% of infections (interpolating medians)
    th = []
    for arm in ('SOC', 'POC'):
        s = reach_frame(t, arm)
        for target in (5, 10):
            r = np.interp(target, s.averted_pct_med, s.reach) if s.averted_pct_med.max() >= target else np.nan
            th.append(dict(arm=arm, target=target, reach=r,
                           unwarranted=np.interp(r, s.reach, s.unwarranted_by_women_med),
                           by_women=np.interp(r, s.reach, s.by_women_med)))
    th = pd.DataFrame(th)
    th.to_csv(RES / 'pn_thresholds.csv', index=False)

    # Headline numbers
    L = ['# Partner-notification headline numbers', '',
         'Median (95% UI) across parameter sets; 2027–40; POC at 98% specificity unless stated. '
         'Per-year values are annual means. Generated by analysis/pn_harms.py.', '']
    for arm in ('SOC', 'POC'):
        L += [f'## {arm}', '']
        for pn in ['none'] + NAMED:
            row = t[(t.arm == arm) & (t.pn == pn)]
            if not len(row):
                continue
            row = row.iloc[0]
            L.append(f"- **{LABEL[pn]}**: infections averted {ui(row, 'averted_pct')}% "
                     f"({ui(row, 'averted_per_yr', 0)} per year); notifications by women {ui(row, 'by_women', 0)} per year, "
                     f"of which unwarranted {ui(row, 'unwarranted_by_women', 0)} ({ui(row, 'unwarranted_share')}%); "
                     f"unwarranted per 100 infections averted {ui(row, 'unwarranted_per_100_averted')}; "
                     f"notifications by women per 100 averted {ui(row, 'by_women_per_100_averted')}")
        L.append('')
    L += ['## Reach of current stable partners needed (from the reach sweep, medians)', '']
    for _, r in th.iterrows():
        L.append(f"- {r.arm}, avert {r.target}%: reach {fmt(r.reach, 2)}; unwarranted notifications by women "
                 f"{fmt(r.unwarranted, 0)} per year; all notifications by women {fmt(r.by_women, 0)} per year")
    L += ['', '## POC specificity (current patient referral and EPT)', '']
    for _, r in sp[sp.pn.isin(['current', 'ept'])].iterrows():
        L.append(f"- {r.spec_label}, {LABEL[r.pn]}: unwarranted {ui(r, 'unwarranted_by_women', 0)} per year "
                 f"({ui(r, 'unwarranted_share')}%); infections averted {ui(r, 'averted_pct')}%")
    (RES / 'headlines_pn.md').write_text('\n'.join(L) + '\n')
    print('\n'.join(L))

    set_style(9)
    # Appendix figure S3: benefit and harm against reach
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), constrained_layout=True)
    for arm in ('SOC', 'POC'):
        s = reach_frame(t, arm)
        for ax, m, div in ((axes[0], 'averted_pct', 1), (axes[1], 'unwarranted_by_women', 1e3)):
            ax.plot(s.reach, s[f'{m}_med'] / div, color=COLORS[arm], lw=1.8, label=ARM_LABEL[arm])
            ax.fill_between(s.reach, s[f'{m}_lo'] / div, s[f'{m}_hi'] / div, color=COLORS[arm], alpha=0.18, lw=0)
    for target in (5, 10):
        axes[0].axhline(target, color='#bbbbbb', lw=0.6, ls=':')
    axes[0].set_ylabel('Infections averted vs no PN (%)')
    axes[1].set_ylabel('Unwarranted notifications by women\n(thousands per year)')
    for ax, lab in zip(axes, 'AB'):
        ax.set_xlabel('Share of current stable partners reached')
        ax.set_xlim(0, 0.9)
        ax.set_ylim(bottom=0)
        ax.set_title(lab, loc='left', fontsize=13)
    axes[0].legend(loc='upper left')
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(FIG / 'supplementary' / f'figS3_pn_reach.{ext}')

    # Figure 3: (A) benefit against reach, with the named strategies at their reach; (B) benefit against harm
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True, width_ratios=[1, 1.25])
    ax = axes[0]
    for arm in ('SOC', 'POC'):
        s = reach_frame(t, arm)
        ax.plot(s.reach, s.averted_pct_med, color=COLORS[arm], lw=1.8, label=ARM_LABEL[arm])
        ax.fill_between(s.reach, s.averted_pct_lo, s.averted_pct_hi, color=COLORS[arm], alpha=0.18, lw=0)
        for pn, r in STRATEGY_REACH.items():
            row = t[(t.arm == arm) & (t.pn == pn)].iloc[0]
            ax.errorbar(r, row.averted_pct_med, yerr=[[row.averted_pct_med - row.averted_pct_lo],
                        [row.averted_pct_hi - row.averted_pct_med]], fmt='o', ms=5, color=COLORS[arm],
                        mec='white', mew=0.6, lw=0.8, capsize=0, zorder=3)
            if arm == 'POC':
                dx, dy, ha = REACH_LABEL_OFFSET.get(pn, (6, -3, 'left'))
                ax.annotate(LABEL[pn], (r, row.averted_pct_med), xytext=(dx, dy), textcoords='offset points',
                            fontsize=7.5, ha=ha, color=MUTED_INK,
                            bbox=dict(boxstyle='square,pad=0.15', fc='white', ec='none', alpha=0.85))
    ax.set_xlabel('Share of current stable partners reached')
    ax.set_ylabel('Infections averted vs no PN, 2027–40 (%)')
    ax.set_xlim(0, 0.9)
    ax.set_ylim(bottom=0)
    ax.legend(loc='upper left')
    ax.set_title('A', loc='left', fontsize=13)

    ax = axes[1]
    for arm in ('SOC', 'POC'):
        s = t[(t.arm == arm) & t.pn.isin(NAMED)]
        ax.errorbar(s.averted_pct_med, s.unwarranted_by_women_med / 1e3,
                    xerr=[s.averted_pct_med - s.averted_pct_lo, s.averted_pct_hi - s.averted_pct_med],
                    yerr=[(s.unwarranted_by_women_med - s.unwarranted_by_women_lo) / 1e3,
                          (s.unwarranted_by_women_hi - s.unwarranted_by_women_med) / 1e3],
                    fmt='o', color=COLORS[arm], ms=5, lw=0.8, capsize=0, label=ARM_LABEL[arm])
        for _, r in s.iterrows():
            dx, dy, ha = LABEL_OFFSET[arm].get(r.pn, (5, 4, 'left'))
            ax.annotate(LABEL[r.pn], (r.averted_pct_med, r.unwarranted_by_women_med / 1e3), fontsize=7,
                        xytext=(dx, dy), textcoords='offset points', color=COLORS[arm], ha=ha)
    ax.set_xlabel('Infections averted vs no PN, 2027–40 (%)')
    ax.set_ylabel('Unwarranted notifications by women\n(thousands per year, log scale)')
    ax.set_xlim(left=0)
    ax.set_yscale('log')
    ax.set_ylim(2, 400)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}'))
    ax.set_title('B', loc='left', fontsize=13)
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(FIG / f'fig3_pn_benefit_harm.{ext}')
    print('wrote figures')


if __name__ == '__main__':
    main()
