"""Figure 1: management of women presenting with vaginal discharge syndrome (VDS), under syndromic
management (A) and with a point-of-care (POC) test for NG, CT, and TV (B).

The treatment probabilities in panel A are read from interventions.SYNDROMIC_TX_MIX_CERV / _NONCERV
(women's column), and the presumptive-BV probability in panel B is run_scenarios.P_MTNZ_NEG's value used
for the paper (0.8). Writes figures/fig1_algos.{png,pdf,svg}.

    PYTHONPATH=. python plotting/plot_fig1_algos.py
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from interventions import SYNDROMIC_TX_MIX_CERV, SYNDROMIC_TX_MIX_NONCERV

P_MTNZ_NEG = 0.8  # As in the paper's scenario runs (docs/submission/README.md)
OUT = Path(__file__).resolve().parents[1] / 'figures'

INK = '#1f2328'
DARK = '#2f3a45'
ARROW = '#8a6d00'
WITH = '#cfe3fb'      # Women with NG or CT (cervical infection)
WITHOUT = '#fbe0e3'   # Women without
LABELS = dict(all3='Treat for NG/CT\n+ BV/TV', ngct='Treat for NG/CT\nonly', mtnz='Treat for BV/TV\nonly',
              none='No treatment')

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'svg.fonttype': 'none', 'pdf.fonttype': 42})


def box(ax, x, y, w, h, text, fc='white', ec=INK, tc=INK, lw=1.2, size=10, weight='normal'):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='square,pad=0', fc=fc, ec=ec, lw=lw))
    ax.text(x, y, text, ha='center', va='center', color=tc, fontsize=size, weight=weight, linespacing=1.25)
    return dict(l=(x - w / 2, y), r=(x + w / 2, y), t=(x, y + h / 2), b=(x, y - h / 2))


def arrow(ax, a, b):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=11, color=ARROW, lw=1.1,
                                 shrinkA=0, shrinkB=0))


fig = plt.figure(figsize=(10.5, 8.4))
axA = fig.add_axes([0, 0.36, 1, 0.64])
axB = fig.add_axes([0, 0, 1, 0.33])
for ax, ylim in ((axA, (0, 10)), (axB, (0, 5))):
    ax.set_xlim(0, 16)
    ax.set_ylim(*ylim)
    ax.axis('off')
fig.add_artist(plt.Line2D([0.01, 0.99], [0.345, 0.345], color='#c8693a', lw=1))

# --- A: syndromic management ---------------------------------------------------------
axA.text(0.15, 9.6, 'A', fontsize=20, weight='bold', va='top')
box(axA, 1.3, 5.0, 2.2, 1.0, 'Syndromic\nmanagement', fc=DARK, ec=DARK, tc='white', size=11)
w_with = box(axA, 4.3, 8.3, 3.0, 0.9, 'Women with NG or CT\n(cervical infection)', fc=WITH, ec=WITH)
w_without = box(axA, 4.3, 1.7, 3.0, 0.9, 'Women without NG or CT\n(no cervical infection)', fc=WITHOUT, ec=WITHOUT)
pres = box(axA, 4.3, 5.0, 1.8, 1.0, 'Presents\nwith VDS')
arrow(axA, w_with['b'], pres['t'])
arrow(axA, w_without['t'], pres['b'])
assess = box(axA, 7.2, 5.0, 2.6, 1.3, 'Risk assessment\nand speculum\nexamination')
arrow(axA, pres['r'], assess['l'])
ys = [9.2, 8.2, 7.2, 6.2, 3.8, 2.8, 1.8, 0.8]
mixes = [(k, SYNDROMIC_TX_MIX_CERV[k][0], WITH) for k in LABELS] + \
        [(k, SYNDROMIC_TX_MIX_NONCERV[k][0], WITHOUT) for k in LABELS]
for y, (k, p, fc) in zip(ys, mixes):
    o = box(axA, 12.2, y, 2.6, 0.85, LABELS[k], fc=fc, ec=fc)
    arrow(axA, assess['r'], o['l'])
    axA.text(14.0, y, f'{p:.0%}', va='center', fontsize=11)

# --- B: POC test ---------------------------------------------------------------------
axB.text(0.15, 4.85, 'B', fontsize=20, weight='bold', va='top')
box(axB, 1.3, 2.3, 2.2, 1.2, 'POC test for\nNG, CT,\nand TV', fc=DARK, ec=DARK, tc='white', size=11)
pres = box(axB, 4.3, 2.3, 1.8, 1.0, 'Presents\nwith VDS')
test = box(axB, 7.2, 2.3, 2.6, 1.3, 'Speculum\nexamination and\nPOC test')
arrow(axB, pres['r'], test['l'])
pos = box(axB, 10.0, 3.6, 2.0, 1.0, 'Positive for\nNG, CT, or TV')
neg = box(axB, 10.0, 1.0, 2.0, 1.0, 'Negative for\nNG, CT, and TV')
arrow(axB, test['r'], pos['l'])
arrow(axB, test['r'], neg['l'])
tx = box(axB, 13.0, 3.6, 2.6, 1.0, 'Treat each\ninfection detected')
arrow(axB, pos['r'], tx['l'])
bv = box(axB, 13.0, 1.0, 2.6, 1.0, 'Treat presumed BV\n(metronidazole)?')
arrow(axB, neg['r'], bv['l'])
arrow(axB, bv['r'], (15.0, 1.45))
arrow(axB, bv['r'], (15.0, 0.55))
axB.text(15.1, 1.45, f'Yes  {P_MTNZ_NEG:.0%}', va='center', fontsize=11)
axB.text(15.1, 0.55, f'No   {1 - P_MTNZ_NEG:.0%}', va='center', fontsize=11)

for ext in ('png', 'pdf', 'svg'):
    fig.savefig(OUT / f'fig1_algos.{ext}', dpi=300 if ext == 'png' else None, bbox_inches='tight')
print('wrote', OUT / 'fig1_algos.{png,pdf,svg}')
