"""Figure 2: (A) care cascade for women's NG, CT, and TV infections under SOC, with cures by route; (B) notifications
by women, by what the notifying woman had, under SOC and POC.

(A) reads results/care_cascade.csv (diagnostics/care_cascade.py): per 100 new infections in women, 2027-40, medians
across parameter sets. (B) current patient referral, 2027-40, per year (median across parameter sets of the
seed-averaged counts), from results/scenarios_pn.kavg.csv through analysis/pn_harms.load().
Writes figures/fig2_cascade_notifications.{png,pdf,svg}.

    PYTHONPATH=. conda run -n stinotif4 python plotting/plot_fig2_cascade_notifications.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO / 'analysis'), str(REPO / 'plotting')]
from pn_harms import load, YEARS  # noqa: E402
from style import set_style  # noqa: E402

CATS = {  # index category (pn.py): label, colour
    'ngct': ('NG or CT', '#1f4e79'),
    'tv': ('TV, without NG or CT', '#6fa8dc'),
    'fp_ngct': ('No STI; treated for NG or CT', '#b5394b'),
    'fp_mtnz': ('No STI; metronidazole only', '#f0a3ad'),
}
ARMS = {'SOC': 'Syndromic\nmanagement', 'POC': 'Point-of-care\ntesting'}


PATHOGENS = {'ng': 'Gonorrhoea', 'ct': 'Chlamydia', 'tv': 'Trichomoniasis'}
ROUTES = {  # route to a successful treatment: label, colour
    'cured_own': ('Discharge from this infection', '#2b6f6b'),
    'cured_other_discharge': ('Discharge from a coinfection', '#8cc3bc'),
    'cured_pn': ('Partner notification', '#e0a526'),
}
STEP_COLOUR = '#a7afb8'


def cascade(axes):
    c = pd.read_csv(REPO / 'results' / 'care_cascade.csv').set_index(['disease', 'step'])['median']
    for ax, (p, name) in zip(axes, PATHOGENS.items()):
        y = [2, 1, 0]
        ax.barh(y[0], c[(p, 'symptomatic')], color=STEP_COLOUR, height=0.7)
        ax.barh(y[1], c[(p, 'sought_care')], color=STEP_COLOUR, height=0.7)
        left = 0
        for r, (lab, colour) in ROUTES.items():
            ax.barh(y[2], c[(p, r)], left=left, color=colour, height=0.7, edgecolor='white', linewidth=1,
                    label=lab if p == 'ng' else None)
            left += c[(p, r)]
        for yy, v in zip(y, (c[(p, 'symptomatic')], c[(p, 'sought_care')], left)):
            ax.text(v + 1, yy, f'{v:.0f}', va='center', fontsize=9)
        ax.set_yticks(y, ['Symptomatic', 'Led to presentation', 'Treated'])
        ax.set_xlim(0, 100)
        ax.set_title(name, loc='left', fontsize=10)
        ax.grid(axis='y', visible=False)
    axes[-1].set_xlabel('Per 100 new infections in women, 2027–40')


def notifications(ax):
    d = load()
    d = d[(d.pn == 'current') & d.spec_label.isin(['SOC', '0.98'])]
    for x, arm in enumerate(ARMS):
        g = d[d.arm == arm]
        vals = {c: (g[f'pn_new_notified_by_{c}_m'] / YEARS).median() / 1e3 for c in CATS}
        bottom = 0
        for c, (name, colour) in CATS.items():
            ax.bar(x, vals[c], bottom=bottom, width=0.58, color=colour, edgecolor='white', linewidth=1.2,
                   label=name if x == 0 else None)
            bottom += vals[c]
        per_set = {c: g[f'pn_new_notified_by_{c}_m'] for c in CATS}
        share = 100 * ((per_set['fp_ngct'] + per_set['fp_mtnz']) / sum(per_set.values())).median()
        ax.text(x, bottom * 1.02, f'{share:.0f}% no STI', ha='center', va='bottom', fontsize=9)
    ax.set_xticks(range(len(ARMS)), ARMS.values())
    ax.set_ylabel('Notifications by women (thousands per year)')
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(0, ax.get_ylim()[1] * 1.08)
    ax.grid(axis='x', visible=False)


def main():
    set_style(10)
    fig = plt.figure(figsize=(11, 5.2), constrained_layout=True)
    left, right = fig.subfigures(1, 2, width_ratios=[1.15, 1])
    axes = left.subplots(3, 1, sharex=True)
    cascade(axes)
    left.suptitle('A', x=0.02, ha='left', fontsize=13)
    left.legend(*axes[0].get_legend_handles_labels(), loc='outside lower center', ncol=1, title='How the infection came to be treated',
                title_fontsize=9)
    ax = right.subplots()
    notifications(ax)
    right.suptitle('B', x=0.02, ha='left', fontsize=13)
    h, l = ax.get_legend_handles_labels()
    right.legend(h, l, loc='outside lower center', ncol=2, title='Notifying woman had', title_fontsize=9)
    out = REPO / 'figures' / 'fig2_cascade_notifications'
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(out.with_suffix(f'.{ext}'))
    print('wrote', out.with_suffix('.png'))


if __name__ == '__main__':
    main()
