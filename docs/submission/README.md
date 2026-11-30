# The Lancet Global Health submission

The requirements are in `docs/tlgh-info-for-authors.pdf` (August 2026). Edit
`manuscript_src.md`, then run `python docs/submission/build.py` from the repo root.
The build writes `manuscript.md` and `manuscript.docx` and reports reference and
word counts. Citation keys in {braces} map to `REFS` in `build.py`.
`docs/sti_manuscript_v3.md` is the superseded working draft.

The literature search behind Research in context is in `lit_search/`.

## Figures

The journal wants editable vector files. Each script writes PNG, PDF and SVG to
`figures/`.

| Figure | File | Script |
|---|---|---|
| 1 | `fig1_algos.png` | No script. Needs the editable PowerPoint source. |
| 2 | `fig_slide4_etiology.*` | `plotting/plot_slide4_etiology.py` |
| 3 | `fig_slide5.*` | `plotting/plot_slide5.py` |
| 4 | `fig_fp_mechanism.*` | `analysis/fp_harms.py` |
| 5 | `fig_slide12.*` | `plotting/plot_slide12.py` |
| 6 | `fig_harm_benefit.*` | `analysis/fp_harms.py` |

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
- **Figure 2:** it shows 2027–40 under SOC. The calibration comparison in Results is for 2014–16, which is in the appendix only.
- **Appendix:** a single PDF with a table of contents and page numbers. It holds the ODD description, parameter tables, calibration fit and validation, time series, and full factorial results.
- **Cover letter:** uploaded at the "Enter Comments" step.
- **Not needed at submission:** the signed forms are requested after peer review, and the Equitable Partnership Declaration at revision.
