"""Exp 18: exp 17's 50 retained sets x 5 seeds to 2030, with exp 17's targets, under the current PN index rule."""
import importlib.util
import os
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
E17 = HERE.parent / '17_2026-12-02_ct_adult_band'
sys.path.insert(0, str(E17))
import targets  # noqa: E402

spec = importlib.util.spec_from_file_location('exp10', HERE.parent / '10_2026-11-25_v4_calibration' / 'run.py')
exp10 = sys.modules['exp10'] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exp10)
targets.patch_exp10(exp10)
used = pd.read_csv(E17 / 'outputs' / 'draws_used.csv')
priors = pd.read_csv(E17 / 'outputs' / 'priors.csv')
draws = priors[priors.draw_idx.isin(used.draw_idx)]
exp10.generate_prior_draws = lambda *_a, **_k: draws
exp10.N_DRAWS = len(draws)
exp10.OUT_DIR = HERE / 'outputs'

if __name__ == '__main__':
    exp10.main()
