"""STICH-window CT (women 18-24) against whole-population CT prevalence, 2015-25 means, per network variant (first 200 draws)."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
EXP = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
RUNS = {'Exp 11: old network': EXP / '11_2026-11-25_v4_coverage/outputs',
        'Exp 15: option 1': EXP / '15_2026-12-02_network_debut_coverage/outputs',
        'A: prop_f2 0.02': HERE / 'outputs_A_prop_f2',
        'B: smaller gaps <25': HERE / 'outputs_B_young_gaps',
        'C: A + B': HERE / 'outputs_C_both'}
fig, axes = plt.subplots(1, 5, figsize=(16, 3.6), sharex=True, sharey=True)
for ax, (name, d) in zip(axes, RUNS.items()):
    t = pd.read_parquet(d / 'timeseries.parquet')
    t = t[(t.draw_idx < 200) & (t.disease == 'ct') & t.year.between(2015, 2025)]
    ct = t.pivot_table(index='draw_idx', columns='result_name', values='value')
    p = pd.read_csv(d / 'per_draw_means.csv').set_index('draw_idx')
    w = ct.join(p, how='inner')
    ax.axhspan(13.7, 18.5, color='#d9d9d9', lw=0)
    ax.axvspan(2.6, 2.9, color='#d9d9d9', lw=0)
    ax.scatter(100 * w.prevalence, 100 * w.ct_prev_f_18_24_stich, s=14, c='#257de0', alpha=.7, lw=0)
    ax.set_title(name, fontsize=10)
    ax.set_xlabel('CT prevalence, whole population (%)')
    ax.spines[['top', 'right']].set_visible(False)
axes[0].set_ylabel('CT, women 18-24 (%)')
axes[0].text(2.75, 44, 'IHME', ha='center', fontsize=8, color='#555')
axes[0].text(19, 16.1, 'STICH', va='center', fontsize=8, color='#555')
for ax in axes: ax.set_xlim(0, 25); ax.set_ylim(0, 47)
fig.tight_layout()
fig.savefig(HERE / 'figures/stich_vs_adult_ct.png', dpi=130)
