#!/bin/bash
# Exp 16: the three variants in turn, then the comparison table
cd ~/sti_notification
E=experiments/16_2026-12-02_network_levers_coverage
for V in A_prop_f2 B_young_gaps C_both; do
  VARIANT=$V PYTHONPATH=. STARSIM_RUST_REQUIRED=1 N_WORKERS=120 nice conda run --no-capture-output -n stinotif4 python $E/run.py > $E/run_$V.log 2>&1
done
conda run --no-capture-output -n stinotif4 python $E/compare.py > $E/compare.txt 2>&1
