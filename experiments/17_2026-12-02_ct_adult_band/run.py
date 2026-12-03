"""Exp 17: exp 14's mix-and-match calibration with the CT targets in targets.py (see README.md).

    STAGE=screen  3000 LHS draws x 1 seed to 2026 -> outputs/screen/
    STAGE=combine 2000 combinations of the per-pathogen pools x 5 seeds to 2030 -> outputs/
"""
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import targets  # noqa: E402
STAGE = os.environ.get('STAGE', 'screen')
if STAGE == 'screen':
    for k, v in dict(N_DRAWS='3000', K_SEEDS='1', STOP='2026').items():
        os.environ.setdefault(k, v)
else:
    os.environ.setdefault('N_DRAWS', os.environ.get('N_COMBOS', '2000'))

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = sys.modules[name] = importlib.util.module_from_spec(spec)  # workers unpickle run_one by module name
    spec.loader.exec_module(mod)
    return mod


if STAGE == 'screen':
    exp10 = load('exp10', HERE.parent / '10_2026-11-25_v4_calibration' / 'run.py')
    targets.patch_exp10(exp10)
    exp10.LHS_TOTAL = int(os.environ['N_DRAWS'])
    exp10.OUT_DIR = HERE / 'outputs' / 'screen'
else:
    n = os.environ['N_DRAWS']
    os.environ['N_COMBOS'] = '1'  # exp 12 builds 1 combination from exp 11 on import; the real ones are built below
    exp12 = load('exp12', HERE.parent / '12_2026-11-25_mix_and_match' / 'run.py')  # loads exp10 as sys.modules['exp10']
    exp10 = exp12.exp10
    targets.patch_exp10(exp10)
    targets.patch_exp12(exp12)
    exp12.SCREEN = HERE / 'outputs' / 'screen'
    combos, pool_sizes = exp12.build_combos(int(n), seed=14)
    exp10.generate_prior_draws = lambda *_a, **_k: combos[[c for c in combos.columns if not c.startswith('src_')]]
    exp10.OUT_DIR = HERE / 'outputs'

if __name__ == '__main__':
    exp10.OUT_DIR.mkdir(parents=True, exist_ok=True)
    if STAGE != 'screen':
        print(f'exp 17 pools: {pool_sizes}; {len(combos)} combos', flush=True)
        combos.to_csv(exp10.OUT_DIR / 'combos.csv', index=False)
    exp10.main()
