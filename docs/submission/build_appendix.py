"""
Build the supplementary appendix PDF from appendix_src.md.

Fills @@TABLE_...@@ placeholders from the calibration and scenario outputs, numbers
citations (separately from the main paper, as LGH requires), and renders a PDF in
10 pt Times (TeX Gyre Termes) with a table of contents and page numbers.

    python docs/submission/build_appendix.py      # needs pandoc + tectonic (conda env `pandoc`)
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
from build import REFS as MAIN_REFS, fmt, superscript  # noqa: E402

BIN = Path.home() / 'miniconda/envs/pandoc/bin'
PANDOC = shutil.which('pandoc') or str(BIN / 'pandoc')
EXP = REPO / 'experiments' / '13_2026-11-25_nonsti_vds' / 'outputs'

REFS = dict(MAIN_REFS)
REFS.update({
    'Grimm2020': ('Grimm V, Railsback SF, Vincenot CE, et al', 'The ODD protocol for describing agent-based and other simulation models: a second update to improve clarity, replication, and structural realism', 'J Artif Soc Soc Simul', 2020, 23, '7', '10.18564/jasss.4259'),
    'Shapley1953': 'Shapley LS. A value for n-person games. In: Kuhn HW, Tucker AW, eds. Contributions to the theory of games, volume II. Princeton, NJ: Princeton University Press, 1953: 307–17.',
})


def d(x, nd=1):
    """Number with a midline decimal point."""
    return f'{x:.{nd}f}'.replace('.', '·')


def pct(x, nd=0):
    return d(100 * x, nd)


def thou(x):
    x = int(round(x, -2 if x >= 1000 else 0))
    return f'{x:,}'.replace(',', ' ') if x >= 10_000 else str(x)


def md_table(header, rows, caption):
    out = [f'**{caption}**', '', '| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)]
    out += ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows]
    return '\n'.join(out)


# ---------------------------------------------------------------- static tables
NETWORK = md_table(['Parameter', 'Value'], [
    ['Share of women in low, medium, and high risk groups', 'Low: calibrated (table S5); high: 0·10'],
    ['Share of men in low, medium, and high risk groups', 'Low: 0·55; high: 0·20'],
    ['Concurrency, medium-risk women and men', '0·15 and 0·20'],
    ['Concurrency, high-risk women and men', '1·0 and calibrated (table S5)'],
    ['Age at sexual debut, women and men (years)', 'Lognormal, mean 20 (SD 3) and 21 (SD 3)'],
    ['Sex acts per partnership per year', 'Lognormal, mean 80 (SD 30)'],
    ['Stable partnership duration, adults', 'Low risk: lifelong; medium risk: mean 12 years (SD 3)'],
    ['Casual partnership duration', 'Lognormal, mean 1 year (SD 3)'],
    ['Share of women who engage in sex work; of men who are clients', '0·10; 0·20'],
    ['Duration of sex work (years)', 'Calibrated (table S5)'],
    ['Partners remembered for notification after a partnership ends', '3 months'],
    ['Condom use', 'By partnership type and year, from Zimbabwean survey data'],
], 'Table S1: Sexual network parameters')

HIV = md_table(['Parameter', 'Value'], [
    ['Male-to-female transmission probability per act', 'Calibrated (table S5)'],
    ['Female-to-male transmission, relative to male-to-female', '0·5'],
    ['Acute phase: duration; relative transmission', 'Lognormal, mean 1·7 months (SD 1); 5·3'],
    ['Latent phase: duration', 'Lognormal, mean 10 years (SD 3)'],
    ['Late (falling CD4) phase: duration; relative transmission', 'Lognormal, mean 3 years (SD 1); 8'],
    ['Condom efficacy', '0·95'],
    ['Efficacy of VMMC against acquisition', '0·6'],
    ['Efficacy of suppressive ART against transmission', '0·99, from 6 months after starting'],
    ['Mortality multiplier', 'Calibrated (table S5)'],
    ['HIV testing probability, 1990 to 2020 (then to 2040)', 'Female sex workers 0 to 0·75 (0·85); CD4 <200 cells per μL 0 to 0·85 (0·95); others 0 to 0·50 (0·60)'],
    ['Numbers on ART and of VMMCs', 'National programme data'],
    ['Initial prevalence', 'By age and sex from data, times a calibrated multiplier (table S5)'],
], 'Table S2: HIV parameters')

STI = md_table(['Parameter', 'NG', 'CT', 'TV'], [
    ['Male-to-female transmission probability per act', 'Calibrated', 'Calibrated', 'Calibrated'],
    ['Female-to-male, relative to male-to-female', '0·5', '0·5', '0·5'],
    ['Condom efficacy', '0·7', '0·8', '0·8'],
    ['Probability of symptoms, women; men', '0·13; 0·65', '0·30; 0·54', '0·60; 0·50'],
    ['Probability that symptomatic people seek care, women; men', '0·49; 0·83', '0·49; 0·83', '0·49; 0·27'],
    ['Time from symptoms to seeking care, women; men', '2 months (SD 1); 1 week (SD 2)', 'As NG', 'As NG'],
    ['Untreated duration, asymptomatic, women; men', 'Calibrated (both sexes)', '18; 12 months', '48 months; 26 weeks'],
    ['Untreated duration, symptomatic, women; men', '9; 6 months', '18; 12 months', '20; 18 weeks'],
    ['Share of untreated infections that persist', '0', '0', '0·9'],
    ['Treatment efficacy', '0·96', '0·9', '0·9 (metronidazole)'],
], 'Table S3: Natural history of NG, CT, and TV')

SYNDROMIC = md_table(['Treatment', 'Women with cervical infection', 'Women without cervical infection', 'Men'], [
    ['NG and CT treatment plus metronidazole', '50%', '40%', '10%'],
    ['NG and CT treatment only', '20%', '10%', '80%'],
    ['Metronidazole only', '15%', '25%', '0'],
    ['No treatment', '15%', '25%', '10%'],
], 'Table S4: Treatment under syndromic management, by presence of cervical infection (NG or CT)')

# ---------------------------------------------------------------- calibration tables
PRIOR_ROWS = [  # column in draws_used.csv, label, low, high, log scale
    ('hiv.beta_m2f', 'HIV male-to-female transmission probability per act', 0.005, 0.03, False),
    ('hiv.rel_init_prev', 'HIV initial prevalence multiplier', 0.3, 1.5, False),
    ('log_hiv.rel_death', 'HIV mortality multiplier', 0.5, 3.0, True),
    ('log_ng.beta_m2f', 'NG male-to-female transmission probability per act', 0.05, 0.60, True),
    ('log_ng.dur_asymp2clear', 'NG untreated duration, asymptomatic (months)', 3, 18, True),
    ('log_ct.beta_m2f', 'CT male-to-female transmission probability per act', 0.05, 0.50, True),
    ('log_tv.beta_m2f', 'TV male-to-female transmission probability per act', 0.02, 0.60, True),
    ('structuredsexual.prop_f0', 'Share of women in the low-risk group', 0.55, 0.90, False),
    ('structuredsexual.m2_conc', 'Concurrency of high-risk men', 2.0, 8.0, False),
    ('structuredsexual.dur_sw', 'Mean duration of sex work (years)', 2, 15, False),
]


def sig(x):
    return d(x, 3) if x < 0.1 else d(x, 2) if x < 10 else d(x, 1)


def priors_table():
    used = pd.read_csv(EXP / 'draws_used.csv')
    rows = []
    for col, label, lo, hi, log in PRIOR_ROWS:
        v = np.exp(used[col]) if col.startswith('log_') else used[col]
        rows.append([label, f'{sig(lo)}–{sig(hi)}', 'Log-uniform' if log else 'Uniform',
                     f'{sig(v.median())} ({sig(v.min())}–{sig(v.max())})'])
    return md_table(['Parameter', 'Prior range', 'Prior', 'Retained, median (range)'], rows,
                    'Table S5: Calibrated parameters')


TARGET_INFO = {  # target: (label, window, source)
    'hiv_prev_15_49': ('HIV prevalence, 15–49 years', '2010–20', 'UNAIDS{UNAIDS}'),
    'hiv_prev_2000s': ('HIV prevalence, all ages', '2000–09', 'UNAIDS{UNAIDS}'),
    'hiv_prev_2010s': ('HIV prevalence, all ages', '2010–21', 'UNAIDS{UNAIDS}'),
    'hiv_inf_2000s': ('HIV new infections per year', '2000–09', 'UNAIDS{UNAIDS}'),
    'hiv_inf_2010s': ('HIV new infections per year', '2010–21', 'UNAIDS{UNAIDS}'),
    'hiv_deaths_2000s': ('HIV deaths per year', '2000–09', 'UNAIDS{UNAIDS}'),
    'hiv_deaths_2010s': ('HIV deaths per year', '2010–21', 'UNAIDS{UNAIDS}'),
    'ng_prev': ('NG prevalence, adults', '2015–25', 'IHME{IHME}'),
    'tv_prev': ('TV prevalence, adults', '2015–25', 'IHME{IHME}'),
    'ng_prev_f_18_24_stich': ('NG prevalence, women 18–24 years', '2021–22', 'STICH{DzivaChikwari2025}'),
    'ct_prev_f_18_24_stich': ('CT prevalence, women 18–24 years', '2021–22', 'STICH{DzivaChikwari2025}'),
    'tv_prev_f_18_24_stich': ('TV prevalence, women 18–24 years', '2021–22', 'STICH{DzivaChikwari2025}'),
    'nonsti_share_vds_f': ('Women presenting with VDS without NG, CT, or TV', '2014–16', 'Zimbabwe STI Etiology Study{Chirenje2018}'),
    'ng_new_inf_per_yr': ('NG new infections per year', '2015–25', 'IHME{IHME}'),
    'ct_new_inf_per_yr': ('CT new infections per year', '2015–25', 'IHME{IHME}'),
    'tv_new_inf_per_yr': ('TV new infections per year', '2015–25', 'IHME{IHME}'),
}


def targets_table():
    t = pd.read_csv(EXP / 'targets.csv').set_index('target')
    rows = []
    for k, (label, win, src) in TARGET_INFO.items():
        lo, hi = t.at[k, 'lo'], t.at[k, 'hi']
        band = f'{pct(lo, 1)}–{pct(hi, 1)}%' if hi < 1 else f'{thou(lo)}–{thou(hi)}'
        tol = t.at[k, 'accept_tol']
        rows.append([label, win, band, src, d(t.at[k, 'weight'], 1),
                     d(tol, 1) if pd.notna(tol) else 'Not used'])
    return md_table(['Target', 'Window', 'Band', 'Source', 'Weight', 'Acceptance tolerance (band-widths)'], rows,
                    'Table S6: Calibration targets')


def validation_table():
    used = pd.read_csv(EXP / 'draws_used.csv').draw_idx
    m = pd.read_csv(EXP / 'per_draw_means.csv').set_index('draw_idx').loc[used]
    ens = pd.read_csv(REPO / 'results' / 'vds_etiology_presenters_ensemble.csv').set_index('metric')
    r = lambda s: f'{pct(s.median())}% ({pct(s.min())}–{pct(s.max())})'
    rows = [
        ['NG, CT, or TV among women aged 18–24 years, 2021–22', r(m.stich_any_sti_f_18_24), '25%', 'STICH{DzivaChikwari2025}'],
        ['NG or CT among women presenting with VDS, 2014–16', f"{pct(ens.at['ngct', 'median'])}% ({pct(ens.at['ngct', 'lo'])}–{pct(ens.at['ngct', 'hi'])})", 'About 33%', 'Zimbabwe STI Etiology Study{Chirenje2018}'],
    ]
    return md_table(['Measure (not fitted)', 'Model, median (range)', 'Data', 'Source'], rows,
                    'Table S7: Validation against data not used in calibration')


# ---------------------------------------------------------------- results tables
def pn_kavg():
    d = pd.read_csv(REPO / 'results' / 'scenarios_pn.kavg.csv')
    d['arm'] = np.where(d.cell.str.startswith('SOC'), 'SOC', 'POC')
    return d[(d.arm == 'SOC') | d.spec.round(4).eq(0.98)]


def ui3(s, f):
    return f'{f(s.median())} ({f(s.quantile(0.025))}–{f(s.quantile(0.975))})'


def reach_table():
    t = pd.read_csv(REPO / 'results' / 'pn_strategies.csv')
    rows = []
    for arm, title in (('SOC', 'Syndromic management'), ('POC', 'POC testing')):
        s = t[(t.arm == arm) & (t.pn.str.startswith('reach') | (t.pn == 'none'))].copy()
        s['r'] = s.pn.map(lambda x: 0.0 if x == 'none' else float(x.split('-')[1]))
        for _, r in s.sort_values('r').iterrows():
            rows.append([title if r.r == 0 else '', f'{pct(r.r)}%',
                         f"{d(r.averted_pct_med)} ({d(r.averted_pct_lo)}–{d(r.averted_pct_hi)})",
                         thou(r.by_women_med), thou(r.unwarranted_by_women_med), d(r.unwarranted_share_med)])
    return md_table(['Diagnosis', 'Stable partners reached', 'Infections averted, %', 'Notifications by women per year',
                     'Unwarranted notifications by women per year', 'Unwarranted, %'], rows,
                    'Table S8: Reach sweep, 2027–40. Infections averted are median (95% UI) across 30 parameter sets, relative to no partner notification; other columns are medians. Casual partners are reached half as often as stable partners, and every notified partner attends.')


def men_table():
    k = pn_kavg()
    cats = ('ngct', 'tv', 'fp_ngct', 'fp_mtnz')
    k['by_men'] = sum(k[f'pn_new_notified_by_{c}_f'] for c in cats) / 14
    k['unw_men'] = sum(k[f'pn_new_notified_by_{c}_f'] for c in ('fp_ngct', 'fp_mtnz')) / 14
    k['share_men'] = 100 * k.unw_men / k.by_men
    labels = {'current': 'Patient referral (current)', 'enhanced': 'Enhanced counselling', 'ipsaz': 'Patient referral, IPSAZ-like',
              'current_past': 'Patient referral + past partners', 'ept': 'EPT', 'ept_past': 'EPT + past partners'}
    rows = []
    for arm, title in (('SOC', 'Syndromic management'), ('POC', 'POC testing')):
        for i, (pn, lab) in enumerate(labels.items()):
            g = k[(k.arm == arm) & (k.pn == pn)]
            rows.append([title if i == 0 else '', lab, ui3(g.by_men, thou), ui3(g.unw_men, thou), ui3(g.share_men, d)])
    return md_table(['Diagnosis', 'Strategy', 'Notifications by men per year', 'Unwarranted notifications by men per year',
                     'Unwarranted, %'], rows,
                    'Table S9: Notifications by men (female partners notified by male index cases), 2027–40. Median (95% UI) across 30 parameter sets.')


def sens_table():
    t = pd.read_csv(REPO / 'results' / 'pn_sensitivity.csv')
    t = t[t.pn != 'none']
    labels = {'current': 'Patient referral (current)', 'ept': 'EPT'}
    rows = []
    for arm, title in (('SOC', 'Syndromic management'), ('POC', 'POC testing')):
        first = True
        for var in ('base', 'bv_lo', 'bv_hi', 'conc_lo', 'conc_hi'):
            for pn, lab in labels.items():
                r = t[(t.arm == arm) & (t.variant == var) & (t.pn == pn)].iloc[0]
                rows.append([title if first else '', r.variant_label if pn == 'current' else '', lab,
                             f"{d(r.averted_pct_med)} ({d(r.averted_pct_lo)}–{d(r.averted_pct_hi)})",
                             thou(r.by_women_med), d(r.unwarranted_share_med), d(r.unwarranted_per_100_averted_med)])
                first = False
    return md_table(['Diagnosis', 'Parameter', 'Strategy', 'Infections averted, %', 'Notifications by women per year',
                     'Unwarranted, %', 'Unwarranted per 100 infections averted'], rows,
                    'Table S10: One-way sensitivity analysis, 2027–40. Each parameter was changed from 1985 without recalibration. Infections averted are median (95% UI) across 30 parameter sets, relative to no partner notification under the same parameter values; other columns are medians.')


HEADER = r"""
\usepackage{fontspec}
\setmainfont{texgyretermes}[Extension=.otf, UprightFont=*-regular, BoldFont=*-bold, ItalicFont=*-italic, BoldItalicFont=*-bolditalic]
\usepackage{titlesec}
\titleformat*{\section}{\bfseries\fontsize{12}{14}\selectfont}
\titleformat*{\subsection}{\bfseries\fontsize{10}{12}\selectfont}
\titleformat*{\subsubsection}{\bfseries\itshape\fontsize{10}{12}\selectfont}
\usepackage{caption}
\captionsetup{font=small,labelformat=empty}
\AtBeginEnvironment{longtable}{\footnotesize}
\usepackage{etoolbox}
\usepackage{xurl}
"""


def main():
    src = (HERE / 'appendix_src.md').read_text()
    src = re.sub(r'<!--.*?-->\n*', '', src, flags=re.S)
    tables = dict(NETWORK=NETWORK, HIV=HIV, STI=STI, SYNDROMIC=SYNDROMIC, PRIORS=priors_table(),
                  TARGETS=targets_table(), VALIDATION=validation_table(), REACH=reach_table(), MEN=men_table(), SENS=sens_table())
    for k, v in tables.items():
        src = src.replace(f'@@TABLE_{k}@@', v)
    order = {}

    def repl(m):
        keys = [k.strip() for k in m.group(1).split(',')]
        for k in keys:
            if k not in REFS:
                sys.exit(f'Unknown citation key: {k}')
            order.setdefault(k, len(order) + 1)
        return superscript(order[k] for k in keys)
    out = re.sub(r'\{([A-Za-z][A-Za-z0-9]*(?:,[A-Za-z][A-Za-z0-9]*)*)\}', repl, src)
    reflist = '\n'.join(f'{n}. {fmt(REFS[k])}' for k, n in sorted(order.items(), key=lambda kv: kv[1]))
    out = out.replace('@@REFERENCES@@', reflist)
    out = re.sub(r'(?<![<(])(https?://[^\s)]+[^\s).,])', r'<\1>', out)  # hyperlink bare URLs so they wrap
    left = re.findall(r'@@\w+@@', out)
    if left:
        sys.exit(f'Unfilled placeholders: {left}')
    md = HERE / 'appendix.md'
    md.write_text(out)
    (HERE / '_appendix_header.tex').write_text(HEADER)
    env = dict(__import__('os').environ, PATH=f"{BIN}:{__import__('os').environ['PATH']}")
    subprocess.run([PANDOC, md.name, '-o', 'appendix.pdf', '--pdf-engine=tectonic',
                    '-V', 'fontsize=10pt', '-V', 'geometry:margin=2.2cm', '-V', 'linestretch=1',
                    '-V', 'colorlinks=true',
                    '-H', '_appendix_header.tex'], check=True, cwd=HERE, env=env)
    (HERE / '_appendix_header.tex').unlink()
    print(f'{len(order)} appendix references; wrote appendix.md and appendix.pdf')


if __name__ == '__main__':
    main()
