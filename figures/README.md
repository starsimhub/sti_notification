# Figures

The manuscript and appendix figures, each as PNG, PDF and SVG, in Libertinus Sans
(`assets/LibertinusSans-Regular.otf`, set by `plotting/style.py`).

| File | Figure | Script |
|---|---|---|
| `fig1_vds_management.*` | 1: management of VDS under SOC and POC | `plotting/plot_fig1_vds_management.py` |
| `fig2_vds_aetiology.*` | 2: aetiology of discharge among presenting women | `plotting/plot_fig2_vds_aetiology.py` |
| `fig3_pn_reach.*` | 3: benefit and harm against partner reach | `analysis/pn_harms.py` |
| `fig4_pn_strategies.*` | 4: strategies, infections averted against unwarranted notifications | `analysis/pn_harms.py` |
| `supplementary/figS1_calibration.*` | S1: calibration fit | `plotting/plot_figS1_calibration.py` |

Run each from the repo root with `PYTHONPATH=. conda run -n stinotif4 python <script>`.

`archive/` holds superseded figures: `archive/v1/` the slide deck and the factorial analysis (care-seeking and condom
counselling) that preceded the partner-notification paper, with their scripts in `plotting/archive/`.
