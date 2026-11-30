---
title: "Supplementary appendix"
subtitle: "The false-positive share of partner notifications rises as curable sexually transmitted infections decline: a modelling study of point-of-care testing and demand-side interventions in Zimbabwe"
author:
  - "Robyn M Stuart, Lori M Newman, Michael Marks, Griffins Manguro,"
  - "Chido Dziva Chikwari, Remco P H Peters, Darcy W Rao"
---

\tableofcontents

\newpage

# 1 Model description

We describe the model following the ODD (overview, design concepts, and details) protocol.^1^ The model is STIsim, an agent-based model of sexually transmitted infections built on Starsim 4.^2^ The code for this analysis, including the model configuration, calibration, scenarios, and figures, is at <https://github.com/starsimhub/sti_notification>.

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

The population is initialised from the 1985 age distribution of Zimbabwe.^3^ HIV is seeded by age and sex from initial prevalence data, scaled by a calibrated multiplier. NG, CT, and TV are seeded at 1% prevalence; non-STI discharge arises spontaneously. The period 1985–99 is a burn-in, and only targets from 2000 are fitted.

## 1.6 Input data

Fertility, background mortality, and migration follow UN World Population Prospects 2022.^3^ Background mortality has AIDS deaths removed, since the HIV module generates AIDS deaths itself. Condom use by partnership type and year follows Zimbabwean survey data. The numbers of people on ART and of VMMCs follow national programme data. [Verify sources for condom use, ART, and VMMC inputs.] HIV calibration data are UNAIDS estimates,^4^ and NG, CT, and TV prevalence and incidence are IHME estimates.^5^

## 1.7 Submodels

### Sexual network

Women and men are assigned at sexual debut to one of three risk groups, which determine their concurrency (number of simultaneous partnerships) and their mixing (table S1). The share of women in the low-risk group is calibrated. Stable partnerships form mostly between people in matching risk groups and last for years or for life; casual partnerships are shorter (lognormal, mean 1 year). A share of high-risk women engage in sex work and a share of men are clients, forming transactional partnerships. Partner age differences depend on the woman's age.

**Table S1: Sexual network parameters**

| Parameter | Value |
|---|---|
| Share of women in low, medium, and high risk groups | Low: calibrated (table S5); high: 0·10 |
| Share of men in low, medium, and high risk groups | Low: 0·55; high: 0·20 |
| Concurrency, medium-risk women and men | 0·15 and 0·20 |
| Concurrency, high-risk women and men | 1·0 and calibrated (table S5) |
| Age at sexual debut, women and men (years) | Lognormal, mean 20 (SD 3) and 21 (SD 3) |
| Sex acts per partnership per year | Lognormal, mean 80 (SD 30) |
| Stable partnership duration, adults | Low risk: lifelong; medium risk: mean 12 years (SD 3) |
| Casual partnership duration | Lognormal, mean 1 year (SD 3) |
| Share of women who engage in sex work; of men who are clients | 0·10; 0·20 |
| Duration of sex work (years) | Calibrated (table S5) |
| Partners remembered for notification after a partnership ends | 3 months |
| Condom use | By partnership type and year, from Zimbabwean survey data |

### HIV

HIV progresses through acute, latent, and late (falling CD4) phases, with transmission raised in the acute and late phases and reduced by ART, condoms, and VMMC (table S2). Testing probabilities rise over time and are higher for female sex workers and for people with CD4 counts below 200 cells per μL. The numbers on ART and of VMMCs follow programme data. HIV mortality depends on CD4 count and ART status, scaled by a calibrated multiplier. The model has no cofactor effect of curable STIs on HIV transmission.

**Table S2: HIV parameters**

| Parameter | Value |
|---|---|
| Male-to-female transmission probability per act | Calibrated (table S5) |
| Female-to-male transmission, relative to male-to-female | 0·5 |
| Acute phase: duration; relative transmission | Lognormal, mean 1·7 months (SD 1); 5·3 |
| Latent phase: duration | Lognormal, mean 10 years (SD 3) |
| Late (falling CD4) phase: duration; relative transmission | Lognormal, mean 3 years (SD 1); 8 |
| Condom efficacy | 0·95 |
| Efficacy of VMMC against acquisition | 0·6 |
| Efficacy of suppressive ART against transmission | 0·99, from 6 months after starting |
| Mortality multiplier | Calibrated (table S5) |
| HIV testing probability, 1990 to 2020 (then to 2040) | Female sex workers 0 to 0·75 (0·85); CD4 <200 cells per μL 0 to 0·85 (0·95); others 0 to 0·50 (0·60) |
| Numbers on ART and of VMMCs | National programme data |
| Initial prevalence | By age and sex from data, times a calibrated multiplier (table S5) |

### NG, CT, and TV

Each infection is transmitted per sex act, with female-to-male transmission half of male-to-female, and is reduced by condoms (table S3). A share of infections become symptomatic; a share of symptomatic people seek care after a delay; and untreated infections clear after a duration that depends on whether they are symptomatic. 90% of untreated TV infections persist. The untreated duration of asymptomatic NG is calibrated. Treatment cures with probability 0·96 for NG (scaled by each infection's relative treatability, which is 1 in this analysis) and 0·9 for CT, and metronidazole cures TV and non-STI discharge with probability 0·9.

**Table S3: Natural history of NG, CT, and TV**

| Parameter | NG | CT | TV |
|---|---|---|---|
| Male-to-female transmission probability per act | Calibrated | Calibrated | Calibrated |
| Female-to-male, relative to male-to-female | 0·5 | 0·5 | 0·5 |
| Condom efficacy | 0·7 | 0·8 | 0·8 |
| Probability of symptoms, women; men | 0·13; 0·65 | 0·30; 0·54 | 0·60; 0·50 |
| Probability that symptomatic people seek care, women; men | 0·49; 0·83 | 0·49; 0·83 | 0·49; 0·27 |
| Time from symptoms to seeking care, women; men | 2 months (SD 1); 1 week (SD 2) | As NG | As NG |
| Untreated duration, asymptomatic, women; men | Calibrated (both sexes) | 18; 12 months | 48 months; 26 weeks |
| Untreated duration, symptomatic, women; men | 9; 6 months | 18; 12 months | 20; 18 weeks |
| Share of untreated infections that persist | 0 | 0 | 0·9 |
| Treatment efficacy | 0·96 | 0·9 | 0·9 (metronidazole) |

### Non-STI discharge

Half of women are prone to non-STI discharge, drawn at birth. Each month, prone women over 15 years without a current episode develop one with probability 0·45; 50% of episodes become symptomatic 1–8 weeks after onset, and 30% of symptomatic women seek care after a mean of 4 weeks. Every episode clears, 1–18 weeks after symptoms (or onset, if asymptomatic), so episodes recur. This condition stands for bacterial vaginosis, candidiasis, and idiopathic discharge together. Its clearance was set so that women present once per episode, which brings the share of women presenting with VDS who have no NG, CT, or TV close to that in the Zimbabwe STI Etiology Study.^6^

### Care and treatment under standard of care

Women seeking care with vaginal discharge, and men with urethral discharge, are managed with the Zimbabwean syndromic algorithm (main text figure 1A). Treatment depends on whether a woman has a cervical infection (NG or CT), which risk assessment and speculum examination detect imperfectly (table S4).^7^ Metronidazole treats TV and non-STI discharge.

**Table S4: Treatment under syndromic management, by presence of cervical infection (NG or CT)**

| Treatment | Women with cervical infection | Women without cervical infection | Men |
|---|---|---|---|
| NG and CT treatment plus metronidazole | 50% | 40% | 10% |
| NG and CT treatment only | 20% | 10% | 80% |
| Metronidazole only | 15% | 25% | 0 |
| No treatment | 15% | 25% | 10% |

### POC testing

From 2027 in POC scenarios, everyone seeking care with discharge, and every partner attending through partner notification, is tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen (95–99·5% in the specificity sweep), independently across pathogens. People are treated for each infection they test positive for. No presumptive metronidazole is given.

### Partner notification

Any NG, CT, or metronidazole treatment makes the treated person an index case. Each current partner of an index case is notified with a probability that depends on the partnership type (stable or casual), and each notified partner attends with a probability that depends on the partnership type and the partner's sex (main text table 1). Attending partners are managed syndromically under SOC (by sex, through the VDS or urethral discharge algorithm), and tested with the POC panel in POC scenarios. Under the baseline, the probabilities reproduce patient referral as observed in Zimbabwe.^8,9^

### Demand-side interventions

All three interventions start in 2027, so that every scenario has the same history to 2026. Care-seeking scales the probability of seeking care for symptoms that start from 2027, for NG, CT, TV, and non-STI discharge, by 1·2, 1·4, or 1·75 (capped at 1).^10^ Partner notification switches the notification and attendance probabilities to the scenario level.^11^ Condom counselling enrols a share of newly treated people, whose susceptibility to NG, CT, and TV is reduced by 30% for 6 months after enrolment.^12,13^

# 2 Calibration

## 2.1 Parameters and targets

We calibrated ten parameters (table S5) against 16 targets (table S6). Each target has a band, from the data source's uncertainty or a stated relative tolerance. The goodness of fit of a simulation is the weighted mean of its distance from each target band, in band-widths (zero inside the band).

**Table S5: Calibrated parameters**

| Parameter | Prior range | Prior | Retained, median (range) |
|---|---|---|---|
| HIV male-to-female transmission probability per act | 0·005–0·030 | Uniform | 0·011 (0·010–0·013) |
| HIV initial prevalence multiplier | 0·30–1·50 | Uniform | 0·82 (0·40–1·48) |
| HIV mortality multiplier | 0·50–3·00 | Log-uniform | 2·27 (0·87–2·64) |
| NG male-to-female transmission probability per act | 0·050–0·60 | Log-uniform | 0·084 (0·061–0·15) |
| NG untreated duration, asymptomatic (months) | 3·00–18·0 | Log-uniform | 11·7 (3·78–16·8) |
| CT male-to-female transmission probability per act | 0·050–0·50 | Log-uniform | 0·15 (0·11–0·18) |
| TV male-to-female transmission probability per act | 0·020–0·60 | Log-uniform | 0·12 (0·089–0·14) |
| Share of women in the low-risk group | 0·55–0·90 | Uniform | 0·66 (0·56–0·81) |
| Concurrency of high-risk men | 2·00–8·00 | Uniform | 4·55 (2·55–7·03) |
| Mean duration of sex work (years) | 2·00–15·0 | Uniform | 6·57 (2·34–13·8) |

**Table S6: Calibration targets**

| Target | Window | Band | Source | Weight | Acceptance tolerance (band-widths) |
|---|---|---|---|---|---|
| HIV prevalence, 15–49 years | 2010–20 | 11·5–15·5% | UNAIDS^4^ | 1·0 | 0·5 |
| HIV prevalence, all ages | 2000–09 | 9·7–13·1% | UNAIDS^4^ | 1·0 | 0·5 |
| HIV prevalence, all ages | 2010–21 | 7·9–10·6% | UNAIDS^4^ | 1·0 | 0·5 |
| HIV new infections per year | 2000–09 | 76 500–127 600 | UNAIDS^4^ | 0·5 | Not used |
| HIV new infections per year | 2010–21 | 35 100–58 500 | UNAIDS^4^ | 0·5 | Not used |
| HIV deaths per year | 2000–09 | 67 300–112 200 | UNAIDS^4^ | 1·0 | 0·5 |
| HIV deaths per year | 2010–21 | 21 800–36 300 | UNAIDS^4^ | 1·0 | 0·5 |
| NG prevalence, adults | 2015–25 | 1·0–2·5% | IHME^5^ | 2·0 | 0·5 |
| TV prevalence, adults | 2015–25 | 7·0–14·0% | IHME^5^ | 2·0 | 0·5 |
| NG prevalence, women 18–24 years | 2021–22 | 2·2–4·6% | STICH^14^ | 2·0 | 0·5 |
| CT prevalence, women 18–24 years | 2021–22 | 13·7–18·5% | STICH^14^ | 2·0 | 0·5 |
| TV prevalence, women 18–24 years | 2021–22 | 7·6–11·5% | STICH^14^ | 2·0 | 0·5 |
| Women presenting with VDS without NG, CT, or TV | 2014–16 | 50·6–64·4% | Zimbabwe STI Etiology Study^6^ | 2·0 | 0·5 |
| NG new infections per year | 2015–25 | 200 000–450 000 | IHME^5^ | 0·5 | 1·0 |
| CT new infections per year | 2015–25 | 200 000–450 000 | IHME^5^ | 0·5 | Not used |
| TV new infections per year | 2015–25 | 700 000–1 600 000 | IHME^5^ | 0·5 | Not used |

## 2.2 Procedure

Each disease's targets depended almost entirely on its own parameters: in an earlier calibration of the same model structure, each disease's prevalence was explained by its own parameters with R² of 0·94–1·00, and the network parameters added at most 0·02. A single Latin hypercube sample therefore rarely meets every disease's targets at once. We screened 500 Latin hypercube samples with one seed each, and formed a pool for each disease of the samples in which that disease was sustained and met its targets (for HIV, prevalence and deaths; for NG, prevalence and incidence; for CT and TV, prevalence). HIV samples also carried the network parameters. We then formed 200 candidate parameter sets by drawing one sample from each pool, and ran each with five seeds.

A parameter set was accepted if every infection was sustained (incidence above zero and female prevalence of at least 0·1% in 2025–30) in at least four of five seeds, and if every prevalence target, both HIV mortality targets, and the VDS-aetiology target lay within half a band-width of its band; NG incidence had to lie within one band-width. Of the 200 sets, 66 were accepted, and we retained the 30 with the lowest goodness-of-fit score. Table S5 gives the retained values, and figure S1 the fit.

![Calibration fit. Lines show the 30 retained parameter sets (each the mean of five seeds), the grey band the 5–95% range across all 200 candidate sets, shaded boxes the target bands over their windows, and points the data. HIV data are UNAIDS estimates; NG, CT, and TV adult data are IHME estimates; young-women targets are from the STICH population survey.](../../figures/supplementary/fig_calibration.pdf){width=100%}

## 2.3 Validation

**Table S7: Validation against data not used in calibration**

| Measure (not fitted) | Model, median (range) | Data | Source |
|---|---|---|---|
| NG, CT, or TV among women aged 18–24 years, 2021–22 | 22% (17–27) | 25% | STICH^14^ |
| NG or CT among women presenting with VDS, 2014–16 | 37% (29–44) | About 33% | Zimbabwe STI Etiology Study^6^ |

## 2.4 Caveats

Modelled CT incidence is about four times the IHME estimate, while CT prevalence in young women matches STICH. This suggests that modelled CT infections are shorter than IHME's estimates imply; CT incidence was therefore given a low weight and not used for acceptance. Modelled TV incidence is also above the IHME estimate. Modelled HIV deaths after 2015 are lower than UNAIDS estimates, and HIV prevalence rises more slowly than the data in the early 1990s, before the fitted period. HIV prevalence among women aged 50 years or older in 2027 is higher than ZIMPHIA estimates. Because the model has no HIV–STI cofactor, these HIV discrepancies affect STI outcomes only through shared sexual behaviour and mortality.

# 3 Outcomes

Outcomes are summed over 2027–40 and scaled to the national population. For each scenario and parameter set, outcomes are averaged over five seeds, and we report the median and IQR across the 30 parameter sets.

*Infections averted* are the reduction in cumulative NG, CT, and TV infections relative to SOC with the same parameter set and seeds.

*Index cases and the false-positive share.* Any NG, CT, or metronidazole treatment triggers partner notification. For the false-positive measures, an index case is a person whose NG or CT treatment fired, and a false-positive index case is one with neither NG nor CT at the time of treatment. The false-positive share is the number of false-positive index cases divided by all index cases, by sex.

*False-positive notifications.* The partner-notification module does not tag notified partners by their index case's infection status, so the number of false-positive notifications is estimated as the number of male partners notified multiplied by the false-positive share of female index cases, plus the number of female partners notified multiplied by the false-positive share of male index cases.

*Presenter prevalence* is NG or CT prevalence among women presenting with discharge, recorded before detection and treatment within the step.

*Shapley decomposition.* For each of the three interventions *i* (care-seeking, partner notification, and condom counselling) at a given intensity, let *v*(*S*) be the infections averted beyond POC alone when the interventions in *S* are at that intensity and the others at baseline. The Shapley share of intervention *i* is the average, over the six orders in which the three interventions can be added, of the increase in *v* when *i* is added, divided by *v* of all three.^15^ The shares sum to one.

# 4 Additional results

**Table S8: False-positive share of index cases by sex (%), 2027–40, 98% specificity. Median (IQR) across 30 parameter sets.**

| Scenario | Women | Men |
|---|---|---|
| Standard of care | 60·8 (58·5–64·0) | 18·6 (17·1–22·0) |
| POC alone | 8·1 (7·3–9·0) | 1·1 (0·9–1·3) |
| All interventions at high intensity | 12·3 (11·1–14·2) | 2·6 (2·4–3·2) |

**Table S9: All 64 POC scenarios at 98% specificity, 2027–40. Median (IQR) across 30 parameter sets; notifications and presenter prevalence are medians. Infections averted are relative to standard of care.**

| Care-seeking | Partner notification | Condom counselling | Infections averted, % | False-positive share, female index cases, % | False-positive notifications per year | Presenter NG or CT prevalence, % |
|---|---|---|---|---|---|---|
| Baseline | Baseline | None | 7·5 (6·8–8·1) | 8·1 (7·3–9·0) | 6800 | 31·4 |
| Baseline | Baseline | Low | 10·5 (9·7–11·3) | 8·2 (7·5–9·3) | 6800 | 30·8 |
| Baseline | Baseline | Moderate | 13·0 (12·1–13·6) | 8·5 (7·7–9·5) | 6800 | 30·2 |
| Baseline | Baseline | High | 15·3 (14·2–15·9) | 8·7 (7·9–9·7) | 6900 | 29·7 |
| Baseline | Low | None | 10·5 (9·5–11·3) | 8·1 (7·3–9·1) | 11 200 | 30·8 |
| Baseline | Low | Low | 13·5 (12·7–14·3) | 8·3 (7·6–9·3) | 11 200 | 30·2 |
| Baseline | Low | Moderate | 16·2 (14·9–16·6) | 8·6 (7·7–9·6) | 11 300 | 29·4 |
| Baseline | Low | High | 18·3 (17·0–19·0) | 8·8 (7·9–9·9) | 11 200 | 28·9 |
| Baseline | Moderate | None | 15·2 (14·4–16·7) | 8·2 (7·5–9·3) | 20 200 | 29·6 |
| Baseline | Moderate | Low | 18·2 (17·3–19·5) | 8·5 (7·7–9·5) | 20 100 | 28·8 |
| Baseline | Moderate | Moderate | 20·6 (19·5–21·9) | 8·7 (7·9–9·9) | 20 100 | 28·2 |
| Baseline | Moderate | High | 22·9 (21·6–23·9) | 8·9 (8·1–10·2) | 19 900 | 27·7 |
| Baseline | High | None | 22·0 (21·0–23·8) | 8·6 (7·9–9·8) | 32 800 | 27·3 |
| Baseline | High | Low | 24·8 (24·1–26·5) | 8·8 (8·1–10·1) | 32 500 | 26·7 |
| Baseline | High | Moderate | 27·4 (26·2–29·0) | 9·1 (8·3–10·5) | 32 700 | 26·2 |
| Baseline | High | High | 29·3 (28·0–30·8) | 9·3 (8·4–10·8) | 32 100 | 25·8 |
| Low | Baseline | None | 8·6 (7·6–9·3) | 8·8 (7·9–9·9) | 7600 | 29·2 |
| Low | Baseline | Low | 11·4 (10·9–12·1) | 9·0 (8·3–10·2) | 7600 | 28·6 |
| Low | Baseline | Moderate | 14·2 (12·9–14·6) | 9·2 (8·5–10·5) | 7700 | 28·0 |
| Low | Baseline | High | 16·2 (15·1–16·8) | 9·4 (8·7–10·8) | 7700 | 27·5 |
| Low | Low | None | 11·5 (10·5–12·4) | 8·8 (8·0–10·0) | 12 500 | 28·7 |
| Low | Low | Low | 14·5 (13·4–15·3) | 9·0 (8·3–10·3) | 12 400 | 27·9 |
| Low | Low | Moderate | 17·2 (15·9–17·6) | 9·4 (8·5–10·6) | 12 500 | 27·2 |
| Low | Low | High | 19·3 (18·0–19·9) | 9·6 (8·7–10·9) | 12 600 | 26·6 |
| Low | Moderate | None | 16·5 (15·2–17·8) | 8·9 (8·2–10·1) | 22 200 | 27·4 |
| Low | Moderate | Low | 19·4 (18·2–20·5) | 9·2 (8·5–10·4) | 22 000 | 26·7 |
| Low | Moderate | Moderate | 21·9 (20·5–22·8) | 9·5 (8·7–10·9) | 22 100 | 26·0 |
| Low | Moderate | High | 24·2 (22·7–24·8) | 9·7 (8·9–11·2) | 22 100 | 25·5 |
| Low | High | None | 23·2 (22·0–24·8) | 9·3 (8·5–10·7) | 35 400 | 25·2 |
| Low | High | Low | 26·0 (25·2–27·5) | 9·6 (8·8–11·0) | 35 200 | 24·6 |
| Low | High | Moderate | 28·5 (27·3–29·8) | 9·8 (9·0–11·4) | 35 400 | 24·1 |
| Low | High | High | 30·6 (29·1–31·8) | 10·0 (9·2–11·8) | 35 000 | 23·7 |
| Moderate | Baseline | None | 9·4 (8·5–10·1) | 9·4 (8·5–10·7) | 8500 | 27·5 |
| Moderate | Baseline | Low | 12·3 (11·5–13·1) | 9·7 (8·8–11·0) | 8500 | 26·9 |
| Moderate | Baseline | Moderate | 15·0 (13·8–15·7) | 9·9 (9·1–11·3) | 8600 | 26·2 |
| Moderate | Baseline | High | 17·1 (16·2–17·8) | 10·2 (9·3–11·7) | 8600 | 25·7 |
| Moderate | Low | None | 12·5 (11·3–13·2) | 9·4 (8·6–10·7) | 13 800 | 26·9 |
| Moderate | Low | Low | 15·4 (14·2–16·2) | 9·7 (8·9–11·1) | 13 700 | 26·3 |
| Moderate | Low | Moderate | 18·1 (16·9–18·8) | 10·1 (9·2–11·4) | 13 800 | 25·5 |
| Moderate | Low | High | 20·3 (19·1–20·9) | 10·3 (9·4–11·8) | 13 800 | 25·0 |
| Moderate | Moderate | None | 17·5 (16·2–19·0) | 9·6 (8·7–10·9) | 24 200 | 25·7 |
| Moderate | Moderate | Low | 20·5 (18·9–21·6) | 9·9 (9·1–11·3) | 24 200 | 25·0 |
| Moderate | Moderate | Moderate | 22·7 (21·4–24·1) | 10·2 (9·3–11·7) | 24 300 | 24·3 |
| Moderate | Moderate | High | 25·1 (23·5–26·0) | 10·5 (9·6–12·2) | 24 300 | 23·7 |
| Moderate | High | None | 23·8 (22·9–25·7) | 10·0 (9·1–11·5) | 38 300 | 23·5 |
| Moderate | High | Low | 26·7 (26·1–28·6) | 10·4 (9·4–11·9) | 38 500 | 22·8 |
| Moderate | High | Moderate | 29·6 (28·5–30·9) | 10·6 (9·7–12·4) | 38 400 | 22·4 |
| Moderate | High | High | 31·5 (30·2–33·0) | 10·9 (9·8–12·8) | 38 200 | 21·9 |
| High | Baseline | None | 10·8 (9·5–11·8) | 10·6 (9·5–11·9) | 10 000 | 25·3 |
| High | Baseline | Low | 13·8 (12·6–14·5) | 10·9 (9·8–12·3) | 10 000 | 24·6 |
| High | Baseline | Moderate | 16·5 (15·1–17·2) | 11·2 (10·1–12·7) | 10 100 | 24·0 |
| High | Baseline | High | 18·6 (17·6–19·4) | 11·5 (10·4–13·1) | 10 100 | 23·5 |
| High | Low | None | 14·0 (12·5–14·9) | 10·6 (9·5–12·0) | 16 200 | 24·6 |
| High | Low | Low | 17·2 (15·5–17·8) | 10·9 (9·9–12·4) | 16 200 | 23·9 |
| High | Low | Moderate | 19·7 (18·1–20·3) | 11·3 (10·2–12·8) | 16 300 | 23·3 |
| High | Low | High | 21·9 (20·3–22·6) | 11·6 (10·5–13·2) | 16 300 | 22·8 |
| High | Moderate | None | 19·1 (17·6–20·8) | 10·8 (9·8–12·2) | 27 900 | 23·3 |
| High | Moderate | Low | 22·0 (20·6–23·3) | 11·2 (10·2–12·7) | 28 000 | 22·6 |
| High | Moderate | Moderate | 24·4 (22·8–25·6) | 11·5 (10·4–13·1) | 28 200 | 22·0 |
| High | Moderate | High | 26·6 (25·1–27·5) | 11·8 (10·7–13·5) | 28 200 | 21·5 |
| High | High | None | 25·9 (24·8–27·2) | 11·3 (10·1–12·9) | 43 400 | 21·3 |
| High | High | Low | 28·6 (27·4–30·3) | 11·7 (10·4–13·3) | 43 200 | 20·6 |
| High | High | Moderate | 31·3 (29·9–32·6) | 12·0 (10·8–13·9) | 43 300 | 20·1 |
| High | High | High | 33·3 (32·1–34·5) | 12·3 (11·1–14·2) | 43 200 | 19·7 |

\newpage

# References

1. Grimm V, Railsback SF, Vincenot CE, et al. The ODD protocol for describing agent-based and other simulation models: a second update to improve clarity, replication, and structural realism. *J Artif Soc Soc Simul* 2020; **23:** 7.
2. Institute for Disease Modeling. STIsim: an agent-based model of sexually transmitted infections. <https://github.com/starsimhub/stisim> (accessed Nov 30, 2026).
3. UN Department of Economic and Social Affairs, Population Division. World population prospects 2022. New York: United Nations, 2022.
4. UNAIDS. AIDSinfo: Zimbabwe HIV estimates. <https://aidsinfo.unaids.org> (accessed [date]).
5. Institute for Health Metrics and Evaluation. GBD results tool. <https://vizhub.healthdata.org/gbd-results/> (accessed [date]).
6. Chirenje ZM, Dhibi N, Handsfield HH, et al. The etiology of vaginal discharge syndrome in Zimbabwe: results from the Zimbabwe STI Etiology Study. *Sex Transm Dis* 2018; **45:** 422–28.
7. Stuart RM, Newman LM, Manguro G, et al. Reduction in overtreatment of gonorrhoea and chlamydia through point-of-care testing compared with syndromic management for vaginal discharge: a modelling study for Zimbabwe. *Sex Transm Infect* 2026; **102 (suppl 2):** s62–68.
8. Lariat J, Chikwari CD, Dauya E, et al. "It's not safe for me and what would it achieve?" Acceptability of patient-referral partner notification for sexually transmitted infections to young people, a mixed methods study from Zimbabwe. *Sex Reprod Health Matters* 2023; **31:** 2220188.
9. Martin K, Mackworth-Young CRS, Nyamwanza R, et al. Financial incentives to improve uptake of partner treatment for sexually transmitted infections in antenatal care: a cluster randomised trial in Zimbabwe. *Lancet Glob Health* 2025; **13:** e2097–110.
10. Seidu AA, Aboagye RG, Okyere J, Adu C, Aboagye-Mensah R, Ahinkorah BO. Towards the prevention of sexually transmitted infections (STIs): healthcare-seeking behaviour of women with STIs or STI symptoms in sub-Saharan Africa. *Sex Transm Infect* 2023; **99:** 296–302.
11. Taleghani S, Joseph-Davey D, West SB, Klausner HJ, Wynn A, Klausner JD. Acceptability and efficacy of partner notification for curable sexually transmitted infections in sub-Saharan Africa: a systematic review. *Int J STD AIDS* 2019; **30:** 292–303.
12. Kamb ML, Fishbein M, Douglas JM Jr, et al. Efficacy of risk-reduction counseling to prevent human immunodeficiency virus and sexually transmitted diseases: a randomized controlled trial. *JAMA* 1998; **280:** 1161–67.
13. Henderson JT, Senger CA, Henninger M, Bean SI, Redmond N, O'Connor EA. Behavioral counseling interventions to prevent sexually transmitted infections: updated evidence report and systematic review for the US Preventive Services Task Force. *JAMA* 2020; **324:** 682–99.
14. Dziva Chikwari C, Dauya E, Simms V, et al. Effect of a community-based intervention for sexually transmitted infections on population-level prevalence among youth in Zimbabwe (STICH): a cluster-randomised trial. *Lancet Glob Health* 2025; **13:** e134–45.
15. Shapley LS. A value for n-person games. In: Kuhn HW, Tucker AW, eds. Contributions to the theory of games, volume II. Princeton, NJ: Princeton University Press, 1953: 307–17.
