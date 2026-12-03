"""
Scenario ladders for the POC-diagnostic x demand-side analysis (exp 07 onward).

Three single-axis intensity ladders layered on the POC arm, plus a POC
specificity sweep. Ladders were re-anchored in Nov 2026 after co-author
review (M. Marks: the earlier PN and condom-counselling top rungs were
"a stretch" / "optimistic"; D. Rao: anchor care-seeking multipliers).

PN_INTENSITY
    Notification x attendance by edge type (and partner sex for attendance).
    Effective per-partner reach for the dominant flow (male partner of a
    female index) = notify x attend_m:

        rung       stable   casual   anchor
        baseline    10%      2.5%    patient referral as observed in Zimbabwe:
                                     STICH youth 5.7% of partners treated
                                     (Lariat 2023, SRHM); IPSAZ ANC ~27% of
                                     slip-takers had >=1 partner treated
                                     (Martin 2025, Lancet GH)
        low         18%      5%      best observed patient referral (IPSAZ)
        moderate    32%      11%     SSA patient-referral mean: 53% notify x
                                     25% attend among notified (Taleghani 2019)
        high        51%      23%     provider-assisted referral / EPT-like:
                                     69-84% of notified partners treated in
                                     small SSA studies (Taleghani 2019)

CARE_SEEKING
    Multiplier on symptomatic care-seeking (p_symp_care) for NG/CT/TV and BV,
    applied from 2027 by CareSeekScaler. Female baseline is 0.49 per
    symptomatic episode. Anchored to DHS data for 28 SSA countries (Seidu
    2023, STI): 66% of women with STI symptoms sought care, range 38%
    (Ethiopia) to 86% (Liberia).

        baseline 1.00 -> 0.49    calibrated SOC
        low      1.20 -> 0.59
        moderate 1.40 -> 0.69    ~SSA mean (66%)
        high     1.75 -> 0.86    ~best-performing SSA country (86%)

CONDOM_COUNSELLING  (formerly "bundled prevention")
    Coverage of newly treated people enrolled in a 6-month window of 30%
    lower re-acquisition risk for NG/CT/TV. Effect anchored to Project
    RESPECT (30% fewer incident STIs through 6 months; Kamb 1998, JAMA) and
    the USPSTF review (pooled OR 0.66; Henderson 2020, JAMA). Coverage is the
    only axis.

SPEC_SWEEP
    Per-pathogen POC specificity. Base case 98% (NAAT-based POC; M. Marks).
    95% retained as a pessimistic bound; 99% and 99.5% as optimistic.
"""

# --- Partner notification --------------------------------------------------
PN_INTENSITY = {
    'baseline': dict(
        notify_rates={'stable': 0.20, 'casual': 0.10},
        attendance_rates={'stable': {'f': 0.80, 'm': 0.50},
                          'casual': {'f': 0.50, 'm': 0.25}}),
    'low': dict(
        notify_rates={'stable': 0.30, 'casual': 0.15},
        attendance_rates={'stable': {'f': 0.85, 'm': 0.60},
                          'casual': {'f': 0.55, 'm': 0.35}}),
    'moderate': dict(
        notify_rates={'stable': 0.45, 'casual': 0.25},
        attendance_rates={'stable': {'f': 0.85, 'm': 0.70},
                          'casual': {'f': 0.60, 'm': 0.45}}),
    'high': dict(
        notify_rates={'stable': 0.60, 'casual': 0.35},
        attendance_rates={'stable': {'f': 0.90, 'm': 0.85},
                          'casual': {'f': 0.70, 'm': 0.65}}),
}

# --- Symptomatic care-seeking ---------------------------------------------
CARE_SEEKING = {
    'baseline': 1.00,
    'low':      1.20,
    'moderate': 1.40,
    'high':     1.75,
}

# --- Condom promotion + risk-reduction counselling for the newly treated ---
CONDOM_COUNSELLING = {
    'none':     dict(coverage=0.00, eff=0.30, dur_months=6),
    'low':      dict(coverage=0.25, eff=0.30, dur_months=6),
    'moderate': dict(coverage=0.50, eff=0.30, dur_months=6),
    'high':     dict(coverage=0.75, eff=0.30, dur_months=6),
}
# Back-compat alias for plotting scripts written against the old name.
BUNDLED_PREVENTION = CONDOM_COUNSELLING

# --- POC specificity -------------------------------------------------------
BASE_SPEC = 0.98
SPEC_SWEEP = (0.95, 0.98, 0.99, 0.995)

# Cells re-run at every SPEC_SWEEP value (in addition to the full factorial,
# which is run at BASE_SPEC). (care, pn, cc) tuples.
SPEC_SWEEP_CELLS = (
    ('baseline', 'baseline', 'none'),       # POC alone
    ('high',     'baseline', 'none'),       # each lever alone at high
    ('baseline', 'high',     'none'),
    ('baseline', 'baseline', 'high'),
    ('moderate', 'moderate', 'moderate'),   # all moderate
    ('high',     'high',     'high'),       # all high
)

PN_LEVELS = list(PN_INTENSITY)
CC_LEVELS = list(CONDOM_COUNSELLING)
BP_LEVELS = CC_LEVELS
CARE_LEVELS = list(CARE_SEEKING)


# --- Partner-notification strategies (Dec 2026 redesign) --------------------
# The PN-focused design (run_scenarios.py with DESIGN=pn): SOC and POC, each with
# these strategies from 2027. Evidence in docs/pn_strategies_review.md. Each entry has
# notify_rates / attendance_rates (as PN_INTENSITY), and optionally notify_previous /
# attend_previous (partnerships ended in the last 3 months) and ept.
#
#   none      no partner notification from 2027 (reference for PN's benefit and harm)
#   current   patient referral with slips as calibrated: stable male partner of a
#             female index reached 0.20 x 0.50 = 0.10, casual 0.025 (youth-like; STICH)
#   ipsaz     current, with notification x2.5: stable male partner reached 0.25,
#             as in IPSAZ antenatal care (Martin 2025); a sensitivity on current
#   enhanced  enhanced PN counselling (Mathews 2021, Cape Town RCT): notification by
#             male index cases x1.35 (45% -> 61%), by female index cases unchanged
#             (69% -> 70%); casual partners x1.5 (35.5% -> 56.6%); attendance unchanged
#   ept       expedited partner therapy (hypothetical in Zimbabwe): the index offers EPT to
#             a partner with probability 0.75 (stable; Juma 2026 uptake [verify]) or 0.40
#             (casual), who takes it with probability 0.90 (Omollo 2021): stable 0.68 and
#             casual 0.36 reached, as in Nuwaha 2001 (74%, 34%); partners receive the
#             oral part of their index's regimen (CT treatment, metronidazole), without
#             testing. NG treatment (ceftriaxone) is injectable and cannot be given through
#             EPT, so partners of an index treated for NG are also referred to the clinic,
#             attending at the current patient-referral rates (past partners: 0.25)
#   *_past    adds partnerships ended in the last 3 months: extrapolated (no data)
_BASE_ATT = PN_INTENSITY['baseline']['attendance_rates']
PN_STRATEGIES = {
    'none':     dict(notify_rates={'stable': 0.0, 'casual': 0.0}, attendance_rates=_BASE_ATT),
    'current':  PN_INTENSITY['baseline'],
    'ipsaz':    dict(notify_rates={'stable': 0.50, 'casual': 0.25}, attendance_rates=_BASE_ATT),
    'enhanced': dict(notify_rates={'stable': {'f': 0.27, 'm': 0.20}, 'casual': {'f': 0.15, 'm': 0.15}},
                     attendance_rates=_BASE_ATT),
    'ept':      dict(notify_rates={'stable': 0.75, 'casual': 0.40},
                     attendance_rates={'stable': {'f': 0.90, 'm': 0.90}, 'casual': {'f': 0.90, 'm': 0.90}},
                     ept=True, ept_clinic_rates=_BASE_ATT),
}
PN_STRATEGIES['current_past'] = dict(PN_STRATEGIES['current'], notify_previous=0.15, attend_previous=0.25)
PN_STRATEGIES['ept_past'] = dict(PN_STRATEGIES['ept'], notify_previous=0.25, attend_previous=0.90, ept_clinic_previous=0.25)

# Stylised reach sweep: a share r of current stable partners and r/2 of casual partners
# are reached (notified and attend), for "how good does PN have to be?"
PN_REACH = (0.05, 0.10, 0.20, 0.30, 0.45, 0.60, 0.75, 0.90)
_ALL_ATTEND = {'stable': {'f': 1.0, 'm': 1.0}, 'casual': {'f': 1.0, 'm': 1.0}}
for _r in PN_REACH:
    PN_STRATEGIES[f'reach-{_r:g}'] = dict(notify_rates={'stable': _r, 'casual': _r / 2}, attendance_rates=_ALL_ATTEND)

PN_SPEC_SWEEP_STRATEGIES = ('current', 'ept')  # POC cells re-run at the other SPEC_SWEEP values

# WHO target product profiles for point-of-care STI tests (WHO 2023, tables 1-3): clinical specificity,
# minimal and optimal. NG minimal 90%, optimal >98%; CT minimal 98% (lower limit >95%), optimal 100%;
# TV minimal 99%, optimal 100%. Optimal values of 100% are modelled as 99.9%; NG ">98%" as 99%.
TPP_SPECS = {
    'tppmin': {'ng': [0.90, 0.90], 'ct': [0.98, 0.98], 'tv': [0.99, 0.99]},
    'tppopt': {'ng': [0.99, 0.99], 'ct': [0.999, 0.999], 'tv': [0.999, 0.999]},
}
PN_TPP_STRATEGIES = ('none', 'current', 'ept')


# One-way sensitivity analysis (DESIGN=pn_sens): parameters fixed in the calibration, varied from 1985 without
# recalibration, for these strategies under SOC and POC. Non-STI discharge drives the unwarranted share, and
# concurrency the number of current partners an index case can notify.
#   bv_lo / bv_hi      care-seeking for non-STI discharge 0.15 / 0.45 (base 0.30)
#   conc_lo / conc_hi  concurrency of medium-risk women and men x0.5 / x2 (base 0.15 and 0.20)
PN_SENS_STRATEGIES = ('none', 'current', 'ept')
PN_SENSITIVITY = {
    'bv_lo':   {'bv.p_symp_care': 0.15},
    'bv_hi':   {'bv.p_symp_care': 0.45},
    'conc_lo': {'structuredsexual.f1_conc': 0.075, 'structuredsexual.m1_conc': 0.10},
    'conc_hi': {'structuredsexual.f1_conc': 0.30, 'structuredsexual.m1_conc': 0.40},
}
