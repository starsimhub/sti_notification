"""One-way sensitivity analysis of the benefits and harms of partner notification (DESIGN=pn_sens runs).

Reads results/scenarios_pn_sens.kavg.csv and, for the base case, results/scenarios_pn.kavg.csv. Each variant
(scenarios.PN_SENSITIVITY) changes one fixed parameter from 1985, without recalibration; infections averted are
relative to no PN under the same variant and diagnostic strategy. Writes results/pn_sensitivity.csv.

    python analysis/pn_sensitivity.py
"""
import pandas as pd
from pn_harms import RES, load, summarise

VARIANTS = {'base': 'Base case', 'bv_lo': 'Care-seeking for non-STI discharge 0·15 (base 0·30)',
            'bv_hi': 'Care-seeking for non-STI discharge 0·45', 'conc_lo': 'Concurrency of medium-risk adults ×0·5',
            'conc_hi': 'Concurrency of medium-risk adults ×2'}


def main():
    raw = pd.read_csv(RES / 'scenarios_pn_sens.kavg.csv')
    raw['variant'] = raw.cell.str.extract(r'_x-(\w+)$')[0]
    s = load(raw, ref_keys=('variant',))
    b = load()
    b = b[b.spec_label.isin(['SOC', '0.98']) & b.pn.isin(s.pn.unique())].assign(variant='base')
    d = pd.concat([b, s], ignore_index=True)
    d['prev_end'] = 100 * (d.ng_prev_end + d.ct_prev_end + d.tv_prev_end)  # Sum of NG, CT, TV prevalence, 2040
    t = summarise(d, ['variant', 'arm', 'pn'])
    t = t.merge(d.groupby(['variant', 'arm', 'pn']).prev_end.median().rename('prev_end_med').reset_index())
    t['variant_label'] = t.variant.map(VARIANTS)
    t.to_csv(RES / 'pn_sensitivity.csv', index=False)
    cols = ['variant', 'arm', 'pn', 'averted_pct_med', 'unwarranted_share_med', 'unwarranted_per_100_averted_med',
            'by_women_med', 'prev_end_med']
    print(t[t.pn != 'none'][cols].round(1).to_string(index=False))


if __name__ == '__main__':
    main()
