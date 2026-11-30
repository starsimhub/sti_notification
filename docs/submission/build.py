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
    'Hoffman2019': ('Hoffman CM, Fritz L, Matlakala N, et al', 'Community-based strategies to identify the unmet need for care of individuals with sexually transmitted infection-associated symptoms in rural South Africa', 'Trop Med Int Health', 2019, 24, '987–93', '10.1111/tmi.13274'),
    'Fortas2024': ('Fortas C, Delarocque-Astagneau E, Randremanana RV, Crucitti T, Huynh BT', 'Asymptomatic infections with Chlamydia trachomatis, Neisseria gonorrhoeae, and Trichomonas vaginalis among women in low- and middle-income countries: a systematic review and meta-analysis', 'PLOS Glob Public Health', 2024, 4, 'e0003226', '10.1371/journal.pgph.0003226'),
}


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
