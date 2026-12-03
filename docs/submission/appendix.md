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

Women and men are assigned at sexual debut to one of three risk groups, which determine their concurrency (number of simultaneous partnerships) and their mixing (table S1). The share of women in the low-risk group is calibrated. Stable partnerships form mostly between people in matching risk groups and last for years or for life; casual partnerships are shorter (lognormal, mean 1 year). A share of high-risk women engage in sex work and a share of men are clients, forming transactional partnerships. Partner age differences depend on the woman's age. Low-risk stable partnerships formed before the woman is 25 are short (premarital), lasting a mean of 2 years if formed before 20 and 4 years if formed at 20–24; those formed later are lifelong. Zimbabwe has a high rate of early marriage, so these short partnerships represent premarital turnover, not the timing of marriage.

**Table S1: Sexual network parameters**

| Parameter | Value |
|---|---|
| Share of women in low, medium, and high risk groups | Low: calibrated (table S6); high: 0·10 |
| Share of men in low, medium, and high risk groups | Low: 0·55; high: 0·20 |
| Concurrency, medium-risk women and men | 0·15 and 0·20 |
| Concurrency, high-risk women and men | 1·0 and calibrated (table S6) |
| Age at sexual debut, women and men (years) | Lognormal, mean 19·1 (SD 3·3) and 21·0 (SD 4·0), fitted to the Zimbabwe DHS 2015^6^ |
| Sex acts per partnership per year | Lognormal, mean 80 (SD 30) |
| Stable partnership duration, by the woman's age when it forms (years) | Low risk: under 20, mean 2 (SD 1); 20–24, mean 4 (SD 2); 25 or older, lifelong. Medium risk: mean 8 (SD 2), 10 (SD 3), and 12 (SD 3) |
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

Each infection is transmitted per sex act, with female-to-male transmission half of male-to-female, and is reduced by condoms (table S3). A share of infections become symptomatic; a share of symptomatic people seek care after a delay; and untreated infections clear after a duration that depends on whether they are symptomatic. 90% of untreated asymptomatic TV infections in women persist; all other TV infections clear. The untreated duration of asymptomatic NG is calibrated. Treatment cures with probability 0·96 for NG (scaled by each infection's relative treatability, which starts at 1 and falls slightly after each unsuccessful or unnecessary treatment) and 0·9 for CT, and metronidazole cures TV and non-STI discharge with probability 0·9.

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

Symptoms and care-seeking (table S4) were not recalibrated here. For women, they are the values estimated in our previous analysis of syndromic management in Zimbabwe, in the scenario in which most women presenting with VDS receive NG and CT treatment.^7^

**Table S4: Symptoms and care-seeking for NG, CT, and TV. Values are fixed in this analysis. Non-STI discharge: 50% of episodes are symptomatic and 30% of symptomatic women seek care (varied from 15% to 45% in the sensitivity analysis, table S11).**

| Parameter | Sex | NG | CT | TV | Source |
|---|---|---|---|---|---|
| Probability that an infection becomes symptomatic | Women | 0·13 | 0·30 | 0·60 | Estimated by calibration to Zimbabwe, in the scenario in which most women presenting with VDS receive NG and CT treatment (posterior means 0·13, 0·28, and 0·61; best 500 of 5000 parameter sets)^7^ |
|  | Men | 0·65 | 0·54 | 0·50 | NG: Newman et al;^8^ CT: Althaus et al;^9^ TV: Bowden and Garnett^10^ |
| Probability that a person with symptoms seeks care | Women | 0·49 | 0·49 | 0·49 | Estimated by calibration, as above (posterior mean 0·48);^7^ in line with 66% (range 38–86%) of women with STI symptoms seeking care across 28 countries in sub-Saharan Africa^11^ |
|  | Men | 0·83 | 0·83 | 0·27 | STIsim defaults [source to confirm] |
| Time from symptoms to seeking care, mean (SD) | Women | 2 months (1 month) | As NG | As NG | STIsim default [source to confirm] |
|  | Men | 1 week (2 weeks) | As NG | As NG | STIsim default [source to confirm] |

### Non-STI discharge

Half of women are prone to non-STI discharge, drawn at birth. Each month, prone women over 15 years without a current episode develop one with probability 0·45; 50% of episodes become symptomatic 1–8 weeks after onset, and 30% of symptomatic women seek care after a mean of 4 weeks. Every episode clears, 1–18 weeks after symptoms (or onset, if asymptomatic), so episodes recur. This condition stands for bacterial vaginosis, candidiasis, and idiopathic discharge together. Its clearance was set so that women present once per episode, which brings the share of women presenting with VDS who have no NG, CT, or TV close to that in the Zimbabwe STI Etiology Study.^12^

### Care and treatment under standard of care

Women seeking care with vaginal discharge, and men with urethral discharge, are managed with the Zimbabwean syndromic algorithm (figure S1). Treatment depends on whether a woman has a cervical infection (NG or CT), which risk assessment and speculum examination detect imperfectly (table S5).^7^ Metronidazole treats TV and non-STI discharge.

**Table S5: Treatment under syndromic management, by presence of cervical infection (NG or CT)**

| Treatment | Women with cervical infection | Women without cervical infection | Men |
|---|---|---|---|
| NG and CT treatment plus metronidazole | 50% | 40% | 10% |
| NG and CT treatment only | 20% | 10% | 80% |
| Metronidazole only | 15% | 25% | 0 |
| No treatment | 15% | 25% | 10% |

![Figure S1: Management of vaginal discharge syndrome under the two diagnostic strategies. (A) Syndromic standard of care, as applied in practice in Zimbabwe: after risk assessment and speculum examination, the share of women with (blue) and without (pink) cervical infection receiving each treatment combination (table S5). (B) Point-of-care testing for NG, CT, and TV, with treatment for each infection detected; 80% of women testing negative receive presumptive treatment for bacterial vaginosis. This algorithm was described in our previous analysis.^7^ BV=bacterial vaginosis. VDS=vaginal discharge syndrome. POC=point-of-care.](../../figures/supplementary/figS1_vds_management.pdf){width=100%}

### POC testing

From 2027 in POC scenarios, everyone seeking care with discharge, and every partner attending through partner notification, is tested for NG, CT, and TV, with 95% sensitivity and 98% specificity per pathogen, independently across pathogens. Specificity was varied from 95% to 99·5%, and also set to the WHO minimal (NG 90%, CT 98%, TV 99%) and optimal (NG >98%, modelled as 99%; CT and TV 100%, modelled as 99·9%) specificities.^13^ People are treated for each infection they test positive for. Women who test negative for all three receive presumptive metronidazole with probability 0·8 (figure S1B); this treatment does not make them index cases.

### Partner notification

Under SOC, NG or CT treatment makes the treated person an index case; women treated syndromically with metronidazole alone, for vaginitis, are not asked to notify partners. In POC scenarios from 2027, treatment for a positive NG, CT, or TV test makes the person an index case, but presumptive metronidazole after a negative test does not. Treatment given through expedited partner therapy (EPT) alone never does. Each current partner of an index case is notified with a probability that depends on the partnership type (stable or casual), and each notified partner attends with a probability that depends on the partnership type and the partner's sex. Transactional partnerships are not notified. Attending partners are managed syndromically under SOC (by sex, through the VDS or urethral discharge algorithm), and tested with the POC panel in POC scenarios. A partner who attends and is treated becomes an index case in turn, but does not notify the index case who notified them within the previous 3 months. Before this exclusion was added, index cases could be notified back by their own partners; the exclusion reduced notifications by 8% and changed mean STI prevalence in 2015–25 by less than 0·03 percentage points. Under current patient referral, the probabilities reproduce patient referral as observed in Zimbabwe,^14,15^ and were used throughout the calibration.

### Partner-notification strategies

From 2027, every scenario switches to its partner-notification strategy (main text table 1), so that every scenario has the same history to 2026. Under EPT, an attending partner receives the oral part of the index case's treatment (CT treatment, metronidazole, or both, as the index received) the following month, without testing. NG treatment is injectable ceftriaxone, which cannot be given through EPT, so the partner of an index case treated for NG is also referred to the clinic. The partner attends with the probability for current patient referral (table 1 of the main text; 0·25 for partners from partnerships that have ended), and is then managed as any attending partner: syndromically under SOC, and with the POC test in POC scenarios. A partner who attends the clinic and is treated becomes an index case; a partner treated through EPT alone does not. Strategies that include past partners also notify partners from partnerships that ended in the previous 3 months, with a single notification and attendance probability for all partnership types. In the reach sweep, current stable partners are notified with probability *r* and casual partners with probability *r*/2, and every notified partner attends.

# 2 Calibration

## 2.1 Parameters and targets

We calibrated ten parameters (table S6) against 17 targets (table S7). Each target has a band, from the data source's uncertainty or a stated relative tolerance. The goodness of fit of a simulation is the weighted mean of its distance from each target band, in band-widths (zero inside the band).

**Table S6: Calibrated parameters**

| Parameter | Prior range | Prior | Retained, median (range) |
|---|---|---|---|
| HIV male-to-female transmission probability per act | 0·005–0·030 | Uniform | 0·008 (0·007–0·010) |
| HIV initial prevalence multiplier | 0·30–1·50 | Uniform | 0·99 (0·37–1·46) |
| HIV mortality multiplier | 0·50–3·00 | Log-uniform | 2·47 (1·00–2·94) |
| NG male-to-female transmission probability per act | 0·050–0·60 | Log-uniform | 0·11 (0·056–0·19) |
| NG untreated duration, asymptomatic (months) | 3·00–18·0 | Log-uniform | 7·20 (3·51–17·6) |
| CT male-to-female transmission probability per act | 0·050–0·50 | Log-uniform | 0·10 (0·091–0·12) |
| TV male-to-female transmission probability per act | 0·020–0·60 | Log-uniform | 0·094 (0·080–0·11) |
| Share of women in the low-risk group | 0·55–0·90 | Uniform | 0·70 (0·55–0·90) |
| Concurrency of high-risk men | 2·00–8·00 | Uniform | 6·38 (2·02–7·98) |
| Mean duration of sex work (years) | 2·00–15·0 | Uniform | 6·12 (2·88–14·8) |

**Table S7: Calibration targets**

| Target | Window | Band | Retained sets, median (range) | Source | Weight | Acceptance tolerance (band-widths) |
|---|---|---|---|---|---|---|
| HIV prevalence, 15–49 years | 2010–20 | 11·5–15·5% | 14·0% (12·4–15·7) | UNAIDS^4^ | 1·0 | 0·5 |
| HIV prevalence, all ages | 2000–09 | 9·7–13·1% | 11·5% (10·7–12·5) | UNAIDS^4^ | 1·0 | 0·5 |
| HIV prevalence, all ages | 2010–21 | 7·9–10·6% | 10·9% (9·8–11·9) | UNAIDS^4^ | 1·0 | 0·5 |
| HIV new infections per year | 2000–09 | 76 500–127 600 | 127 300 (115 400–141 900) | UNAIDS^4^ | 0·5 | Not used |
| HIV new infections per year | 2010–21 | 35 100–58 500 | 51 400 (38 700–62 700) | UNAIDS^4^ | 0·5 | Not used |
| HIV deaths per year | 2000–09 | 67 300–112 200 | 87 700 (74 900–100 200) | UNAIDS^4^ | 1·0 | 0·5 |
| HIV deaths per year | 2010–21 | 21 800–36 300 | 19 200 (14 600–26 400) | UNAIDS^4^ | 1·0 | 0·5 |
| NG prevalence, adults | 2015–25 | 1·0–2·5% | 1·2% (0·8–2·1) | IHME^5^ | 2·0 | 0·5 |
| CT prevalence, adults | 2015–25 | 2·0–8·0% | 7·2% (5·6–8·0) | IHME^5^ (band widened) | 2·0 | 0·0 |
| TV prevalence, adults | 2015–25 | 7·0–14·0% | 11·8% (9·4–13·9) | IHME^5^ | 2·0 | 0·5 |
| NG prevalence, women 18–24 years | 2021–22 | 2·2–4·6% | 3·4% (1·7–5·1) | STICH^16^ | 2·0 | 0·5 |
| CT prevalence, women 18–24 years | 2021–22 | 13·7–18·5% | 13·2% (10·8–15·1) | STICH^16^ | 1·0 | Not used |
| TV prevalence, women 18–24 years | 2021–22 | 7·6–11·5% | 9·9% (7·0–12·3) | STICH^16^ | 2·0 | 0·5 |
| Women presenting with VDS without NG, CT, or TV | 2014–16 | 50·6–64·4% | 53·0% (49·6–58·7) | Zimbabwe STI Etiology Study^12^ | 2·0 | 0·5 |
| NG new infections per year | 2015–25 | 200 000–450 000 | 421 700 (177 300–654 300) | IHME^5^ | 0·5 | 1·0 |
| CT new infections per year | 2015–25 | 200 000–450 000 | 1 182 900 (929 400–1 336 200) | IHME^5^ | 0·5 | Not used |
| TV new infections per year | 2015–25 | 700 000–1 600 000 | 1 568 200 (1 163 900–1 929 500) | IHME^5^ | 0·5 | Not used |

## 2.2 Procedure

Each disease's targets depended almost entirely on its own parameters: across the 3000 screening samples described below, each disease's prevalence was explained by its own parameters with a cross-validated R² of 0·98–0·99 (cubic polynomial regression), and the network parameters added at most 0·002. A single Latin hypercube sample therefore rarely meets every disease's targets at once. We screened 3000 Latin hypercube samples with one seed each, and formed a pool for each disease of the samples in which that disease was sustained and met its targets (for HIV, prevalence and deaths; for NG, prevalence and incidence; for CT, adult prevalence; for TV, prevalence). HIV samples also carried the network parameters. The pools held 82 samples for HIV, 396 for NG, 709 for CT, and 337 for TV. We then formed 2000 candidate parameter sets by drawing one sample from each pool at random, and ran each with five seeds.

A parameter set was accepted if every infection was sustained (incidence above zero and female prevalence of at least 0·1% in 2025–30) in at least four of five seeds, and if adult CT prevalence lay within its band, every other prevalence target except CT in young women, both HIV mortality targets, and the VDS-aetiology target lay within half a band-width of its band, and NG incidence lay within one band-width. Of the 2000 sets, 443 were accepted. We ranked the accepted sets by their goodness of fit to every target except CT incidence (section 2.4), and retained the best-fitting 50 (2·5% of the candidates). In these, every acceptance target lay within 0·49 band-widths of its band, NG incidence within 0·82, and CT prevalence in young women within 0·59 (below the band). Table S6 gives the retained parameter values, table S7 the fit to each target, and figure S2 the model by sex and age and the HIV fit.

![Figure S2: The calibrated model. (A–C) NG, CT, and TV prevalence and (D–F) incidence per 100 person-years at risk by sex and age, 2015–25; bars are medians and whiskers 5–95% ranges across the 50 retained parameter sets, each the mean of five seeds. (G–I) HIV prevalence, new infections, and deaths from 2000: lines show the 50 retained parameter sets, the grey band the 5–95% range across all 2000 candidate sets, shaded boxes the target bands over their windows, and points UNAIDS estimates. Table S7 gives the fit to every calibration target.](../../figures/supplementary/figS2_calibration.pdf){width=100%}

## 2.3 Validation

**Table S8: Validation against data not used in calibration**

| Measure (not fitted) | Model, median (range) | Data | Source |
|---|---|---|---|
| NG, CT, or TV among women aged 18–24 years, 2021–22 | 21% (19–24) | 25% | STICH^16^ |
| NG or CT among women presenting with VDS, 2014–16 | 32% (26–35) | About 33% | Zimbabwe STI Etiology Study^12^ |

## 2.4 Caveats

The model could not reproduce both CT prevalence among women aged 18–24 years in STICH (16%) and the much lower CT prevalence among all adults estimated by IHME (2·6–2·9%). In the model, CT prevalence in young women was about 1·8 times that among all adults whatever the transmission probability, and changing sexual debut, the share of high-risk women, or partner age differences for young women did not change this ratio. Meeting STICH would have put adult CT prevalence at 9–10%. We therefore required adult CT prevalence to lie within a widened band of 2–8% and kept the STICH CT target in the goodness of fit only (weight 1). In the retained sets, adult CT prevalence was 7·2% (6·0–7·9; median and 5–95% range across the retained sets, 2015–25) and CT prevalence among women aged 18–24 years 13·2% (11·2–14·8; 2021–22), so the model probably overestimates CT among older adults and slightly underestimates it among young women. Modelled CT incidence is about four times the IHME estimate; CT incidence was not used for acceptance or for ranking parameter sets. Modelled TV incidence is also above the IHME estimate. Modelled HIV deaths after 2015 are lower than UNAIDS estimates, and HIV prevalence rises more slowly than the data in the early 1990s, before the fitted period. HIV prevalence among women aged 50 years or older in 2027 is higher than ZIMPHIA estimates. Because the model has no HIV–STI cofactor, these HIV discrepancies affect STI outcomes only through shared sexual behaviour and mortality.

# 3 Outcomes

Outcomes are summed over 2027–40 and scaled to the national population; per-year values are means over the period. For each scenario and parameter set, outcomes are averaged over five seeds, and we report the median and 95% uncertainty interval (2·5th–97·5th percentiles) across the 50 parameter sets.

*Infections averted* are the reduction in cumulative NG, CT, and TV infections relative to no partner notification under the same diagnostic strategy, with the same parameter set and seeds. For POC scenarios at other specificities, the reference is no partner notification under POC at 98% specificity.

*Index cases* are classified by their infections at the time of the treatment that triggered partner notification, using treatment outcomes recorded before treatment clears infection: (1) NG or CT present; (2) TV present, without NG or CT; (3) treated for NG or CT without NG, CT, or TV; and (4) treated with metronidazole only, without TV. Categories 3 and 4 are unwarranted index cases: under SOC, mostly women with non-STI discharge treated syndromically for NG and CT; under POC, false-positive tests. Category 4 arises only under POC (a false-positive TV test), because metronidazole alone does not lead to notification under SOC.

*Notifications* are counted by the category of the index case who notified the partner. A partner notified by index cases in more than one category in the same month is attributed to the first category in the order above. *Notifications by women* are male partners notified by female index cases. *Unwarranted notifications* are notifications by index cases in categories 3 and 4.

*Reach needed* to avert 5% or 10% of infections is found by linear interpolation of the median infections averted across the reach sweep.

# 4 Additional results

**Table S9: Reach sweep, 2027–40. Infections averted are median (95% UI) across 50 parameter sets, relative to no partner notification; other columns are medians. Casual partners are reached half as often as stable partners, and every notified partner attends.**

| Diagnosis | Stable partners reached | Infections averted, % | Notifications by women per year | Unwarranted notifications by women per year | Unwarranted, % |
|---|---|---|---|---|---|
| Syndromic management | 0% | 0·0 (0·0–0·0) | 373 | 205 | 58·2 |
|  | 5% | 1·0 (0·6–1·4) | 16 900 | 9000 | 53·0 |
|  | 10% | 2·1 (1·7–2·5) | 33 500 | 17 900 | 53·2 |
|  | 20% | 4·1 (3·4–4·8) | 66 700 | 35 900 | 54·0 |
|  | 30% | 6·3 (5·2–7·2) | 100 000 | 54 400 | 54·5 |
|  | 45% | 9·4 (8·2–10·8) | 149 200 | 83 200 | 55·7 |
|  | 60% | 12·5 (11·1–14·2) | 198 500 | 112 300 | 56·8 |
|  | 75% | 15·7 (14·1–17·8) | 246 400 | 142 400 | 58·2 |
|  | 90% | 18·7 (16·9–21·0) | 293 200 | 173 800 | 59·5 |
| POC testing | 0% | 0·0 (0·0–0·0) | 329 | 12 | 6·1 |
|  | 5% | 2·3 (1·7–3·0) | 13 900 | 1100 | 7·8 |
|  | 10% | 4·5 (4·0–5·4) | 26 900 | 2200 | 8·1 |
|  | 20% | 9·0 (7·7–10·1) | 51 300 | 4300 | 8·5 |
|  | 30% | 13·3 (11·7–15·1) | 74 300 | 6700 | 9·0 |
|  | 45% | 19·5 (17·3–21·6) | 104 900 | 10 400 | 9·9 |
|  | 60% | 25·0 (22·7–27·5) | 132 200 | 14 300 | 10·8 |
|  | 75% | 30·1 (27·3–33·4) | 153 700 | 18 300 | 11·8 |
|  | 90% | 34·8 (31·8–38·1) | 174 000 | 22 300 | 12·9 |

![Figure S3: Benefit and harm of partner notification by the share of partners reached, 2027–40. (A) NG, CT, and TV infections averted relative to no partner notification, and (B) unwarranted notifications by women per year, against the share of current stable partners reached (casual partners are reached half as often), under syndromic management and point-of-care testing at 98% specificity. Lines show medians and shaded bands 95% UIs across 50 parameter sets; dotted lines mark 5% and 10% of infections averted.](../../figures/supplementary/figS3_pn_reach.pdf){width=100%}

**Table S10: Notifications by men (female partners notified by male index cases), 2027–40. Median (95% UI) across 50 parameter sets.**

| Diagnosis | Strategy | Notifications by men per year | Unwarranted notifications by men per year | Unwarranted, % |
|---|---|---|---|---|
| Syndromic management | Patient referral (current) | 121 900 (100 400–147 500) | 25 000 (17 400–30 300) | 19·7 (15·3–25·8) |
|  | Enhanced counselling | 170 900 (140 600–205 200) | 34 300 (24 100–41 700) | 19·7 (14·9–26·0) |
|  | Patient referral, IPSAZ-like | 295 100 (244 500–354 500) | 63 800 (44 800–77 300) | 20·9 (15·8–27·6) |
|  | Patient referral + past partners | 226 400 (183 200–272 400) | 36 900 (26 500–43 100) | 15·7 (12·1–21·2) |
|  | EPT | 404 000 (332 500–482 300) | 95 900 (71 900–115 600) | 23·2 (18·2–30·7) |
|  | EPT + past partners | 540 900 (436 900–641 900) | 124 400 (97 000–149 400) | 22·6 (18·0–30·2) |
| POC testing | Patient referral (current) | 115 800 (95 400–142 000) | 317 (202–472) | 0·3 (0·2–0·4) |
|  | Enhanced counselling | 159 200 (132 100–193 800) | 491 (354–634) | 0·3 (0·2–0·4) |
|  | Patient referral, IPSAZ-like | 262 300 (215 100–317 300) | 1500 (1100–1800) | 0·5 (0·4–0·7) |
|  | Patient referral + past partners | 213 100 (171 800–257 900) | 957 (710–1200) | 0·5 (0·4–0·6) |
|  | EPT | 347 800 (278 100–418 500) | 1200 (769–1600) | 0·3 (0·2–0·4) |
|  | EPT + past partners | 463 700 (358 900–562 000) | 6300 (3000–11 800) | 1·4 (0·8–2·6) |

## 4.1 Sensitivity analysis

Two parameters that were fixed in the calibration and bear on the balance of benefit and harm were varied one at a time, from 1985 and without recalibration, for no partner notification, current patient referral, and EPT, under SOC and POC (table S11). Care-seeking for non-STI discharge (0·30 per symptomatic episode) sets how many women without an STI present and are treated syndromically, and so the unwarranted share under SOC; it was set to 0·15 and 0·45. The concurrency of medium-risk women and men (0·15 and 0·20) sets how many current partners an index case has to notify; it was halved and doubled. Because the model was not recalibrated, these variants also change STI prevalence and the aetiology of presenting discharge, which was a calibration target.

**Table S11: One-way sensitivity analysis, 2027–40. Each parameter was changed from 1985 without recalibration. Infections averted are median (95% UI) across 50 parameter sets, relative to no partner notification under the same parameter values; other columns are medians.**

| Diagnosis | Parameter | Strategy | Infections averted, % | Notifications by women per year | Unwarranted, % | Unwarranted per 100 infections averted |
|---|---|---|---|---|---|---|
| Syndromic management | Base case | Patient referral (current) | 2·6 (2·2–3·2) | 66 700 | 53·3 | 35·5 |
|  |  | EPT | 14·9 (13·4–16·6) | 250 800 | 58·4 | 25·4 |
|  | Care-seeking for non-STI discharge 0·15 (base 0·30) | Patient referral (current) | 2·5 (2·0–3·4) | 42 300 | 39·9 | 16·9 |
|  |  | EPT | 13·8 (12·6–15·7) | 161 200 | 44·2 | 13·0 |
|  | Care-seeking for non-STI discharge 0·45 | Patient referral (current) | 2·8 (2·3–3·5) | 91 200 | 60·9 | 54·0 |
|  |  | EPT | 16·0 (14·4–17·8) | 341 300 | 66·3 | 38·4 |
|  | Concurrency of medium-risk adults ×0·5 | Patient referral (current) | 2·6 (2·2–3·6) | 65 400 | 55·4 | 36·3 |
|  |  | EPT | 14·9 (13·3–16·8) | 241 600 | 60·5 | 26·1 |
|  | Concurrency of medium-risk adults ×2 | Patient referral (current) | 2·7 (2·1–3·4) | 71 700 | 50·3 | 32·0 |
|  |  | EPT | 15·5 (14·2–17·8) | 280 700 | 55·0 | 23·8 |
| POC testing | Base case | Patient referral (current) | 5·9 (5·1–6·8) | 52 800 | 8·2 | 2·1 |
|  |  | EPT | 22·5 (20·1–25·2) | 167 200 | 10·5 | 2·3 |
|  | Care-seeking for non-STI discharge 0·15 (base 0·30) | Patient referral (current) | 5·8 (4·8–6·7) | 42 900 | 4·5 | 0·9 |
|  |  | EPT | 21·9 (19·6–24·4) | 140 300 | 6·1 | 1·0 |
|  | Care-seeking for non-STI discharge 0·45 | Patient referral (current) | 6·1 (5·3–7·2) | 60 200 | 11·3 | 3·5 |
|  |  | EPT | 22·7 (20·8–26·0) | 188 900 | 14·5 | 3·7 |
|  | Concurrency of medium-risk adults ×0·5 | Patient referral (current) | 5·7 (5·0–7·1) | 49 900 | 8·7 | 2·2 |
|  |  | EPT | 22·4 (20·1–25·3) | 157 400 | 11·0 | 2·4 |
|  | Concurrency of medium-risk adults ×2 | Patient referral (current) | 6·0 (5·1–7·1) | 61 000 | 7·4 | 1·9 |
|  |  | EPT | 22·7 (20·6–25·7) | 189 600 | 9·7 | 2·1 |

\newpage

# References

1. Grimm V, Railsback SF, Vincenot CE, et al. The ODD protocol for describing agent-based and other simulation models: a second update to improve clarity, replication, and structural realism. *J Artif Soc Soc Simul* 2020; **23:** 7.
2. Institute for Disease Modeling. STIsim: an agent-based model of sexually transmitted infections. <https://github.com/starsimhub/stisim> (accessed Nov 30, 2026).
3. UN Department of Economic and Social Affairs, Population Division. World population prospects 2022. New York: United Nations, 2022.
4. UNAIDS. AIDSinfo: Zimbabwe HIV estimates. <https://aidsinfo.unaids.org> (accessed [date]).
5. Institute for Health Metrics and Evaluation. GBD results tool. <https://vizhub.healthdata.org/gbd-results/> (accessed [date]).
6. Zimbabwe National Statistics Agency, ICF International. Zimbabwe Demographic and Health Survey 2015: final report. Rockville, MD: ZIMSTAT and ICF International, 2016.
7. Stuart RM, Newman LM, Manguro G, et al. Reduction in overtreatment of gonorrhoea and chlamydia through point-of-care testing compared with syndromic management for vaginal discharge: a modelling study for Zimbabwe. *Sex Transm Infect* 2026; **102 (suppl 2):** s62–68.
8. Newman L, Rowley J, Vander Hoorn S, et al. Global estimates of the prevalence and incidence of four curable sexually transmitted infections in 2012 based on systematic review and global reporting. *PLoS One* 2015; **10:** e0143304.
9. Althaus CL, Heijne JCM, Roellin A, Low N. Transmission dynamics of Chlamydia trachomatis affect the impact of screening programmes. *Epidemics* 2010; **2:** 123–31.
10. Bowden FJ, Garnett GP. Trichomonas vaginalis epidemiology: parameterising and analysing a model of treatment interventions. *Sex Transm Infect* 2000; **76:** 248–56.
11. Seidu AA, Aboagye RG, Okyere J, Adu C, Aboagye-Mensah R, Ahinkorah BO. Towards the prevention of sexually transmitted infections (STIs): healthcare-seeking behaviour of women with STIs or STI symptoms in sub-Saharan Africa. *Sex Transm Infect* 2023; **99:** 296–302.
12. Chirenje ZM, Dhibi N, Handsfield HH, et al. The etiology of vaginal discharge syndrome in Zimbabwe: results from the Zimbabwe STI Etiology Study. *Sex Transm Dis* 2018; **45:** 422–28.
13. WHO. Point-of-care tests for sexually transmitted infections: target product profiles. Geneva: World Health Organization, 2023.
14. Lariat J, Chikwari CD, Dauya E, et al. "It's not safe for me and what would it achieve?" Acceptability of patient-referral partner notification for sexually transmitted infections to young people, a mixed methods study from Zimbabwe. *Sex Reprod Health Matters* 2023; **31:** 2220188.
15. Martin K, Mackworth-Young CRS, Nyamwanza R, et al. Financial incentives to improve uptake of partner treatment for sexually transmitted infections in antenatal care: a cluster randomised trial in Zimbabwe. *Lancet Glob Health* 2025; **13:** e2097–110.
16. Dziva Chikwari C, Dauya E, Simms V, et al. Effect of a community-based intervention for sexually transmitted infections on population-level prevalence among youth in Zimbabwe (STICH): a cluster-randomised trial. *Lancet Glob Health* 2025; **13:** e134–45.
