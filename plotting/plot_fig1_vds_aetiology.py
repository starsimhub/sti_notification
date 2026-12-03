"""Figure 1: aetiology of vaginal discharge among women presenting for care (upset plot). Writes figures/fig1_vds_aetiology.{png,pdf,svg}.

Reuses the upset_panels function from plot_result1 so both figures stay
in sync -- if the upset definition changes, both update together. Sized
to sit alongside a PPV/NPV/FDR/FOR table on Slide 4.

  PYTHONPATH=. conda run -n stinotif4 python plotting/plot_fig1_vds_aetiology.py
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import sciris as sc
import matplotlib.pyplot as pl
from matplotlib.gridspec import GridSpec

from plot_result1 import upset_panels, VDS_PATHS, COMBOS, FONT

REPO = Path(__file__).resolve().parent.parent
VDS_CSV = REPO / 'results' / 'vds_etiology_presenters_ensemble.csv'  # women presenting with discharge, 2014-16, 50 parameter sets x 5 seeds (diagnostics/vds_etiology_ensemble.py)
FIGS = REPO / 'figures'


def main():
    sc.fonts(add=FONT)
    sc.options(font='Libertinus Sans', fontsize=11)

    ens = pd.read_csv(VDS_CSV).set_index('metric')
    vd = ens['median'].to_dict()
    vds_prev = None
    marg = {p: vd[f'marg_{p}'] for p in VDS_PATHS}
    combo = {c: vd[c] for c in COMBOS}

    # 4.25 x 5.88 inches -- portrait. Bars on top (larger), matrix + set on
    # bottom. Bar row taller than matrix row for readability of the tall
    # first bar (~51% non-STI only).
    fig = pl.figure(figsize=(5.88, 4.25))
    gs = GridSpec(2, 2, figure=fig,
                  width_ratios=[1.05, 5], height_ratios=[3.6, 1.6],
                  left=0.07, right=0.985, top=0.98, bottom=0.11,
                  hspace=0.06, wspace=0.32)
    ax_bar = fig.add_subplot(gs[0, 1])
    ax_mat = fig.add_subplot(gs[1, 1], sharex=ax_bar)
    ax_set = fig.add_subplot(gs[1, 0], sharey=ax_mat)

    err = {c: (ens.at[c, 'lo'], ens.at[c, 'hi']) for c in COMBOS}
    upset_panels(ax_bar, ax_mat, ax_set, marg, combo, vds_prev, fs=11, err=err,
                 names={'bv': 'Non-STI\ncause'}, set_label='Share carrying (%)')
    # Comparison with the Zimbabwe STI Etiology Study (Chirenje 2018): calibration target and validation
    rng = lambda k: f"{ens.at[k, 'median']:.0%} ({ens.at[k, 'lo']:.0%}–{ens.at[k, 'hi']:.0%})"
    ax_bar.text(0.98, 0.95, 'Model vs Zimbabwe STI Etiology Study\n\n'
                f"No NG, CT, or TV:  {rng('no_ngcttv')} vs ~57%\n"
                f"NG or CT:  {rng('ngct')} vs ~33%",
                transform=ax_bar.transAxes, ha='right', va='top', fontsize=9.5, linespacing=1.3)

    FIGS.mkdir(exist_ok=True)
    p = FIGS / 'fig1_vds_aetiology.png'
    fig.savefig(p, dpi=300)
    for ext in ('pdf', 'svg'):
        fig.savefig(p.with_suffix(f'.{ext}'))
    print('wrote', p)


if __name__ == '__main__':
    main()
