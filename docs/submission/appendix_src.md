---
title: "Supplementary appendix"
subtitle: "Weighing the harms and benefits of partner notification for curable STIs in Zimbabwe: a modelling study"
author:
  - "Robyn M Stuart, Lori M Newman, Michael Marks, Griffins Manguro,"
  - "Chido Dziva Chikwari, Remco P H Peters, Darcy W Rao"
---

<!-- Source for the LGH appendix. Citation keys in {braces} and @@TABLE_...@@ placeholders are filled by build_appendix.py. -->

\tableofcontents

\newpage

# 1 Model description

We describe the model following the ODD (overview, design concepts, and details) protocol.{Grimm2020} The model is STIsim, an agent-based model of sexually transmitted infections built on Starsim 4.{STIsim} The code for this analysis, including the model configuration, calibration, scenarios, and figures, is at https://github.com/starsimhub/sti_notification.

## 1.1 Purpose

The model estimates the benefits (infections averted) and harms (notifications asked of women, and unwarranted notifications) of partner-notification strategies for *Neisseria gonorrhoeae* (NG), *Chlamydia trachomatis* (CT), and *Trichomonas vaginalis* (TV) in Zimbabwe, under syndromic management of vaginal discharge syndrome (VDS) and under point-of-care (POC) testing. It is designed to reproduce three patterns: Zimbabwe's HIV epidemic since 2000, the prevalence of NG, CT, and TV among adults and young women, and the aetiology of VDS among women presenting for care.

## 1.2 Entities, state variables, and scales

The agents are people. Each has an age, a sex assigned at birth (female or male), a sexual risk group (low, medium, or high), and, for those in the high-risk group, sex-work or client status. Agents hold infection states for HIV, NG, CT, TV, and a non-sexually-transmitted condition representing every non-STI cause of vaginal discharge (bacterial vaginosis, candidiasis, and idiopathic discharge; called non-STI discharge below). Partnerships are edges in a heterosexual network, each with a type (stable, casual, or transactional), a duration, a number of sex acts per year, and a condom-use probability. Ended partnerships are remembered for 3 months, which bounds the partners an index case can notify.

The model runs from 1985 to 2040 with a monthly time step. 10 000 agents represent the Zimbabwean population of 8·7 million in 1985; results are scaled to the national population.

## 1.3 Process overview and scheduling

Each month the model updates, in order: demography (ageing, births, deaths, and migration); the sexual network (sexual debut, partnership formation and dissolution); disease progression, including the onset of symptoms and the decision to seek care; interventions; and transmission over the network. Interventions run in a fixed order: HIV testing, antiretroviral therapy (ART), voluntary medical male circumcision (VMMC), and pre-exposure prophylaxis; recording of the infection status of people presenting for care; syndromic management or the POC panel; NG, CT, and metronidazole treatment; partner notification; and, in scenarios, the switch to the scenario's partner-notification strategy in 2027. Detection precedes treatment within the step, so people presenting under SOC and POC are treated in the same month.

## 1.4 Design concepts

Population-level prevalence, incidence, the aetiology of VDS presentations, and the share of notifications that are unwarranted emerge from individual infection, symptom, care-seeking, testing, and partner-notification events. Stochasticity enters through partnership formation, transmission, natural history, care-seeking, test results, and notification; each parameter set is run with five random seeds, and seeds are paired across scenarios so that differences between scenarios are not driven by random noise. Model outputs are recorded by analyzers that count events (eg, treatments, notifications, presentations) and states (eg, prevalence by age and sex) at each step.

## 1.5 Initialisation

The population is initialised from the 1985 age distribution of Zimbabwe.{WPP2022} HIV is seeded by age and sex from initial prevalence data, scaled by a calibrated multiplier. NG, CT, and TV are seeded at 1% prevalence; non-STI discharge arises spontaneously. The period 1985–99 is a burn-in, and only targets from 2000 are fitted.

## 1.6 Input data

Fertility, background mortality, and migration follow UN World Population Prospects 2022.{WPP2022} Background mortality has AIDS deaths removed, since the HIV module generates AIDS deaths itself. Condom use by partnership type and year follows Zimbabwean survey data. The numbers of people on ART and of VMMCs follow national programme data. [Verify sources for condom use, ART, and VMMC inputs.] HIV calibration data are UNAIDS estimates,{UNAIDS} and NG, CT, and TV prevalence and incidence are IHME estimates.{IHME}

## 1.7 Submodels

### Sexual network

Women and men are assigned at sexual debut to one of three risk groups, which determine their concurrency (number of simultaneous partnerships) and their mixing (table S1). The share of women in the low-risk group is calibrated. Stable partnerships form mostly between people in matching risk groups and last for years or for life; casual partnerships are shorter (lognormal, mean 1 year). A share of high-risk women engage in sex work and a share of men are clients, forming transactional partnerships. Partner age differences depend on the woman's age. Low-risk stable partnerships formed before the woman is 25 are short (premarital), lasting a mean of 2 years if formed before 20 and 4 years if formed at 20–24; those formed later are lifelong. Zimbabwe has a high rate of early marriage, so these short partnerships represent premarital turnover, not the timing of marriage.

@@TABLE_NETWORK@@

### HIV

HIV progresses through acute, latent, and late (falling CD4) phases, with transmission raised in the acute and late phases and reduced by ART, condoms, and VMMC (table S2). Testing probabilities rise over time and are higher for female sex workers and for people with CD4 counts below 200 cells per μL. The numbers on ART and of VMMCs follow programme data. HIV mortality depends on CD4 count and ART status, scaled by a calibrated multiplier. The model has no cofactor effect of curable STIs on HIV transmission.

@@TABLE_HIV@@

### NG, CT, and TV

Each infection is transmitted per sex act, with female-to-male transmission half of male-to-female, and is reduced by condoms (table S3). A share of infections become symptomatic; a share of symptomatic people seek care after a delay; and untreated infections clear after a duration that depends on whether they are symptomatic. 90% of untreated asymptomatic TV infections in women persist; all other TV infections clear. The untreated duration of asymptomatic NG is calibrated. Treatment cures with probability 0·96 for NG (scaled by each infection's relative treatability, which starts at 1 and falls slightly after each unsuccessful or unnecessary treatment) and 0·9 for CT, and metronidazole cures TV and non-STI discharge with probability 0·9.

@@TABLE_STI@@

Symptoms and care-seeking (table S4) were not recalibrated here. For women, they are the values estimated in our previous analysis of syndromic management in Zimbabwe, in the scenario in which most women presenting with VDS receive NG and CT treatment.{Stuart2026}

@@TABLE_CARE@@

### Non-STI discharge

Half of women are prone to non-STI discharge, drawn at birth. Each month, prone women over 15 years without a current episode develop one with probability 0·45; 50% of episodes become symptomatic 1–8 weeks after onset, and 30% of symptomatic women seek care after a mean of 4 weeks. Every episode clears, 1–18 weeks after symptoms (or onset, if asymptomatic), so episodes recur. This condition stands for bacterial vaginosis, candidiasis, and idiopathic discharge together. Its clearance was set so that women present once per episode, which brings the share of women presenting with VDS who have no NG, CT, or TV close to that in the Zimbabwe STI Etiology Study.{Chirenje2018}

### Care and treatment under standard of care

Women seeking care with vaginal discharge, and men with urethral discharge, are managed with the Zimbabwean syndromic algorithm (figure S1). Treatment depends on whether a woman has a cervical infection (NG or CT), which risk assessment and speculum examination detect imperfectly (table S5).{Stuart2026} Metronidazole treats TV and non-STI discharge.

@@TABLE_SYNDROMIC@@

![Figure S1: Management of vaginal discharge syndrome under the two diagnostic strategies. (A) Syndromic standard of care, as applied in practice in Zimbabwe: after risk assessment and speculum examination, the share of women with (blue) and without (pink) cervical infection receiving each treatment combination (table S5). (B) Point-of-care testing for NG, CT, and TV, with treatment for each infection detected; 80% of women testing negative receive presumptive treatment for bacterial vaginosis. This algorithm was described in our previous analysis.{Stuart2026} BV=bacterial vaginosis. VDS=vaginal discharge syndrome. POC=point-of-care.](../../figures/supplementary/figS1_vds_management.pdf){width=100%}

### POC testing

From 2027 in POC scenarios, everyone seeking care with discharge, and every partner attending through partner notification, is tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen, independently across pathogens. Specificity was varied from 95% to 99·5%, and also set to the WHO minimal (NG 90%, CT 98%, TV 99%) and optimal (NG >98%, modelled as 99%; CT and TV 100%, modelled as 99·9%) specificities.{WHOTPP2023} People are treated for each infection they test positive for. Women who test negative for all three receive presumptive metronidazole with probability 0·8 (figure S1B); this treatment does not make them index cases.

### Partner notification

Under SOC, NG or CT treatment makes the treated person an index case; women treated syndromically with metronidazole alone, for vaginitis, are not asked to notify partners. In POC scenarios from 2027, treatment for a positive NG, CT, or TV test makes the person an index case, but presumptive metronidazole after a negative test does not. Treatment given through expedited partner therapy (EPT) alone never does. Each current partner of an index case is notified with a probability that depends on the partnership type (stable or casual), and each notified partner attends with a probability that depends on the partnership type and the partner's sex. Transactional partnerships are not notified. Attending partners are managed syndromically under SOC (by sex, through the VDS or urethral discharge algorithm), and tested with the POC panel in POC scenarios. A partner who attends and is treated becomes an index case in turn, but does not notify the index case who notified them within the previous 3 months. Before this exclusion was added, index cases could be notified back by their own partners; the exclusion reduced notifications by 8% and changed mean STI prevalence in 2015–25 by less than 0·03 percentage points. Under current patient referral, the probabilities reproduce patient referral as observed in Zimbabwe,{Lariat2023,Martin2025} and were used throughout the calibration.

### Partner-notification strategies

From 2027, every scenario switches to its partner-notification strategy (main text table 1), so that every scenario has the same history to 2026. Under EPT, an attending partner receives the oral part of the index case's treatment (CT treatment, metronidazole, or both, as the index received) the following month, without testing. NG treatment is injectable ceftriaxone, which cannot be given through EPT, so the partner of an index case treated for NG is also referred to the clinic. The partner attends with the probability for current patient referral (table 1 of the main text; 0·25 for partners from partnerships that have ended), and is then managed as any attending partner: syndromically under SOC, and with the POC test in POC scenarios. A partner who attends the clinic and is treated becomes an index case; a partner treated through EPT alone does not. Strategies that include past partners also notify partners from partnerships that ended in the previous 3 months, with a single notification and attendance probability for all partnership types. In the reach sweep, current stable partners are notified with probability *r* and casual partners with probability *r*/2, and every notified partner attends.

# 2 Calibration

## 2.1 Parameters and targets

We calibrated ten parameters (table S6) against 17 targets (table S7). Each target has a band, from the data source's uncertainty or a stated relative tolerance. The goodness of fit of a simulation is the weighted mean of its distance from each target band, in band-widths (zero inside the band).

@@TABLE_PRIORS@@

@@TABLE_TARGETS@@

## 2.2 Procedure

Each disease's targets depended almost entirely on its own parameters: across the 3000 screening samples described below, each disease's prevalence was explained by its own parameters with a cross-validated R² of 0·98–0·99 (cubic polynomial regression), and the network parameters added at most 0·002. A single Latin hypercube sample therefore rarely meets every disease's targets at once. We screened 3000 Latin hypercube samples with one seed each, and formed a pool for each disease of the samples in which that disease was sustained and met its targets (for HIV, prevalence and deaths; for NG, prevalence and incidence; for CT, adult prevalence; for TV, prevalence). HIV samples also carried the network parameters. The pools held 82 samples for HIV, 396 for NG, 709 for CT, and 337 for TV. We then formed 2000 candidate parameter sets by drawing one sample from each pool at random, and ran each with five seeds.

A parameter set was accepted if every infection was sustained (incidence above zero and female prevalence of at least 0·1% in 2025–30) in at least four of five seeds, and if adult CT prevalence lay within its band, every other prevalence target except CT in young women, both HIV mortality targets, and the VDS-aetiology target lay within half a band-width of its band, and NG incidence lay within one band-width. Of the 2000 sets, 443 were accepted. We ranked the accepted sets by their goodness of fit to every target except CT incidence (section 2.4), and retained the best-fitting 50 (2·5% of the candidates). In these, every acceptance target lay within 0·49 band-widths of its band, NG incidence within 0·82, and CT prevalence in young women within 0·59 (below the band). Table S6 gives the retained parameter values, table S7 the fit to each target, and figure S2 the model by sex and age and the HIV fit.

![Figure S2: The calibrated model. (A–C) NG, CT, and TV prevalence and (D–F) incidence per 100 person-years at risk by sex and age, 2015–25; bars are medians and whiskers 5–95% ranges across the 50 retained parameter sets, each the mean of five seeds. (G–I) HIV prevalence, new infections, and deaths from 2000: lines show the 50 retained parameter sets, the grey band the 5–95% range across all 2000 candidate sets, shaded boxes the target bands over their windows, and points UNAIDS estimates. Table S7 gives the fit to every calibration target.](../../figures/supplementary/figS2_calibration.pdf){width=100%}

## 2.3 Validation

@@TABLE_VALIDATION@@

## 2.4 Caveats

The model could not reproduce both CT prevalence among women aged 18–24 years in STICH (16%) and the much lower CT prevalence among all adults estimated by IHME (2·6–2·9%). In the model, CT prevalence in young women was about 1·8 times that among all adults whatever the transmission probability, and changing sexual debut, the share of high-risk women, or partner age differences for young women did not change this ratio. Meeting STICH would have put adult CT prevalence at 9–10%. We therefore required adult CT prevalence to lie within a widened band of 2–8% and kept the STICH CT target in the goodness of fit only (weight 1). In the retained sets, adult CT prevalence was 7·2% (6·0–7·9; median and 5–95% range across the retained sets, 2015–25) and CT prevalence among women aged 18–24 years 13·2% (11·2–14·8; 2021–22), so the model probably overestimates CT among older adults and slightly underestimates it among young women. Modelled CT incidence is about four times the IHME estimate; CT incidence was not used for acceptance or for ranking parameter sets. Modelled TV incidence is also above the IHME estimate. Modelled HIV deaths after 2015 are lower than UNAIDS estimates, and HIV prevalence rises more slowly than the data in the early 1990s, before the fitted period. HIV prevalence among women aged 50 years or older in 2027 is higher than ZIMPHIA estimates. Because the model has no HIV–STI cofactor, these HIV discrepancies affect STI outcomes only through shared sexual behaviour and mortality.

# 3 Outcomes

Outcomes are summed over 2027–40 and scaled to the national population; per-year values are means over the period. For each scenario and parameter set, outcomes are averaged over five seeds, and we report the median and 95% uncertainty interval (2·5th–97·5th percentiles) across the 50 parameter sets.

*Infections averted* are the reduction in cumulative NG, CT, and TV infections relative to no partner notification under the same diagnostic strategy, with the same parameter set and seeds. For POC scenarios at other specificities, the reference is no partner notification under POC at 98% specificity.

*Index cases* are classified by their infections at the time of the treatment that triggered partner notification, using treatment outcomes recorded before treatment clears infection: (1) NG or CT present; (2) TV present, without NG or CT; (3) treated for NG or CT without NG, CT, or TV; and (4) treated with metronidazole only, without TV. Categories 3 and 4 are unwarranted index cases: under SOC, mostly women with non-STI discharge treated syndromically for NG and CT; under POC, false-positive tests. Category 4 arises only under POC (a false-positive TV test), because metronidazole alone does not lead to notification under SOC.

*Notifications* are counted by the category of the index case who notified the partner. A partner notified by index cases in more than one category in the same month is attributed to the first category in the order above. *Notifications by women* are male partners notified by female index cases. *Unwarranted notifications* are notifications by index cases in categories 3 and 4.

*Reach needed* to avert 5% or 10% of infections is found by linear interpolation of the median infections averted across the reach sweep.

# 4 Additional results

@@TABLE_REACH@@

![Figure S3: Benefit and harm of partner notification by the share of partners reached, 2027–40. (A) NG, CT, and TV infections averted relative to no partner notification, and (B) unwarranted notifications by women per year, against the share of current stable partners reached (casual partners are reached half as often), under syndromic management and point-of-care testing at 98% specificity. Lines show medians and shaded bands 95% UIs across 50 parameter sets; dotted lines mark 5% and 10% of infections averted.](../../figures/supplementary/figS3_pn_reach.pdf){width=100%}

@@TABLE_MEN@@

## 4.1 Sensitivity analysis

Two parameters that were fixed in the calibration and bear on the balance of benefit and harm were varied one at a time, from 1985 and without recalibration, for no partner notification, current patient referral, and EPT, under SOC and POC (table S11). Care-seeking for non-STI discharge (0·30 per symptomatic episode) sets how many women without an STI present and are treated syndromically, and so the unwarranted share under SOC; it was set to 0·15 and 0·45. The concurrency of medium-risk women and men (0·15 and 0·20) sets how many current partners an index case has to notify; it was halved and doubled. Because the model was not recalibrated, these variants also change STI prevalence and the aetiology of presenting discharge, which was a calibration target.

@@TABLE_SENS@@

\newpage

# References

@@REFERENCES@@
