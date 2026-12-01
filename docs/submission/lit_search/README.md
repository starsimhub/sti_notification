# Literature searches

1. Research in context panel (30 Nov 2026), below.
2. Partner-notification strategies (1 Dec 2026), at the end: the evidence behind the scenarios in table 1.

# Literature search for the Research in context panel

Run on 30 Nov 2026 with `pubmed_search.py` (NCBI E-utilities). Publication dates
1 Jan 2000 to 30 Nov 2026, with no language restriction. The deduplicated records
are in `records_2026-11-30.tsv`.

| Search | Records | Query |
|---|---:|---|
| 1. PN and test accuracy | 82 | ("partner notification" OR "partner referral" OR "contact tracing" OR "expedited partner therapy") AND ("point-of-care" OR "syndromic management" OR "etiological" OR "aetiological" OR "positive predictive value" OR "false positive" OR "specificity") AND (gonorrhoea OR gonorrhea OR chlamydia OR trichomon* OR "sexually transmitted") |
| 2. Modelling of POC or syndromic management in LMICs | 51 | (model* OR simulation) AND ("point-of-care" OR "syndromic management" OR "etiological management" OR "aetiological management") AND (gonorrhoea OR gonorrhea OR chlamydia OR trichomon* OR "vaginal discharge") AND (Africa OR "low-income" OR "middle-income" OR LMIC) |
| 3. PPV and overtreatment in VDS | 44 | ("positive predictive value" OR "false positive" OR overtreatment) AND ("vaginal discharge" OR "syndromic management") AND (gonorrhoea OR gonorrhea OR chlamydia) |

That gives 168 unique records. Claude Code screened them on title and
abstract. RMS still needs to check the screening.

Inclusion criterion: the study reports at least one of the following.
- The effect of POC or aetiological testing on overtreatment or infections, compared with syndromic management, in a low-income or middle-income country.
- Partner-notification uptake or harms in sub-Saharan Africa.
- Infection positivity among notified partners.

## Records judged relevant

| PMID | Study | Relevance |
|---|---|---|
| 41644303 | Stuart 2026, Sex Transm Infect | Our previous model: POC vs syndromic overtreatment in Zimbabwe |
| 41842612 | Michalow 2026, J Infect Dis | Kenya NG model; prioritise diagnostic confirmation among symptomatic attendees over screening |
| 42497228 | Lekodeba 2026, PLOS Glob Public Health | South Africa GeneXpert costs; excess antibiotic use reduced by up to 88% |
| 14573829 | Vickerman 2003, Sex Transm Infect | Model of POC *sensitivity* requirements; specificity not addressed |
| 17012515 | Vickerman 2006, Sex Transm Infect | POC cost-effectiveness among FSW (model) |
| 12916139 | 2003, Sex Transm Dis | Cost-effectiveness of NG/CT protocols for women in Africa |
| 20660594 | Cornier 2010, Sex Transm Infect | VDS algorithm cost-effectiveness (Bulgaria) |
| 27706174 | Zemouri 2016, PLoS One | Meta-analysis: VDS syndromic management performance |
| 30782948 | Garrett 2019, BMJ Open | Xpert CT/NG specificity 97·6% (CT), 100% (NG) in young South African women |
| 36250382 | 2023, Clin Infect Dis | POC STI testing in HVTN702 (South Africa) |
| 41240948 | Martin 2025, Lancet Glob Health | IPSAZ: partner treated for 27% (control) vs 29% (US$3 incentive) |
| 37593222 | Dziva Chikwari 2023, EClinicalMedicine | STICH intervention: partner returned for 103/1807 |
| 36757077 | Da Costa Dias 2023, S Afr Med J | PN intention lower in men and with casual partners |
| 40587331 | Llata 2025, Sex Transm Dis | ~60% of notified contacts of CT/NG had neither (USA) |
| 38781286 | Fortas 2024, PLOS Glob Public Health | Meta-analysis: >50% of CT/NG/TV in LMIC women asymptomatic |

No record quantified how the false-positive share of partner notifications
changes as prevalence among those tested falls. Lariat 2023, Mathews 2018,
Bennin 2025 and Taleghani 2019 (PN harms and uptake) were known beforehand and
did not match the search strings.

# Partner-notification strategies

The evidence for the strategies in table 1 is in `docs/pn_strategies_review.md`. It was gathered on
30 Nov 2026 from PubMed and Europe PMC searches plus citation-chasing, and every PMID in it was
retrieved and read. Those exploratory queries were not saved, so on 1 Dec 2026 the search was rerun as
one reproducible query with `pn_strategy_search.py`. Publication dates were 1 Jan 1990 to 30 Nov 2026,
with no language restriction. The 477 records are in `records_pn_strategies_2026-12-01.tsv`.

Query: ("partner notification" OR "partner referral" OR "partner services" OR "expedited partner
therapy" OR "patient-delivered partner therapy" OR "partner therapy" OR "partner treatment" OR "contact
slip\*" OR "contact tracing") AND (gonorrhoea OR gonorrhea OR chlamydia OR trichomon\* OR syphilis OR
"sexually transmitted" OR STI OR STIs OR STD OR "vaginal discharge" OR "urethral discharge") AND (Africa
OR "sub-Saharan" OR one of 18 country names; see the script).

Inclusion criterion: the study reports, for curable STIs in sub-Saharan Africa, partner-notification
uptake (partners notified, attending, or treated, per index case or per partner), a comparison of
strategies, or harms of notification.

The query retrieves 43 of the 48 PMIDs cited in the review. The other five are outside its scope by
design and were found by citation-chasing: two global systematic reviews (Trelle 2007, 17237298;
Woodward 2024, 38754986), a trial in Bangladesh (Alam 2011, 20656725), and two HIV partner-services
trials in Malawi (Rosenberg 2015, 26520928; Choko 2021, 34143996). The 477 records have not been
screened in full. RMS should check whether any study missing from the review would change table 1.
