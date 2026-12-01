"""Shared figure style: Libertinus Sans (assets/LibertinusSans-Regular.otf) and editable vector text."""
from pathlib import Path
import matplotlib as mpl
from matplotlib import font_manager

FONT = Path(__file__).resolve().parents[1] / 'assets' / 'LibertinusSans-Regular.otf'
INK = '#1f2328'
MUTED = '#59636e'


def set_style(fontsize=10):
    font_manager.fontManager.addfont(str(FONT))
    mpl.rcParams.update({
        'font.family': 'Libertinus Sans', 'font.size': fontsize,
        'axes.titlesize': fontsize + 1, 'axes.labelsize': fontsize, 'xtick.labelsize': fontsize - 1,
        'ytick.labelsize': fontsize - 1, 'legend.fontsize': fontsize - 1, 'legend.frameon': False,
        'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': MUTED, 'xtick.color': MUTED, 'ytick.color': MUTED,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 0.8,
        'axes.grid': True, 'grid.color': '#e6e8eb', 'grid.linewidth': 0.6, 'axes.axisbelow': True,
        'svg.fonttype': 'none', 'pdf.fonttype': 42, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
        'mathtext.fontset': 'custom', 'mathtext.rm': 'Libertinus Sans',
    })
