---
title: "Weighing the harms and benefits of partner notification for curable STIs in Zimbabwe: a modelling study"
---

Robyn M Stuart [degree], Lori M Newman [degree], Michael Marks [degree], Griffins Manguro [degree], Chido Dziva Chikwari [degree], Remco P H Peters [degree], Darcy W Rao [degree]

Gates Foundation, Seattle, WA, USA (R M Stuart [degree], L M Newman [degree], G Manguro [degree], D W Rao [degree]); MRC International Statistics and Epidemiology Group, Department of Infectious Disease Epidemiology, London School of Hygiene & Tropical Medicine, London, UK (C Dziva Chikwari [degree]); Biomedical Research and Training Institute, Harare, Zimbabwe (C Dziva Chikwari); Clinical Research Department, London School of Hygiene & Tropical Medicine, London, UK (M Marks [degree]); Hospital for Tropical Diseases, University College London Hospital, London, UK (M Marks); Division of Infection and Immunity, University College London, London, UK (M Marks); Department of Global HIV, Hepatitis and STI Programmes, World Health Organization, Geneva, Switzerland (R P H Peters [degree])

Correspondence to: Dr Robyn M Stuart, Gates Foundation, 500 Fifth Avenue North, Seattle, WA 98109, USA; [email]; [telephone]

\newpage

# Summary

**Background** Partner notification for curable sexually transmitted infections (STIs) in sub-Saharan Africa relies mostly on women telling their partners, which risks blame, abandonment, and violence. Most women treated syndromically for vaginal discharge have no STI, and point-of-care tests that could change this are in development. We estimated the benefits and harms of partner notification under syndromic management and point-of-care testing.

**Methods** We used an agent-based model of HIV, *Neisseria gonorrhoeae*, *Chlamydia trachomatis*, *Trichomonas vaginalis*, and non-STI vaginal discharge calibrated to Zimbabwe. We compared no partner notification with current patient referral, enhanced counselling, higher referral, expedited partner therapy, notification of past partners, and a sweep of partner reach, under syndromic management and point-of-care testing, over 2027–40. Harms were the notifications women made, and unwarranted notifications, those made by women without an STI.

**Findings** Under syndromic management, current patient referral averted 2·2% (95% UI 1·6–2·8) of infections, and 56·7% of women's notifications were unwarranted: 66·2 unwarranted notifications per 100 infections averted. With point-of-care testing at 98% specificity, patient referral averted 5·1% (95% UI 4·1–5·7), with 2·3 unwarranted notifications per 100 infections averted. Averting 10% of infections required reaching 27% of stable partners with testing, as the best patient referral observed in Zimbabwe does, and 60% under syndromic management; expedited partner therapy averted 17·9% (95% UI 15·8–20·2).

**Interpretation** Under syndromic management, partner notification asks women to make many unwarranted disclosures for little benefit. Accurate diagnosis makes it defensible, but meaningful benefit needs partner notification to reach many more partners than it does now.

**Funding** Gates Foundation.

\newpage

# Research in context

**Evidence before this study**

We searched PubMed on Nov 30, 2026, for articles published from Jan 1, 2000, with no language restrictions, combining terms for partner notification ("partner notification", "partner referral", "contact tracing", "expedited partner therapy"), diagnostic approach and accuracy ("point-of-care", "syndromic management", "aetiological", "positive predictive value", "false positive", "specificity"), mathematical modelling, and gonorrhoea, chlamydia, trichomoniasis, or sexually transmitted infections. We screened 168 records by title and abstract, and searched separately for evaluations of partner-notification strategies in sub-Saharan Africa. Under patient referral, few partners are treated: about a quarter of pregnant women in a Zimbabwean trial had a partner attend, and a financial incentive did not change this. Enhanced counselling, text-message reminders, and incentives had small or no effects in regional trials; expedited partner therapy increased the number of partners treated, but outcomes were mostly self-reported. Qualitative and observational studies documented blame, abandonment, and violence after women notified partners. Modelling studies had estimated the effect of point-of-care testing on overtreatment, but none had weighed the benefit of partner notification against the number of disclosures it requires, or how diagnostic accuracy changes that balance. The evidence is mostly from observational studies and small trials, and we did not formally assess risk of bias.

**Added value of this study**

Using a transmission model calibrated to Zimbabwe, including the aetiology of vaginal discharge among women presenting for care, we estimated the infections averted by partner-notification strategies alongside the notifications women are asked to make, and the share of those that follow a diagnosis without an STI. Under syndromic management, most notifications by women are unwarranted and current partner notification averts few infections. Point-of-care testing reduces unwarranted notifications by more than 90% and roughly doubles the benefit of the same reach, but notification must reach about a quarter of stable partners, as only the best patient referral or expedited partner therapy does, to avert 10% of infections.

**Implications of all the available evidence**

Programmes should weigh the harms of asking women to notify partners against a small benefit, particularly when the diagnosis is syndromic. Where point-of-care tests are introduced, specifications for their specificity should account for the notifications that each false-positive result triggers, and partner notification should be paired with partner treatment that does not depend on women persuading partners to attend.

\newpage

# Introduction

Curable sexually transmitted infections (STIs) remain a major cause of preventable morbidity in sub-Saharan Africa, contributing to pelvic inflammatory disease, infertility, and adverse pregnancy outcomes.^1^ In most of the region, women with vaginal discharge are managed with syndromic algorithms that treat presumptively for *Neisseria gonorrhoeae* (NG), *Chlamydia trachomatis* (CT), and *Trichomonas vaginalis* (TV).^1,2^ Yet most vaginal discharge is caused by bacterial vaginosis, candidiasis, or no identified pathogen: in Zimbabwe's STI Etiology Study, fewer than half of women presenting with discharge had NG, CT, TV, or *Mycoplasma genitalium*.^3^ Syndromic management therefore overtreats.^4,5^

Each treated woman is also asked to tell her partners. Partner notification aims to prevent reinfection and onward transmission, and is a standard part of STI case management.^1^ In Zimbabwe, as across much of the region, it relies on patient referral: the woman is given a slip and asked to inform her partners. Few partners are reached. In the IPSAZ trial in antenatal care in Harare, about a quarter of women had a partner attend for treatment, and a financial incentive did not change this;^6^ among young people in the STICH trial, 103 partners returned among 1807 people offered slips.^7^ Notification also carries risks that fall mostly on women: blame, accusations of infidelity, abandonment, and violence.^7–9^ When the woman has no STI, these risks are borne for no benefit.

Screening programmes have long been judged against the principle that all screening programmes do harm and some do good as well [verify quotation].^10^ Partner notification has rarely been held to the same standard. Two developments make the question timely. Point-of-care (POC) tests for NG, CT, and TV that could replace syndromic diagnosis are in development, and WHO target product profiles set their minimal clinical specificity at 90% for NG, 98% for CT, and 99% for TV.^11^ Each false-positive result would trigger notification. And strategies to strengthen partner notification, from enhanced counselling to expedited partner therapy (EPT), have been evaluated in the region with mixed results.^12–14^

We used a transmission model calibrated to Zimbabwe to estimate the infections averted by partner-notification strategies and the notifications they require of women, under syndromic management and under POC testing; to identify how many partners notification must reach to avert a meaningful share of infections; and to assess how test specificity changes the share of notifications that are unwarranted.

# Methods

## Setting and model

Zimbabwe has a high burden of curable STIs: in the STICH trial's population survey, 25% of women aged 18–24 years in the control arm had CT, NG, or TV.^15^ We used STIsim, an open-source agent-based model built on Starsim 4.^16^ It simulates HIV, NG, CT, TV, and non-STI causes of vaginal discharge in an age-structured and risk-structured heterosexual network with stable, casual, and transactional partnerships. The Zimbabwean population from 1985 is represented by 10 000 agents, scaled to UN population estimates, with background mortality excluding AIDS deaths and net emigration following UN estimates.^17^ HIV is included because it shapes mortality, partnership structure, and the calibration of the network; the model has no HIV–STI cofactor, and we report no HIV outcomes. Agents are assigned female or male sex at birth, which determines anatomical site of infection, symptoms, and care pathways; gender identity and same-sex partnerships are not modelled. Symptomaticity and care-seeking for each STI follow our previous analysis.^5^ Bacterial vaginosis, candidiasis, and idiopathic discharge are modelled together as one non-sexually-transmitted condition, whose episodes arise spontaneously, are symptomatic in half of cases, clear, and recur. The model and parameter tables are described in the appendix.

## Calibration

We calibrated ten parameters (the HIV, NG, CT, and TV transmission probabilities; initial HIV prevalence and an HIV mortality multiplier; the untreated duration of asymptomatic NG; and three network parameters) to HIV prevalence, incidence, and deaths since 2000;^18^ NG and TV prevalence and NG incidence among adults;^19^ NG, CT, and TV prevalence among women aged 18–24 years in the STICH control arm;^15^ and the share of women presenting with vaginal discharge syndrome (VDS) who had none of NG, CT, or TV (about 57%).^3^ Of 200 candidate parameter sets, 66 met every acceptance criterion, and we retained the 30 best-fitting (appendix).

## Diagnosis and treatment

Under standard of care (SOC), women presenting with VDS undergo risk assessment and speculum examination (figure 1A). Following our previous analysis of how the algorithm is applied in practice,^5^ 70% of women with and 50% of women without a cervical infection received NG and CT treatment, 65% received metronidazole, and men with urethral discharge received NG and CT treatment. In POC scenarios (figure 1B), from 2027 people presenting with discharge and partners attending through notification were tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen, and treated for each infection they tested positive for. Women who tested negative received presumptive metronidazole for bacterial vaginosis with probability 0·8. We varied specificity from 95% to 99·5%, and also used the WHO minimal and optimal specificities for each pathogen.^11^ POC tests with this performance are not yet available; the POC scenarios describe what such tests would do.

## Partner notification

Any NG, CT, or metronidazole treatment made the treated person an index case, except presumptive metronidazole after a negative POC test. Each current partner of an index case was notified with a probability that depended on partnership type, and each notified partner attended with a probability that depended on partnership type and the partner's sex. Attending partners were managed syndromically under SOC and tested under POC. A partner who attended and was then treated could notify their own partners, but not the index case who had notified them. Transactional partnerships were not notified.

Under current patient referral, calibrated to observations in Zimbabwe,^6,7^ the stable male partner of a female index case was notified with probability 0·20 and attended with probability 0·50, so was reached 10% of the time; casual partners were reached 2·5% of the time. From 2027, we compared this with no partner notification and five strategies drawn from evaluations in sub-Saharan Africa (table 1): referral at the level observed among pregnant women in IPSAZ;^6^ enhanced counselling, which raised notification by men and of casual partners but not by women in a Cape Town trial;^13^ EPT, under which partners received the oral part of the index case's treatment (for CT and TV) without being tested, with uptake from Kenyan and Ugandan studies;^14,20,21^ because NG treatment is injectable, partners of index cases treated for NG were also referred to the clinic, attending as under current referral; and patient referral or EPT extended to partnerships that had ended in the previous 3 months. We do not model financial incentives or text-message reminders, which had no significant effect in regional trials,^6,22^ or provider referral, which is not used for curable STIs in Zimbabwe. EPT is not part of Zimbabwean practice, and we treat it as hypothetical. To ask how good notification must be, we also swept the share of current stable partners reached from 5% to 90%, with casual partners reached half as often.

## Scenarios and outcomes

Each partner-notification strategy, and each level of the reach sweep, was run under SOC and POC (30 cells), with current referral and EPT also run at each other specificity (12 cells), for 30 parameter sets and five seeds each. Outcomes were summed over 2027–40. Infections averted were NG, CT, and TV infections averted relative to no partner notification under the same diagnostic strategy. Notifications by women were male partners notified by female index cases. A notification was unwarranted if the index case had none of NG, CT, or TV at the time of the treatment that triggered it, whether after syndromic treatment, a false-positive test, or metronidazole for non-STI discharge. Each notification was attributed to its index case, so unwarranted notifications are counted directly. Uncertainty is reported as the median and 95% uncertainty interval (UI) across parameter sets. The model and analysis code are openly available (see data sharing).

## Role of the funding source

[To confirm.] The study was funded by the Gates Foundation. RMS, LMN, GM, and DWR are employees of the Gates Foundation and contributed to study design, data analysis, data interpretation, and writing of the report as authors. The funder had no other role in the study.

# Results

The retained parameter sets reproduced the HIV, NG, CT, and TV targets (appendix). Among women presenting with discharge in 2014–16, 52% (range 47–58) had none of NG, CT, or TV, compared with about 57% in the Zimbabwe STI Etiology Study, and 37% (29–44) had NG or CT, compared with about 33% (figure 2).^3^

Under SOC, current patient referral averted 2·2% (95% UI 1·6–2·8) of NG, CT, and TV infections over 2027–40 relative to no partner notification (table 2). Women made 98 100 (95% UI 90 900–105 300) notifications per year, of which 56·7% (95% UI 52·3–64·9) were unwarranted, because most women treated for discharge had no STI. That is 66·2 unwarranted notifications for every 100 infections averted. Stronger notification under SOC raised the benefit and the harm together: EPT averted 10·2% (95% UI 8·1–12·5) of infections, while unwarranted notifications by women rose to 216 500 per year.

With POC testing at 98% specificity, the same patient referral averted 5·1% (95% UI 4·1–5·7) of infections, and 7·7% (95% UI 6·1–9·9) of women's 55 400 notifications per year were unwarranted: 2·3 per 100 infections averted (table 2, figure 3). Women made fewer notifications than under SOC because fewer were treated, and the partners they notified were more often infected, so each partner reached did more good.

The benefit of partner notification depended on how many partners it reached (figure 3A). With POC testing, averting 5% of infections required reaching 13% of current stable partners, and averting 10% required 27%, with women making about 74 100 notifications per year, of which about 6100 were unwarranted. Under SOC, averting 10% required reaching 60% of stable partners and about 178 500 unwarranted notifications by women per year. Current referral reaches 10% of stable partners. With POC testing, enhanced counselling averted 6·7% (95% UI 5·4–7·5) of infections; referral at the IPSAZ level, which reaches a quarter of stable partners, 11·3% (95% UI 9·5–12·7); and EPT, which reaches about two-thirds, 17·9% (95% UI 15·8–20·2) (figure 4).

Extending notification to partnerships that had ended in the previous 3 months nearly tripled the notifications women made under POC testing, from 55 400 to 157 400 per year, and raised infections averted from 5·1% to 6·8%.

Specificity determined the unwarranted share under POC testing (table 3). Under current referral, unwarranted notifications by women fell from 10 500 per year at 95% specificity to 1100 at 99·5%, while infections averted were unchanged. At the WHO minimal specificities, 15·0% (95% UI 12·6–19·2) of women's notifications were unwarranted, and at the optimal specificities, 1·7% (95% UI 1·2–2·2).

# Discussion

Partner notification for curable STIs has a cost that is rarely counted: the disclosures it asks of women. Under syndromic management, current patient referral in our model averted about 2% of infections, while more than half the notifications women made followed a diagnosis without an STI, two for every three infections averted. Strengthening notification under syndromic management raised the benefit and the unwarranted notifications together. Accurate POC diagnosis changed the balance: unwarranted notifications fell to fewer than three per 100 infections averted, and the same reach did more than twice the good. But even with accurate diagnosis, notification had to reach about a quarter of stable partners, more than twice what patient referral achieves among young people in Zimbabwe, before it averted 10% of infections: about what referral achieved among pregnant women in IPSAZ, and less than EPT.

The finding under syndromic management follows from the aetiology of vaginal discharge. Fewer than half of women presenting with discharge in Zimbabwe have an STI,^3^ and syndromic management treats many of the rest, so most of the women asked to notify have nothing to notify. The partners they do notify are less often infected, so the same reach does less good. Programmes should therefore weigh whether to ask women treated syndromically for vaginal discharge, without an aetiological diagnosis, to notify partners at all, given a benefit of a few per cent of infections and the harms documented in the region.^7–9^ In Cape Town, women who notified partners reported violence after 0·9% of notifications and abandonment after 3·3%,^8^ and in a trial of enhanced counselling, abandonment rose with more notification.^13^ Applied to the 56 000 unwarranted notifications by women per year under syndromic management, these rates would mean about 500 women reporting violence and 1800 abandonment each year after notifying a partner of an infection they did not have [verify: Mathews rates are self-reported, per partner notified, from Cape Town].

Our results are consistent with the evidence on partner notification in sub-Saharan Africa. A systematic review found that about half of index cases notified a partner, and a quarter of those had a partner who sought care;^12^ trials of enhanced counselling, text-message reminders, and incentives found small or no effects.^6,13,22^ EPT increased the number of partners treated, and in a Cochrane review reduced reinfection of the index case (risk ratio 0·71), although the effect was attenuated when trials with high attrition were excluded (0·80, 95% CI 0·62–1·04).^23^ In Kenya, women experiencing intimate-partner violence were less likely to take up EPT,^20^ which suggests that women weigh these risks when they can choose. Outcomes in the regional studies were largely self-reported.^14,21^ EPT is also limited by NG treatment: first-line treatment is injectable ceftriaxone, which cannot be handed to a partner, so EPT can deliver only CT and TV treatment. Partners of index cases treated for NG, who include most women treated syndromically, still have to attend a clinic, and in our model they did so at the rates of current referral.

POC tests for NG, CT, and TV are in development, and WHO target product profiles specify their minimal and optimal performance.^11^ Our results add a reason to aim for high specificity: every false-positive result asks a woman to notify a partner of an infection she does not have. At the WHO minimal specificities, including 90% for NG, the unwarranted share of notifications was 15·0%, compared with 1·7% at the optimal specificities. A lateral flow assay for NG recently met the minimal specificity requirement.^24^ Where tests of modest specificity are used, positive results could be confirmed before notification is advised.

This study has strengths. The model was calibrated to Zimbabwe's HIV epidemic, to STI prevalence among adults and young women, and to the aetiology of vaginal discharge among women presenting for care, which drives the unwarranted share. Partner-notification strategies were drawn from regional trials, and unwarranted notifications were counted directly, by index case, rather than inferred.

There are limitations. We counted notifications, not the harms that follow them, and the harms of a notification differ by relationship and circumstance; we do not model violence. The effects of strategies come from small studies with mostly self-reported outcomes, and we have no data on notification of past partners. The reach sweep is stylised: partners reached were assumed to be treated. Transactional partnerships, and men who have sex with men and gender-diverse people, were not modelled. Specificity was assumed independent across pathogens. The model overestimates CT incidence relative to IHME estimates while matching prevalence in young women, and overestimates HIV prevalence among women aged 50 years or older; the model has no HIV–STI cofactor, so this affects STI outcomes only through shared behaviour. Our calibrated share of presenting women with an STI is slightly higher than observed (37% *vs* 33% with NG or CT), which, if anything, understates the unwarranted share. We report infections averted, not disability-adjusted life-years or costs. Findings are specific to Zimbabwe, although the mechanism applies wherever most vaginal discharge is not caused by an STI.

All partner notification does harm, and some does good. Under syndromic management, partner notification for curable STIs does little good relative to the disclosures it asks of women. Accurate diagnosis makes it defensible, and only partner notification that reaches far more partners than it does today would reduce transmission meaningfully.

## Contributors

[To complete. State each author's contributions, and name the authors who accessed and verified the underlying data, as LGH requires; for example, "RMS and DWR accessed and verified the data."] All authors had full access to all the data in the study and had final responsibility for the decision to submit for publication.

## Declaration of interests

[To complete from each author's ICMJE form.] RMS, LMN, GM, and DWR are employees of the Gates Foundation. [Other authors.]

## Data sharing

This modelling study used no individual participant data. The model code (STIsim and Starsim), calibration targets, accepted parameter sets, scenario definitions, and analysis code are openly available with publication at https://github.com/starsimhub/sti_notification, with no access restrictions.

## Declaration of generative AI use

[To confirm.] The authors used Claude Code (Anthropic; Claude Opus 5.5) to help write and debug model and analysis code, run literature searches through the PubMed application programming interface and screen their results, and draft and edit manuscript text. The authors reviewed and verified all outputs, including all references, and take full responsibility for the content.

## Acknowledgments

This study was funded by the Gates Foundation. [Other acknowledgments.]

\newpage

# References

1. WHO. Guidelines for the management of symptomatic sexually transmitted infections. Geneva: World Health Organization, 2021.
2. Ministry of Health and Child Care. Zimbabwe national guidelines for the management of sexually transmitted infections. Harare: Ministry of Health and Child Care, 2019. [Verify title and year.]
3. Chirenje ZM, Dhibi N, Handsfield HH, et al. The etiology of vaginal discharge syndrome in Zimbabwe: results from the Zimbabwe STI Etiology Study. *Sex Transm Dis* 2018; **45:** 422–28.
4. Zemouri C, Wi TE, Kiarie J, et al. The performance of the vaginal discharge syndromic management in treating vaginal and cervical infection: a systematic review and meta-analysis. *PLoS One* 2016; **11:** e0163365.
5. Stuart RM, Newman LM, Manguro G, et al. Reduction in overtreatment of gonorrhoea and chlamydia through point-of-care testing compared with syndromic management for vaginal discharge: a modelling study for Zimbabwe. *Sex Transm Infect* 2026; **102 (suppl 2):** s62–68.
6. Martin K, Mackworth-Young CRS, Nyamwanza R, et al. Financial incentives to improve uptake of partner treatment for sexually transmitted infections in antenatal care: a cluster randomised trial in Zimbabwe. *Lancet Glob Health* 2025; **13:** e2097–110.
7. Lariat J, Chikwari CD, Dauya E, et al. "It's not safe for me and what would it achieve?" Acceptability of patient-referral partner notification for sexually transmitted infections to young people, a mixed methods study from Zimbabwe. *Sex Reprod Health Matters* 2023; **31:** 2220188.
8. Mathews C, Kalichman MO, Laubscher R, et al. Sexual relationships, intimate partner violence and STI partner notification in Cape Town, South Africa: an observational study. *Sex Transm Infect* 2018; **94:** 144–50.
9. Bennin F, Sindelo S, Mahlalela NB, et al. "I wish someone else could notify the partner": barriers to STI partner notification identified and experienced by young women and health care workers in Cape Town, South Africa. *Front Reprod Health* 2025; **7:** 1640282.
10. Gray JA, Patnick J, Blanks RG. Maximising benefit and minimising harm of screening. *BMJ* 2008; **336:** 480–83.
11. WHO. Point-of-care tests for sexually transmitted infections: target product profiles. Geneva: World Health Organization, 2023.
12. Taleghani S, Joseph-Davey D, West SB, Klausner HJ, Wynn A, Klausner JD. Acceptability and efficacy of partner notification for curable sexually transmitted infections in sub-Saharan Africa: a systematic review. *Int J STD AIDS* 2019; **30:** 292–303.
13. Mathews C, Lombard C, Kalichman M, et al. Effects of enhanced STI partner notification counselling and provider-assisted partner services on partner referral and the incidence of STI diagnosis in Cape Town, South Africa: randomised controlled trial. *Sex Transm Infect* 2021; **97:** 38–44.
14. Nuwaha F, Kambugu F, Nsubuga PS, Höjer B, Faxelid E. Efficacy of patient-delivered partner medication in the treatment of sexual partners in Uganda. *Sex Transm Dis* 2001; **28:** 105–10.
15. Dziva Chikwari C, Dauya E, Simms V, et al. Effect of a community-based intervention for sexually transmitted infections on population-level prevalence among youth in Zimbabwe (STICH): a cluster-randomised trial. *Lancet Glob Health* 2025; **13:** e134–45.
16. Institute for Disease Modeling. STIsim: an agent-based model of sexually transmitted infections. https://github.com/starsimhub/stisim (accessed Nov 30, 2026).
17. UN Department of Economic and Social Affairs, Population Division. World population prospects 2022. New York: United Nations, 2022.
18. UNAIDS. AIDSinfo: Zimbabwe HIV estimates. https://aidsinfo.unaids.org (accessed [date]).
19. Institute for Health Metrics and Evaluation. GBD results tool. https://vizhub.healthdata.org/gbd-results/ (accessed [date]).
20. Juma L, Thayalan S, Rono B, et al. Expedited partner therapy uptake and STI clearance among cisgender women in a prospective study in Kenya. *Sex Transm Dis* 2026; published online Nov 25. https://doi.org/10.1097/OLQ.0000000000002446.
21. Omollo V, Bukusi EA, Kidoguchi L, et al. A pilot evaluation of expedited partner treatment and partner human immunodeficiency virus self-testing among adolescent girls and young women diagnosed with Chlamydia trachomatis and Neisseria gonorrhoeae in Kisumu, Kenya. *Sex Transm Dis* 2021; **48:** 766–72.
22. Parkes-Ratanshi R, Mbazira Kimeze J, Nakku-Joloba E, et al. Low male partner attendance after syphilis screening in pregnant women leads to worse birth outcomes: the Syphilis Treatment of Partners (STOP) randomised control trial. *Sex Health* 2020; **17:** 214–22.
23. Ferreira A, Young T, Mathews C, Zunza M, Low N. Strategies for partner notification for sexually transmitted infections, including HIV. *Cochrane Database Syst Rev* 2013; **10:** CD002843.
24. Peters RPH, Klausner JD, Mazzola L, et al. Novel lateral flow assay for point-of-care detection of Neisseria gonorrhoeae infection in syndromic management settings: a cross-sectional performance evaluation. *Lancet* 2024; **403:** 657–64.

\newpage

# Tables

**Table 1: Partner-notification strategies, from 2027**

| Strategy | Notification of current partners | Attendance | Stable male partner of a female index case reached | Basis |
|---|---|---|---|---|
| No partner notification | None | .. | 0% | Reference |
| Patient referral (current) | Stable 20%, casual 10% | Male partners: stable 50%, casual 25%; female partners: stable 80%, casual 50% | 10% | Calibrated to observations in Zimbabwe |
| Patient referral, IPSAZ-like | Stable 50%, casual 25% | As current | 25% | Antenatal care in Harare |
| Enhanced counselling | Stable: by men 27%, by women 20%; casual 15% | As current | 10% | Cape Town randomised trial |
| Expedited partner therapy (hypothetical) | Stable 75%, casual 40% (offered EPT) | 90% take oral treatment for CT and TV, without testing; partners of an index case treated for NG are also referred for injectable treatment, attending as current | 68% (oral treatment) | Kenya and Uganda |
| Plus past partners | Partnerships ended in the previous 3 months: patient referral 15% × 25%; EPT 25% × 90% | .. | .. | Extrapolated |
| Reach sweep | A share *r* of current stable partners and *r*/2 of casual partners reached, *r* from 5% to 90% | .. | *r* | Stylised |

Notification and attendance are probabilities per partner. Sources: IPSAZ,^6^ STICH,^7^ enhanced counselling,^13^ and expedited partner therapy.^14,20,21^ EPT=expedited partner therapy.

**Table 2: Benefits and harms of partner-notification strategies, 2027–40**

| Strategy | Infections averted, % | Notifications by women per year | Unwarranted notifications by women per year | Unwarranted, % | Unwarranted per 100 infections averted |
|---|---|---|---|---|---|
| **Syndromic management** | | | | | |
| Patient referral (current) | 2·2 (1·6–2·8) | 98 100 (90 900–105 300) | 56 000 (51 800–61 300) | 56·7 (52·3–64·9) | 66·2 (48·4–78·7) |
| Enhanced counselling | 2·9 (2·2–3·9) | 111 000 (102 200–119 000) | 60 000 (55 200–65 300) | 53·6 (48·3–62·0) | 52·6 (39·0–65·0) |
| Patient referral, IPSAZ-like | 5·2 (4·2–6·5) | 248 000 (227 300–267 300) | 144 300 (131 400–155 000) | 57·5 (52·5–65·2) | 68·3 (51·7–79·8) |
| Patient referral plus past partners | 3·1 (2·3–4·1) | 189 700 (174 100–213 500) | 69 000 (63 300–75 400) | 36·0 (31·1–42·2) | 55·1 (43·1–74·7) |
| Expedited partner therapy | 10·2 (8·1–12·5) | 354 600 (329 100–377 400) | 216 500 (198 900–234 500) | 60·4 (55·4–68·1) | 53·1 (40·2–70·5) |
| Expedited partner therapy plus past partners | 14·3 (10·8–18·0) | 466 300 (433 200–509 500) | 237 600 (218 100–258 700) | 50·1 (45·5–56·9) | 41·6 (32·4–55·7) |
| **Point-of-care testing (98% specificity)** | | | | | |
| Patient referral (current) | 5·1 (4·1–5·7) | 55 400 (44 800–67 600) | 4400 (3800–4800) | 7·7 (6·1–9·9) | 2·3 (1·7–2·8) |
| Enhanced counselling | 6·7 (5·4–7·5) | 67 400 (53 500–81 500) | 4700 (4000–5100) | 6·7 (5·4–8·9) | 1·8 (1·4–2·2) |
| Patient referral, IPSAZ-like | 11·3 (9·5–12·7) | 136 700 (106 400–162 900) | 11 400 (10 200–12 400) | 8·3 (6·7–11·0) | 2·7 (2·1–3·3) |
| Patient referral plus past partners | 6·8 (5·4–7·9) | 157 400 (129 100–189 800) | 5300 (4600–5900) | 3·3 (2·5–4·2) | 2·1 (1·6–2·5) |
| Expedited partner therapy | 17·9 (15·8–20·2) | 186 000 (142 600–219 200) | 17 400 (15 700–18 500) | 9·2 (7·7–12·6) | 2·5 (2·1–3·1) |
| Expedited partner therapy plus past partners | 23·7 (20·1–26·5) | 288 900 (235 400–354 200) | 18 900 (17 400–20 100) | 6·3 (5·2–8·4) | 2·1 (1·7–2·7) |

Data are median (95% UI) across 30 parameter sets. Infections averted are NG, CT, and TV infections relative to no partner notification under the same diagnostic strategy. Notifications by women are male partners notified by female index cases. Unwarranted notifications are made by index cases with none of NG, CT, or TV at the time of treatment. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

**Table 3: Unwarranted notifications by women under point-of-care testing, by test specificity, 2027–40**

| Specificity | Strategy | Unwarranted notifications by women per year | Unwarranted, % | Infections averted, % |
|---|---|---|---|---|
| WHO minimal (NG 90%, CT 98%, TV 99%) | Patient referral (current) | 9400 (8500–10 200) | 15·0 (12·6–19·2) | 5·1 (4·1–5·7) |
|  | Expedited partner therapy | 37 300 (34 000–39 500) | 18·2 (14·7–23·4) | 17·9 (15·9–20·2) |
| 95% | Patient referral (current) | 10 500 (9600–11 300) | 16·5 (14·1–21·5) | 5·1 (4·1–5·7) |
|  | Expedited partner therapy | 42 000 (38 600–44 300) | 20·0 (16·3–25·8) | 18·0 (16·0–20·3) |
| 98% | Patient referral (current) | 4400 (3800–4800) | 7·7 (6·1–9·9) | 5·1 (4·1–5·7) |
|  | Expedited partner therapy | 17 400 (15 700–18 500) | 9·2 (7·7–12·6) | 17·9 (15·8–20·2) |
| 99% | Patient referral (current) | 2200 (1800–2600) | 4·1 (2·9–5·3) | 5·1 (4·1–5·7) |
|  | Expedited partner therapy | 8800 (8000–9400) | 5·0 (4·0–6·7) | 17·8 (15·8–20·1) |
| 99·5% | Patient referral (current) | 1100 (870–1300) | 2·2 (1·4–2·8) | 5·1 (4·1–5·7) |
|  | Expedited partner therapy | 4400 (4000–4900) | 2·6 (2·0–3·3) | 17·8 (15·8–20·1) |
| WHO optimal (NG 99%, CT and TV 99·9%) | Patient referral (current) | 880 (710–1100) | 1·7 (1·2–2·2) | 5·1 (4·1–5·7) |
|  | Expedited partner therapy | 3500 (3100–4100) | 2·1 (1·6–2·9) | 17·8 (15·8–20·1) |

Data are median (95% UI) across 30 parameter sets. Specificity applies to each of NG, CT, and TV unless shown by pathogen. WHO minimal and optimal specificities are from the WHO target product profiles for point-of-care STI tests; optimal specificities of 100% were modelled as 99·9%, and NG >98% as 99%. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

\newpage

# Figure legends

**Figure 1: Management of vaginal discharge syndrome under the two diagnostic strategies**

(A) Syndromic standard of care, as applied in practice in Zimbabwe: after risk assessment and speculum examination, the share of women with (blue) and without (pink) cervical infection receiving each treatment combination. (B) Point-of-care testing for NG, CT, and TV, with treatment matched to the identified infections; 80% of women testing negative receive presumptive treatment for bacterial vaginosis. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. BV=bacterial vaginosis. VDS=vaginal discharge syndrome. POC=point-of-care.

**Figure 2: Aetiology of vaginal discharge among women presenting for care, 2014–16**

Vertical bars show the median share of women presenting with VDS who carry each combination of infections (marked by the dots below), across the 30 calibrated parameter sets (five seeds each); the 5% of presentations in which no infection was present at the time of presentation are not shown. Horizontal bars show the share carrying each infection. The inset compares the model with the Zimbabwe STI Etiology Study, which was a calibration target (no NG, CT, or TV) and a validation (NG or CT). Non-STI=bacterial vaginosis, candidiasis, or idiopathic discharge. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. VDS=vaginal discharge syndrome.

**Figure 3: Benefit and harm of partner notification by the share of partners reached, 2027–40**

(A) NG, CT, and TV infections averted relative to no partner notification, and (B) unwarranted notifications by women per year, against the share of current stable partners reached (casual partners are reached half as often), under syndromic management and point-of-care testing at 98% specificity. Lines show medians and shaded bands 95% UIs across 30 parameter sets; dotted lines mark 5% and 10% of infections averted. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

**Figure 4: Infections averted and unwarranted notifications by partner-notification strategy, 2027–40**

Each point is a strategy under syndromic management or point-of-care testing at 98% specificity, showing the median and 95% UI across 30 parameter sets of infections averted relative to no partner notification and unwarranted notifications by women per year (log scale). EPT=expedited partner therapy.
