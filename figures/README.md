# Figures

The manuscript and appendix figures, each as PNG, PDF and SVG, in Libertinus Sans
(`assets/LibertinusSans-Regular.otf`, set by `plotting/style.py`).

| File | Figure | Script |
|---|---|---|
| `fig1_vds_aetiology.*` | 1: aetiology of discharge among presenting women | `plotting/plot_fig1_vds_aetiology.py` |
| `fig2_cascade_notifications.*` | 2: care cascade for women's infections, and notifications by women | `plotting/plot_fig2_cascade_notifications.py`, reading `results/care_cascade.csv` from `diagnostics/care_cascade.py` |
| `fig3_specificity_prevalence.*` | 3: unwarranted share by specificity and prevalence among women tested | `plotting/plot_fig3_specificity_prevalence.py` |
| `fig4_pn_benefit_harm.*` | 4: benefit against reach, and benefit against harm, by strategy | `analysis/pn_harms.py` |
| `supplementary/figS1_vds_management.*` | S1: management of VDS under SOC and POC | `plotting/plot_figS1_vds_management.py` |
| `supplementary/figS2_calibration.*` | S2: calibration fit | `plotting/plot_figS2_calibration.py` |
| `supplementary/figS3_pn_reach.*` | S3: benefit and harm against reach | `analysis/pn_harms.py` |

Run each from the repo root with `PYTHONPATH=. conda run -n stinotif4 python <script>`.

`archive/` holds superseded figures: `archive/v1/` the slide deck and the factorial analysis (care-seeking and condom
counselling) that preceded the partner-notification paper, with their scripts in `plotting/archive/`.
