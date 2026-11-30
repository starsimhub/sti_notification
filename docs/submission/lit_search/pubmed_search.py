import json,sys,urllib.request,urllib.parse,time
E="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def search(q,out):
    p=urllib.parse.urlencode(dict(db='pubmed',term=q,mindate='2000/01/01',maxdate='2026/11/30',datetype='pdat',retmax=500,retmode='json'))
    ids=json.load(urllib.request.urlopen(E+'esearch.fcgi?'+p))['esearchresult']['idlist']
    time.sleep(0.5)
    s=json.load(urllib.request.urlopen(E+'esummary.fcgi?'+urllib.parse.urlencode(dict(db='pubmed',id=','.join(ids),retmode='json'))))['result']
    with open(out,'w') as f:
        for i in ids:
            r=s[i]; f.write(f"{i}\t{r.get('pubdate','')[:4]}\t{r.get('source','')}\t{r.get('title','')}\n")
    print(out,len(ids))
Q1='("partner notification" OR "partner referral" OR "contact tracing" OR "expedited partner therapy") AND ("point-of-care" OR "syndromic management" OR "etiological" OR "aetiological" OR "positive predictive value" OR "false positive" OR "specificity") AND (gonorrhoea OR gonorrhea OR chlamydia OR trichomon* OR "sexually transmitted")'
Q2='(model* OR simulation) AND ("point-of-care" OR "syndromic management" OR "etiological management" OR "aetiological management") AND (gonorrhoea OR gonorrhea OR chlamydia OR trichomon* OR "vaginal discharge") AND (Africa OR "low-income" OR "middle-income" OR LMIC)'
Q3='("positive predictive value" OR "false positive" OR overtreatment) AND ("vaginal discharge" OR "syndromic management") AND (gonorrhoea OR gonorrhea OR chlamydia)'
search(Q1,'s1.tsv'); time.sleep(1); search(Q2,'s2.tsv'); time.sleep(1); search(Q3,'s3.tsv')
