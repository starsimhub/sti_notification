#!/bin/bash
# Exp 14 chain: screen, combinations, then (if >=30 acceptable) the PN scenarios and sensitivity analysis on the new ensemble
cd ~/sti_notification
E=experiments/14_2026-12-01_larger_mix_and_match
R="conda run --no-capture-output -n stinotif4 env PYTHONPATH=. N_WORKERS=150"
STAGE=screen nice $R python $E/run.py > $E/run_screen.log 2>&1 || exit 1
STAGE=combine nice $R python $E/run.py > $E/run_combine.log 2>&1 || exit 1
n=$(($(wc -l < $E/outputs/draws_used.csv) - 1))
echo "kept $n" >> $E/run_combine.log
[ "$n" -ge 30 ] || exit 0
export DRAWS=$PWD/$E/outputs/draws_used.csv P_MTNZ_NEG=0.8 N_SEEDS=5 N_WORKERS=150 PYTHONPATH=.
DESIGN=pn OUT_TAG=_pn_e14 nice conda run --no-capture-output -n stinotif4 python run_scenarios.py > results/scenarios_run_pn_e14.log 2>&1
DESIGN=pn_sens OUT_TAG=_pn_sens_e14 nice conda run --no-capture-output -n stinotif4 python run_scenarios.py > results/scenarios_run_pn_sens_e14.log 2>&1
