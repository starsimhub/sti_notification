"""
Build the Lancet Global Health submission from manuscript_src.md.

Citation keys in {braces} become superscript numbers, ordered by first mention,
with runs of three or more collapsed to ranges. The reference list is written in
Lancet (Vancouver) style. Outputs: manuscript.md, manuscript.docx (needs pandoc).

    python docs/submission/build.py
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
PANDOC = shutil.which('pandoc') or str(Path.home() / 'miniconda/envs/pandoc/bin/pandoc')

# Journal articles: (authors, title, journal, year, volume, pages, doi). Other items: preformatted string.
REFS = {
    'WHO2021': 'WHO. Guidelines for the management of symptomatic sexually transmitted infections. Geneva: World Health Organization, 2021.',
    'GBD2019': ('GBD 2019 Diseases and Injuries Collaborators', 'Global burden of 369 diseases and injuries in 204 countries and territories, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019', 'Lancet', 2020, 396, '1204–22', '10.1016/S0140-6736(20)30925-9'),
    'MoHCC2019': 'Ministry of Health and Child Care. Zimbabwe national guidelines for the management of sexually transmitted infections. Harare: Ministry of Health and Child Care, 2019. [Verify title and year.]',
    'Chirenje2018': ('Chirenje ZM, Dhibi N, Handsfield HH, et al', 'The etiology of vaginal discharge syndrome in Zimbabwe: results from the Zimbabwe STI Etiology Study', 'Sex Transm Dis', 2018, 45, '422–28', '10.1097/OLQ.0000000000000771'),
    'Zemouri2016': ('Zemouri C, Wi TE, Kiarie J, et al', 'The performance of the vaginal discharge syndromic management in treating vaginal and cervical infection: a systematic review and meta-analysis', 'PLoS One', 2016, 11, 'e0163365', '10.1371/journal.pone.0163365'),
    'Mathews2018': ('Mathews C, Kalichman MO, Laubscher R, et al', 'Sexual relationships, intimate partner violence and STI partner notification in Cape Town, South Africa: an observational study', 'Sex Transm Infect', 2018, 94, '144–50', '10.1136/sextrans-2017-053434'),
    'Bennin2025': ('Bennin F, Sindelo S, Mahlalela NB, et al', '"I wish someone else could notify the partner": barriers to STI partner notification identified and experienced by young women and health care workers in Cape Town, South Africa', 'Front Reprod Health', 2025, 7, '1640282', '10.3389/frph.2025.1640282'),
    'Lariat2023': ('Lariat J, Chikwari CD, Dauya E, et al', '"It\'s not safe for me and what would it achieve?" Acceptability of patient-referral partner notification for sexually transmitted infections to young people, a mixed methods study from Zimbabwe', 'Sex Reprod Health Matters', 2023, 31, '2220188', '10.1080/26410397.2023.2220188'),
    'Stuart2026': ('Stuart RM, Newman LM, Manguro G, et al', 'Reduction in overtreatment of gonorrhoea and chlamydia through point-of-care testing compared with syndromic management for vaginal discharge: a modelling study for Zimbabwe', 'Sex Transm Infect', 2026, '102 (suppl 2)', 's62–68', '10.1136/sextrans-2025-056646'),
    'Seidu2023': ('Seidu AA, Aboagye RG, Okyere J, Adu C, Aboagye-Mensah R, Ahinkorah BO', 'Towards the prevention of sexually transmitted infections (STIs): healthcare-seeking behaviour of women with STIs or STI symptoms in sub-Saharan Africa', 'Sex Transm Infect', 2023, 99, '296–302', '10.1136/sextrans-2022-055424'),
    'Martin2025': ('Martin K, Mackworth-Young CRS, Nyamwanza R, et al', 'Financial incentives to improve uptake of partner treatment for sexually transmitted infections in antenatal care: a cluster randomised trial in Zimbabwe', 'Lancet Glob Health', 2025, 13, 'e2097–110', '10.1016/S2214-109X(25)00306-7'),
    'Kamb1998': ('Kamb ML, Fishbein M, Douglas JM Jr, et al', 'Efficacy of risk-reduction counseling to prevent human immunodeficiency virus and sexually transmitted diseases: a randomized controlled trial', 'JAMA', 1998, 280, '1161–67', '10.1001/jama.280.13.1161'),
    'Henderson2020': ('Henderson JT, Senger CA, Henninger M, Bean SI, Redmond N, O\'Connor EA', 'Behavioral counseling interventions to prevent sexually transmitted infections: updated evidence report and systematic review for the US Preventive Services Task Force', 'JAMA', 2020, 324, '682–99', '10.1001/jama.2020.10371'),
    'DzivaChikwari2025': ('Dziva Chikwari C, Dauya E, Simms V, et al', 'Effect of a community-based intervention for sexually transmitted infections on population-level prevalence among youth in Zimbabwe (STICH): a cluster-randomised trial', 'Lancet Glob Health', 2025, 13, 'e134–45', '10.1016/S2214-109X(24)00373-5'),
    'STIsim': 'Institute for Disease Modeling. STIsim: an agent-based model of sexually transmitted infections. https://github.com/starsimhub/stisim (accessed Nov 30, 2026).',
    'WPP2022': 'UN Department of Economic and Social Affairs, Population Division. World population prospects 2022. New York: United Nations, 2022.',
    'UNAIDS': 'UNAIDS. AIDSinfo: Zimbabwe HIV estimates. https://aidsinfo.unaids.org (accessed [date]).',
    'IHME': 'Institute for Health Metrics and Evaluation. GBD results tool. https://vizhub.healthdata.org/gbd-results/ (accessed [date]).',
    'Garrett2019': ('Garrett N, Mitchev N, Osman F, et al', 'Diagnostic accuracy of the Xpert CT/NG and OSOM Trichomonas Rapid assays for point-of-care STI testing among young women in South Africa: a cross-sectional study', 'BMJ Open', 2019, 9, 'e026888', '10.1136/bmjopen-2018-026888'),
    'HardingEsch2018': ('Harding-Esch EM, Cousins EC, Chow SC, et al', 'A 30-min nucleic acid amplification point-of-care test for genital Chlamydia trachomatis infection in women: a prospective, multi-center study of diagnostic accuracy', 'EBioMedicine', 2018, 28, '120–27', '10.1016/j.ebiom.2017.12.029'),
    'Taleghani2019': ('Taleghani S, Joseph-Davey D, West SB, Klausner HJ, Wynn A, Klausner JD', 'Acceptability and efficacy of partner notification for curable sexually transmitted infections in sub-Saharan Africa: a systematic review', 'Int J STD AIDS', 2019, 30, '292–303', '10.1177/0956462418803983'),
    'Lekodeba2026': ('Lekodeba NA, Snyman K, Nichols BE, Jamieson L', 'Leveraging current capacity to address the high prevalence of Chlamydia trachomatis, Neisseria gonorrhoeae, and Trichomonas vaginalis in South Africa: modelling potential costs and benefits of near point-of-care GeneXpert testing for STIs', 'PLOS Glob Public Health', 2026, 6, 'e0004480', '10.1371/journal.pgph.0004480'),
    'Michalow2026': ('Michalow J, Cori A, Kimani J, Bhattacharjee P, Boily MC, Imai-Eaton JW', 'Optimal deployment of gonorrhoea point-of-care tests: modeling the potential impact of diagnostic confirmation testing and screening strategies across five priority populations in Kenya', 'J Infect Dis', 2026, 234, 'e714–23', '10.1093/infdis/jiag162'),
    'Vickerman2003': ('Vickerman P, Watts C, Alary M, Mabey D, Peeling RW', 'Sensitivity requirements for the point of care diagnosis of Chlamydia trachomatis and Neisseria gonorrhoeae in women', 'Sex Transm Infect', 2003, 79, '363–67', '10.1136/sti.79.5.363'),
    'DaCostaDias2023': ('Da Costas Dias B, Kufa T, Kularatne RS', 'Factors associated with partner notification intentions among symptomatic sexually transmitted infection service attendees in South Africa', 'S Afr Med J', 2023, 113, '91–97', '10.7196/SAMJ.2023.v113i2.16510'),
    'Llata2025': ('Llata E, Danforth B, Tang J, et al', 'Infection positivity among sexual contacts to chlamydia and gonorrhea, STI Surveillance Network, 2021–2023', 'Sex Transm Dis', 2025, 52, '654–58', '10.1097/OLQ.0000000000002210'),
    'Mhlongo2010': ('Mhlongo S, Magooa P, Müller EE, et al', 'Etiology and STI/HIV coinfections among patients with urethral and vaginal discharge syndromes in South Africa', 'Sex Transm Dis', 2010, 37, '566–70', '10.1097/OLQ.0b013e3181d877b7'),
    'Michalow2024': ('Michalow J, Walters MK, Edun O, et al', 'Aetiology of vaginal discharge, urethral discharge, and genital ulcer in sub-Saharan Africa: a systematic review and meta-regression', 'PLoS Med', 2024, 21, 'e1004385', '10.1371/journal.pmed.1004385'),
    'Hoffman2019': ('Hoffman CM, Fritz L, Matlakala N, et al', 'Community-based strategies to identify the unmet need for care of individuals with sexually transmitted infection-associated symptoms in rural South Africa', 'Trop Med Int Health', 2019, 24, '987–93', '10.1111/tmi.13274'),
    'Gray2008': ('Gray JA, Patnick J, Blanks RG', 'Maximising benefit and minimising harm of screening', 'BMJ', 2008, 336, '480–83', '10.1136/bmj.39470.643218.94'),
    'WHOTPP2023': 'WHO. Point-of-care tests for sexually transmitted infections: target product profiles. Geneva: World Health Organization, 2023.',
    'Peters2024': ('Peters RPH, Klausner JD, Mazzola L, et al', 'Novel lateral flow assay for point-of-care detection of Neisseria gonorrhoeae infection in syndromic management settings: a cross-sectional performance evaluation', 'Lancet', 2024, 403, '657–64', '10.1016/S0140-6736(23)02240-7'),
    'Mathews2021': ('Mathews C, Lombard C, Kalichman M, et al', 'Effects of enhanced STI partner notification counselling and provider-assisted partner services on partner referral and the incidence of STI diagnosis in Cape Town, South Africa: randomised controlled trial', 'Sex Transm Infect', 2021, 97, '38–44', '10.1136/sextrans-2020-054499'),
    'Nuwaha2001': ('Nuwaha F, Kambugu F, Nsubuga PS, Höjer B, Faxelid E', 'Efficacy of patient-delivered partner medication in the treatment of sexual partners in Uganda', 'Sex Transm Dis', 2001, 28, '105–10', '10.1097/00007435-200102000-00008'),
    'Juma2026': 'Juma L, Thayalan S, Rono B, et al. Expedited partner therapy uptake and STI clearance among cisgender women in a prospective study in Kenya. *Sex Transm Dis* 2026; published online Nov 25. https://doi.org/10.1097/OLQ.0000000000002446.',
    'Omollo2021': ('Omollo V, Bukusi EA, Kidoguchi L, et al', 'A pilot evaluation of expedited partner treatment and partner human immunodeficiency virus self-testing among adolescent girls and young women diagnosed with Chlamydia trachomatis and Neisseria gonorrhoeae in Kisumu, Kenya', 'Sex Transm Dis', 2021, 48, '766–72', '10.1097/OLQ.0000000000001430'),
    'Ferreira2013': ('Ferreira A, Young T, Mathews C, Zunza M, Low N', 'Strategies for partner notification for sexually transmitted infections, including HIV', 'Cochrane Database Syst Rev', 2013, 10, 'CD002843', '10.1002/14651858.CD002843.pub2'),
    'ParkesRatanshi2020': ('Parkes-Ratanshi R, Mbazira Kimeze J, Nakku-Joloba E, et al', 'Low male partner attendance after syphilis screening in pregnant women leads to worse birth outcomes: the Syphilis Treatment of Partners (STOP) randomised control trial', 'Sex Health', 2020, 17, '214–22', '10.1071/SH19092'),
    'Fortas2024': ('Fortas C, Delarocque-Astagneau E, Randremanana RV, Crucitti T, Huynh BT', 'Asymptomatic infections with Chlamydia trachomatis, Neisseria gonorrhoeae, and Trichomonas vaginalis among women in low- and middle-income countries: a systematic review and meta-analysis', 'PLOS Glob Public Health', 2024, 4, 'e0003226', '10.1371/journal.pgph.0003226'),
}


RES = HERE.parent.parent / 'results'
COUNT_METRICS = ('by_women', 'unwarranted_by_women', 'averted_per_yr', 'unwarranted', 'by_women_th', 'index_f',
                 'index_f_ngct', 'index_f_unwarranted', 'by_women_fp_ngct', 'by_women_fp_mtnz')
STRATEGY_LABEL = {'none': 'No partner notification', 'current': 'Patient referral (current)',
                  'enhanced': 'Enhanced counselling', 'ipsaz': 'Patient referral, IPSAZ-like',
                  'current_past': 'Patient referral plus past partners', 'ept': 'Expedited partner therapy',
                  'ept_past': 'Expedited partner therapy plus past partners'}
SPEC_LABEL = {'0.95': '95%', '0.98': '98%', '0.99': '99%', '0.995': '99·5%',
              'tppmin': 'WHO minimal (NG 90%, CT 98%, TV 99%)', 'tppopt': 'WHO optimal (NG 99%, CT and TV 99·9%)'}


def num(x, metric):
    """ Lancet number format: midline decimal; counts to the nearest 100, with a thin space from 10 000 """
    import math
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return 'NA'
    if metric in COUNT_METRICS:
        v = int(round(x, -2)) if x >= 1000 else int(round(x, -1)) if x >= 100 else int(round(x))
        return f'{v:,}'.replace(',', ' ') if v >= 10_000 else str(v)
    if metric == 'reach':
        return f'{100 * x:.0f}%'
    return f'{x:.1f}'.replace('.', '·')


def results_tokens(text):
    """ Replace [[arm:strategy:metric(:ui|:uip)]], [[spec:label:strategy:metric(...)]] and
    [[th:arm:target:field]] with numbers from results/pn_*.csv """
    import pandas as pd
    st = pd.read_csv(RES / 'pn_strategies.csv')
    sp = pd.read_csv(RES / 'pn_specificity.csv', dtype={'spec_label': str})
    th = pd.read_csv(RES / 'pn_thresholds.csv')
    se = pd.read_csv(RES / 'pn_sensitivity.csv')
    ca = pd.read_csv(RES / 'care_cascade.csv')
    co = pd.read_csv(RES / 'coinfection.csv', index_col=0)

    def value(row, metric, style):
        med = num(row[f'{metric}_med'], metric)
        if not style:
            return med
        lo, hi = num(row[f'{metric}_lo'], metric), num(row[f'{metric}_hi'], metric)
        if style == 'ui':
            return f'{med} ({lo}–{hi})'
        if style == 'uip':
            return f'{med}% (95% UI {lo}–{hi})'
        if style == 'uin':
            return f'{med} (95% UI {lo}–{hi})'
        raise ValueError(style)

    def repl(m):
        parts = m.group(1).split(':')
        if parts[0] == 'th':
            _, arm, target, field = parts
            r = th[(th.arm == arm) & (th.target == int(target))].iloc[0]
            return num(r[field], 'reach' if field == 'reach' else 'unwarranted')
        if parts[0] == 'casc':  # [[casc:disease:step]], per 100 new infections in women (diagnostics/care_cascade.py)
            _, dis, step = parts
            r = ca[(ca.disease == dis) & (ca.step == step)]
            if not len(r):
                sys.exit(f'No result for token {m.group(0)}')
            return f"{r.iloc[0]['median']:.0f}"
        if parts[0] == 'coinf':  # [[coinf:infection:column]], % of women 15-49 with it (diagnostics/coinfection.py)
            _, inf, col = parts
            return f'{100 * co.at[inf, col]:.0f}%'
        if parts[0] == 'sens':  # [[sens:variant:arm:strategy:metric(:style)]], from the sensitivity analysis
            _, var, arm, pn, metric, *style = parts
            r = se[(se.variant == var) & (se.arm == arm) & (se.pn == pn)]
            if not len(r):
                sys.exit(f'No result for token {m.group(0)}')
            return value(r.iloc[0], metric, style[0] if style else None)
        if parts[0] == 'spec':
            _, lab, pn, metric, *style = parts
            r = sp[(sp.spec_label == lab) & (sp.pn == pn)]
        else:
            arm, pn, metric, *style = parts
            r = st[(st.arm == arm) & (st.pn == pn)]
        if not len(r):
            sys.exit(f'No result for token {m.group(0)}')
        return value(r.iloc[0], metric, style[0] if style else None)
    text = re.sub(r'\[\[([^\]]+)\]\]', repl, text)

    # Tables
    def row(arm, pn, src=st, key='arm'):
        r = src[(src[key] == arm) & (src.pn == pn)].iloc[0]
        return r
    lines = ['| Strategy | Infections averted, % | Notifications by women per year | Unwarranted notifications by women per year | Unwarranted, % | Unwarranted per 100 infections averted |',
             '|---|---|---|---|---|---|']
    for arm, title in (('SOC', 'Syndromic management'), ('POC', 'Point-of-care testing (98% specificity)')):
        lines.append(f'| **{title}** | | | | | |')
        for pn in ('current', 'enhanced', 'ipsaz', 'current_past', 'ept', 'ept_past'):
            r = row(arm, pn)
            lines.append(f"| {STRATEGY_LABEL[pn]} | {value(r, 'averted_pct', 'ui')} | {value(r, 'by_women', 'ui')} | "
                         f"{value(r, 'unwarranted_by_women', 'ui')} | {value(r, 'unwarranted_share', 'ui')} | "
                         f"{value(r, 'unwarranted_per_100_averted', 'ui')} |")
    text = text.replace('@@TABLE_PN@@', '\n'.join(lines))
    lines = ['| Specificity | Strategy | Unwarranted notifications by women per year | Unwarranted, % | Infections averted, % |',
             '|---|---|---|---|---|']
    for lab in ('tppmin', '0.95', '0.98', '0.99', '0.995', 'tppopt'):
        for pn in ('current', 'ept'):
            r = sp[(sp.spec_label == lab) & (sp.pn == pn)]
            if not len(r):
                continue
            r = r.iloc[0]
            lines.append(f"| {SPEC_LABEL[lab] if pn == 'current' else ''} | {STRATEGY_LABEL[pn]} | "
                         f"{value(r, 'unwarranted_by_women', 'ui')} | {value(r, 'unwarranted_share', 'ui')} | {value(r, 'averted_pct', 'ui')} |")
    text = text.replace('@@TABLE_SPEC@@', '\n'.join(lines))
    return text


def fmt(ref):
    if isinstance(ref, str):
        return ref
    au, ti, jo, yr, vol, pg, doi = ref
    return f'{au}. {ti}. *{jo}* {yr}; **{vol}:** {pg}.'


def superscript(nums):
    nums = sorted(set(nums))
    parts, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        parts.append(f'{nums[i]}–{nums[j]}' if j - i >= 2 else ','.join(map(str, nums[i:j + 1])))
        i = j + 1
    return '^' + ','.join(parts) + '^'


def main():
    src = (HERE / 'manuscript_src.md').read_text()
    src = re.sub(r'<!--.*?-->\n*', '', src, flags=re.S)
    src = results_tokens(src)
    order = {}
    def repl(m):
        keys = [k.strip() for k in m.group(1).split(',')]
        for k in keys:
            if k not in REFS:
                sys.exit(f'Unknown citation key: {k}')
            order.setdefault(k, len(order) + 1)
        return superscript(order[k] for k in keys)
    out = re.sub(r'\{([A-Za-z][A-Za-z0-9]*(?:,[A-Za-z][A-Za-z0-9]*)*)\}', repl, src)
    unused = sorted(set(REFS) - set(order))
    reflist = '\n'.join(f'{n}. {fmt(REFS[k])}' for k, n in sorted(order.items(), key=lambda kv: kv[1]))
    out = out.replace('@@REFERENCES@@', reflist)
    (HERE / 'manuscript.md').write_text(out)
    print(f'{len(order)} references cited (limit 30); unused: {unused or "none"}')

    # Word counts as LGH defines them: Summary, and main text (Introduction to end of Discussion).
    def words(text):
        text = re.sub(r'\^[^^]*\^', '', text)
        text = re.sub(r'\*\*(Background|Methods|Findings|Interpretation|Funding)\*\*', '', text)
        return len([w for w in re.sub(r'[#*]', '', text).split() if w.strip()])
    summ = out.split('# Summary')[1].split('\\newpage')[0]
    main_txt = out.split('# Introduction')[1].split('## Contributors')[0]
    main_txt = main_txt.replace('# Methods', '').replace('# Results', '').replace('# Discussion', '')
    main_txt = re.sub(r'^## .*$', '', main_txt, flags=re.M)  # subheadings are not counted
    print(f'Summary: {words(summ)} words (limit 250); main text: {words(main_txt)} words (limit 3500)')

    ref_doc = HERE / 'reference.docx'
    cmd = [PANDOC, str(HERE / 'manuscript.md'), '-o', str(HERE / 'manuscript.docx')]
    if ref_doc.exists():
        cmd += ['--reference-doc', str(ref_doc)]
    subprocess.run(cmd, check=True)
    print('Wrote manuscript.md and manuscript.docx')


if __name__ == '__main__':
    main()
