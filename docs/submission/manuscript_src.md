---
title: "Weighing the harms and benefits of partner notification for curable STIs in Zimbabwe: a modelling study"
---

<!-- Source for the LGH submission. Citation keys in {braces} are numbered by build.py; [[...]] tokens and @@TABLE_...@@ are filled from results/pn_*.csv (analysis/pn_harms.py). build.py writes manuscript.md and manuscript.docx. Edit this file, not the outputs. -->

Robyn M Stuart, Lori M Newman, Michael Marks, Griffins Manguro, Chido Dziva Chikwari, Remco P H Peters, Darcy W Rao

\newpage

# Summary

**Background** Partner notification for curable sexually transmitted infections (STIs) in sub-Saharan Africa relies mostly on women telling their partners, which risks blame, abandonment, and violence. Most women treated syndromically for vaginal discharge have no STI, and point-of-care tests that could change this are in development. We estimated the benefits and harms of partner notification under syndromic management and point-of-care testing.

**Methods** We used an agent-based model of HIV, *Neisseria gonorrhoeae*, *Chlamydia trachomatis*, *Trichomonas vaginalis*, and non-STI vaginal discharge calibrated to Zimbabwe. We compared no partner notification with current patient referral, enhanced counselling, higher referral, expedited partner therapy, notification of past partners, and a sweep of partner reach, under syndromic management and point-of-care testing, over 2027–40. Endpoints were infections, total notifications women made, and unwarranted notifications (those made by women without an STI).

**Findings** Under syndromic management, current patient referral averted [[SOC:current:averted_pct:uip]] of infections, and [[SOC:current:unwarranted_share]]% of women's notifications were unwarranted, with [[SOC:current:unwarranted_per_100_averted]] unwarranted notifications per 100 infections averted. With point-of-care testing at 98% specificity, patient referral averted [[POC:current:averted_pct:uip]], with [[POC:current:unwarranted_per_100_averted]] unwarranted notifications per 100 infections averted. Averting 10% of infections required reaching [[th:POC:10:reach]] of stable partners with testing, as the best patient referral observed in Zimbabwe does, and [[th:SOC:10:reach]] under syndromic management; expedited partner therapy averted [[POC:ept:averted_pct:uip]].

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

Curable sexually transmitted infections (STIs) remain a major cause of preventable morbidity in sub-Saharan Africa, contributing to pelvic inflammatory disease, infertility, and adverse pregnancy outcomes.{WHO2021} In most of the region, women with vaginal discharge are managed with syndromic algorithms that treat presumptively for *Neisseria gonorrhoeae* (NG), *Chlamydia trachomatis* (CT), and *Trichomonas vaginalis* (TV).{WHO2021,MoHCC2019} Yet most vaginal discharge is caused by bacterial vaginosis, candidiasis, or no identified pathogen: in Zimbabwe's STI Etiology Study, fewer than half of women presenting with discharge had NG, CT, TV, or *Mycoplasma genitalium*.{Chirenje2018} Syndromic management therefore overtreats.{Zemouri2016,Stuart2026}

Partner notification aims to prevent reinfection and onward transmission, and is a standard part of STI case management.{WHO2021} In Zimbabwe, as across much of the region, it relies on patient referral: the woman is given a slip and asked to inform her partners. In the IPSAZ trial in antenatal care in Harare, about a quarter of women had a partner attend for treatment, and a financial incentive did not change this;{Martin2025} among young people in the STICH trial, 103 partners returned among 1807 people offered slips.{Lariat2023} Notification also carries risks that fall mostly on women: blame, accusations of infidelity, abandonment, and violence.{Mathews2018,Lariat2023,Bennin2025} When the woman has no STI, these risks are borne for no benefit.

Screening programmes have historically been judged against the principle that all screening programmes do harm and some do good as well.{Gray2008} A similar principle applies to partner notification, a topic that warrants revisiting in the context of potential forthcoming point-of-care (POC) tests for NG, CT, and TV that could replace syndromic diagnosis. WHO target product profiles set the minimal clinical specificity for these tests at 90% for NG, 98% for CT, and 99% for TV.{WHOTPP2023} The share of positive results that are false depends on both the specificity of a test and the prevalence of infection among the people tested, and every false-positive result would lead to a notification. Strategies to strengthen partner notification, from enhanced counselling to expedited partner therapy (EPT), have been evaluated in the region with mixed results.{Taleghani2019,Mathews2021,Nuwaha2001}

We used a transmission model calibrated to Zimbabwe to estimate the infections averted by partner-notification strategies and the notifications they require of women, under syndromic management and under POC testing; to identify how many partners notification must reach to avert a meaningful share of infections; and to assess how test specificity changes the share of notifications that are unwarranted.

# Methods

## Setting and model

Zimbabwe has a high burden of curable STIs: in the STICH trial's population survey, 25% of women aged 18–24 years in the control arm had CT, NG, or TV.{DzivaChikwari2025} We used STIsim, an open-source agent-based model built on Starsim.{STIsim} It simulates HIV, NG, CT, TV, and non-STI causes of vaginal discharge in an age-structured and risk-structured heterosexual network with stable, casual, and transactional partnerships. The Zimbabwean population from 1985 is represented by 10,000 agents, scaled to UN population estimates, with background mortality excluding AIDS deaths and net emigration following UN estimates.{WPP2022} HIV is included because it shapes mortality, partnership structure, and the calibration of the network. For women, the probabilities that an infection becomes symptomatic (NG 0·13, CT 0·30, TV 0·60) and that a woman with symptoms seeks care (0·49) are those estimated by calibration to Zimbabwean data in our previous analysis;{Stuart2026} for men, the probabilities of symptoms (NG 0·65, CT 0·54, TV 0·50) are from published estimates (appendix table S4). Bacterial vaginosis, candidiasis, and idiopathic discharge are modelled together as one non-sexually-transmitted condition, whose episodes arise spontaneously, are symptomatic in half of cases, clear, and recur. The model and parameter tables are described in the appendix.

## Calibration

We calibrated ten parameters (the HIV, NG, CT, and TV transmission probabilities; initial HIV prevalence and an HIV mortality multiplier; the untreated duration of asymptomatic NG; and three network parameters) to HIV prevalence, incidence, and deaths since 2000;{UNAIDS} NG, CT, and TV prevalence and NG incidence among adults;{IHME} NG, CT, and TV prevalence among women aged 18–24 years in the STICH control arm;{DzivaChikwari2025} and the share of women presenting with vaginal discharge syndrome (VDS) who had none of NG, CT, or TV (about 57%).{Chirenje2018} Because each pathogen's targets depended almost entirely on its own parameters, we calibrated in two stages. We drew 3000 parameter sets from the prior distributions by Latin hypercube sampling, ran each once, and kept for each pathogen the sets that fitted its own targets; we then ran 2000 combinations of these, each with five seeds. Of the 2000, 443 met every acceptance criterion, and we retained the best-fitting 50 (2·5% of the candidates; appendix). CT incidence, which no combination reproduced, was not used to rank them. The model could not reproduce both CT prevalence among young women in STICH and the much lower adult CT prevalence estimated by IHME, so we required adult CT prevalence to lie within a widened band (2–8%) and used the STICH CT target in the goodness of fit only; the retained sets had CT prevalence of 7·2% among adults and 13·2% among women aged 18–24 years, against 16·1% in STICH.

## Diagnosis and treatment

Under standard of care (SOC), women presenting with VDS undergo risk assessment and speculum examination (appendix figure S1). Following our previous analysis of how the algorithm is applied in practice,{Stuart2026} 70% of women with and 50% of women without a cervical infection received NG and CT treatment, 65% received metronidazole, and 90% of men with urethral discharge received NG and CT treatment. In POC scenarios, from 2027 people presenting with discharge and partners attending through notification were tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen, and treated for each infection they tested positive for. Women who tested negative received presumptive metronidazole for bacterial vaginosis with probability 0·8. We varied specificity from 95% to 99·5%, and also used the WHO minimal and optimal specificities for each pathogen.{WHOTPP2023} POC tests with this performance are not yet available and should be considered hypothetical.

## Partner notification

Any NG, CT, or metronidazole treatment made the treated person an index case, except presumptive metronidazole after a negative POC test. Under current patient referral, each current partner of an index case was notified with probability 0·20 (stable partnerships) or 0·10 (casual), and each notified partner attended with a probability that depended on partnership type and the partner's sex: 0·50 for stable and 0·25 for casual male partners, and 0·80 and 0·50 for female partners. The stable male partner of a female index case was therefore reached 10% of the time, and a casual male partner 2·5% of the time, consistent with observations in Zimbabwe.{Lariat2023,Martin2025} Transactional partnerships were not notified. Attending partners were managed syndromically under SOC and tested under POC. A partner who attended and was then treated could notify their own partners, but not the index case who had notified them.

From 2027, we compared current patient referral with no partner notification and five strategies drawn from evaluations in sub-Saharan Africa (table 1): referral at the level observed among pregnant women in IPSAZ;{Martin2025} enhanced counselling, which raised notification by men and of casual partners but not by women in a Cape Town trial;{Mathews2021} EPT, under which partners received the oral part of the index case's treatment (for CT and TV) without being tested, with uptake from Kenyan and Ugandan studies;{Juma2026,Omollo2021,Nuwaha2001} because NG treatment is injectable, partners of index cases treated for NG were also referred to the clinic, attending as under current referral; and patient referral or EPT extended to partnerships that had ended in the previous 3 months. We do not model financial incentives or text-message reminders, which had no significant effect in regional trials,{Martin2025,ParkesRatanshi2020} or provider referral, which is not used for curable STIs in Zimbabwe. EPT is not part of Zimbabwean practice, and we treat it as hypothetical. To ask how good notification must be, we also swept the share of current stable partners reached from 5% to 90%, with casual partners reached half as often.

## Scenarios and outcomes

Each partner-notification strategy, and each level of the reach sweep, was run under SOC and POC (30 cells), with current referral and EPT also run at three other specificities and, with no notification, at the two WHO specificity profiles (12 cells), for 50 parameter sets and five seeds each. Outcomes were summed over 2027–40. Infections averted were NG, CT, and TV infections averted relative to no partner notification under the same diagnostic strategy. Notifications by women were male partners notified by female index cases. A notification was unwarranted if the index case had none of NG, CT, or TV at the time of the treatment that triggered it, whether after syndromic treatment, a false-positive test, or metronidazole for non-STI discharge. Each notification was attributed to its index case, so unwarranted notifications are counted directly. Uncertainty is reported as the median and 95% uncertainty interval (UI) across parameter sets. In a one-way sensitivity analysis, we varied two parameters that were fixed in the calibration, without recalibrating: care-seeking for non-STI discharge (0·15 and 0·45, against 0·30), which sets how many women without an STI are treated syndromically, and the concurrency of medium-risk adults (halved and doubled), which sets how many current partners an index case has (appendix table S11). The model and analysis code are openly available (see data sharing).

## Role of the funding source

RMS, LMN, GM, and DWR are employees of the Gates Foundation and contributed to study design, data analysis, data interpretation, and writing of the report as authors. The funder had no other role in the study.

# Results

Among women presenting with vaginal discharge syndrome over 2014–16, our calibrated model estimates that 53% (range 49–59) had none of NG, CT, or TV, compared with about 57% in the Zimbabwe STI Etiology Study, and 32% (26–35) had NG or CT, compared with about 33% (figure 1).{Chirenje2018}

Under SOC, most NG infections in women that were cured were cured incidentally (figure 2A). Of every 100 new NG infections in women over 2027–40, [[casc:ng:symptomatic]] caused symptoms and [[casc:ng:sought_care]] led the woman to present with discharge. Treatment cured [[casc:ng:treated]]: [[casc:ng:cured_own]] in women whose gonorrhoea brought them to care, [[casc:ng:cured_other_discharge]] in women presenting with discharge caused by a coinfection, whose gonorrhoea was mostly asymptomatic, and [[casc:ng:cured_pn]] in women notified as partners. NG rarely occurred alone: [[coinf:ng:co_sti]] of women with NG also had CT or TV, against [[coinf:ng:indep_sti]] if the infections were independent. Of every 100 CT and TV infections, [[casc:ct:treated]] and [[casc:tv:treated]] were treated, of which [[casc:ct:cured_pn]] and [[casc:tv:cured_pn]] followed notification.

Under SOC, current patient referral averted [[SOC:current:averted_pct:uip]] of NG, CT, and TV infections over 2027–40 relative to no partner notification (table 2). We estimate that women made [[SOC:current:by_women:uin]] notifications per year, of which [[SOC:current:unwarranted_share:uip]] were unwarranted, because most women treated for discharge had no STI (figure 2), translating to [[SOC:current:unwarranted_per_100_averted]] unwarranted notifications for every 100 infections averted. Stronger notification under SOC increased both infections averted and unwarranted notifications: EPT averted [[SOC:ept:averted_pct:uip]] of infections, while unwarranted notifications by women rose to [[SOC:ept:unwarranted_by_women]] per year.

With POC testing at 98% specificity, the same patient referral averted [[POC:current:averted_pct:uip]] of infections, and [[POC:current:unwarranted_share:uip]] of women's [[POC:current:by_women]] notifications per year were unwarranted: [[POC:current:unwarranted_per_100_averted]] per 100 infections averted (table 2, figure 2). Women made fewer notifications than under SOC because fewer were treated, and the partners they notified were more often infected.

Under SOC, [[SOC:current:index_f]] women a year became index cases, of whom [[SOC:current:index_f_unwarranted]] had no STI. Their unwarranted notifications comprised [[SOC:current:by_women_fp_ngct]] a year after NG and CT treatment and [[SOC:current:by_women_fp_mtnz]] after metronidazole alone (figure 2B). With POC testing, fewer women became index cases ([[POC:current:index_f]] a year), more of them had NG or CT ([[POC:current:index_f_ngct]] against [[SOC:current:index_f_ngct]] a year), and [[POC:current:index_f_unwarranted]] had no STI.

The benefit of partner notification depended on how many partners it reached (figure 4A). With POC testing, averting 5% of infections required reaching [[th:POC:5:reach]] of current stable partners, and averting 10% required [[th:POC:10:reach]], with women making about [[th:POC:10:by_women]] notifications per year, of which about [[th:POC:10:unwarranted]] were unwarranted. Under SOC, averting 10% required reaching [[th:SOC:10:reach]] of stable partners and about [[th:SOC:10:unwarranted]] unwarranted notifications by women per year. Current referral reaches 10% of stable partners. With POC testing, enhanced counselling averted [[POC:enhanced:averted_pct:uip]] of infections; referral at the IPSAZ level, which reaches a quarter of stable partners, [[POC:ipsaz:averted_pct:uip]]; and EPT, which reaches about two-thirds, [[POC:ept:averted_pct:uip]] (figure 4B). EPT averted fewer infections than the reach sweep at the same reach (figure 4A): NG treatment is injectable and was not given through EPT, and EPT averted [[POC:ept:ng_averted_pct]]% of NG infections under POC testing, compared with [[POC:ipsaz:ng_averted_pct]]% under IPSAZ-level referral, and [[POC:ept:ct_averted_pct]]% of CT and [[POC:ept:tv_averted_pct]]% of TV infections.

Extending notification to partnerships that had ended in the previous 3 months nearly tripled the notifications women made under POC testing, from [[POC:current:by_women]] to [[POC:current_past:by_women]] per year, and raised infections averted from [[POC:current:averted_pct]]% to [[POC:current_past:averted_pct]]%.

Specificity determined the unwarranted share under POC testing (table 3, figure 3). Under current referral, unwarranted notifications by women fell from [[spec:0.95:current:unwarranted_by_women]] per year at 95% specificity to [[spec:0.995:current:unwarranted_by_women]] at 99·5%, while infections averted were unchanged. At the WHO minimal specificities, [[spec:tppmin:current:unwarranted_share:uip]] of women's notifications were unwarranted, and at the optimal specificities, [[spec:tppopt:current:unwarranted_share:uip]]. The unwarranted shares in the model matched those implied by test accuracy and the prevalence of NG, CT, or TV among women presenting (figure 3).

Notifications by men were less often unwarranted than notifications by women: [[SOC:current:unwarranted_share_men]]% under SOC and [[POC:current:unwarranted_share_men]]% under POC testing with current referral (appendix table S10), because most men with urethral discharge have NG or CT.

In the sensitivity analysis, infections averted by current referral changed by less than half a percentage point. Under SOC, the unwarranted share of women's notifications ranged from [[sens:bv_lo:SOC:current:unwarranted_share]]% to [[sens:bv_hi:SOC:current:unwarranted_share]]% as care-seeking for non-STI discharge was varied, and from [[sens:conc_hi:SOC:current:unwarranted_share]]% to [[sens:conc_lo:SOC:current:unwarranted_share]]% as concurrency was varied; under POC testing, it ranged from [[sens:bv_lo:POC:current:unwarranted_share]]% to [[sens:bv_hi:POC:current:unwarranted_share]]% (appendix table S11).

# Discussion

The potential harms of partner notification for women, including blame, abandonment, and violence, are well documented, and are one reason why its role in the management of curable STIs is debated.{Mathews2018,Lariat2023,Bennin2025} We quantified one measure of these harms, notifications made by women without an STI, alongside the infections that partner notification averts, and examined how the balance changes with accurate diagnosis. Under syndromic management, current patient referral in our model averted about 3% of infections, while more than half the notifications women made followed a diagnosis without an STI, about one for every two infections averted (from one for every four to five for every six across the sensitivity analysis). Strengthening notification under syndromic management raised the benefit and the unwarranted notifications together. Accurate POC diagnosis changed the balance: unwarranted notifications fell to fewer than three per 100 infections averted, and the same reach did more than twice the good. But even with accurate diagnosis, notification had to reach about a quarter of stable partners, more than twice what patient referral achieves among young people in Zimbabwe, before it averted 10% of infections: about what referral achieved among pregnant women in IPSAZ, and less than EPT.

The finding under syndromic management follows from the aetiology of vaginal discharge. Fewer than half of women presenting with discharge in Zimbabwe have an STI,{Chirenje2018} and syndromic management treats many of the rest, so most of the women asked to notify have nothing to notify. The partners they do notify are less often infected, so the same reach does less good. Programmes should therefore weigh whether to ask women treated syndromically for vaginal discharge, without an aetiological diagnosis, to notify partners at all, given a benefit of a few per cent of infections and the harms documented in the region.{Mathews2018,Lariat2023,Bennin2025} In Cape Town, women who notified partners reported violence after 0·9% of notifications and abandonment after 3·3%,{Mathews2018} and in a trial of enhanced counselling, abandonment rose with more notification.{Mathews2021} Applied to the [[SOC:current:unwarranted_by_women]] unwarranted notifications by women per year under syndromic management, these rates would mean about 500 women reporting violence and 1800 abandonment each year after notifying a partner of an infection they did not have.

Our results are consistent with the evidence on partner notification in sub-Saharan Africa. A systematic review found that about half of index cases notified a partner, and a quarter of those had a partner who sought care;{Taleghani2019} trials of enhanced counselling, text-message reminders, and incentives found small or no effects.{Mathews2021,ParkesRatanshi2020,Martin2025} EPT increased the number of partners treated, and in a Cochrane review reduced reinfection of the index case (risk ratio 0·71), although the effect was attenuated when trials with high attrition were excluded (0·80, 95% CI 0·62–1·04).{Ferreira2013} In Kenya, women experiencing intimate-partner violence were less likely to take up EPT,{Juma2026} which suggests that women weigh these risks when they can choose. Outcomes in the regional studies were largely self-reported.{Nuwaha2001,Omollo2021} EPT is also limited by NG treatment: first-line treatment is injectable ceftriaxone, which cannot be handed to a partner, so EPT can deliver only CT and TV treatment. Partners of index cases treated for NG, who include most women treated syndromically, still have to attend a clinic, and in our model they did so at the rates of current referral.

POC tests for NG, CT, and TV are in development, and WHO target product profiles specify their minimal and optimal performance.{WHOTPP2023} Our results add a reason to aim for high specificity: every false-positive result asks a woman to notify a partner of an infection she does not have. At the WHO minimal specificities, including 90% for NG, the unwarranted share of notifications was [[spec:tppmin:current:unwarranted_share]]%, compared with [[spec:tppopt:current:unwarranted_share]]% at the optimal specificities. A lateral flow assay for NG recently met the minimal specificity requirement.{Peters2024} Where tests of modest specificity are used, positive results could be confirmed before notification is advised.

The unwarranted share follows from two quantities that can be estimated in any setting: the specificity of the test, and the share of women presenting with discharge who have an STI. Because the model's unwarranted shares matched those implied by test accuracy alone (figure 3), the relationship can be read for other settings. Where fewer women presenting have NG, CT, or TV, the same test yields a larger share of unwarranted notifications: at 98% specificity, about a fifth where 20% of women presenting have one of these infections, and more than a third where 10% do. At the WHO minimal specificities, the corresponding shares are about a third and more than half. Syndromic management sits well above these curves, because it treats women without a positive test.

This study has limitations that must be considered when interpreting the results. We counted notifications, not the harms that follow them, and the harms of a notification differ by relationship and circumstance; we do not model violence. The effects of strategies come from small studies with mostly self-reported outcomes, and we have no data on notification of past partners. The reach sweep is stylised: partners reached were assumed to be treated. Transactional partnerships, and men who have sex with men and gender-diverse people, were not modelled. Specificity was assumed independent across pathogens. Modelled CT prevalence among adults is more than twice the IHME estimate and below STICH among young women, because the model could not reproduce the fall in CT with age that the two sources together imply. We report infections averted, not disability-adjusted life-years or costs. Findings are specific to Zimbabwe, and care is needed in generalising them. The unwarranted share depends on the prevalence of STIs among the people tested and on the aetiology of discharge: where a smaller share of people presenting with discharge have an STI, a test of given specificity produces a larger share of false-positive results, and the minimal and optimal specificities needed to keep unwarranted notifications low are correspondingly higher.

We considered POC testing only for people presenting with discharge and for attending partners. POC tests could also be used to detect asymptomatic infections, for example in antenatal care or among key populations, which we did not model. Screening finds infections that syndromic management misses, but its balance of benefit and harm would depend on prevalence in the group screened: where prevalence is lower than among women presenting with discharge, a larger share of positive results, and of the notifications they trigger, would be false; in groups with higher prevalence, such as female sex workers, a smaller share would be. Our conclusion that partner notification needs accurate diagnosis would apply to screening too, with specificity mattering most where prevalence is low.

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

@@REFERENCES@@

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

Notification and attendance are probabilities per partner. Sources: IPSAZ,{Martin2025} STICH,{Lariat2023} enhanced counselling,{Mathews2021} and expedited partner therapy.{Juma2026,Omollo2021,Nuwaha2001} EPT=expedited partner therapy.

**Table 2: Benefits and harms of partner-notification strategies, 2027–40**

@@TABLE_PN@@

Data are median (95% UI) across 50 parameter sets. Infections averted are NG, CT, and TV infections relative to no partner notification under the same diagnostic strategy. Notifications by women are male partners notified by female index cases. Unwarranted notifications are made by index cases with none of NG, CT, or TV at the time of treatment. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

**Table 3: Unwarranted notifications by women under point-of-care testing, by test specificity, 2027–40**

@@TABLE_SPEC@@

Data are median (95% UI) across 50 parameter sets. Specificity applies to each of NG, CT, and TV unless shown by pathogen. WHO minimal and optimal specificities are from the WHO target product profiles for point-of-care STI tests; optimal specificities of 100% were modelled as 99·9%, and NG >98% as 99%. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.

\newpage

# Figure legends

**Figure 1: Aetiology of vaginal discharge among women presenting for care, 2014–16**

Vertical bars show the median share of women presenting with VDS who carry each combination of infections (marked by the dots below), across the 50 calibrated parameter sets (five seeds each), with whiskers showing the range across parameter sets; unlabelled combinations each account for less than 2%. Horizontal bars show the share carrying each infection. The inset compares the model (median and range) with the Zimbabwe STI Etiology Study, which was a calibration target (no NG, CT, or TV) and a validation (NG or CT). Non-STI cause=bacterial vaginosis, candidiasis, or idiopathic discharge. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. VDS=vaginal discharge syndrome.

**Figure 2: Treatment of women's infections, and the notifications women made, under syndromic management, 2027–40**

(A) Per 100 new NG, CT, and TV infections in women under syndromic management with current patient referral: infections that became symptomatic, that led the woman to present with discharge, and that were treated successfully, by how the infection came to be treated: discharge from this infection, discharge from a coinfection, or partner notification. Treated infections can exceed those that led to presentation, because women presenting with discharge from one infection are treated syndromically for others. (B) Male partners notified by women per year under syndromic management and point-of-care testing at 98% specificity, by what the notifying woman had at the treatment that triggered notification; percentages are the share of notifications by women with no STI. Bars are medians across 50 parameter sets. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. STI=sexually transmitted infection.

**Figure 3: Unwarranted share of women's notifications by test specificity and the prevalence of NG, CT, or TV among women presenting with discharge**

Lines show the share implied by test accuracy alone, for a woman tested for NG, CT, and TV with independent errors and 95% sensitivity per pathogen. Points are model results under point-of-care testing with current patient referral, one per parameter set at each specificity, together with the sensitivity-analysis variants at 98%; prevalence is among women presenting for care, 2027–40. The diamond is syndromic management (median across 50 parameter sets). WHO minimal specificities are NG 90%, CT 98%, and TV 99%; optimal are NG 99%, CT and TV 99·9%. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*. POC=point-of-care.

**Figure 4: Benefit and harm of partner-notification strategies, 2027–40**

(A) NG, CT, and TV infections averted relative to no partner notification against the share of current stable partners reached (casual partners are reached half as often), under syndromic management and point-of-care testing at 98% specificity; lines show medians and bands 95% UIs across 50 parameter sets. Points are named strategies at the reach of the stable male partner of a female index case (table 1). (B) Infections averted against unwarranted notifications by women per year (log scale) for each strategy. Points and bars are medians and 95% UIs. EPT=expedited partner therapy. NG=*Neisseria gonorrhoeae*. CT=*Chlamydia trachomatis*. TV=*Trichomonas vaginalis*.
