#!/bin/bash
cd ~/sti_notification
E=experiments/18_2026-12-03_pn_ngct_index
nice conda run --no-capture-output -n stinotif4 env PYTHONPATH=. STARSIM_RUST_REQUIRED=1 N_WORKERS=150 K_SEEDS=5 STOP=2030 N_KEEP=50 python $E/run.py > $E/run.log 2>&1 || exit 1
echo done > $E/chain.done
