# The Lancet Global Health submission

The requirements are in `docs/tlgh-info-for-authors.pdf` (August 2026). Edit
`manuscript_src.md`, then run `python docs/submission/build.py` from the repo root.
The build writes `manuscript.md` and `manuscript.docx` and reports reference and
word counts. Citation keys in {braces} map to `REFS` in `build.py`.
`docs/sti_manuscript_v3.md` is the superseded working draft.

The appendix is `appendix_src.md`. Build it with `python docs/submission/build_appendix.py`, which writes
`appendix.pdf` and needs pandoc, tectonic and poppler from the `pandoc` conda env.
Tables S5–S9 are filled from the calibration and results files. The cover letter is
`cover_letter.md`, with a `.docx` built by pandoc.

The literature search behind Research in context is in `lit_search/`.

## Figures

The journal wants editable vector files. Each script writes PNG, PDF and SVG to
`figures/`.

| Figure | File | Script |
|---|---|---|
| 1 | `fig1_algos.png` | No script. Needs the editable PowerPoint source. |
| 2 | `fig_slide4_etiology.*` | `plotting/plot_slide4_etiology.py`, reading `results/vds_etiology_presenters_ensemble.csv` from `diagnostics/vds_etiology_ensemble.py` |
| 3 | `fig_slide5.*` | `plotting/plot_slide5.py` |
| 4 | `fig_fp_mechanism.*` | `analysis/fp_harms.py` |
| 5 | `fig_slide12.*` | `plotting/plot_slide12.py` |
| 6 | `fig_harm_benefit.*` | `analysis/fp_harms.py` |
| S1 | `supplementary/fig_calibration.*` | `plotting/plot_appendix_calibration.py` |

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
- **Figure 1:** fix the legend for the blue and pink boxes, and give the speculum examination equal weight with risk assessment.
- **Appendix placeholder:** the sources for the condom-use, ART and VMMC inputs (section 1.6).
- **Cover letter placeholders:** the date, the email, whether the work has been presented or preprinted, and co-author approval. The letter is uploaded at the "Enter Comments" step.
- **Presenter age range:** the VDS-aetiology target and Figure 2 count presenting women of all ages. Restricting to 15–49 lowers the share without NG/CT/TV from 52% to 47%. Check which matches the Zimbabwe STI Etiology Study's eligibility.
- **HIV at older ages:** modelled HIV prevalence among women aged 50–64 in 2027 is about 52%, against roughly 13–25% in ZIMPHIA. It is in the appendix caveats, and the age figure (`figures/supplementary/fig_epi_overview.png`) is left out.
- **Not needed at submission:** the signed forms are requested after peer review, and the Equitable Partnership Declaration at revision.
