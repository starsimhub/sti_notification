"""Figure 2: female index cases and the notifications they make, by what the index case had, under SOC and POC.

Current patient referral, 2027-40, per year (median across parameter sets of the seed-averaged counts). Reads
results/scenarios_pn.kavg.csv through analysis/pn_harms.load(). Writes figures/fig2_index_notifications.{png,pdf,svg}.

    PYTHONPATH=. conda run -n stinotif4 python plotting/plot_fig2_index_notifications.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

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


def main():
    set_style(10)
    d = load()
    d = d[(d.pn == 'current') & d.spec_label.isin(['SOC', '0.98'])]
    panels = {'A': ('Female index cases (thousands per year)', 'pn_new_index_{c}_f'),
              'B': ('Notifications by women (thousands per year)', 'pn_new_notified_by_{c}_m')}
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.2), constrained_layout=True)
    for ax, (lab, (ylabel, col)) in zip(axes, panels.items()):
        for x, arm in enumerate(ARMS):
            g = d[d.arm == arm]
            vals = {c: (g[col.format(c=c)] / YEARS).median() / 1e3 for c in CATS}
            bottom = 0
            for c, (name, colour) in CATS.items():
                ax.bar(x, vals[c], bottom=bottom, width=0.58, color=colour, edgecolor='white', linewidth=1.2,
                       label=name if x == 0 else None)
                bottom += vals[c]
            share = 100 * (vals['fp_ngct'] + vals['fp_mtnz']) / bottom
            ax.text(x, bottom * 1.02, f'{share:.0f}% no STI', ha='center', va='bottom', fontsize=9)
        ax.set_xticks(range(len(ARMS)), ARMS.values())
        ax.set_ylabel(ylabel)
        ax.set_xlim(-0.6, 1.6)
        ax.grid(axis='x', visible=False)
        ax.set_title(lab, loc='left', fontsize=13)
        ax.set_ylim(0, ax.get_ylim()[1] * 1.08)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles[::-1], labels[::-1], loc='outside right center')
    out = REPO / 'figures' / 'fig2_index_notifications'
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(out.with_suffix(f'.{ext}'))
    print('wrote', out.with_suffix('.png'))


if __name__ == '__main__':
    main()
