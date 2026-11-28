#!/usr/bin/env python3
"""List every researched school that offers ED II, with the fields section (E) ranks on."""
import json, glob, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for f in sorted(glob.glob(os.path.join(BASE, 'batches', 'batch_*.json'))):
    for r in json.load(open(f)):
        e = r.get('c21_c22', {}); dl = r.get('deadlines', {})
        ed2 = str(e.get('ed2_offered', '')).upper()
        has = ed2.startswith('YES') or (dl.get('ed2') and not str(dl.get('ed2')).upper().startswith(('NONE', 'NOT', 'N/A', 'NO ')))
        if not has: continue
        h, g, c, rg, p = r['h6'], r['g1'], r['c1'], r['round_guidance'], r['policy']
        num = lambda v: v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
        rows.append(dict(name=r['name'], cat=rg.get('category'), about=rg.get('applies_to'), rd=rg.get('recommends_rd_over_ed2'),
                         need=p.get('need_status'), full=p.get('meets_full_need_intl'), aided=num(h.get('aided_count')),
                         avg=num(h.get('avg_award')), coa=num(g.get('coa')), gap=num(g.get('gap')), iar=c.get('intl_admit_rate'),
                         edr=e.get('ed_admit_rate'), ed2=dl.get('ed2'), mfc=r['min_family_contribution'].get('amount')))
rows.sort(key=lambda x: (-(x['avg'] or 0)))
for x in rows:
    f = lambda v, m='{:,.0f}': (m.format(v) if isinstance(v, (int, float)) else '-')
    print(f"{x['name'][:26]:26} {str(x['cat'])[:26]:26} {str(x['about'])[:11]:11} rd={'Y' if x['rd'] else '-'} {str(x['need'])[:10]:10} full={str(x['full'])[:4]:4} "
          f"aided={f(x['aided']):>5} avg={f(x['avg']):>7} gap={f(x['gap']):>7} iar={f(x['iar'],'{:.3f}'):>5} edr={f(x['edr'],'{:.2f}'):>4} ed2={str(x['ed2'])[:16]:16} mfc={str(x['mfc'])[:40]}")
print(len(rows), 'schools with ED II')
