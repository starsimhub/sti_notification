#!/bin/bash
# After exp 18 (exp 17 sets re-evaluated): PN scenarios, sensitivity analysis and diagnostics on the 49 sets that stay acceptable (draws paths
# in run_scenarios.py and diagnostics/ point at exp 18). Analyses, figures and builds are run by hand afterwards.
cd ~/sti_notification
E=experiments/18_2026-12-03_pn_ngct_index
export P_MTNZ_NEG=0.8 N_SEEDS=5 N_WORKERS=150 NCPUS=150 PYTHONPATH=. STARSIM_RUST_REQUIRED=1
R="nice conda run --no-capture-output -n stinotif4 python"
DESIGN=pn OUT_TAG=_pn $R run_scenarios.py > results/scenarios_run_pn.log 2>&1 || exit 1
DESIGN=pn_sens OUT_TAG=_pn_sens $R run_scenarios.py > results/scenarios_run_pn_sens.log 2>&1 || exit 1
$R diagnostics/vds_etiology_ensemble.py > results/vds_etiology_ensemble.log 2>&1
$R diagnostics/care_cascade.py > results/care_cascade.log 2>&1
$R diagnostics/coinfection.py > results/coinfection.log 2>&1
$R diagnostics/network_age_profile.py > results/network_age_profile.log 2>&1
echo done > $E/downstream.done
