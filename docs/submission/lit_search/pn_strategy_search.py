"""PubMed search for partner-notification strategies for curable STIs in sub-Saharan Africa (NCBI E-utilities).
Writes records_pn_strategies_2026-12-01.tsv and reports which PMIDs cited in docs/pn_strategies_review.md it found.

    python docs/submission/lit_search/pn_strategy_search.py
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path

E = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
HERE = Path(__file__).resolve().parent
Q = ('("partner notification" OR "partner referral" OR "partner services" OR "expedited partner therapy" '
     'OR "patient-delivered partner therapy" OR "partner therapy" OR "partner treatment" OR "contact slip*" '
     'OR "contact tracing") AND (gonorrhoea OR gonorrhea OR chlamydia OR trichomon* OR syphilis '
     'OR "sexually transmitted" OR STI OR STIs OR STD OR "vaginal discharge" OR "urethral discharge") '
     'AND (Africa OR "sub-Saharan" OR Zimbabwe OR Kenya OR Uganda OR "South Africa" OR Botswana OR Zambia '
     'OR Tanzania OR Malawi OR Mozambique OR Madagascar OR Nigeria OR Ghana OR Ethiopia OR Rwanda OR Lesotho '
     'OR Eswatini OR Swaziland OR Namibia)')


def get(endpoint, **pars):
    time.sleep(0.4)
    return json.load(urllib.request.urlopen(E + endpoint + '?' + urllib.parse.urlencode(pars)))


ids = get('esearch.fcgi', db='pubmed', term=Q, mindate='1990/01/01', maxdate='2026/11/30', datetype='pdat',
          retmax=2000, retmode='json')['esearchresult']['idlist']
rows = []
for k in range(0, len(ids), 200):
    s = get('esummary.fcgi', db='pubmed', id=','.join(ids[k:k + 200]), retmode='json')['result']
    rows += [f"{i}\t{s[i].get('pubdate', '')[:4]}\t{s[i].get('source', '')}\t{s[i].get('title', '')}" for i in ids[k:k + 200]]
(HERE / 'records_pn_strategies_2026-12-01.tsv').write_text('pmid\tyear\tjournal\ttitle\n' + '\n'.join(rows) + '\n')
print('records:', len(ids))

review = (HERE.parents[1] / 'pn_strategies_review.md').read_text()
cited = sorted(set(re.findall(r'PMID (\d{7,8})', review)) | set(re.findall(r'\((\d{7,8})\)', review)))
found = [p for p in cited if p in ids]
print(f'review PMIDs found by the search: {len(found)}/{len(cited)}')
print('not found:', ' '.join(p for p in cited if p not in ids))
