"""Figure 3: unwarranted share of women's notifications against NG/CT/TV prevalence among women presenting for care.

Curves: the share of female index cases with no STI implied by test accuracy alone, for a woman tested for NG, CT,
and TV with independent errors (sensitivity 95% per pathogen):

    u(p) = (1 - p)(1 - S) / ((1 - p)(1 - S) + 0.95 p),   S = product of the three specificities

where p is the share of women tested who have any of NG, CT, or TV. Points: model results under POC testing with
current patient referral, one per parameter set, at each specificity (results/scenarios_pn.kavg.csv) and for the
sensitivity-analysis variants at 98% (results/scenarios_pn_sens.kavg.csv); prevalence is among women presenting for
care, 2027-40. The SOC point is the median across parameter sets. Writes figures/fig3_specificity_prevalence.{png,pdf,svg}.

    PYTHONPATH=. conda run -n stinotif4 python plotting/plot_fig3_specificity_prevalence.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO / 'analysis'), str(REPO / 'plotting'), str(REPO)]
from pn_harms import load, RES  # noqa: E402
from scenarios import TPP_SPECS  # noqa: E402
from style import set_style, INK  # noqa: E402

SENS = 0.95
SPECS = {  # label: (per-pathogen specificities, colour, line style)
    '0.95': ((0.95,) * 3, '#a6c8e6', '-'),
    '0.98': ((0.98,) * 3, '#5a9bd4', '-'),
    '0.99': ((0.99,) * 3, '#2a64ad', '-'),
    '0.995': ((0.995,) * 3, '#0c2c6b', '-'),
    'tppmin': (tuple(TPP_SPECS['tppmin'][d][0] for d in ('ng', 'ct', 'tv')), '#9a5fb8', '--'),
    'tppopt': (tuple(TPP_SPECS['tppopt'][d][0] for d in ('ng', 'ct', 'tv')), '#4b1a63', '--'),
}
LABEL = {'0.95': '95%', '0.98': '98%', '0.99': '99%', '0.995': '99·5%', 'tppmin': 'WHO minimal', 'tppopt': 'WHO optimal'}


def unwarranted_share(p, specs):
    fp = (1 - p) * (1 - np.prod(specs))
    return fp / (fp + SENS * p)


def points(d):
    d = d.copy()
    d['prev'] = 100 * d.pres_any_care_f / d.pres_n_care_f
    return d


def main():
    set_style(10)
    d = points(load())
    poc = d[(d.arm == 'POC') & (d.pn == 'current')]
    soc = d[(d.arm == 'SOC') & (d.pn == 'current')]
    sens_path = RES / 'scenarios_pn_sens.kavg.csv'
    var = None
    if sens_path.exists():
        raw = pd.read_csv(sens_path)
        raw['variant'] = raw.cell.str.extract(r'_x-(\w+)$')[0]
        var = points(load(raw, ref_keys=('variant',)))
        var = var[(var.arm == 'POC') & (var.pn == 'current')]

    fig, ax = plt.subplots(figsize=(6.4, 4.6), constrained_layout=True)
    p = np.linspace(0.05, 0.9, 200)
    for lab, (specs, colour, ls) in SPECS.items():
        ax.plot(100 * p, 100 * unwarranted_share(p, specs), color=colour, ls=ls, lw=1.6, label=LABEL[lab])
        g = poc[poc.spec_label == lab]
        ax.scatter(g.prev, g.unwarranted_share, s=12, color=colour, edgecolor='white', linewidth=0.4, zorder=3)
        if lab == '0.98' and var is not None:
            ax.scatter(var.prev, var.unwarranted_share, s=12, color=colour, edgecolor='white', linewidth=0.4, zorder=3)
    ax.scatter(soc.prev.median(), soc.unwarranted_share.median(), s=46, marker='D', color='#6f6f6f', zorder=4,
               label='Syndromic management')
    ax.set_xlabel('Women presenting with discharge who have NG, CT, or TV (%)')
    ax.set_ylabel('Notifications by women that are unwarranted (%)')
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 70)
    ax.legend(title='POC test specificity', loc='upper right', title_fontsize=9)
    out = REPO / 'figures' / 'fig3_specificity_prevalence'
    for ext in ('png', 'pdf', 'svg'):
        fig.savefig(out.with_suffix(f'.{ext}'))
    print('wrote', out.with_suffix('.png'))


if __name__ == '__main__':
    main()
