---
title: "Supplementary appendix"
subtitle: "Weighing the harms and benefits of partner notification for curable STIs in Zimbabwe: a modelling study"
author:
  - "Robyn M Stuart, Lori M Newman, Michael Marks, Griffins Manguro,"
  - "Chido Dziva Chikwari, Remco P H Peters, Darcy W Rao"
---

\tableofcontents

\newpage

# 1 Model description

We describe the model following the ODD (overview, design concepts, and details) protocol.^1^ The model is STIsim, an agent-based model of sexually transmitted infections built on Starsim 4.^2^ The code for this analysis, including the model configuration, calibration, scenarios, and figures, is at <https://github.com/starsimhub/sti_notification>.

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

The population is initialised from the 1985 age distribution of Zimbabwe.^3^ HIV is seeded by age and sex from initial prevalence data, scaled by a calibrated multiplier. NG, CT, and TV are seeded at 1% prevalence; non-STI discharge arises spontaneously. The period 1985–99 is a burn-in, and only targets from 2000 are fitted.

## 1.6 Input data

Fertility, background mortality, and migration follow UN World Population Prospects 2022.^3^ Background mortality has AIDS deaths removed, since the HIV module generates AIDS deaths itself. Condom use by partnership type and year follows Zimbabwean survey data. The numbers of people on ART and of VMMCs follow national programme data. [Verify sources for condom use, ART, and VMMC inputs.] HIV calibration data are UNAIDS estimates,^4^ and NG, CT, and TV prevalence and incidence are IHME estimates.^5^

## 1.7 Submodels

### Sexual network

Women and men are assigned at sexual debut to one of three risk groups, which determine their concurrency (number of simultaneous partnerships) and their mixing (table S1). The share of women in the low-risk group is calibrated. Stable partnerships form mostly between people in matching risk groups and last for years or for life; casual partnerships are shorter (lognormal, mean 1 year). A share of high-risk women engage in sex work and a share of men are clients, forming transactional partnerships. Partner age differences depend on the woman's age.

**Table S1: Sexual network parameters**

| Parameter | Value |
|---|---|
| Share of women in low, medium, and high risk groups | Low: calibrated (table S6); high: 0·10 |
| Share of men in low, medium, and high risk groups | Low: 0·55; high: 0·20 |
| Concurrency, medium-risk women and men | 0·15 and 0·20 |
| Concurrency, high-risk women and men | 1·0 and calibrated (table S6) |
| Age at sexual debut, women and men (years) | Lognormal, mean 20 (SD 3) and 21 (SD 3) |
| Sex acts per partnership per year | Lognormal, mean 80 (SD 30) |
| Stable partnership duration, adults | Low risk: lifelong; medium risk: mean 12 years (SD 3) |
| Casual partnership duration | Lognormal, mean 1 year (SD 3) |
| Share of women who engage in sex work; of men who are clients | 0·10; 0·20 |
| Duration of sex work (years) | Calibrated (table S6) |
| Partners remembered for notification after a partnership ends | 3 months |
| Condom use | By partnership type and year, from Zimbabwean survey data |

### HIV

HIV progresses through acute, latent, and late (falling CD4) phases, with transmission raised in the acute and late phases and reduced by ART, condoms, and VMMC (table S2). Testing probabilities rise over time and are higher for female sex workers and for people with CD4 counts below 200 cells per μL. The numbers on ART and of VMMCs follow programme data. HIV mortality depends on CD4 count and ART status, scaled by a calibrated multiplier. The model has no cofactor effect of curable STIs on HIV transmission.

**Table S2: HIV parameters**

| Parameter | Value |
|---|---|
| Male-to-female transmission probability per act | Calibrated (table S6) |
| Female-to-male transmission, relative to male-to-female | 0·5 |
| Acute phase: duration; relative transmission | Lognormal, mean 1·7 months (SD 1); 5·3 |
| Latent phase: duration | Lognormal, mean 10 years (SD 3) |
| Late (falling CD4) phase: duration; relative transmission | Lognormal, mean 3 years (SD 1); 8 |
| Condom efficacy | 0·95 |
| Efficacy of VMMC against acquisition | 0·6 |
| Efficacy of suppressive ART against transmission | 0·99, from 6 months after starting |
| Mortality multiplier | Calibrated (table S6) |
| HIV testing probability, 1990 to 2020 (then to 2040) | Female sex workers 0 to 0·75 (0·85); CD4 <200 cells per μL 0 to 0·85 (0·95); others 0 to 0·50 (0·60) |
| Numbers on ART and of VMMCs | National programme data |
| Initial prevalence | By age and sex from data, times a calibrated multiplier (table S6) |

### NG, CT, and TV

Each infection is transmitted per sex act, with female-to-male transmission half of male-to-female, and is reduced by condoms (table S3). A share of infections become symptomatic; a share of symptomatic people seek care after a delay; and untreated infections clear after a duration that depends on whether they are symptomatic. 90% of untreated TV infections persist. The untreated duration of asymptomatic NG is calibrated. Treatment cures with probability 0·96 for NG (scaled by each infection's relative treatability, which is 1 in this analysis) and 0·9 for CT, and metronidazole cures TV and non-STI discharge with probability 0·9.

**Table S3: Transmission and natural history of NG, CT, and TV. Symptoms and care-seeking are in table S4.**

| Parameter | NG | CT | TV |
|---|---|---|---|
| Male-to-female transmission probability per act | Calibrated | Calibrated | Calibrated |
| Female-to-male, relative to male-to-female | 0·5 | 0·5 | 0·5 |
| Condom efficacy | 0·7 | 0·8 | 0·8 |
| Untreated duration, asymptomatic, women; men | Calibrated (both sexes) | 18; 12 months | 48 months; 26 weeks |
| Untreated duration, symptomatic, women; men | 9; 6 months | 18; 12 months | 20; 18 weeks |
| Share of untreated infections that persist | 0 | 0 | 0·9 |
| Treatment efficacy | 0·96 | 0·9 | 0·9 (metronidazole) |

Symptoms and care-seeking (table S4) were not recalibrated here. For women, they are the values estimated in our previous analysis of syndromic management in Zimbabwe, in the scenario in which most women presenting with VDS receive NG and CT treatment.^6^

**Table S4: Symptoms and care-seeking for NG, CT, and TV. Values are fixed in this analysis. Non-STI discharge: 50% of episodes are symptomatic and 30% of symptomatic women seek care (varied from 15% to 45% in the sensitivity analysis, table S11).**

| Parameter | Sex | NG | CT | TV | Source |
|---|---|---|---|---|---|
| Probability that an infection becomes symptomatic | Women | 0·13 | 0·30 | 0·60 | Estimated by calibration to Zimbabwe, in the scenario in which most women presenting with VDS receive NG and CT treatment (posterior means 0·13, 0·28, and 0·61; best 500 of 5000 parameter sets)^6^ |
|  | Men | 0·65 | 0·54 | 0·50 | NG: Newman et al;^7^ CT: Althaus et al;^8^ TV: Bowden and Garnett^9^ |
| Probability that a person with symptoms seeks care | Women | 0·49 | 0·49 | 0·49 | Estimated by calibration, as above (posterior mean 0·48);^6^ in line with 66% (range 38–86%) of women with STI symptoms seeking care across 28 countries in sub-Saharan Africa^10^ |
|  | Men | 0·83 | 0·83 | 0·27 | STIsim defaults [source to confirm] |
| Time from symptoms to seeking care, mean (SD) | Women | 2 months (1 month) | As NG | As NG | STIsim default [source to confirm] |
|  | Men | 1 week (2 weeks) | As NG | As NG | STIsim default [source to confirm] |

### Non-STI discharge

Half of women are prone to non-STI discharge, drawn at birth. Each month, prone women over 15 years without a current episode develop one with probability 0·45; 50% of episodes become symptomatic 1–8 weeks after onset, and 30% of symptomatic women seek care after a mean of 4 weeks. Every episode clears, 1–18 weeks after symptoms (or onset, if asymptomatic), so episodes recur. This condition stands for bacterial vaginosis, candidiasis, and idiopathic discharge together. Its clearance was set so that women present once per episode, which brings the share of women presenting with VDS who have no NG, CT, or TV close to that in the Zimbabwe STI Etiology Study.^11^

### Care and treatment under standard of care

Women seeking care with vaginal discharge, and men with urethral discharge, are managed with the Zimbabwean syndromic algorithm (figure S1). Treatment depends on whether a woman has a cervical infection (NG or CT), which risk assessment and speculum examination detect imperfectly (table S5).^6^ Metronidazole treats TV and non-STI discharge.

**Table S5: Treatment under syndromic management, by presence of cervical infection (NG or CT)**

| Treatment | Women with cervical infection | Women without cervical infection | Men |
|---|---|---|---|
| NG and CT treatment plus metronidazole | 50% | 40% | 10% |
| NG and CT treatment only | 20% | 10% | 80% |
| Metronidazole only | 15% | 25% | 0 |
| No treatment | 15% | 25% | 10% |

![Figure S1: Management of vaginal discharge syndrome under the two diagnostic strategies. (A) Syndromic standard of care, as applied in practice in Zimbabwe: after risk assessment and speculum examination, the share of women with (blue) and without (pink) cervical infection receiving each treatment combination (table S5). (B) Point-of-care testing for NG, CT, and TV, with treatment for each infection detected; 80% of women testing negative receive presumptive treatment for bacterial vaginosis. This algorithm was described in our previous analysis.^6^ BV=bacterial vaginosis. VDS=vaginal discharge syndrome. POC=point-of-care.](../../figures/supplementary/figS1_vds_management.pdf){width=100%}

### POC testing

From 2027 in POC scenarios, everyone seeking care with discharge, and every partner attending through partner notification, is tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen, independently across pathogens. Specificity was varied from 95% to 99·5%, and also set to the WHO minimal (NG 90%, CT 98%, TV 99%) and optimal (NG >98%, modelled as 99%; CT and TV 100%, modelled as 99·9%) specificities.^12^ People are treated for each infection they test positive for. Women who test negative for all three receive presumptive metronidazole with probability 0·8 (main text figure 1B); this treatment does not make them index cases.

### Partner notification

Any NG, CT, or metronidazole treatment makes the treated person an index case, except presumptive metronidazole after a negative POC test and treatment given through expedited partner therapy (EPT) alone. Each current partner of an index case is notified with a probability that depends on the partnership type (stable or casual), and each notified partner attends with a probability that depends on the partnership type and the partner's sex. Transactional partnerships are not notified. Attending partners are managed syndromically under SOC (by sex, through the VDS or urethral discharge algorithm), and tested with the POC panel in POC scenarios. A partner who attends and is treated becomes an index case in turn, but does not notify the index case who notified them within the previous 3 months. Before this exclusion was added, index cases could be notified back by their own partners; the exclusion reduced notifications by 8% and changed STI prevalence in 2015–25 by less than 0·02 percentage points. Under current patient referral, the probabilities reproduce patient referral as observed in Zimbabwe,^13,14^ and were used throughout the calibration.

### Partner-notification strategies

From 2027, every scenario switches to its partner-notification strategy (main text table 1), so that every scenario has the same history to 2026. Under EPT, an attending partner receives the oral part of the index case's treatment (CT treatment, metronidazole, or both, as the index received) the following month, without testing. NG treatment is injectable ceftriaxone, which cannot be given through EPT, so the partner of an index case treated for NG is also referred to the clinic. The partner attends with the probability for current patient referral (table 1 of the main text; 0·25 for partners from partnerships that have ended), and is then managed as any attending partner: syndromically under SOC, and with the POC test in POC scenarios. A partner who attends the clinic and is treated becomes an index case; a partner treated through EPT alone does not. Strategies that include past partners also notify partners from partnerships that ended in the previous 3 months, with a single notification and attendance probability for all partnership types. In the reach sweep, current stable partners are notified with probability *r* and casual partners with probability *r*/2, and every notified partner attends.

# 2 Calibration

## 2.1 Parameters and targets

We calibrated ten parameters (table S6) against 16 targets (table S7). Each target has a band, from the data source's uncertainty or a stated relative tolerance. The goodness of fit of a simulation is the weighted mean of its distance from each target band, in band-widths (zero inside the band).

**Table S6: Calibrated parameters**

| Parameter | Prior range | Prior | Retained, median (range) |
|---|---|---|---|
| HIV male-to-female transmission probability per act | 0·005–0·030 | Uniform | 0·012 (0·010–0·013) |
| HIV initial prevalence multiplier | 0·30–1·50 | Uniform | 0·78 (0·35–1·49) |
| HIV mortality multiplier | 0·50–3·00 | Log-uniform | 2·47 (1·62–2·98) |
| NG male-to-female transmission probability per act | 0·050–0·60 | Log-uniform | 0·088 (0·058–0·17) |
| NG untreated duration, asymptomatic (months) | 3·00–18·0 | Log-uniform | 10·2 (3·40–17·7) |
| CT male-to-female transmission probability per act | 0·050–0·50 | Log-uniform | 0·14 (0·13–0·19) |
| TV male-to-female transmission probability per act | 0·020–0·60 | Log-uniform | 0·11 (0·095–0·14) |
| Share of women in the low-risk group | 0·55–0·90 | Uniform | 0·71 (0·55–0·88) |
| Concurrency of high-risk men | 2·00–8·00 | Uniform | 4·13 (2·27–7·97) |
| Mean duration of sex work (years) | 2·00–15·0 | Uniform | 6·94 (2·05–14·8) |

**Table S7: Calibration targets**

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
| NG prevalence, women 18–24 years | 2021–22 | 2·2–4·6% | STICH^15^ | 2·0 | 0·5 |
| CT prevalence, women 18–24 years | 2021–22 | 13·7–18·5% | STICH^15^ | 2·0 | 0·5 |
| TV prevalence, women 18–24 years | 2021–22 | 7·6–11·5% | STICH^15^ | 2·0 | 0·5 |
| Women presenting with VDS without NG, CT, or TV | 2014–16 | 50·6–64·4% | Zimbabwe STI Etiology Study^11^ | 2·0 | 0·5 |
| NG new infections per year | 2015–25 | 200 000–450 000 | IHME^5^ | 0·5 | 1·0 |
| CT new infections per year | 2015–25 | 200 000–450 000 | IHME^5^ | 0·5 | Not used |
| TV new infections per year | 2015–25 | 700 000–1 600 000 | IHME^5^ | 0·5 | Not used |

## 2.2 Procedure

Each disease's targets depended almost entirely on its own parameters: in an earlier calibration of the same model structure, each disease's prevalence was explained by its own parameters with R² of 0·94–1·00, and the network parameters added at most 0·02. A single Latin hypercube sample therefore rarely meets every disease's targets at once. We screened 3000 Latin hypercube samples with one seed each, and formed a pool for each disease of the samples in which that disease was sustained and met its targets (for HIV, prevalence and deaths; for NG, prevalence and incidence; for CT and TV, prevalence). HIV samples also carried the network parameters. The pools held 159 samples for HIV, 425 for NG, 593 for CT, and 414 for TV. We then formed 2000 candidate parameter sets by drawing one sample from each pool at random, and ran each with five seeds.

A parameter set was accepted if every infection was sustained (incidence above zero and female prevalence of at least 0·1% in 2025–30) in at least four of five seeds, and if every prevalence target, both HIV mortality targets, and the VDS-aetiology target lay within half a band-width of its band; NG incidence had to lie within one band-width. Of the 2000 sets, 582 were accepted. We ranked the candidate sets by their goodness of fit to every target except CT incidence (section 2.4), and retained the best-fitting 2·5%: 50 sets, all of which were accepted, with every target within 0·48 band-widths of its band. Table S6 gives the retained values, and figure S2 the fit.

![Figure S2: Calibration fit. Lines show the 50 retained parameter sets (each the mean of five seeds), the grey band the 5–95% range across all 2000 candidate sets, shaded boxes the target bands over their windows, and points the data. HIV data are UNAIDS estimates; NG, CT, and TV adult data are IHME estimates; young-women targets are from the STICH population survey.](../../figures/supplementary/figS2_calibration.pdf){width=100%}

## 2.3 Validation

**Table S8: Validation against data not used in calibration**

| Measure (not fitted) | Model, median (range) | Data | Source |
|---|---|---|---|
| NG, CT, or TV among women aged 18–24 years, 2021–22 | 22% (19–25) | 25% | STICH^15^ |
| NG or CT among women presenting with VDS, 2014–16 | 38% (33–42) | About 33% | Zimbabwe STI Etiology Study^11^ |

## 2.4 Caveats

Modelled CT incidence is about four times the IHME estimate, while CT prevalence in young women matches STICH. This suggests that modelled CT infections are shorter than IHME's estimates imply; CT incidence was therefore not used for acceptance or for ranking parameter sets. Modelled TV incidence is also above the IHME estimate. Modelled HIV deaths after 2015 are lower than UNAIDS estimates, and HIV prevalence rises more slowly than the data in the early 1990s, before the fitted period. HIV prevalence among women aged 50 years or older in 2027 is higher than ZIMPHIA estimates. Because the model has no HIV–STI cofactor, these HIV discrepancies affect STI outcomes only through shared sexual behaviour and mortality.

# 3 Outcomes

Outcomes are summed over 2027–40 and scaled to the national population; per-year values are means over the period. For each scenario and parameter set, outcomes are averaged over five seeds, and we report the median and 95% uncertainty interval (2·5th–97·5th percentiles) across the 50 parameter sets.

*Infections averted* are the reduction in cumulative NG, CT, and TV infections relative to no partner notification under the same diagnostic strategy, with the same parameter set and seeds. For POC scenarios at other specificities, the reference is no partner notification under POC at 98% specificity.

*Index cases* are classified by their infections at the time of the treatment that triggered partner notification, using treatment outcomes recorded before treatment clears infection: (1) NG or CT present; (2) TV present, without NG or CT; (3) treated for NG or CT without NG, CT, or TV; and (4) treated with metronidazole only, without TV. Categories 3 and 4 are unwarranted index cases: under SOC, mostly women with non-STI discharge treated syndromically; under POC, false-positive tests.

*Notifications* are counted by the category of the index case who notified the partner. A partner notified by index cases in more than one category in the same month is attributed to the first category in the order above. *Notifications by women* are male partners notified by female index cases. *Unwarranted notifications* are notifications by index cases in categories 3 and 4.

*Reach needed* to avert 5% or 10% of infections is found by linear interpolation of the median infections averted across the reach sweep.

# 4 Additional results

**Table S9: Reach sweep, 2027–40. Infections averted are median (95% UI) across 50 parameter sets, relative to no partner notification; other columns are medians. Casual partners are reached half as often as stable partners, and every notified partner attends.**

| Diagnosis | Stable partners reached | Infections averted, % | Notifications by women per year | Unwarranted notifications by women per year | Unwarranted, % |
|---|---|---|---|---|---|
| Syndromic management | 0% | 0·0 (0·0–0·0) | 516 | 298 | 58·3 |
|  | 5% | 0·8 (0·6–1·1) | 24 300 | 13 900 | 57·5 |
|  | 10% | 1·6 (1·3–2·1) | 48 400 | 27 900 | 57·4 |
|  | 20% | 3·3 (2·5–4·0) | 96 500 | 56 300 | 57·7 |
|  | 30% | 5·0 (4·0–6·1) | 146 200 | 85 100 | 58·0 |
|  | 45% | 7·6 (6·1–9·0) | 220 100 | 129 700 | 59·1 |
|  | 60% | 10·1 (8·1–11·9) | 294 000 | 175 300 | 60·2 |
|  | 75% | 12·6 (10·4–14·7) | 367 000 | 222 400 | 60·8 |
|  | 90% | 15·0 (12·6–17·6) | 438 000 | 270 500 | 61·8 |
| POC testing | 0% | 0·0 (0·0–0·0) | 286 | 25 | 7·0 |
|  | 5% | 1·9 (1·5–2·4) | 14 100 | 1100 | 7·8 |
|  | 10% | 3·9 (3·0–4·4) | 27 600 | 2100 | 7·7 |
|  | 20% | 7·4 (6·3–8·7) | 53 700 | 4300 | 8·0 |
|  | 30% | 11·0 (9·4–12·4) | 79 300 | 6600 | 8·3 |
|  | 45% | 15·7 (14·0–17·9) | 115 000 | 10 000 | 8·9 |
|  | 60% | 20·4 (18·0–22·7) | 145 000 | 13 900 | 9·5 |
|  | 75% | 24·5 (21·8–27·0) | 174 000 | 17 700 | 10·0 |
|  | 90% | 28·4 (25·5–31·4) | 198 900 | 21 500 | 10·7 |

![Figure S3: Benefit and harm of partner notification by the share of partners reached, 2027–40. (A) NG, CT, and TV infections averted relative to no partner notification, and (B) unwarranted notifications by women per year, against the share of current stable partners reached (casual partners are reached half as often), under syndromic management and point-of-care testing at 98% specificity. Lines show medians and shaded bands 95% UIs across 50 parameter sets; dotted lines mark 5% and 10% of infections averted.](../../figures/supplementary/figS3_pn_reach.pdf){width=100%}

**Table S10: Notifications by men (female partners notified by male index cases), 2027–40. Median (95% UI) across 50 parameter sets.**

| Diagnosis | Strategy | Notifications by men per year | Unwarranted notifications by men per year | Unwarranted, % |
|---|---|---|---|---|
| Syndromic management | Patient referral (current) | 127 200 (111 700–137 100) | 16 200 (14 200–21 600) | 13·4 (10·3–17·1) |
|  | Enhanced counselling | 178 300 (155 700–191 600) | 22 400 (19 400–29 700) | 13·2 (10·2–17·0) |
|  | Patient referral, IPSAZ-like | 306 600 (266 400–329 500) | 41 600 (36 500–55 500) | 14·3 (11·3–18·6) |
|  | Patient referral + past partners | 244 800 (209 800–270 400) | 25 500 (21 200–34 100) | 10·7 (8·3–14·3) |
|  | EPT | 419 100 (362 900–460 300) | 62 700 (54 000–83 200) | 15·5 (12·2–20·3) |
|  | EPT + past partners | 589 500 (519 700–652 400) | 84 100 (72 300–111 600) | 14·7 (11·7–19·5) |
| POC testing | Patient referral (current) | 124 200 (106 200–134 700) | 273 (177–385) | 0·2 (0·1–0·3) |
|  | Enhanced counselling | 172 300 (146 100–185 300) | 423 (289–591) | 0·2 (0·2–0·3) |
|  | Patient referral, IPSAZ-like | 284 800 (243 600–308 000) | 1100 (829–1400) | 0·4 (0·3–0·5) |
|  | Patient referral + past partners | 237 500 (207 200–264 000) | 858 (662–1100) | 0·4 (0·3–0·5) |
|  | EPT | 386 800 (328 000–424 500) | 945 (696–1300) | 0·2 (0·2–0·3) |
|  | EPT + past partners | 537 500 (461 700–594 100) | 5600 (3200–11 000) | 1·0 (0·6–2·2) |

## 4.1 Sensitivity analysis

Two parameters that were fixed in the calibration and bear on the balance of benefit and harm were varied one at a time, from 1985 and without recalibration, for no partner notification, current patient referral, and EPT, under SOC and POC (table S11). Care-seeking for non-STI discharge (0·30 per symptomatic episode) sets how many women without an STI present and are treated syndromically, and so the unwarranted share under SOC; it was set to 0·15 and 0·45. The concurrency of low-risk women and men (0·15 and 0·20) sets how many current partners an index case has to notify; it was halved and doubled. Because the model was not recalibrated, these variants also change STI prevalence and the aetiology of presenting discharge, which was a calibration target.

**Table S11: One-way sensitivity analysis, 2027–40. Each parameter was changed from 1985 without recalibration. Infections averted are median (95% UI) across 50 parameter sets, relative to no partner notification under the same parameter values; other columns are medians.**

| Diagnosis | Parameter | Strategy | Infections averted, % | Notifications by women per year | Unwarranted, % | Unwarranted per 100 infections averted |
|---|---|---|---|---|---|---|
| Syndromic management | Base case | Patient referral (current) | 2·1 (1·6–2·7) | 96 700 | 57·4 | 65·6 |
|  |  | EPT | 11·5 (10·0–13·2) | 368 300 | 60·4 | 45·8 |
|  | Care-seeking for non-STI discharge 0·15 (base 0·30) | Patient referral (current) | 2·1 (1·6–2·6) | 60 100 | 44·7 | 29·6 |
|  |  | EPT | 10·8 (9·3–12·7) | 234 200 | 47·0 | 23·5 |
|  | Care-seeking for non-STI discharge 0·45 | Patient referral (current) | 2·3 (1·7–2·8) | 134 100 | 64·4 | 92·9 |
|  |  | EPT | 12·3 (10·8–14·1) | 505 300 | 67·8 | 67·5 |
|  | Concurrency of low-risk adults ×0·5 | Patient referral (current) | 2·1 (1·5–2·6) | 93 900 | 59·7 | 66·6 |
|  |  | EPT | 11·4 (9·8–13·0) | 351 400 | 62·6 | 48·2 |
|  | Concurrency of low-risk adults ×2 | Patient referral (current) | 2·2 (1·6–2·9) | 105 000 | 53·4 | 56·0 |
|  |  | EPT | 12·3 (10·4–14·7) | 409 400 | 56·3 | 42·1 |
| POC testing | Base case | Patient referral (current) | 4·9 (4·3–5·9) | 55 200 | 7·7 | 2·2 |
|  |  | EPT | 17·9 (16·2–19·9) | 179 200 | 9·6 | 2·5 |
|  | Care-seeking for non-STI discharge 0·15 (base 0·30) | Patient referral (current) | 5·0 (4·0–5·7) | 44 100 | 4·6 | 1·0 |
|  |  | EPT | 17·5 (15·9–19·0) | 145 800 | 5·8 | 1·2 |
|  | Care-seeking for non-STI discharge 0·45 | Patient referral (current) | 5·1 (4·3–6·0) | 64 800 | 10·2 | 3·4 |
|  |  | EPT | 18·5 (16·8–20·5) | 208 500 | 12·7 | 3·8 |
|  | Concurrency of low-risk adults ×0·5 | Patient referral (current) | 5·0 (3·9–5·8) | 51 200 | 8·2 | 2·3 |
|  |  | EPT | 17·7 (16·1–19·5) | 168 100 | 10·1 | 2·6 |
|  | Concurrency of low-risk adults ×2 | Patient referral (current) | 5·2 (4·1–6·3) | 65 600 | 6·8 | 2·0 |
|  |  | EPT | 18·4 (16·4–20·5) | 210 800 | 8·5 | 2·3 |

\newpage

# References

1. Grimm V, Railsback SF, Vincenot CE, et al. The ODD protocol for describing agent-based and other simulation models: a second update to improve clarity, replication, and structural realism. *J Artif Soc Soc Simul* 2020; **23:** 7.
2. Institute for Disease Modeling. STIsim: an agent-based model of sexually transmitted infections. <https://github.com/starsimhub/stisim> (accessed Nov 30, 2026).
3. UN Department of Economic and Social Affairs, Population Division. World population prospects 2022. New York: United Nations, 2022.
4. UNAIDS. AIDSinfo: Zimbabwe HIV estimates. <https://aidsinfo.unaids.org> (accessed [date]).
5. Institute for Health Metrics and Evaluation. GBD results tool. <https://vizhub.healthdata.org/gbd-results/> (accessed [date]).
6. Stuart RM, Newman LM, Manguro G, et al. Reduction in overtreatment of gonorrhoea and chlamydia through point-of-care testing compared with syndromic management for vaginal discharge: a modelling study for Zimbabwe. *Sex Transm Infect* 2026; **102 (suppl 2):** s62–68.
7. Newman L, Rowley J, Vander Hoorn S, et al. Global estimates of the prevalence and incidence of four curable sexually transmitted infections in 2012 based on systematic review and global reporting. *PLoS One* 2015; **10:** e0143304.
8. Althaus CL, Heijne JCM, Roellin A, Low N. Transmission dynamics of Chlamydia trachomatis affect the impact of screening programmes. *Epidemics* 2010; **2:** 123–31.
9. Bowden FJ, Garnett GP. Trichomonas vaginalis epidemiology: parameterising and analysing a model of treatment interventions. *Sex Transm Infect* 2000; **76:** 248–56.
10. Seidu AA, Aboagye RG, Okyere J, Adu C, Aboagye-Mensah R, Ahinkorah BO. Towards the prevention of sexually transmitted infections (STIs): healthcare-seeking behaviour of women with STIs or STI symptoms in sub-Saharan Africa. *Sex Transm Infect* 2023; **99:** 296–302.
11. Chirenje ZM, Dhibi N, Handsfield HH, et al. The etiology of vaginal discharge syndrome in Zimbabwe: results from the Zimbabwe STI Etiology Study. *Sex Transm Dis* 2018; **45:** 422–28.
12. WHO. Point-of-care tests for sexually transmitted infections: target product profiles. Geneva: World Health Organization, 2023.
13. Lariat J, Chikwari CD, Dauya E, et al. "It's not safe for me and what would it achieve?" Acceptability of patient-referral partner notification for sexually transmitted infections to young people, a mixed methods study from Zimbabwe. *Sex Reprod Health Matters* 2023; **31:** 2220188.
14. Martin K, Mackworth-Young CRS, Nyamwanza R, et al. Financial incentives to improve uptake of partner treatment for sexually transmitted infections in antenatal care: a cluster randomised trial in Zimbabwe. *Lancet Glob Health* 2025; **13:** e2097–110.
15. Dziva Chikwari C, Dauya E, Simms V, et al. Effect of a community-based intervention for sexually transmitted infections on population-level prevalence among youth in Zimbabwe (STICH): a cluster-randomised trial. *Lancet Glob Health* 2025; **13:** e134–45.
