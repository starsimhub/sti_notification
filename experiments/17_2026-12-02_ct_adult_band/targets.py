"""Exp 17 target changes, applied to exp 10's machinery and exp 12's pool rule after they are loaded.

* CT gains a whole-population prevalence band of 2-8% (the same `prevalence` measure as the NG/TV IHME targets; IHME CT
  is 2.6-2.9%, loosened because IHME are modelled estimates). It must be met: acceptance tolerance 0.
* CT in women 18-24 (STICH) stays in the goodness-of-fit at weight 1, but is no longer an acceptance criterion
  (exp 16: in this model it is about 1.8x whole-population CT, so meeting it would put CT at 9-10% overall).
* The CT screening pool is selected on the whole-population band instead of STICH.
"""
CT_BAND = (0.02, 0.08)


def patch_exp10(exp10):
    exp10.TARGETS['ct_prev'] = (CT_BAND, ('ct', 'prevalence', exp10.WIN, 'mean'))
    exp10.WEIGHTS['ct_prev'] = 2.0
    exp10.WEIGHTS['ct_prev_f_18_24_stich'] = 1.0
    exp10.ACCEPT['ct_prev'] = 0.0
    exp10.ACCEPT.pop('ct_prev_f_18_24_stich')
    exp10.PREV_TARGETS = [k for k in exp10.TARGETS if 'prev' in k]


def patch_exp12(exp12):
    cols, _ = exp12.GROUPS['ct']
    exp12.GROUPS['ct'] = (cols, ['ct_prev'])
