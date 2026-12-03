# The Lancet Global Health submission

The requirements are in `docs/tlgh-info-for-authors.pdf` (August 2026). Edit
`manuscript_src.md`, then run `python docs/submission/build.py` from the repo root.
The build writes `manuscript.md` and `manuscript.docx` and reports reference and
word counts. Citation keys in {braces} map to `REFS` in `build.py`.
`docs/sti_manuscript_v3.md` is the superseded working draft.

The appendix is `appendix_src.md`. Build it with `python docs/submission/build_appendix.py`, which writes
`appendix.pdf` and needs pandoc, tectonic and poppler from the `pandoc` conda env.
Tables S6–S10 are filled from the calibration and results files. The cover letter is
`cover_letter.md`, with a `.docx` built by pandoc.

The literature searches, for Research in context and for the partner-notification strategies, are in `lit_search/`. The SAGER checklist is `sager_checklist.md`.

## Figures

The journal wants editable vector files. Each script writes PNG, PDF and SVG to
`figures/`. Result numbers in the text and tables 2–3 come from `results/pn_*.csv`, made by
`analysis/pn_harms.py`; `build.py` fills the `[[...]]` tokens.

| Figure | File | Script |
|---|---|---|
| 1 | `fig1_vds_aetiology.*` | `plotting/plot_fig1_vds_aetiology.py`, reading `results/vds_etiology_presenters_ensemble.csv` from `diagnostics/vds_etiology_ensemble.py` |
| 2 | `fig2_cascade_notifications.*` | `plotting/plot_fig2_cascade_notifications.py`, reading `results/care_cascade.csv` from `diagnostics/care_cascade.py` |
| 3 | `fig3_pn_benefit_harm.*` | `analysis/pn_harms.py` |
| 4 | `fig4_specificity_prevalence.*` | `plotting/plot_fig4_specificity_prevalence.py` |
| S1 | `supplementary/figS1_vds_management.*` | `plotting/plot_figS1_vds_management.py` (probabilities read from `interventions.py`) |
| S2 | `supplementary/figS2_calibration.*` | `plotting/plot_figS2_calibration.py` |
| S3 | `supplementary/figS3_pn_reach.*` | `analysis/pn_harms.py` |

Scenario runs (DESIGN=pn in `run_scenarios.py`, 42 cells including the WHO target-product-profile cells),
with output in `results/scenarios_pn.kavg.csv`:

```
DESIGN=pn P_MTNZ_NEG=0.8 OUT_TAG=_pn N_SEEDS=5 N_WORKERS=150 PYTHONPATH=. python run_scenarios.py
```

## Still to do before submission

Square-bracketed placeholders in `manuscript_src.md`:
- Authors' degrees, the corresponding author's email and telephone, and a check of the affiliations.
- Contributors: name the authors who accessed and verified the data.
- Declaration of interests.
- Role of the funding source: confirm the wording, since four authors are employed by the funder.
- AI declaration: confirm the wording.
- Access dates for the UNAIDS and IHME references.
- The title and year of the Zimbabwe MoHCC STI guidelines.

Other checks:
- **Screening:** check the literature screening in `lit_search/README.md`.
- **[verify] flags in the manuscript:** the Gray 2008 quotation, and the violence and abandonment arithmetic from Mathews 2018.
- **EPT and NG:** EPT is modelled as oral treatment (CT, TV) only, with partners of index cases treated for NG referred to the clinic at current attendance rates; check that this is the right comparison. Zimbabwe's legal position on EPT is still unconfirmed.
- **Appendix placeholder:** the sources for the condom-use, ART and VMMC inputs (section 1.6).
- **Cover letter placeholders:** the date, the email, whether the work has been presented or preprinted, and co-author approval. The letter is uploaded at the "Enter Comments" step.
- **Presenter age range:** the VDS-aetiology target and Figure 2 count presenting women of all ages. Restricting to 15–49 lowers the share without NG/CT/TV from 52% to 47%. Check which matches the Zimbabwe STI Etiology Study's eligibility.
- **HIV at older ages:** modelled HIV prevalence among women aged 50–64 in 2027 is about 52%, against roughly 13–25% in ZIMPHIA. It is in the appendix caveats, and the age figure (`figures/archive/v1/supplementary/fig_epi_overview.png`) is left out.
- **Not needed at submission:** the signed forms are requested after peer review, and the Equitable Partnership Declaration at revision.
