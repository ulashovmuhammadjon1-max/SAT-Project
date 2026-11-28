"""Step 1b: narrow the 1,532 candidates to schools with evidence of meaningful aid for internationals.
Evidence source for the screen: Kent & Levy, 'Financial Aid for International Noncitizens, Class of 2026' (Aug 2023),
compiled from each school's CDS 2022-23 H6. It is two years old, so it is only a screen; Step 2 re-reads current CDS files."""
import pandas as pd
KL_URL = 'https://static1.squarespace.com/static/5d1ad956be52e800010a2502/t/64c9494d6759433a8746fda9/1690913102131/Financial+Aid+for+International+Noncitizens+Class+of+2026.pdf'
cand = pd.read_csv('step1_candidates.csv'); kl = pd.read_csv('sources/kent_levy_matched_to_ipeds.csv')
kl = kl[kl.decision=='KEEP'].drop_duplicates('ipeds_unitid')
m = cand.merge(kl.drop(columns=['decision']), on='ipeds_unitid', how='left', suffixes=('',''))
m['kl_ratio'] = (m.kl_avg_award / m.kl_coa).round(3)
NO_ECON = {  # whole curriculum is arts/music/design or engineering-only: no economics major for this applicant
 'Harvey Mudd College':'STEM-only college; no economics major', "St. John's College":'single Great Books curriculum; no economics major',
 'The Juilliard School':'performing-arts conservatory','Curtis Institute of Music':'music conservatory','Berklee College of Music':'music college',
 'The Cooper Union for the Advancement of Science and Art':'art/architecture/engineering only','Franklin W Olin College of Engineering':'engineering only',
 'Rhode Island School of Design':'art and design school','Webb Institute':'naval engineering only (and US citizens only)'}
# Schools absent from, or blank in, the sheet that publicly state need-based / full-need / full-scholarship aid for internationals.
# PROVISIONAL: the statement must be confirmed from the school's own page in Step 2.
ADD = {
 'University of Chicago':'blank in sheet; states it meets full demonstrated need for admitted international students',
 'Oberlin College':'blank in sheet; offers need-based aid to international students',
 'Occidental College':'blank in sheet; states it meets full demonstrated need for admitted international students',
 'Babson College':'sheet lists Need & Merit policy and 782 FT internationals but no award data',
 'Sarah Lawrence College':'blank in sheet; offers need-based aid to international students',
 'Soka University of America':'blank in sheet; full-tuition Soka Opportunity Scholarship by family income, open to internationals',
 'Wheaton College (Massachusetts)':'blank in sheet; offers need-based and merit aid to international students',
 'Centre College':'not in sheet; offers need-based and merit aid to internationals (user note: recommends EA/RD)',
 'Berea College':'not in sheet; tuition-free for every admitted student, internationals receive full aid package',
 'Minerva University':'not in sheet; need-based aid for international students',
 'Kalamazoo College':'not in sheet; offers need-based and merit aid to international students',
 'Barnard College':'sheet: ~175 internationals aided, avg $36,454 vs COA $84,409 (43%), policy cell blank; states it meets full need for admitted students',
 'New York University':'sheet: ~530 internationals aided, avg $29,387 vs COA $82,095 (36%), need-based policy; below the 40% line but offers ED II, so included for the round comparison',
 'Emory University-Oxford College':'separate entry point to Emory with its own ED I/ED II; Emory aid applies',
}
def classify(r):
    if r['name'] in NO_ECON and (r.kl_est_aided>=10 or r['name'] in ADD):
        return 'EXCLUDE', 'aid evidence present but '+NO_ECON[r['name']]
    est, ratio, pol = r.kl_est_aided, r.kl_ratio, str(r.kl_policy)
    nums = (f"Kent&Levy 2023 (CDS 2022-23 H6): ~{int(est)} internationals aided, avg ${int(r.kl_avg_award):,} vs COA ${int(r.kl_coa):,} ({ratio:.0%}); policy {pol if pol!='nan' else 'not stated'}"
            if est==est and r.kl_avg_award==r.kl_avg_award else None)
    if est==est and est>=10 and ratio==ratio and ratio>=0.5: return 'SHORTLIST', 'Rule Q1 (>=10 aided, avg award >=50% of COA). '+nums
    if est==est and est>=10 and 'Need' in pol and ratio==ratio and ratio>=0.4: return 'SHORTLIST', 'Rule Q2 (need-based policy, >=10 aided, avg >=40% of COA). '+nums
    if r['name'] in ADD and r['name'] in ('Barnard College','New York University'): return 'SHORTLIST', 'Rule K (manual add): '+ADD[r['name']]
    if r['name'] in ADD: return 'SHORTLIST', 'Rule K (school statement, PROVISIONAL - confirm in Step 2): '+ADD[r['name']]
    if est==est and est>=10: return 'NEAR_MISS', 'has >=10 aided internationals but average award too small for a $4K-$25K family. '+(nums or '')
    if pol=='No Aid': return 'EXCLUDE', 'Kent&Levy 2023: school reports no institutional aid for internationals'
    if est==est: return 'EXCLUDE', f'Kent&Levy 2023: only ~{int(est)} internationals aided'
    if pol!='nan' or r.kl_coa==r.kl_coa: return 'EXCLUDE', 'in Kent&Levy 2023 but no usable H6 data, and no known full-need/full-scholarship statement'
    return 'EXCLUDE', 'no evidence found of meaningful international aid (not in Kent&Levy CDS compilation; no known statement)'
m[['step1b','step1b_reason']] = m.apply(lambda r: pd.Series(classify(r)), axis=1)
m['evidence_source'] = m.step1b_reason.apply(lambda s: KL_URL if 'Kent&Levy' in s else ('school website (to be cited in Step 2)' if 'Rule K' in s else ''))
cols = ['name','state','ipeds_unitid','sector_label','WEBADDR','ug_nonres_f23','kl_policy','kl_coa','kl_ft_intl','kl_avg_award','kl_pct_aided','kl_est_aided','kl_ratio','step1b_reason','evidence_source']
s = m[m.step1b=='SHORTLIST'].sort_values('name')
s[cols].rename(columns={'step1b_reason':'reason'}).to_csv('step1_shortlist.csv', index=False)
m[m.step1b=='NEAR_MISS'].sort_values('kl_ratio',ascending=False)[cols].rename(columns={'step1b_reason':'reason'}).to_csv('step1_near_miss.csv', index=False)
m[cols+['step1b']].to_csv('step1_candidates_screened.csv', index=False)
print(m.step1b.value_counts()); print(s.sector_label.value_counts())
print(s.step1b_reason.str.extract(r'^(Rule \w+)')[0].value_counts())
