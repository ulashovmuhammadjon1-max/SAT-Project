"""Step 1a: hard filter of the IPEDS institution list using IPEDS HD2024/IC2024 fields.
Every row of the input CSV gets a keep/exclude decision and a reason (step1_all_decisions.csv)."""
import pandas as pd, re, sys
IP = sys.argv[1]; SRC = sys.argv[2]; OUT = sys.argv[3]
rd = lambda f: pd.read_csv(f, encoding='utf-8-sig', low_memory=False)
hd = rd(f'{IP}/HD2024.csv'); ic = rd(f'{IP}/IC2024.csv')[['UNITID','DISTNCED','DISTPGS']]
ef = rd(f'{IP}/ef2023a.csv'); ef = ef[ef.EFALEVEL==2][['UNITID','EFTOTLT','EFNRALT']].rename(columns={'EFTOTLT':'ug_enroll_f23','EFNRALT':'ug_nonres_f23'})
adm = rd(f'{IP}/adm2023.csv')[['UNITID','APPLCN','ADMSSN']]
fin = rd(f'{IP}/f2223_f2.csv')[['UNITID','F2H02']].rename(columns={'F2H02':'endowment_fy23'})
src = pd.read_csv(SRC)
m = src.merge(hd, left_on='ipeds_unitid', right_on='UNITID', how='left').merge(ic, on='UNITID', how='left') \
       .merge(ef, on='UNITID', how='left').merge(adm, on='UNITID', how='left').merge(fin, on='UNITID', how='left')
m['admit_rate_f23'] = (m.ADMSSN / m.APPLCN).round(3)
CARN = {24:'faith-related special focus (seminary/Bible college)',25:'medical school/center',26:'health-professions special focus',31:'law school',33:'tribal college'}
NAME_EX = [
  (r'Seminary|Theolog|Divinity|Yeshiva(?! University)|Rabbinical|Talmud|Mesivta|Beth Medrash|Bais|Kollel|Torah', 'seminary/religious-training institution'),
  (r'School of Nursing|College of Nursing|Nursing (School|Institute|Academy)', 'nursing-only school'),
  (r'School of Law\b|Law School|College of Law\b', 'law school'),
  (r'Medical (School|College|Center|University|Institute)|College of Medicine|Osteopathic|Health Science(s)? (Center|University)|Chiropractic|Podiatr|Optometr|Pharmacy|Acupunct|Oriental Medicine|Chinese Medicine|Naturopath|Mortuary|Funeral', 'medical/health-professions-only school'),
  (r'Barber|Beauty|Cosmetolog|Esthetic|Salon|Paul Mitchell|Aveda', 'beauty/barber school'),
  (r'Truck Driving|Welding|Aviation Institute|Technical Institute|Career (College|Institute)|Institute of Technology-[A-Z]', None),  # flag only
]
EXCEPT = {'Emory University-Oxford College':'two-year entry college of Emory University (students finish the Emory BA); Emory aid applies',
          "Bard College at Simon's Rock":'early college of Bard; awards BA and gives institutional aid'}
def decide(r):
    if r['name'] in EXCEPT: return 'KEEP','exception: '+EXCEPT[r['name']]
    if pd.isna(r.UNITID): return 'EXCLUDE','not found in IPEDS HD2024 (closed or merged)'
    if r.likely_beauty_barber_school=='yes': return 'EXCLUDE','beauty/barber school (input flag)'
    if r.CYACTIVE!=1: return 'EXCLUDE','not active in IPEDS 2024 (closed/merging)'
    if r.CONTROL==3: return 'EXCLUDE','for-profit'
    if r.ICLEVEL!=1: return 'EXCLUDE','not a 4-year institution (2-year or less: community/junior/trade)'
    if r.UGOFFER!=1 or r.INSTCAT==1: return 'EXCLUDE','graduate-only (no undergraduate degrees)'
    if r.INSTCAT==4 or (r.INSTCAT==3 and not (r.C21BASIC in list(range(15,23))+[27,28,29,30,32])):
        return 'EXCLUDE','primarily associate-degree institution (community/state college)'
    if r.INSTCAT==6 or r.DEGGRANT==2: return 'EXCLUDE','not degree-granting'
    if r.C21BASIC in range(1,15): return 'EXCLUDE','Carnegie associate/2-year classification'
    if r.C21BASIC in CARN: return 'EXCLUDE','Carnegie: '+CARN[int(r.C21BASIC)]
    if r.DISTNCED==1: return 'EXCLUDE','online-only (IPEDS: all programs via distance education)'
    op = re.sub(r'\D','',str(r.OPEID)).zfill(8) if not pd.isna(r.OPEID) else ''
    if op and op[-2:]!='00' and not re.search(r'Oxford College', r['name']):
        return 'EXCLUDE',f'branch campus (OPEID {op} has non-00 branch suffix)'
    for pat,why in NAME_EX:
        if why and re.search(pat, r['name'], re.I): return 'EXCLUDE','name: '+why
    if re.search(r'\bOnline\b|Global Campus|\bGlobal$|-Global\b|Worldwide', r['name']): return 'EXCLUDE','online-only (name)'
    return 'KEEP','4-year public or private nonprofit, offers bachelor\'s, not special-focus/branch/online'
m[['decision','reason']] = m.apply(lambda r: pd.Series(decide(r)), axis=1)
sec = {1:'public 4yr',2:'private nonprofit 4yr',3:'for-profit 4yr',4:'public 2yr',5:'private nonprofit 2yr',6:'for-profit 2yr',7:'public <2yr',8:'nonprofit <2yr',9:'for-profit <2yr'}
m['sector_label'] = m.SECTOR.map(sec)
cols = ['name','city','state','ipeds_unitid','sector_label','C21BASIC','INSTCAT','OPEID','WEBADDR','ug_enroll_f23','ug_nonres_f23','admit_rate_f23','endowment_fy23','decision','reason']
m[cols].to_csv(f'{OUT}/step1_all_decisions.csv', index=False)
k = m[m.decision=='KEEP']
k[cols[:-2]].to_csv(f'{OUT}/step1_candidates.csv', index=False)
print('total',len(m),'kept',len(k)); print(m.reason.value_counts().to_string())
print(k.sector_label.value_counts())
