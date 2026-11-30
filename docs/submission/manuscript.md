---
title: "The false-positive share of partner notifications rises as curable sexually transmitted infections decline: a modelling study of point-of-care testing and demand-side interventions in Zimbabwe"
---

Robyn M Stuart [degree], Lori M Newman [degree], Michael Marks [degree], Griffins Manguro [degree], Chido Dziva Chikwari [degree], Remco P H Peters [degree], Darcy W Rao [degree]

Gates Foundation, Seattle, WA, USA (R M Stuart [degree], L M Newman [degree], G Manguro [degree], D W Rao [degree]); MRC International Statistics and Epidemiology Group, Department of Infectious Disease Epidemiology, London School of Hygiene & Tropical Medicine, London, UK (C Dziva Chikwari [degree]); Biomedical Research and Training Institute, Harare, Zimbabwe (C Dziva Chikwari); Clinical Research Department, London School of Hygiene & Tropical Medicine, London, UK (M Marks [degree]); Hospital for Tropical Diseases, University College London Hospital, London, UK (M Marks); Division of Infection and Immunity, University College London, London, UK (M Marks); Department of Global HIV, Hepatitis and STI Programmes, World Health Organization, Geneva, Switzerland (R P H Peters [degree])

Correspondence to: Dr Robyn M Stuart, Gates Foundation, 500 Fifth Avenue North, Seattle, WA 98109, USA; [email]; [telephone]

\newpage

# Summary

**Background** Point-of-care (POC) tests for *Neisseria gonorrhoeae*, *Chlamydia trachomatis*, and *Trichomonas vaginalis* are replacing syndromic management of vaginal discharge in sub-Saharan Africa, and are expected to make partner notification more targeted. Because a test's positive predictive value falls with the prevalence of infection among those tested, we asked how the false-positive share of partner notifications changes as sexually transmitted infection (STI) programmes succeed.

**Methods** We calibrated an agent-based model of HIV, *N gonorrhoeae*, *C trachomatis*, *T vaginalis*, and non-STI causes of vaginal discharge to Zimbabwe, including the aetiology of discharge among women presenting for care. We compared syndromic standard of care with a POC panel (98% specificity; range 95–99·5%), alone and combined with a factorial of increased care-seeking, partner notification, and condom counselling, over 2027–40, across 30 parameter sets.

**Findings** POC testing alone reduced the false-positive share of female index cases from 61% (IQR 59–64) to 8·1% (7·3–9·0) and averted 7·5% (6·8–8·1) of infections. All three interventions at high intensity averted 33·3% (32·1–34·5), but lowered *N gonorrhoeae* or *C trachomatis* prevalence among women presenting with discharge from 31% to 20%, raising the false-positive share to 12·3% (11·1–14·2), or 25·1% (22·7–28·7) at 95% specificity. False-positive notifications rose from about 6800 to 43 200 per year. Holding the share at the POC-alone level required about 98·8% specificity.

**Interpretation** The false-positive burden of partner notification rises as STI programmes succeed. Test specifications should be set for the prevalence programmes aim to reach, and partner notification designed to limit the harm of a false-positive notification.

**Funding** Gates Foundation.

\newpage

# Research in context

**Evidence before this study**

We searched PubMed on Nov 30, 2026, for articles published from Jan 1, 2000, with no language restrictions. We ran three searches combining terms for partner notification ("partner notification", "partner referral", "contact tracing", "expedited partner therapy"), test performance or diagnostic approach ("point-of-care", "syndromic management", "aetiological", "positive predictive value", "false positive", "specificity", "overtreatment"), mathematical modelling, and *Neisseria gonorrhoeae*, *Chlamydia trachomatis*, *Trichomonas vaginalis*, or sexually transmitted infections. We screened 168 unique records by title and abstract. We included studies that reported the effect of point-of-care or aetiological testing on overtreatment or infections in low-income and middle-income countries, partner-notification uptake or harms in sub-Saharan Africa, or infection positivity among notified partners. Modelling studies in Zimbabwe, Kenya, and South Africa, including our own, found that point-of-care testing substantially reduces overtreatment compared with syndromic management, and that diagnostic testing of people with symptoms is an efficient use of tests. Earlier modelling set sensitivity requirements for point-of-care tests, but not specificity requirements tied to partner notification. Trials and cohort studies in Zimbabwe and South Africa found that few partners are treated under patient referral, even with aetiological diagnosis or a financial incentive, and qualitative and observational studies documented blame, relationship breakdown, and violence after disclosure. The evidence is mostly from observational studies, small trials, and models, and we did not formally assess risk of bias. We found no study that quantified how the false-positive share of partner notifications changes as the prevalence of infection among people tested falls under scaled-up STI control.

**Added value of this study**

We combined a transmission model, calibrated to Zimbabwe's HIV epidemic, its curable STI prevalence, and the aetiology of vaginal discharge among women presenting for care, with a full factorial of evidence-anchored care-seeking, partner-notification, and counselling interventions. Point-of-care testing first cuts the false-positive share of index cases and notifications. That share then climbs back up as the combined interventions reduce gonorrhoea and chlamydia, because the women presenting with discharge are increasingly those without an STI, and the number of false-positive notifications rises six-fold as more partners are notified. We quantify the test specificity needed to hold the false-positive share down.

**Implications of all the available evidence**

Partner notification reaches few partners, so each notification carries weight, for good or harm. Programmes introducing point-of-care STI tests alongside partner notification should set specificity requirements against the lower prevalence that they aim to achieve, and build partner-notification pathways that limit the harm of a false-positive notification.

\newpage

# Introduction

Curable sexually transmitted infections (STIs) remain a major cause of preventable morbidity in sub-Saharan Africa, contributing to pelvic inflammatory disease, infertility, adverse pregnancy outcomes, and HIV acquisition.^1,2^ In most of the region, women with vaginal discharge are managed with syndromic algorithms, which treat presumptively for *Neisseria gonorrhoeae* (NG), *Chlamydia trachomatis* (CT), and *Trichomonas vaginalis* (TV) on the basis of symptoms, risk assessment, and, where available, speculum examination.^1,3^ Most vaginal discharge, however, is caused by bacterial vaginosis, candidiasis, or no identified pathogen. In Zimbabwe's STI Etiology Study, fewer than half of women presenting with discharge had NG, CT, TV, or *Mycoplasma genitalium*.^4^ Syndromic management therefore overtreats substantially.^4,5^

Each presumptive STI diagnosis brings a decision about telling partners. Partner notification prevents reinfection of the index case and onward transmission. But disclosure carries documented risks of blame, accusations of infidelity, relationship breakdown, and intimate-partner violence, particularly for women.^6–8^ When the diagnosis is a false positive, these costs are borne for no clinical or epidemiological benefit.

Point-of-care (POC) aetiological tests for NG, CT, and TV are expected to reduce overtreatment, and our previous analysis estimated large reductions in unnecessary NG and CT treatment in Zimbabwe.^9^ POC testing has also been proposed as a platform for demand-side interventions. A definitive same-day diagnosis might encourage people with symptoms to seek care: across sub-Saharan Africa only 66% of women with STI symptoms do so, ranging from 38% to 86% by country.^10^ It might support more targeted partner notification, yet uptake has stayed low even with aetiological diagnosis. In the IPSAZ trial, embedded in a study of POC STI screening among pregnant women in Harare, about a quarter of index participants had a partner treated, and a financial incentive did not change this.^11^ And it might provide a moment for risk-reduction counselling, which reduced incident STIs by about 30% over 6 months in Project RESPECT.^12,13^

These interventions interact with the test's own performance. The positive predictive value of any test falls as the prevalence of infection among those tested falls. Successful STI control lowers NG and CT prevalence among women presenting with discharge, while non-STI causes of discharge are unaffected. The share of positive results, and therefore of index cases and partner notifications, that are false positives should then climb back up as a programme succeeds, eroding the reduction in false-positive notifications that replacing syndromic management with POC testing first delivers.

We used a transmission model calibrated to Zimbabwe to quantify how the false-positive share of index cases and notifications changes from syndromic management to POC testing and across increasingly successful combinations of demand-side interventions; to estimate the reduction in curable STIs that these combinations achieve and each intervention's contribution; and to identify the test specificity needed to keep the false-positive burden below a given ceiling.

# Methods

## Setting

Zimbabwe has a high burden of curable STIs: in the STICH trial's population survey, 25% of women aged 18–24 years in the control arm had CT, NG, or TV.^14^ It also has a generalised HIV epidemic and an established syndromic management programme.^3^ We modelled the national syndromic algorithm for vaginal discharge syndrome (VDS) as implemented in Zimbabwe (figure 1A); algorithms differ between settings.

## Model

We used STIsim, an open-source agent-based model built on Starsim 4.^15^ It jointly simulates HIV, NG, CT, TV, and non-STI causes of vaginal discharge in an age-structured and risk-structured heterosexual network with marital, casual, and transactional partnerships. The Zimbabwean population from 1985 is represented by 10 000 agents, scaled to UN population estimates. Background mortality excludes AIDS deaths, which the HIV model generates itself, and net emigration follows UN estimates.^16^ Agents are assigned female or male sex at birth, which determines anatomical site of infection, symptoms, and care pathways; gender identity and same-sex partnerships are not modelled. Condom use follows Zimbabwean survey data and reduces the per-act transmission probability of each infection by its condom efficacy. Symptomaticity and care-seeking for each STI follow our previous analysis.^9^ Bacterial vaginosis, candidiasis, and idiopathic discharge are modelled together as one non-sexually-transmitted condition, which arises spontaneously, is symptomatic in half of episodes, clears, and recurs. Full model details, an ODD-format description, and parameter tables are in the appendix.

## Calibration

We calibrated ten parameters: the HIV, NG, CT, and TV transmission probabilities; initial HIV prevalence and an HIV mortality multiplier; the untreated duration of asymptomatic NG; and three network parameters. Targets were HIV prevalence among adults aged 15–49 years in 2010–20; HIV prevalence, new infections, and deaths in the whole population, each averaged over 2000–09 and 2010–21;^17^ NG and TV prevalence among adults in 2015–25;^18^ NG, CT, and TV prevalence among women aged 18–24 years in the control arm of the STICH population survey in 2021–22;^14^ and the share of women presenting with VDS who had none of NG, CT, or TV in 2014–16 (about 57%).^4^ Annual NG incidence in 2015–25 was fitted within a wider tolerance, since the series is a projection;^18^ CT and TV incidence entered the goodness-of-fit score only. HIV targets before 2000 were not fitted.

Each disease's targets depended almost entirely on its own parameters. We therefore screened 500 parameter sets drawn by Latin hypercube sampling, with one seed each, and kept those reaching each disease's targets. We combined these per-disease sets into 200 candidate parameter sets and ran each with five random seeds. A parameter set was accepted only if every infection was sustained in at least four of five seeds, and every prevalence target, both HIV mortality targets, and the VDS-aetiology target lay within half a band-width of its range. Of the 200 sets, 66 were accepted, and we retained the 30 best-fitting. We validated, without fitting, against the share of VDS presentations with NG or CT (about 33%).^4^

## Standard of care

Under standard of care (SOC; figure 1A), women presenting with VDS undergo risk assessment and, where available, speculum examination to assess for cervical infection. Following our previous analysis of how the algorithm is applied in practice,^9^ 70% of women with and 50% of women without a cervical infection received NG and CT treatment, 65% received metronidazole, and 15% of women with and 25% without a cervical infection received no treatment. Men with urethral discharge received NG and CT treatment.

## Point-of-care testing

From 2027 under POC (figure 1B), people presenting with VDS or urethral discharge were tested with a multiplex NG, CT, and TV panel, as were partners attending through partner notification. The base case was 95% sensitivity and 98% specificity per pathogen, reflecting reported performance of nucleic acid amplification-based POC assays.^19,20^ Specificity was varied from 95% to 99·5%. Only people testing positive were treated, with treatment matched to the pathogen.

## Demand-side interventions

We varied three interventions, each at a baseline and three increasing levels (table 1). All started in 2027 and were layered on POC testing.

Symptomatic care-seeking was scaled by a multiplier on the probability that a person with symptomatic NG, CT, TV, or non-STI discharge seeks care. Non-STI discharge was included because a demand-generation campaign would raise care-seeking for discharge whatever its cause. The female baseline probability for NG and CT (0·49 per symptomatic episode) was multiplied by 1·2, 1·4, and 1·75. The moderate level corresponds to the regional mean care-seeking reported in Demographic and Health Surveys across 28 sub-Saharan African countries (66%), and the high level to the highest (86%).^10^

Partner notification varied two probabilities: that an index case notifies each current partner, by stable or casual partnership, and that a notified partner attends, by partnership type and partner sex. The baseline reproduces patient referral as observed in Zimbabwe.^8,11^ The highest level corresponds to provider-assisted referral or expedited partner therapy, under which 69–84% of notified partners sought treatment in small studies in sub-Saharan Africa.^21^

Condom counselling enrolled 0%, 25%, 50%, or 75% of newly treated people in a 6-month window of 30% lower susceptibility to NG, CT, and TV.^12,13^

## Scenarios

We ran SOC plus all 64 POC combinations at 98% specificity, and re-ran six of these at 95%, 99%, and 99·5% specificity: POC alone, each intervention alone at high intensity, all moderate, and all high. This gave 83 scenarios, each run for 30 parameter sets and five seeds, with seeds paired across scenarios. Outcomes were summed over 2027–40.

## Outcomes

New infections were the sum of NG, CT, and TV infections. A treatment was unnecessary if the person was not infected with the targeted pathogen at the time of treatment. Any NG, CT, or metronidazole treatment triggered partner notification. For the false-positive measures, an index case was a person receiving NG or CT treatment; people treated only with metronidazole were excluded, because metronidazole treats bacterial vaginosis as well as TV. A false-positive index case had neither NG nor CT at the time of treatment: under SOC this arises from presumptive treatment, and under POC from a false-positive test. The false-positive share was the number of false-positive index cases divided by all index cases, reported separately for women and men, and a false-positive notification was a partner notified by a false-positive index case (estimated as in the appendix). Presenter prevalence was NG or CT prevalence among women presenting with discharge, which sets the test's positive predictive value.

Uncertainty is reported as the median and IQR across parameter sets. Each intervention's contribution to infections averted was estimated by exact Shapley decomposition over the three interventions, which does not depend on the order in which they are layered. Model and analysis code are available online (see data sharing).

## Role of the funding source

[To confirm.] The study was funded by the Gates Foundation. RMS, LMN, GM, and DWR are employees of the Gates Foundation and contributed to study design, data analysis, data interpretation, and writing of the report as authors. The funder had no other role in the study.

# Results

The 30 retained parameter sets reproduced the HIV, NG, CT, and TV targets (appendix). Among women presenting with discharge in 2014–16, 52% (range 47–58) had none of NG, CT, or TV, compared with about 57% in the Zimbabwe STI Etiology Study,^4^ and 37% (29–44) had NG or CT, compared with about 33% (figure 2).

Relative to SOC, POC testing alone at 98% specificity averted 7·5% (IQR 6·8–8·1) of NG, CT, and TV infections over 2027–40, and reduced unnecessary NG and CT treatment by 97% (97–97). It cut the false-positive share of female index cases from 61% (59–64) to 8·1% (7·3–9·0), and of male index cases from 19% (17–22) to 1·1% (0·9–1·3; figure 3). False-positive notifications fell from about 91 500 to 6800 per year.

Across all scenarios, the false-positive share of female index cases tracked NG or CT prevalence among women presenting with discharge, closely following the analytic relationship 1 – positive predictive value (figure 4A). As combined interventions lowered presenter prevalence from 31% with POC alone to 24% with all interventions at moderate intensity and 20% with all at high intensity, the false-positive share rose from 8·1% to 10·2% (9·3–11·7) and 12·3% (11·1–14·2) at 98% specificity, and from 17% to 21% and 25% at 95% specificity. These shares stayed well below the SOC level of 61% (figure 4B). The number of false-positive notifications rose further, from about 6800 per year with POC alone to 24 300 (all moderate) and 43 200 (all high), nearly half the number under SOC.

Care-seeking drove most of the rise in the share. On its own at high intensity it lowered presenter prevalence to 25% and raised the share to 10·6%, because it brought more women with non-STI discharge to testing. Partner notification and condom counselling alone barely changed the share (8·6% and 8·7%). Partner notification had the largest effect on the number of false-positive notifications, because it scales all notifications: on its own at high intensity it raised them five-fold, to about 33 000 per year.

Infections averted increased with each intervention (figure 5). All interventions at moderate intensity averted 22·7% (21·4–24·1) of infections and all at high intensity 33·3% (32·1–34·5). Of the infections averted beyond POC alone at high intensity, Shapley decomposition attributed 14% (13–15) to care-seeking, 58% (56–59) to partner notification, and 28% (27–30) to condom counselling; at moderate intensity the shares were 13%, 53%, and 35%.

At 95% specificity the false-positive share of female index cases with all interventions at high intensity was 25·1% (22·7–28·7); at 99·5% it was 4·2% (3·8–4·9; table 2). Holding it at the POC-alone level at 98% specificity (8·1%) required a specificity of about 98·8%, interpolated across the sweep. Across the factorial at 98% specificity, false-positive notifications per infection averted ranged from 0·011 to 0·041 (figure 6). The ratio was lowest for POC with condom counselling alone, and highest for POC with high-intensity care-seeking and partner notification but no counselling.

# Discussion

Replacing syndromic management with POC NG, CT, and TV testing sharply reduces the share of partner notifications triggered by a false-positive diagnosis, but that gain is not permanent. As care-seeking, partner notification, and condom counselling reduce NG and CT, the women presenting with discharge are increasingly those with bacterial vaginosis, candidiasis, or no identified pathogen, so the positive predictive value of even a highly specific test falls. At 98% specificity the false-positive share of female index cases climbed back from 8% with POC alone to 12% with all interventions at high intensity, and from 17% to 25% at 95% specificity. Because the same interventions notify more partners per index case, the number of false-positive notifications rose six-fold. Meanwhile, the combined interventions averted a third of curable STI infections over 2027–40.

This is a direct consequence of the aetiology of VDS. Fewer than half of women presenting with discharge in Zimbabwe have an STI,^4^ and our calibrated model reproduces this. Non-STI discharge is unaffected by STI control, so its share of presentations can only grow as STIs decline, and partner notification triggered from the VDS pathway increasingly follows presentations in which a positive result is most likely to be wrong.

The false-positive share matters more because partner notification reaches so few partners. In the IPSAZ trial, about a quarter of women diagnosed through POC screening in antenatal care in Harare had a partner treated within 28 days, and a financial incentive did not change this.^11^ In STICH's community-based service for youth, 103 partners returned for treatment among 1807 young people offered notification slips.^8^ Where so few partners are reached, programmes will look to more intensive partner notification, such as provider-assisted referral, to close the gap. Our results show that such intensification multiplies false-positive notifications along with true ones, and does so at the point where the false-positive share is highest.

Our findings are consistent with previous modelling. We previously estimated that POC testing would largely eliminate unnecessary NG and CT treatment in Zimbabwe,^9^ and a costing analysis in South Africa estimated that GeneXpert testing could reduce excess antibiotic use by up to 88%.^22^ A model of gonorrhoea in Kenya found that diagnostic testing of people with symptoms averted more infections per test than screening.^23^ The reduction in unnecessary treatment was robust here too, at 97% across all parameter sets. What these analyses did not address is that the false-positive share of notifications is not a fixed property of the test. Earlier modelling set sensitivity requirements for POC tests,^24^ and diagnostic accuracy studies report specificity.^19^ But the positive predictive value that governs partner notification depends on prevalence among the people tested, which in our model fell by about 40% as the programme succeeded.

This has implications for procurement. Target product profiles and procurement specifications should set specificity requirements against the presenter prevalence that a programme aims to reach, not the prevalence it starts from. In our analysis, holding the false-positive share at its initial POC level required a specificity of about 98·8%, within the range reported for nucleic acid amplification-based assays.^19,20^ Where presenter prevalence is low, programmes could confirm positive results with a second test before partner notification is triggered, or use a more specific assay for that step, at additional cost per index case. Whether confirmation is affordable will depend on staff and test costs, the most influential parameters in a South African costing of aetiological testing.^22^

Partner-notification pathways can also be designed so that a false-positive notification does as little harm as possible. Provider-assisted notification removes the burden of disclosure from the index case, which young women in Cape Town said they wanted.^7^ In South Africa, intention to notify was lower among men than women, and casual partnerships were a barrier for men.^25^ Notification messages can frame the contact as a possible exposure that warrants testing rather than as a diagnosis, and partners can be routed to testing rather than presumptive treatment, as in our POC arm. Even among notified contacts of confirmed infections in the USA, about 60% had neither CT nor NG.^26^ Screening for intimate-partner violence before notification is warranted given the harms documented in the region.^6,8^ The IPSAZ findings suggest that incentives to partners alone do not raise uptake, and that packages addressing barriers for both the index case and the partner are needed.^11^

Care-seeking was the largest driver of the rise in the false-positive share, because demand generation brings more women with non-STI discharge to testing, but it contributed least to infections averted. Community mobilisation in rural South Africa identified substantial unmet need for care among people with STI-associated symptoms.^27^ More than half of NG, CT, and TV infections among women in low-income and middle-income countries are asymptomatic,^28^ so screening asymptomatic women, for example in antenatal care, would reach infections that symptomatic pathways miss. Screened populations without symptoms would, however, face the same constraint on positive predictive value. Integrating STI testing with HIV prevention, including identifying women who might benefit from pre-exposure prophylaxis, is a further use of POC testing that we did not model.

This study has limitations. Specificity was assumed independent across the three pathogens and constant over time. Bacterial vaginosis, candidiasis, and idiopathic discharge were modelled as one non-STI condition, calibrated to the share of presentations without an STI; the model does not distinguish their treatments and does not include *M genitalium*. Modelled CT incidence exceeds IHME estimates while matching prevalence in young women, suggesting shorter CT infections than the IHME estimates imply, and TV, which can cause cervicitis, was modelled as a vaginal infection only. The model has no HIV–STI cofactor, so we report no HIV outcomes. The intervention levels are anchored to observed ranges, but the highest partner-notification level corresponds to provider-assisted referral, which is not routine in Zimbabwe, and effects of condom counselling beyond 6 months were not modelled. The model represents heterosexual partnerships between people assigned female or male at birth, so our findings do not apply to men who have sex with men or gender-diverse people, whose STI epidemiology and partner-notification needs differ. Syphilis was excluded because its partner management, including presumptive partner treatment and antenatal screening, follows different logic. We report infections averted, not disability-adjusted life-years or costs. Finally, our findings are specific to Zimbabwe's prevalence and VDS aetiology, although the mechanism applies wherever non-STI causes dominate VDS.

The share of partner notifications triggered by a false-positive diagnosis falls when POC testing replaces syndromic management, then climbs back up as STIs decline. Programmes should plan test specificity and partner-notification safeguards for the prevalence they aim to reach, not the prevalence they start from.

## Contributors

[To complete. State each author's contributions, and name the authors who accessed and verified the underlying data, as LGH requires; for example, "RMS and DWR accessed and verified the data."] All authors had full access to all the data in the study and had final responsibility for the decision to submit for publication.

## Declaration of interests

[To complete from each author's ICMJE form.] RMS, LMN, GM, and DWR are employees of the Gates Foundation. [Other authors.]

## Data sharing

This modelling study used no individual participant data. The model code (STIsim and Starsim), calibration targets, accepted parameter sets, scenario definitions, and analysis code are openly available with publication at https://github.com/starsimhub/sti_notification, with no access restrictions.

## Declaration of generative AI use

[To confirm.] The authors used Claude Code (Anthropic; Claude Opus 5.5) to help write and debug model and analysis code, run the literature search through the PubMed application programming interface and screen its results, and draft and edit manuscript text. The authors reviewed and verified all outputs, including all references, and take full responsibility for the content.

## Acknowledgments

This study was funded by the Gates Foundation. [Other acknowledgments.]

\newpage

# References

1. WHO. Guidelines for the management of symptomatic sexually transmitted infections. Geneva: World Health Organization, 2021.
2. GBD 2019 Diseases and Injuries Collaborators. Global burden of 369 diseases and injuries in 204 countries and territories, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019. *Lancet* 2020; **396:** 1204–22.
3. Ministry of Health and Child Care. Zimbabwe national guidelines for the management of sexually transmitted infections. Harare: Ministry of Health and Child Care, 2019. [Verify title and year.]
4. Chirenje ZM, Dhibi N, Handsfield HH, et al. The etiology of vaginal discharge syndrome in Zimbabwe: results from the Zimbabwe STI Etiology Study. *Sex Transm Dis* 2018; **45:** 422–28.
5. Zemouri C, Wi TE, Kiarie J, et al. The performance of the vaginal discharge syndromic management in treating vaginal and cervical infection: a systematic review and meta-analysis. *PLoS One* 2016; **11:** e0163365.
6. Mathews C, Kalichman MO, Laubscher R, et al. Sexual relationships, intimate partner violence and STI partner notification in Cape Town, South Africa: an observational study. *Sex Transm Infect* 2018; **94:** 144–50.
7. Bennin F, Sindelo S, Mahlalela NB, et al. "I wish someone else could notify the partner": barriers to STI partner notification identified and experienced by young women and health care workers in Cape Town, South Africa. *Front Reprod Health* 2025; **7:** 1640282.
8. Lariat J, Chikwari CD, Dauya E, et al. "It's not safe for me and what would it achieve?" Acceptability of patient-referral partner notification for sexually transmitted infections to young people, a mixed methods study from Zimbabwe. *Sex Reprod Health Matters* 2023; **31:** 2220188.
9. Stuart RM, Newman LM, Manguro G, et al. Reduction in overtreatment of gonorrhoea and chlamydia through point-of-care testing compared with syndromic management for vaginal discharge: a modelling study for Zimbabwe. *Sex Transm Infect* 2026; **102 (suppl 2):** s62–68.
10. Seidu AA, Aboagye RG, Okyere J, Adu C, Aboagye-Mensah R, Ahinkorah BO. Towards the prevention of sexually transmitted infections (STIs): healthcare-seeking behaviour of women with STIs or STI symptoms in sub-Saharan Africa. *Sex Transm Infect* 2023; **99:** 296–302.
11. Martin K, Mackworth-Young CRS, Nyamwanza R, et al. Financial incentives to improve uptake of partner treatment for sexually transmitted infections in antenatal care: a cluster randomised trial in Zimbabwe. *Lancet Glob Health* 2025; **13:** e2097–110.
12. Kamb ML, Fishbein M, Douglas JM Jr, et al. Efficacy of risk-reduction counseling to prevent human immunodeficiency virus and sexually transmitted diseases: a randomized controlled trial. *JAMA* 1998; **280:** 1161–67.
13. Henderson JT, Senger CA, Henninger M, Bean SI, Redmond N, O'Connor EA. Behavioral counseling interventions to prevent sexually transmitted infections: updated evidence report and systematic review for the US Preventive Services Task Force. *JAMA* 2020; **324:** 682–99.
14. Dziva Chikwari C, Dauya E, Simms V, et al. Effect of a community-based intervention for sexually transmitted infections on population-level prevalence among youth in Zimbabwe (STICH): a cluster-randomised trial. *Lancet Glob Health* 2025; **13:** e134–45.
15. Institute for Disease Modeling. STIsim: an agent-based model of sexually transmitted infections. https://github.com/starsimhub/stisim (accessed Nov 30, 2026).
16. UN Department of Economic and Social Affairs, Population Division. World population prospects 2022. New York: United Nations, 2022.
17. UNAIDS. AIDSinfo: Zimbabwe HIV estimates. https://aidsinfo.unaids.org (accessed [date]).
18. Institute for Health Metrics and Evaluation. GBD results tool. https://vizhub.healthdata.org/gbd-results/ (accessed [date]).
19. Garrett N, Mitchev N, Osman F, et al. Diagnostic accuracy of the Xpert CT/NG and OSOM Trichomonas Rapid assays for point-of-care STI testing among young women in South Africa: a cross-sectional study. *BMJ Open* 2019; **9:** e026888.
20. Harding-Esch EM, Cousins EC, Chow SC, et al. A 30-min nucleic acid amplification point-of-care test for genital Chlamydia trachomatis infection in women: a prospective, multi-center study of diagnostic accuracy. *EBioMedicine* 2018; **28:** 120–27.
21. Taleghani S, Joseph-Davey D, West SB, Klausner HJ, Wynn A, Klausner JD. Acceptability and efficacy of partner notification for curable sexually transmitted infections in sub-Saharan Africa: a systematic review. *Int J STD AIDS* 2019; **30:** 292–303.
22. Lekodeba NA, Snyman K, Nichols BE, Jamieson L. Leveraging current capacity to address the high prevalence of Chlamydia trachomatis, Neisseria gonorrhoeae, and Trichomonas vaginalis in South Africa: modelling potential costs and benefits of near point-of-care GeneXpert testing for STIs. *PLOS Glob Public Health* 2026; **6:** e0004480.
23. Michalow J, Cori A, Kimani J, Bhattacharjee P, Boily MC, Imai-Eaton JW. Optimal deployment of gonorrhoea point-of-care tests: modeling the potential impact of diagnostic confirmation testing and screening strategies across five priority populations in Kenya. *J Infect Dis* 2026; **234:** e714–23.
24. Vickerman P, Watts C, Alary M, Mabey D, Peeling RW. Sensitivity requirements for the point of care diagnosis of Chlamydia trachomatis and Neisseria gonorrhoeae in women. *Sex Transm Infect* 2003; **79:** 363–67.
25. Da Costas Dias B, Kufa T, Kularatne RS. Factors associated with partner notification intentions among symptomatic sexually transmitted infection service attendees in South Africa. *S Afr Med J* 2023; **113:** 91–97.
26. Llata E, Danforth B, Tang J, et al. Infection positivity among sexual contacts to chlamydia and gonorrhea, STI Surveillance Network, 2021–2023. *Sex Transm Dis* 2025; **52:** 654–58.
27. Hoffman CM, Fritz L, Matlakala N, et al. Community-based strategies to identify the unmet need for care of individuals with sexually transmitted infection-associated symptoms in rural South Africa. *Trop Med Int Health* 2019; **24:** 987–93.
28. Fortas C, Delarocque-Astagneau E, Randremanana RV, Crucitti T, Huynh BT. Asymptomatic infections with Chlamydia trachomatis, Neisseria gonorrhoeae, and Trichomonas vaginalis among women in low- and middle-income countries: a systematic review and meta-analysis. *PLOS Glob Public Health* 2024; **4:** e0003226.

\newpage

# Tables

**Table 1: Intervention levels**

| Intervention | Parameter | Baseline | Low | Moderate | High |
|---|---|---:|---:|---:|---:|
| Care-seeking | Multiplier on symptomatic care-seeking (female NG and CT probability) | 1·0 (0·49) | 1·2 (0·59) | 1·4 (0·69) | 1·75 (0·86) |
| Partner notification | Notify, stable or casual partner | 20% or 10% | 30% or 15% | 45% or 25% | 60% or 35% |
| | Attend, male partner, stable or casual | 50% or 25% | 60% or 35% | 70% or 45% | 85% or 65% |
| | Attend, female partner, stable or casual | 80% or 50% | 85% or 55% | 85% or 60% | 90% or 70% |
| | Effective reach, male partner, stable or casual | 10% or 2·5% | 18% or 5% | 32% or 11% | 51% or 23% |
| Condom counselling | Coverage of newly treated people (30% lower susceptibility for 6 months) | 0% | 25% | 50% | 75% |

Effective reach is the probability that a given male partner of a female index case is notified and attends. Care-seeking levels are anchored to Seidu and colleagues;^10^ partner-notification levels to Lariat and colleagues,^8^ Martin and colleagues,^11^ and Taleghani and colleagues;^21^ and condom counselling to Kamb and colleagues^12^ and Henderson and colleagues.^13^

**Table 2: Specificity sweep, 2027–40**

| Scenario | Specificity | Infections averted, % | False-positive share of female index cases, % | False-positive notifications per year | Presenter NG or CT prevalence, % |
|---|---|---|---|---|---|
| POC alone | 95% | 7·5 (6·8–8·1) | 17·1 (15·7–19·4) | 15 700 | 31·4 |
| | 98% | 7·5 (6·8–8·1) | 8·1 (7·3–9·0) | 6800 | 31·4 |
| | 99% | 7·5 (6·8–8·1) | 4·5 (4·1–5·1) | 3700 | 31·4 |
| | 99·5% | 7·5 (6·8–8·1) | 2·5 (2·4–2·9) | 2100 | 31·4 |
| All moderate | 95% | 22·8 (21·6–24·2) | 21·3 (19·4–24·2) | 55 700 | 24·2 |
| | 98% | 22·7 (21·4–24·1) | 10·2 (9·3–11·7) | 24 300 | 24·3 |
| | 99% | 22·6 (21·4–23·9) | 5·8 (5·3–6·8) | 13 800 | 24·3 |
| | 99·5% | 22·5 (21·3–23·9) | 3·4 (3·1–4·0) | 8400 | 24·3 |
| All high | 95% | 33·6 (32·3–34·8) | 25·1 (22·7–28·7) | 100 000 | 19·6 |
| | 98% | 33·3 (32·1–34·5) | 12·3 (11·1–14·2) | 43 200 | 19·7 |
| | 99% | 33·3 (32·0–34·4) | 7·0 (6·3–8·2) | 24 600 | 19·7 |
| | 99·5% | 33·2 (32·0–34·4) | 4·2 (3·8–4·9) | 15 000 | 19·8 |

Data are median (IQR) across 30 parameter sets, or median. Infections averted are NG, CT, and TV infections relative to standard of care. Notifications are scaled to the population of Zimbabwe. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. POC=point-of-care.

\newpage

# Figure legends

**Figure 1: Management of vaginal discharge syndrome under the two diagnostic strategies**

(A) Syndromic standard of care, as applied in practice in Zimbabwe: after risk assessment and, where available, speculum examination, the share of women with (blue) and without (pink) cervical infection receiving each treatment combination. (B) Point-of-care testing for NG, CT, and TV, with treatment matched to the identified infections and presumptive treatment for bacterial vaginosis. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. BV=bacterial vaginosis. VDS=vaginal discharge syndrome. POC=point-of-care.

**Figure 2: Aetiology of vaginal discharge among women presenting for care, 2014–16**

Vertical bars show the median share of women presenting with VDS who carry each combination of infections (marked by the dots below), across the 30 calibrated parameter sets (five seeds each); the 5% of presentations in which no infection was present at the time of presentation are not shown. Horizontal bars show the share carrying each infection. The inset compares the model with the Zimbabwe STI Etiology Study, which was a calibration target (no NG, CT, or TV) and a validation (NG or CT). Non-STI=bacterial vaginosis, candidiasis, or idiopathic discharge. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. VDS=vaginal discharge syndrome.

**Figure 3: Unnecessary treatment and false-positive notifications under standard of care and point-of-care testing alone, 2027–40**

Annual treatment courses for gonorrhoea, chlamydia, and trichomoniasis, and VDS treatment events in women, divided into warranted and unnecessary courses; and annual notifications of male partners by female index cases, divided into those triggered by true-positive and false-positive index cases. Percentages are the unnecessary share. POC testing at 98% specificity. VDS=vaginal discharge syndrome. POC=point-of-care.

**Figure 4: The false-positive share of index cases rises as presenter prevalence falls**

(A) False-positive share of female NG or CT index cases against NG or CT prevalence among women presenting for testing, for each scenario and parameter set (points) at four test specificities, with the analytic relationship 1 – positive predictive value (lines). (B) False-positive share by intervention intensity and specificity; bars show medians and error bars IQRs across parameter sets, and the dashed line the standard-of-care level. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. POC=point-of-care.

**Figure 5: Infections averted by combining point-of-care testing with demand-side interventions, 2027–40**

Heatmaps show the median percentage reduction in cumulative NG, CT, and TV infections relative to standard of care for each combination of care-seeking, partner notification, and condom counselling, layered on POC testing at 98% specificity. The right panel shows Shapley shares of infections averted beyond POC alone, attributed to each intervention, when all three are at low, moderate, or high intensity. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. POC=point-of-care.

**Figure 6: False-positive notifications per infection averted, 2027–40**

Each point is one of the 64 POC scenarios at 98% specificity, coloured by partner-notification intensity, showing the median infections averted relative to standard of care and the median number of false-positive notifications per infection averted. POC=point-of-care.
