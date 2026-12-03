---
title: "Weighing the harms and benefits of partner notification for curable STIs in Zimbabwe: a modelling study"
---

Robyn M Stuart, Lori M Newman, Michael Marks, Griffins Manguro, Chido Dziva Chikwari, Remco P H Peters, Darcy W Rao

\newpage

# Summary

**Background** Partner notification for curable sexually transmitted infections (STIs) in sub-Saharan Africa relies mostly on women telling their partners, which risks blame, abandonment, and violence. Most women treated syndromically for vaginal discharge have no STI, and point-of-care tests that could change this are in development. We estimated the benefits and harms of partner notification under syndromic management and point-of-care testing.

**Methods** We used an agent-based model of HIV, *Neisseria gonorrhoeae*, *Chlamydia trachomatis*, *Trichomonas vaginalis*, and non-STI vaginal discharge calibrated to Zimbabwe. We compared no partner notification with current patient referral, enhanced counselling, higher referral, expedited partner therapy, notification of past partners, and a sweep of partner reach, under syndromic management and point-of-care testing, over 2027–40. Endpoints were infections, total notifications women made, and unwarranted notifications (those made by women without an STI).

**Findings** Under syndromic management, current patient referral averted 2·6% (95% UI 2·2–3·2) of infections, and 53·3% of women's notifications were unwarranted, with 35·5 unwarranted notifications per 100 infections averted. With point-of-care testing at 98% specificity, patient referral averted 5·9% (95% UI 5·1–6·8), with 2·1 unwarranted notifications per 100 infections averted. Averting 10% of infections required reaching 22% of stable partners with testing, as the best patient referral observed in Zimbabwe does, and 48% under syndromic management; expedited partner therapy averted 22·5% (95% UI 20·1–25·2).

**Interpretation** Under syndromic management, partner notification means many unwarranted disclosures for little benefit. Accurate diagnosis changes this cost-to-benefit ratio, but health benefits remain muted under most feasible rates of partner notification.

**Funding** Gates Foundation.

\newpage

# Research in context

**Evidence before this study**

We searched PubMed on Nov 30, 2026, for articles published from Jan 1, 2000, with no language restrictions, combining terms for partner notification ("partner notification", "partner referral", "contact tracing", "expedited partner therapy"), diagnostic approach and accuracy ("point-of-care", "syndromic management", "aetiological", "positive predictive value", "false positive", "specificity"), mathematical modelling, and gonorrhoea, chlamydia, trichomoniasis, or sexually transmitted infections. We screened 168 records by title and abstract, and searched separately for evaluations of partner-notification strategies in sub-Saharan Africa. Under patient referral, few partners are treated: about a quarter of pregnant women in a Zimbabwean trial had a partner attend, and a financial incentive did not change this. Enhanced counselling, text-message reminders, and incentives had small or no effects in regional trials; expedited partner therapy increased the number of partners treated, but outcomes were mostly self-reported. Qualitative and observational studies documented blame, abandonment, and violence after women notified partners. Modelling studies had estimated the effect of point-of-care testing on overtreatment, but none had weighed the benefit of partner notification against the number of disclosures it requires, or how diagnostic accuracy changes that balance. The evidence is mostly from observational studies and small trials.

**Added value of this study**

Using a transmission model calibrated to Zimbabwe, including the aetiology of vaginal discharge among women presenting for care, we estimated the infections averted by partner-notification strategies alongside the notifications women are asked to make, and the share of those that follow a diagnosis without an STI. Under syndromic management, most notifications by women are unwarranted and current partner notification averts few infections. Point-of-care testing reduces unwarranted notifications by more than 90% and roughly doubles the benefit of the same reach, but notification must reach about a quarter of stable partners, as only the best patient referral or expedited partner therapy does, to avert 10% of infections.

**Implications of all the available evidence**

Programmes should weigh the harms of asking women to notify partners against a small benefit, particularly when the diagnosis is syndromic. Where point-of-care tests are introduced, specifications for their specificity should account for the notifications that each false-positive result triggers, and partner notification should be paired with partner treatment that does not depend on women persuading partners to attend.

\newpage

# Introduction

Curable sexually transmitted infections (STIs) remain a major cause of preventable morbidity in sub-Saharan Africa, contributing to pelvic inflammatory disease, infertility, and adverse pregnancy outcomes.^1^ In most of the region, women with vaginal discharge are managed with syndromic algorithms that treat presumptively for *Neisseria gonorrhoeae* (NG), *Chlamydia trachomatis* (CT), and *Trichomonas vaginalis* (TV).^1,2^ Yet most vaginal discharge is caused by bacterial vaginosis, candidiasis, or no identified pathogen: in Zimbabwe's STI Etiology Study, fewer than half of women presenting with discharge had NG, CT, TV, or *Mycoplasma genitalium*.^3^ Syndromic management therefore overtreats.^4,5^

Partner notification aims to prevent reinfection and onward transmission, and is a standard part of STI case management.^1^ In Zimbabwe, as across much of the region, it relies on patient referral: the woman is given a slip and asked to inform her partners. In the IPSAZ trial in antenatal care in Harare, about a quarter of women had a partner attend for treatment, and a financial incentive did not change this;^6^ among young people in the STICH trial, 103 partners returned among 1807 people offered slips.^7^ Notification also carries risks that fall mostly on women: blame, accusations of infidelity, abandonment, and violence.^7–9^ When the woman has no STI, these risks are borne for no benefit.

Screening programmes have historically been judged against the principle that all screening programmes do harm and some do good as well.^10^ A similar principle applies to partner notification, a topic that warrants revisiting in the context of potential forthcoming point-of-care (POC) tests for NG, CT, and TV that could replace syndromic diagnosis. WHO target product profiles set the minimal clinical specificity for these tests at 90% for NG, 98% for CT, and 99% for TV.^11^ The share of positive results that are false depends on both the specificity of a test and the prevalence of infection among the people tested, and every false-positive result would lead to a notification. Strategies to strengthen partner notification, from enhanced counselling to expedited partner therapy (EPT), have been evaluated in the region with mixed results.^12–14^

We used a transmission model calibrated to Zimbabwe to estimate the infections averted by partner-notification strategies and the notifications they require of women, under syndromic management and under POC testing; to identify how many partners notification must reach to avert a meaningful share of infections; and to assess how test specificity changes the share of notifications that are unwarranted.

# Methods

## Setting and model

Zimbabwe has a high burden of curable STIs: in the STICH trial's population survey, 25% of women aged 18–24 years in the control arm had CT, NG, or TV.^15^ We used STIsim, an open-source agent-based model built on Starsim.^16^ It simulates HIV, NG, CT, TV, and non-STI causes of vaginal discharge in an age-structured and risk-structured heterosexual network with stable, casual, and transactional partnerships. The Zimbabwean population from 1985 is represented by 10,000 agents, scaled to UN population estimates, with background mortality excluding AIDS deaths and net emigration following UN estimates.^17^ HIV is included because it shapes mortality, partnership structure, and the calibration of the network. For women, the probabilities that an infection becomes symptomatic (NG 0·13, CT 0·30, TV 0·60) and that a woman with symptoms seeks care (0·49) are those estimated by calibration to Zimbabwean data in our previous analysis;^5^ for men, the probabilities of symptoms (NG 0·65, CT 0·54, TV 0·50) are from published estimates (appendix table S4). Bacterial vaginosis, candidiasis, and idiopathic discharge are modelled together as one non-sexually-transmitted condition, whose episodes arise spontaneously, are symptomatic in half of cases, clear, and recur. The model and parameter tables are described in the appendix.

## Calibration

We calibrated ten parameters (the HIV, NG, CT, and TV transmission probabilities; initial HIV prevalence and an HIV mortality multiplier; the untreated duration of asymptomatic NG; and three network parameters) to HIV prevalence, incidence, and deaths since 2000;^18^ NG, CT, and TV prevalence and NG incidence among adults;^19^ NG, CT, and TV prevalence among women aged 18–24 years in the STICH control arm;^15^ and the share of women presenting with vaginal discharge syndrome (VDS) who had none of NG, CT, or TV (about 57%).^3^ Because each pathogen's targets depended almost entirely on its own parameters, we calibrated in two stages. We drew 3000 parameter sets from the prior distributions by Latin hypercube sampling, ran each once, and kept for each pathogen the sets that fitted its own targets; we then ran 2000 combinations of these, each with five seeds. Of the 2000, 443 met every acceptance criterion, and we retained the best-fitting 50 (2·5% of the candidates; appendix).

## Diagnosis and treatment

Under standard of care (SOC), women presenting with VDS undergo risk assessment and speculum examination (appendix figure S1). Following our previous analysis of how the algorithm is applied in practice,^5^ we assume that 70% of women with and 50% of women without a cervical infection received NG and CT treatment, 65% received metronidazole, and 90% of men with urethral discharge received NG and CT treatment. In POC scenarios, from 2027 people presenting with discharge and partners attending through notification were tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen, and treated for each infection they tested positive for. Women who tested negative received presumptive metronidazole for bacterial vaginosis with probability 0·8. We varied specificity from 95% to 99·5%, and also used the WHO minimal and optimal specificities for each pathogen.^11^ POC tests with this performance are not yet available and should be considered hypothetical.

## Partner notification

Under SOC, NG or CT treatment made the treated person an index case; women treated with metronidazole alone were not asked to notify partners. Under POC, treatment for a positive NG, CT, or TV test did, but presumptive metronidazole after a negative test did not. Under current patient referral, each current partner of an index case was notified with probability 0·20 (stable partnerships) or 0·10 (casual), and each notified partner attended with a probability that depended on partnership type and the partner's sex: 0·50 for stable and 0·25 for casual male partners, and 0·80 and 0·50 for female partners. The stable male partner of a female index case was therefore reached 10% of the time, and a casual male partner 2·5% of the time, consistent with observations in Zimbabwe.^6,7^ Transactional partnerships were not notified. Attending partners were managed syndromically under SOC and tested under POC. A partner who attended and was then treated could notify their own partners, but not the index case who had notified them.

From 2027, we compared current patient referral with no partner notification and five strategies drawn from evaluations in sub-Saharan Africa (table 1): referral at the level observed among pregnant women in IPSAZ;^6^ enhanced counselling, which raised notification by men and of casual partners but not by women in a Cape Town trial;^13^ EPT, under which partners received the oral part of the index case's treatment (for CT and TV) without being tested, with uptake from Kenyan and Ugandan studies;^14,20,21^ because NG treatment is injectable, partners of index cases treated for NG were also referred to the clinic, attending as under current referral; and patient referral or EPT extended to partnerships that had ended in the previous 3 months. We do not model financial incentives or text-message reminders, which had no significant effect in regional trials,^6,22^ or provider referral, which is not used for curable STIs in Zimbabwe. EPT is not part of Zimbabwean practice, and we treat it as hypothetical. To ask how good notification must be, we also swept the share of current stable partners reached from 5% to 90%, with casual partners reached half as often.

## Scenarios and outcomes

Each partner-notification strategy, and each level of the reach sweep, was run under SOC and POC (30 cells), with current referral and EPT also run at three other specificities and, with no notification, at the two WHO specificity profiles (12 cells), for 50 parameter sets and five seeds each. Outcomes were summed over 2027–40. Infections averted were NG, CT, and TV infections averted relative to no partner notification under the same diagnostic strategy. Notifications by women were male partners notified by female index cases. A notification was unwarranted if the index case had none of NG, CT, or TV at the time of the treatment that triggered it, whether after syndromic treatment, a false-positive test, or metronidazole for non-STI discharge. Each notification was attributed to its index case, so unwarranted notifications are counted directly. Uncertainty is reported as the median and 95% uncertainty interval (UI) across parameter sets. In a one-way sensitivity analysis, we varied two parameters that were fixed in the calibration, without recalibrating: care-seeking for non-STI discharge (0·15 and 0·45, against 0·30), which sets how many women without an STI are treated syndromically, and the concurrency of medium-risk adults (halved and doubled), which sets how many current partners an index case has (appendix table S11). The model and analysis code are openly available (see data sharing).

## Role of the funding source

RMS, LMN, GM, and DWR are employees of the Gates Foundation and contributed to study design, data analysis, data interpretation, and writing of the report as authors. The funder had no other role in the study.

# Results

Among women presenting with vaginal discharge syndrome over 2014–16, our calibrated model estimates that 53% (range 49–59) had none of NG, CT, or TV, compared with about 57% in the Zimbabwe STI Etiology Study, and 32% (26–35) had NG or CT, compared with about 33% (figure 1).^3^

Under SOC, most NG infections in women that were cured were cured incidentally (figure 2A). Of every 100 new NG infections in women over 2027–40, 13 caused symptoms and 6 led the woman to present with discharge. Treatment cured 16: 4 in women whose gonorrhoea brought them to care, 10 in women presenting with discharge caused by a coinfection, whose gonorrhoea was mostly asymptomatic, and 3 in women notified as partners. NG rarely occurred alone: 73% of women with NG also had CT or TV. Of every 100 CT and TV infections, 25 and 44 were treated, of which 3 and 5 followed notification.

Under SOC, current patient referral averted 2·6% (95% UI 2·2–3·2) of NG, CT, and TV infections over 2027–40 relative to no partner notification (table 2). We estimate that women made 66 700 (95% UI 59 700–70 900) notifications per year, of which 53·3% (95% UI 49·6–59·0) were unwarranted, because most women treated for discharge had no STI (figure 2), translating to 35·5 unwarranted notifications for every 100 infections averted. Stronger notification under SOC increased both infections averted and unwarranted notifications: EPT averted 14·9% (95% UI 13·4–16·6) of infections, while unwarranted notifications by women rose to 145 800 per year.

With POC testing at 98% specificity, the same patient referral averted 5·9% (95% UI 5·1–6·8) of infections, and 8·2% (95% UI 6·8–10·1) of women's 52 800 notifications per year were unwarranted: 2·1 per 100 infections averted (table 2, figure 2). Women made fewer notifications than under SOC because fewer were treated, and the partners they notified were more often infected.

Under SOC, 661 200 women a year became index cases, of whom 360 900 had no STI and had been treated syndromically for NG and CT (figure 2B). With POC testing, fewer women became index cases (520 500 a year), more of them had NG or CT (302 000 against 216 900 a year), and 45 200 had no STI.

The benefit of partner notification depended on how many partners it reached (figure 3A). With POC testing, averting 5% of infections required reaching 11% of current stable partners, and averting 10% required 22%, with women making about 56 500 notifications per year, of which about 4900 were unwarranted. Under SOC, averting 10% required reaching 48% of stable partners and about 89 200 unwarranted notifications by women per year. Current referral reaches 10% of stable partners. With POC testing, enhanced counselling averted 7·8% (95% UI 7·0–9·2) of infections; referral at the IPSAZ level, which reaches a quarter of stable partners, 14·0% (95% UI 12·2–16·0); and EPT, which reaches about two-thirds, 22·5% (95% UI 20·1–25·2) (figure 3B). EPT averted fewer infections than the reach sweep at the same reach (figure 3A): NG treatment is injectable and was not given through EPT, and EPT averted 12·5% of NG infections under POC testing, compared with 14·6% under IPSAZ-level referral, and 20·2% of CT and 26·7% of TV infections.

Extending notification to partnerships that had ended in the previous 3 months nearly tripled the notifications women made under POC testing, from 52 800 to 137 000 per year, and raised infections averted from 5·9% to 8·1%.

Specificity determined the unwarranted share under POC testing (table 3, figure 4). Under current referral, unwarranted notifications by women fell from 10 300 per year at 95% specificity to 1100 at 99·5%, while infections averted were unchanged. At the WHO minimal specificities, 16·2% (95% UI 13·4–19·0) of women's notifications were unwarranted, and at the optimal specificities, 1·8% (95% UI 1·5–2·4). The unwarranted shares in the model matched those implied by test accuracy and the prevalence of NG, CT, or TV among women presenting (figure 4).

Notifications by men were less often unwarranted than notifications by women: 19·7% under SOC and 0·3% under POC testing with current referral (appendix table S10), because most men with urethral discharge have NG or CT.

In the sensitivity analysis, infections averted by current referral changed by less than half a percentage point. Under SOC, the unwarranted share of women's notifications ranged from 39·9% to 60·9% as care-seeking for non-STI discharge was varied, and from 50·3% to 55·4% as concurrency was varied; under POC testing, it ranged from 4·5% to 11·3% (appendix table S11).

# Discussion

The potential harms of partner notification for women, including blame, abandonment, and violence, are well documented, and are one reason why its role in the management of curable STIs is debated.^7–9^ We quantified one measure of these harms, notifications made by women without an STI, alongside the infections that partner notification averts, and examined how the balance changes with accurate diagnosis. Under syndromic management, current patient referral in our model averted about 3% of infections, while more than half the notifications women made followed a diagnosis without an STI, about one for every three infections averted (from one for every six to one for every two across the sensitivity analysis). Strengthening notification under syndromic management raised the benefit and the unwarranted notifications together. Accurate POC diagnosis changed the balance: unwarranted notifications fell to fewer than three per 100 infections averted, and the same reach did more than twice the good. But even with accurate diagnosis, notification had to reach about a quarter of stable partners, more than twice what patient referral achieves among young people in Zimbabwe, before it averted 10% of infections: about what referral achieved among pregnant women in IPSAZ, and less than EPT.

The finding under syndromic management follows from the aetiology of vaginal discharge. Fewer than half of women presenting with discharge in Zimbabwe have an STI,^3^ and syndromic management treats many of the rest, so most of the women asked to notify have nothing to notify. The partners they do notify are less often infected, so the same reach does less good. Programmes should therefore weigh whether to ask women treated syndromically for vaginal discharge, without an aetiological diagnosis, to notify partners at all, given a benefit of a few per cent of infections and the harms documented in the region.^7–9^ In Cape Town, women who notified partners reported violence after 0·9% of notifications and abandonment after 3·3%,^8^ and in a trial of enhanced counselling, abandonment rose with more notification.^13^ Applied to the 35 700 unwarranted notifications by women per year under syndromic management, these rates would mean about 300 women reporting violence and 1200 abandonment each year after notifying a partner of an infection they did not have.

Our results are consistent with the evidence on partner notification in sub-Saharan Africa. A systematic review found that about half of index cases notified a partner, and a quarter of those had a partner who sought care;^12^ trials of enhanced counselling, text-message reminders, and incentives found small or no effects.^6,13,22^ EPT increased the number of partners treated, and in a Cochrane review reduced reinfection of the index case (risk ratio 0·71), although the effect was attenuated when trials with high attrition were excluded (0·80, 95% CI 0·62–1·04).^23^ In Kenya, women experiencing intimate-partner violence were less likely to take up EPT,^20^ which suggests that women weigh these risks when they can choose. Outcomes in the regional studies were largely self-reported.^14,21^ EPT is also limited by NG treatment: first-line treatment is injectable ceftriaxone, which cannot be handed to a partner, so EPT can deliver only CT and TV treatment. Partners of index cases treated for NG, who include most women treated syndromically, still have to attend a clinic, and in our model they did so at the rates of current referral.

POC tests for NG, CT, and TV are in development, and WHO target product profiles specify their minimal and optimal performance.^11^ Our results add a reason to aim for high specificity: every false-positive result asks a woman to notify a partner of an infection she does not have. At the WHO minimal specificities, including 90% for NG, the unwarranted share of notifications was 16·2%, compared with 1·8% at the optimal specificities. A lateral flow assay for NG recently met the minimal specificity requirement.^24^ Where tests of modest specificity are used, positive results could be confirmed before notification is advised.

The unwarranted share follows from two quantities that can be estimated in any setting: the specificity of the test, and the share of women presenting with discharge who have an STI. Because the model's unwarranted shares matched those implied by test accuracy alone (figure 4), the relationship can be read for other settings. Where fewer women presenting have NG, CT, or TV, the same test yields a larger share of unwarranted notifications: at 98% specificity, about a fifth where 20% of women presenting have one of these infections, and more than a third where 10% do. At the WHO minimal specificities, the corresponding shares are about a third and more than half. Syndromic management sits well above these curves, because it treats women without a positive test.

This study has limitations that must be considered when interpreting the results. We counted notifications, not the harms that follow them, and the harms of a notification differ by relationship and circumstance; we do not model violence. The effects of strategies come from small studies with mostly self-reported outcomes, and we have no data on notification of past partners. The reach sweep is stylised: partners reached were assumed to be treated. Transactional partnerships, and men who have sex with men and gender-diverse people, were not modelled. Specificity was assumed independent across pathogens. The syndromic algorithm treated only NG and CT as cervical infections, although TV can also cause cervicitis. The model has no interaction between HIV and the other STIs, so we did not estimate effects on HIV transmission or prevention. We report infections averted, not disability-adjusted life-years or costs. Findings are specific to Zimbabwe, and care is needed in generalising them. The unwarranted share depends on the prevalence of STIs among the people tested and on the aetiology of discharge:^25,26^ where a smaller share of people presenting with discharge have an STI, a test of given specificity produces a larger share of false-positive results, and the minimal and optimal specificities needed to keep unwarranted notifications low are correspondingly higher.

We considered POC testing only for people presenting with discharge and for attending partners. POC tests could also be used to detect asymptomatic infections, for example in antenatal care or among key populations, which we did not model, and to identify women who would benefit from HIV pre-exposure prophylaxis. Screening finds infections that syndromic management misses,^27^ but its balance of benefit and harm would depend on prevalence in the group screened: where prevalence is lower than among women presenting with discharge, a larger share of positive results, and of the notifications they trigger, would be false; in groups with higher prevalence, such as female sex workers, a smaller share would be. Our conclusion that partner notification needs accurate diagnosis would apply to screening too, with specificity mattering most where prevalence is low.

Under syndromic management, partner notification for curable STIs does little good relative to the disclosures it asks of women. Adding accurate diagnostic tests to the management of vaginal discharge increases the benefit of partner notification and sharply reduces unwarranted notifications, but on its own it does not make partner notification reduce STI transmission substantially at the levels of partner reach achieved in the region, and its benefits must be considered alongside its potential harms.

## Contributors

MM, LMN, GM, and DWR conceived the study. RMS conducted the modelling. CDC, MM, DWR, and RPHP accessed and verified the underlying data. RMS drafted the manuscript, and all authors reviewed and edited the text. All authors had full access to all the data in the study and had final responsibility for the decision to submit for publication.

## Declaration of interests

RMS, LMN, GM, and DWR are employees of the Gates Foundation.

## Data sharing

This modelling study used no individual participant data. The model code, calibration targets, accepted parameter sets, scenario definitions, and analysis code are openly available with publication at https://github.com/starsimhub/sti_notification, with no access restrictions.

## Declaration of generative AI use

The authors used Claude Code (Anthropic; Claude Opus 5.5) to help write and debug model and analysis code, run literature searches through the PubMed application programming interface and screen their results, and to screen the manuscript text. The authors reviewed and verified all outputs, including all references, and take full responsibility for the content.

## Acknowledgments

None to declare.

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
25. Mhlongo S, Magooa P, Müller EE, et al. Etiology and STI/HIV coinfections among patients with urethral and vaginal discharge syndromes in South Africa. *Sex Transm Dis* 2010; **37:** 566–70.
26. Michalow J, Walters MK, Edun O, et al. Aetiology of vaginal discharge, urethral discharge, and genital ulcer in sub-Saharan Africa: a systematic review and meta-regression. *PLoS Med* 2024; **21:** e1004385.
27. Hoffman CM, Fritz L, Matlakala N, et al. Community-based strategies to identify the unmet need for care of individuals with sexually transmitted infection-associated symptoms in rural South Africa. *Trop Med Int Health* 2019; **24:** 987–93.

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
| Patient referral (current) | 2·6 (2·2–3·2) | 66 700 (59 700–70 900) | 35 700 (31 900–39 400) | 53·3 (49·6–59·0) | 35·5 (27·1–46·4) |
| Enhanced counselling | 3·7 (3·1–4·3) | 76 100 (68 200–80 800) | 38 800 (35 600–42 800) | 51·0 (47·2–57·3) | 27·5 (20·4–36·2) |
| Patient referral, IPSAZ-like | 6·6 (5·6–7·7) | 166 400 (149 000–178 200) | 90 500 (82 000–97 400) | 54·7 (50·7–60·0) | 35·9 (29·1–46·3) |
| Patient referral plus past partners | 3·9 (3·0–4·7) | 131 500 (117 100–148 600) | 45 800 (42 400–49 500) | 34·9 (31·0–39·3) | 31·3 (23·0–40·3) |
| Expedited partner therapy | 14·9 (13·4–16·6) | 250 800 (221 600–272 600) | 145 800 (131 000–157 900) | 58·4 (54·5–63·6) | 25·4 (21·7–32·0) |
| Expedited partner therapy plus past partners | 21·6 (19·6–24·9) | 397 800 (353 000–448 900) | 184 700 (168 900–196 600) | 46·0 (41·9–51·7) | 22·4 (19·3–25·8) |
| **Point-of-care testing (98% specificity)** | | | | | |
| Patient referral (current) | 5·9 (5·1–6·8) | 52 800 (45 100–60 100) | 4300 (3800–4800) | 8·2 (6·8–10·1) | 2·1 (1·6–2·8) |
| Enhanced counselling | 7·8 (7·0–9·2) | 62 300 (52 200–71 300) | 4700 (4200–5200) | 7·6 (6·0–9·6) | 1·7 (1·3–2·3) |
| Patient referral, IPSAZ-like | 14·0 (12·2–16·0) | 123 700 (104 100–140 500) | 11 400 (9900–12 200) | 9·1 (7·4–11·3) | 2·2 (1·8–3·0) |
| Patient referral plus past partners | 8·1 (7·1–9·3) | 137 000 (115 000–162 100) | 5700 (5100–6400) | 4·2 (3·3–5·3) | 2·0 (1·6–2·6) |
| Expedited partner therapy | 22·5 (20·1–25·2) | 167 200 (139 900–188 800) | 17 800 (16 100–19 500) | 10·5 (8·7–13·3) | 2·3 (1·9–2·8) |
| Expedited partner therapy plus past partners | 28·7 (26·4–31·7) | 282 800 (227 500–336 100) | 23 700 (21 100–27 600) | 8·4 (6·9–10·2) | 2·4 (1·9–2·9) |

Data are median (95% UI) across 50 parameter sets. Infections averted are NG, CT, and TV infections relative to no partner notification under the same diagnostic strategy. Notifications by women are male partners notified by female index cases. Unwarranted notifications are made by index cases with none of NG, CT, or TV at the time of treatment. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

**Table 3: Unwarranted notifications by women under point-of-care testing, by test specificity, 2027–40**

| Specificity | Strategy | Unwarranted notifications by women per year | Unwarranted, % | Infections averted, % |
|---|---|---|---|---|
| WHO minimal (NG 90%, CT 98%, TV 99%) | Patient referral (current) | 9300 (8200–10 300) | 16·2 (13·4–19·0) | 5·8 (5·0–6·9) |
|  | Expedited partner therapy | 38 200 (35 100–41 500) | 20·5 (17·3–24·7) | 22·7 (20·5–25·5) |
| 95% | Patient referral (current) | 10 300 (9300–11 400) | 17·5 (15·3–21·1) | 5·9 (5·0–6·9) |
|  | Expedited partner therapy | 42 500 (39 000–45 900) | 22·1 (19·1–27·0) | 22·7 (20·4–25·4) |
| 98% | Patient referral (current) | 4300 (3800–4800) | 8·2 (6·8–10·1) | 5·9 (5·1–6·8) |
|  | Expedited partner therapy | 17 800 (16 100–19 500) | 10·5 (8·7–13·3) | 22·5 (20·1–25·2) |
| 99% | Patient referral (current) | 2200 (1900–2500) | 4·3 (3·6–5·5) | 5·9 (5·1–6·8) |
|  | Expedited partner therapy | 9200 (8100–10 000) | 5·7 (4·8–7·3) | 22·4 (20·0–25·1) |
| 99·5% | Patient referral (current) | 1100 (900–1300) | 2·2 (1·7–2·9) | 5·8 (5·1–6·8) |
|  | Expedited partner therapy | 4700 (4000–5400) | 3·1 (2·5–4·0) | 22·4 (20·0–25·1) |
| WHO optimal (NG 99%, CT and TV 99·9%) | Patient referral (current) | 880 (740–1200) | 1·8 (1·5–2·4) | 5·8 (5·0–6·8) |
|  | Expedited partner therapy | 3900 (3300–4500) | 2·5 (2·0–3·2) | 22·3 (20·0–25·1) |

Data are median (95% UI) across 50 parameter sets. Specificity applies to each of NG, CT, and TV unless shown by pathogen. WHO minimal and optimal specificities are from the WHO target product profiles for point-of-care STI tests; optimal specificities of 100% were modelled as 99·9%, and NG >98% as 99%. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

\newpage

# Figure legends

**Figure 1: Aetiology of vaginal discharge among women presenting for care, 2014–16**

Vertical bars show the median share of women presenting with VDS who carry each combination of infections (marked by the dots below), across the 50 calibrated parameter sets (five seeds each), with whiskers showing the range across parameter sets; unlabelled combinations each account for less than 2%. Horizontal bars show the share carrying each infection. The inset compares the model (median and range) with the Zimbabwe STI Etiology Study, which was a calibration target (no NG, CT, or TV) and a validation (NG or CT). Non-STI cause=bacterial vaginosis, candidiasis, or idiopathic discharge. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. VDS=vaginal discharge syndrome.

**Figure 2: Treatment of women's infections, and the notifications women made, under syndromic management, 2027–40**

(A) Per 100 new NG, CT, and TV infections in women under syndromic management with current patient referral: infections that became symptomatic, that led the woman to present with discharge, and that were treated successfully, by how the infection came to be treated: discharge from this infection, discharge from a coinfection, or partner notification. Treated infections can exceed those that led to presentation, because women presenting with discharge from one infection are treated syndromically for others. (B) Male partners notified by women per year under syndromic management and point-of-care testing at 98% specificity, by what the notifying woman had at the treatment that triggered notification; percentages are the share of notifications by women with no STI. Bars are medians across 50 parameter sets. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. STI=sexually transmitted infection.

**Figure 3: Benefit and harm of partner-notification strategies, 2027–40**

(A) NG, CT, and TV infections averted relative to no partner notification against the share of current stable partners reached (casual partners are reached half as often), under syndromic management and point-of-care testing at 98% specificity; lines show medians and bands 95% UIs across 50 parameter sets. Points are named strategies at the reach of the stable male partner of a female index case (table 1). (B) Infections averted against unwarranted notifications by women per year (log scale) for each strategy. Points and bars are medians and 95% UIs. EPT=expedited partner therapy. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

**Figure 4: Unwarranted share of women's notifications by test specificity and the prevalence of NG, CT, or TV among women presenting with discharge**

Lines show the share implied by test accuracy alone, for a woman tested for NG, CT, and TV with independent errors and 95% sensitivity per pathogen. Points are model results under point-of-care testing with current patient referral, one per parameter set at each specificity, together with the sensitivity-analysis variants at 98%; prevalence is among women presenting for care, 2027–40. The diamond is syndromic management (median across 50 parameter sets). WHO minimal specificities are NG 90%, CT 98%, and TV 99%; optimal are NG 99%, CT and TV 99·9%. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. POC=point-of-care.
