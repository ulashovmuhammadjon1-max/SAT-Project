import json, re, sys, pandas as pd
from difflib import SequenceMatcher
rows = json.load(open(sys.argv[1])); dec = pd.read_csv('step1_all_decisions.csv')
def norm(s):
    s = s.lower().replace('&',' and ').replace('saint ','st ').replace('st. ','st ')
    s = re.sub(r'\(.*?\)','',s); s = re.sub(r'\bthe\b|\bat\b|\bof\b|-main campus|main campus|[^a-z0-9 ]',' ',s)
    return re.sub(r'\s+',' ',s).strip()
ALIAS = {'Virginia Tech':'Virginia Polytechnic Institute and State University','Catholic University':'The Catholic University of America',
 'Brigham Young University':'Brigham Young University-Provo','California Poly State U. - San Luis Obispo':'California Polytechnic State University-San Luis Obispo',
 'California State Poly. U. - Pomona':'California State Polytechnic University-Pomona','Georgia Tech':'Georgia Institute of Technology-Main Campus',
 'MIT':'Massachusetts Institute of Technology','Penn State University':'Pennsylvania State University-Main Campus','Purdue University':'Purdue University-Main Campus',
 'Ohio State University':'Ohio State University-Main Campus','University of Pittsburgh':'University of Pittsburgh-Pittsburgh Campus',
 'Whitworth College':'Whitworth University','Westminster University (UT)':'Westminster University','Wheaton College (MA)':'Wheaton College (Massachusetts)',
 'Arizona State University':'Arizona State University Campus Immersion','Columbia University':'Columbia University in the City of New York',
 'Cooper Union':'The Cooper Union for the Advancement of Science and Art','Eugene Lang College, The New School':'The New School','Parsons, The New School':'The New School',
 'The New School Coll. of Performing Arts':'The New School','Fairleigh Dickinson University':'Fairleigh Dickinson University-Metropolitan Campus',
 'Linfield College':'Linfield University','Nazareth College':'Nazareth University','New Mexico Tech':'New Mexico Institute of Mining and Technology',
 'Ohio State University - Columbus':'Ohio State University-Main Campus','Purdue University - West Lafayette':'Purdue University-Main Campus',
 'Penn State U - University Park':'Pennsylvania State University-Main Campus','SUNY Stony Brook':'Stony Brook University','Susquehanna College':'Susquehanna University',
 'The Citadel':'Citadel Military College of South Carolina','University of Colorado - Denver':'University of Colorado Denver/Anschutz Medical Campus',
 'University of Oklahoma':'University of Oklahoma-Norman Campus','University of South Carolina':'University of South Carolina-Columbia','Utica College':'Utica University',
 'Emory University/Oxford College':'Emory University','St. John\'s College - Santa Fe':"St. John's College"}
STFIX = {"St. John's College - Santa Fe":'NM'}
out=[]
for name, st, pol, nums in rows:
    target = ALIAS.get(name, name); st = STFIX.get(name, st); pool = dec[dec.state==st]
    best=None; bs=0
    for r in pool.itertuples():
        sc = SequenceMatcher(None, norm(target), norm(r.name)).ratio()
        if norm(target)==norm(r.name): sc=1.01
        if sc>bs: bs, best = sc, r
    money=[int(x.strip('$').replace(',','')) for x in nums if x.startswith('$')]
    ints=[int(x.replace(',','')) for x in nums if re.fullmatch(r'[\d,]+',x)]
    pcts=[x for x in nums if x.endswith('%')]
    coa = money[0] if money else None; avg = money[1] if len(money)>1 else None
    ftug = ints[0] if ints else None; ftintl = ints[1] if len(ints)>1 else None
    paid = pcts[1] if len(pcts)>1 else None
    est = round(ftintl*int(paid.strip('%'))/100) if (ftintl is not None and paid and paid!='<1%') else None
    out.append(dict(kl_name=name, kl_state=st, kl_policy=pol, kl_coa=coa, kl_ft_intl=ftintl, kl_avg_award=avg, kl_pct_aided=paid, kl_est_aided=est,
        ipeds_name=best.name if best is not None else None, ipeds_unitid=best.ipeds_unitid if best is not None else None,
        decision=best.decision if best is not None else None, match_score=round(bs,3)))
o=pd.DataFrame(out); o.to_csv(sys.argv[2], index=False)
print(o.match_score.describe()); print(o[o.match_score<0.9][['kl_name','kl_state','ipeds_name','match_score','decision']].to_string())
print('excluded by hard filter:'); print(o[(o.decision!='KEEP')][['kl_name','ipeds_name','decision']].to_string())
