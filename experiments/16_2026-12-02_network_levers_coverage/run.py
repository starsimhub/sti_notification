"""Exp 16 coverage check: network levers on top of exp 15's option 1 network (model.py), exp 10 machinery.

VARIANT selects fixed network parameters added to every draw (see README.md). N_DRAWS (200) LHS draws x 1 seed to 2026.
Outputs in outputs_<VARIANT>/.
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for k, v in dict(N_DRAWS='200', K_SEEDS='1', STOP='2026', N_AGENTS='10000').items():
    os.environ.setdefault(k, v)

YOUNG_GAPS = dict(teens=[(3, 2), (3, 2), (3, 1)], young=[(4, 3), (4, 3), (4, 2)], adult=[(8, 3), (7, 3), (5, 2)])
VARIANTS = {
    'A_prop_f2': {'structuredsexual.prop_f2': 0.02},
    'B_young_gaps': {'structuredsexual.age_diff_pars': YOUNG_GAPS},
    'C_both': {'structuredsexual.prop_f2': 0.02, 'structuredsexual.age_diff_pars': YOUNG_GAPS},
}
VARIANT = os.environ['VARIANT']
EXTRA = VARIANTS[VARIANT]

spec = importlib.util.spec_from_file_location('exp10', HERE.parent / '10_2026-11-25_v4_calibration' / 'run.py')
exp10 = sys.modules['exp10'] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exp10)
exp10.OUT_DIR = HERE / f'outputs_{VARIANT}'
exp10.OUT_DIR.mkdir(exist_ok=True)

_make_sim = exp10.make_sim
def make_sim(seed, sim_pars):
    return _make_sim(seed, {**sim_pars, **EXTRA})
exp10.make_sim = make_sim  # run_one looks make_sim up in exp10's globals; workers fork after this

if __name__ == '__main__':
    print('variant', VARIANT, json.dumps(EXTRA, default=str), flush=True)
    exp10.main()
