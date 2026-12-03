#!/bin/bash
# Exp 17 chain: screen, combinations, retention (scenarios are launched separately after the fit is checked)
cd ~/sti_notification
E=experiments/17_2026-12-02_ct_adult_band
R="conda run --no-capture-output -n stinotif4 env PYTHONPATH=. STARSIM_RUST_REQUIRED=1 N_WORKERS=150"
STAGE=screen nice $R python $E/run.py > $E/run_screen.log 2>&1 || exit 1
STAGE=combine nice $R python $E/run.py > $E/run_combine.log 2>&1 || exit 1
nice $R python $E/retain.py > $E/run_retain.log 2>&1
echo done > $E/chain.done
