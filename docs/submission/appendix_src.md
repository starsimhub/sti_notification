---
title: "Supplementary appendix"
subtitle: "The false-positive share of partner notifications rises as curable sexually transmitted infections decline: a modelling study of point-of-care testing and demand-side interventions in Zimbabwe"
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

The model projects how replacing syndromic management of vaginal discharge syndrome (VDS) with point-of-care (POC) testing for *Neisseria gonorrhoeae* (NG), *Chlamydia trachomatis* (CT), and *Trichomonas vaginalis* (TV), alone and combined with demand-side interventions, changes curable STI incidence and the share of index cases and partner notifications that follow a false-positive diagnosis in Zimbabwe. It is designed to reproduce three patterns: Zimbabwe's HIV epidemic since 2000, the prevalence of NG, CT, and TV among adults and young women, and the aetiology of VDS among women presenting for care.

## 1.2 Entities, state variables, and scales

The agents are people. Each has an age, a sex assigned at birth (female or male), a sexual risk group (low, medium, or high), and, for those in the high-risk group, sex-work or client status. Agents hold infection states for HIV, NG, CT, TV, and a non-sexually-transmitted condition representing every non-STI cause of vaginal discharge (bacterial vaginosis, candidiasis, and idiopathic discharge; called non-STI discharge below). Partnerships are edges in a heterosexual network, each with a type (stable, casual, or transactional), a duration, a number of sex acts per year, and a condom-use probability. Ended partnerships are remembered for 3 months, which bounds the partners an index case can notify.

The model runs from 1985 to 2040 with a monthly time step. 10 000 agents represent the Zimbabwean population of 8·7 million in 1985; results are scaled to the national population.

## 1.3 Process overview and scheduling

Each month the model updates, in order: demography (ageing, births, deaths, and migration); the sexual network (sexual debut, partnership formation and dissolution); disease progression, including the onset of symptoms and the decision to seek care; interventions; and transmission over the network. Interventions run in a fixed order: HIV testing, antiretroviral therapy (ART), voluntary medical male circumcision (VMMC), and pre-exposure prophylaxis; recording of the infection status of people presenting for care; syndromic management or the POC panel; NG, CT, and metronidazole treatment; partner notification; and, in scenarios, the demand-side interventions. Detection precedes treatment within the step, so people presenting under SOC and POC are treated in the same month.

## 1.4 Design concepts

Population-level prevalence, incidence, the aetiology of VDS presentations, and the false-positive share of index cases emerge from individual infection, symptom, care-seeking, testing, and partner-notification events. Stochasticity enters through partnership formation, transmission, natural history, care-seeking, test results, and notification; each parameter set is run with five random seeds, and seeds are paired across scenarios so that differences between scenarios are not driven by random noise. Model outputs are recorded by analyzers that count events (eg, treatments, notifications, presentations) and states (eg, prevalence by age and sex) at each step.

## 1.5 Initialisation

The population is initialised from the 1985 age distribution of Zimbabwe.{WPP2022} HIV is seeded by age and sex from initial prevalence data, scaled by a calibrated multiplier. NG, CT, and TV are seeded at 1% prevalence; non-STI discharge arises spontaneously. The period 1985–99 is a burn-in, and only targets from 2000 are fitted.

## 1.6 Input data

Fertility, background mortality, and migration follow UN World Population Prospects 2022.{WPP2022} Background mortality has AIDS deaths removed, since the HIV module generates AIDS deaths itself. Condom use by partnership type and year follows Zimbabwean survey data. The numbers of people on ART and of VMMCs follow national programme data. [Verify sources for condom use, ART, and VMMC inputs.] HIV calibration data are UNAIDS estimates,{UNAIDS} and NG, CT, and TV prevalence and incidence are IHME estimates.{IHME}

## 1.7 Submodels

### Sexual network

Women and men are assigned at sexual debut to one of three risk groups, which determine their concurrency (number of simultaneous partnerships) and their mixing (table S1). The share of women in the low-risk group is calibrated. Stable partnerships form mostly between people in matching risk groups and last for years or for life; casual partnerships are shorter (lognormal, mean 1 year). A share of high-risk women engage in sex work and a share of men are clients, forming transactional partnerships. Partner age differences depend on the woman's age.

@@TABLE_NETWORK@@

### HIV

HIV progresses through acute, latent, and late (falling CD4) phases, with transmission raised in the acute and late phases and reduced by ART, condoms, and VMMC (table S2). Testing probabilities rise over time and are higher for female sex workers and for people with CD4 counts below 200 cells per μL. The numbers on ART and of VMMCs follow programme data. HIV mortality depends on CD4 count and ART status, scaled by a calibrated multiplier. The model has no cofactor effect of curable STIs on HIV transmission.

@@TABLE_HIV@@

### NG, CT, and TV

Each infection is transmitted per sex act, with female-to-male transmission half of male-to-female, and is reduced by condoms (table S3). A share of infections become symptomatic; a share of symptomatic people seek care after a delay; and untreated infections clear after a duration that depends on whether they are symptomatic. 90% of untreated TV infections persist. The untreated duration of asymptomatic NG is calibrated. Treatment cures with probability 0·96 for NG (scaled by each infection's relative treatability, which is 1 in this analysis) and 0·9 for CT, and metronidazole cures TV and non-STI discharge with probability 0·9.

@@TABLE_STI@@

### Non-STI discharge

Half of women are prone to non-STI discharge, drawn at birth. Each month, prone women over 15 years without a current episode develop one with probability 0·45; 50% of episodes become symptomatic 1–8 weeks after onset, and 30% of symptomatic women seek care after a mean of 4 weeks. Every episode clears, 1–18 weeks after symptoms (or onset, if asymptomatic), so episodes recur. This condition stands for bacterial vaginosis, candidiasis, and idiopathic discharge together. Its clearance was set so that women present once per episode, which brings the share of women presenting with VDS who have no NG, CT, or TV close to that in the Zimbabwe STI Etiology Study.{Chirenje2018}

### Care and treatment under standard of care

Women seeking care with vaginal discharge, and men with urethral discharge, are managed with the Zimbabwean syndromic algorithm (main text figure 1A). Treatment depends on whether a woman has a cervical infection (NG or CT), which risk assessment and speculum examination detect imperfectly (table S4).{Stuart2026} Metronidazole treats TV and non-STI discharge.

@@TABLE_SYNDROMIC@@

### POC testing

From 2027 in POC scenarios, everyone seeking care with discharge, and every partner attending through partner notification, is tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen (95–99·5% in the specificity sweep), independently across pathogens. People are treated for each infection they test positive for. No presumptive metronidazole is given.

### Partner notification

Any NG, CT, or metronidazole treatment makes the treated person an index case. Each current partner of an index case is notified with a probability that depends on the partnership type (stable or casual), and each notified partner attends with a probability that depends on the partnership type and the partner's sex (main text table 1). Attending partners are managed syndromically under SOC (by sex, through the VDS or urethral discharge algorithm), and tested with the POC panel in POC scenarios. Under the baseline, the probabilities reproduce patient referral as observed in Zimbabwe.{Lariat2023,Martin2025}

### Demand-side interventions

All three interventions start in 2027, so that every scenario has the same history to 2026. Care-seeking scales the probability of seeking care for symptoms that start from 2027, for NG, CT, TV, and non-STI discharge, by 1·2, 1·4, or 1·75 (capped at 1).{Seidu2023} Partner notification switches the notification and attendance probabilities to the scenario level.{Taleghani2019} Condom counselling enrols a share of newly treated people, whose susceptibility to NG, CT, and TV is reduced by 30% for 6 months after enrolment.{Kamb1998,Henderson2020}

# 2 Calibration

## 2.1 Parameters and targets

We calibrated ten parameters (table S5) against 16 targets (table S6). Each target has a band, from the data source's uncertainty or a stated relative tolerance. The goodness of fit of a simulation is the weighted mean of its distance from each target band, in band-widths (zero inside the band).

@@TABLE_PRIORS@@

@@TABLE_TARGETS@@

## 2.2 Procedure

Each disease's targets depended almost entirely on its own parameters: in an earlier calibration of the same model structure, each disease's prevalence was explained by its own parameters with R² of 0·94–1·00, and the network parameters added at most 0·02. A single Latin hypercube sample therefore rarely meets every disease's targets at once. We screened 500 Latin hypercube samples with one seed each, and formed a pool for each disease of the samples in which that disease was sustained and met its targets (for HIV, prevalence and deaths; for NG, prevalence and incidence; for CT and TV, prevalence). HIV samples also carried the network parameters. We then formed 200 candidate parameter sets by drawing one sample from each pool, and ran each with five seeds.

A parameter set was accepted if every infection was sustained (incidence above zero and female prevalence of at least 0·1% in 2025–30) in at least four of five seeds, and if every prevalence target, both HIV mortality targets, and the VDS-aetiology target lay within half a band-width of its band; NG incidence had to lie within one band-width. Of the 200 sets, 66 were accepted, and we retained the 30 with the lowest goodness-of-fit score. Table S5 gives the retained values, and figure S1 the fit.

![Calibration fit. Lines show the 30 retained parameter sets (each the mean of five seeds), the grey band the 5–95% range across all 200 candidate sets, shaded boxes the target bands over their windows, and points the data. HIV data are UNAIDS estimates; NG, CT, and TV adult data are IHME estimates; young-women targets are from the STICH population survey.](../../figures/supplementary/fig_calibration.pdf){width=100%}

## 2.3 Validation

@@TABLE_VALIDATION@@

## 2.4 Caveats

Modelled CT incidence is about four times the IHME estimate, while CT prevalence in young women matches STICH. This suggests that modelled CT infections are shorter than IHME's estimates imply; CT incidence was therefore given a low weight and not used for acceptance. Modelled TV incidence is also above the IHME estimate. Modelled HIV deaths after 2015 are lower than UNAIDS estimates, and HIV prevalence rises more slowly than the data in the early 1990s, before the fitted period. HIV prevalence among women aged 50 years or older in 2027 is higher than ZIMPHIA estimates. Because the model has no HIV–STI cofactor, these HIV discrepancies affect STI outcomes only through shared sexual behaviour and mortality.

# 3 Outcomes

Outcomes are summed over 2027–40 and scaled to the national population. For each scenario and parameter set, outcomes are averaged over five seeds, and we report the median and IQR across the 30 parameter sets.

*Infections averted* are the reduction in cumulative NG, CT, and TV infections relative to SOC with the same parameter set and seeds.

*Index cases and the false-positive share.* Any NG, CT, or metronidazole treatment triggers partner notification. For the false-positive measures, an index case is a person whose NG or CT treatment fired, and a false-positive index case is one with neither NG nor CT at the time of treatment. The false-positive share is the number of false-positive index cases divided by all index cases, by sex.

*False-positive notifications.* The partner-notification module does not tag notified partners by their index case's infection status, so the number of false-positive notifications is estimated as the number of male partners notified multiplied by the false-positive share of female index cases, plus the number of female partners notified multiplied by the false-positive share of male index cases.

*Presenter prevalence* is NG or CT prevalence among women presenting with discharge, recorded before detection and treatment within the step.

*Shapley decomposition.* For each of the three interventions *i* (care-seeking, partner notification, and condom counselling) at a given intensity, let *v*(*S*) be the infections averted beyond POC alone when the interventions in *S* are at that intensity and the others at baseline. The Shapley share of intervention *i* is the average, over the six orders in which the three interventions can be added, of the increase in *v* when *i* is added, divided by *v* of all three.{Shapley1953} The shares sum to one.

# 4 Additional results

@@TABLE_MEN@@

@@TABLE_FACTORIAL@@

\newpage

# References

@@REFERENCES@@
