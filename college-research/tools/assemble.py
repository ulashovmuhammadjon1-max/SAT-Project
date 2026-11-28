#!/usr/bin/env python3
"""Step 4: merge batches/batch_*.json into international_aid_rounds.csv and REPORT.md sections A-D.

  python3 tools/assemble.py            # writes international_aid_rounds.csv and report_sections.md
Verification results (verification/verify_*.json) are merged in when present.
"""
import json, glob, os, re, subprocess, sys
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, 'tools'))
from check_batch import check_school

A_CATS = {'FAVORS_ED_FOR_AIDED_INTL', 'ED_SMALL_EDGE_FOR_AIDED_INTL'}
B_CATS = {'RECOMMENDS_RD', 'FAVORS_EA_OR_RD', 'AIDED_INTL_NOT_CONSIDERED_IN_ED', 'ED_NO_ADVANTAGE'}


def _real(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v


def money(v):
    if _real(v): return f'${v:,.0f}'
    return '—' if v in (None, '') or (isinstance(v, float) and v != v) else v


def pct(v):
    return f'{v:.1%}' if _real(v) else '—'


def val(v):
    if isinstance(v, bool): return 'yes' if v else 'no'
    if isinstance(v, float) and v != v: return '—'
    if isinstance(v, (int, float)): return f'{int(v):,}' if float(v).is_integer() else str(v)
    return v if v not in (None, '') else '—'


def load():
    recs = []
    for f in sorted(glob.glob(os.path.join(BASE, 'batches', 'batch_*.json'))):
        for r in json.load(open(f)):
            r['_batch'] = os.path.basename(f)
            recs.append(r)
    ver = {}
    for f in sorted(glob.glob(os.path.join(BASE, 'verification', 'verify_*.json'))):
        for v in json.load(open(f)):
            ver[str(v.get('unitid'))] = v
    return recs, ver


def flat(r, ver):
    g = lambda *ks: (lambda d: d)(_get(r, ks))
    errs, warns = check_school(r)
    qs = lambda path: ' || '.join(q.get('text', '') for q in (_get(r, path) or []))
    us = lambda path: ' || '.join(q.get('url', '') for q in (_get(r, path) or []))
    v = ver.get(str(r.get('unitid')), {})
    return {
        'name': r.get('name'), 'state': r.get('state'), 'unitid': r.get('unitid'),
        'cds_year': g('cds', 'year'), 'cds_url': g('cds', 'url'), 'cds_status': g('cds', 'status'), 'cds_note': g('cds', 'note'),
        'total_applied': g('c1', 'total_applied'), 'total_admitted': g('c1', 'total_admitted'), 'overall_admit_rate': g('c1', 'overall_admit_rate'),
        'intl_applied': g('c1', 'intl_applied'), 'intl_admitted': g('c1', 'intl_admitted'), 'intl_enrolled': g('c1', 'intl_enrolled'),
        'intl_admit_rate': g('c1', 'intl_admit_rate'), 'c1_note': g('c1', 'note'),
        'ed_offered': g('c21_c22', 'ed_offered'), 'ed2_offered': g('c21_c22', 'ed2_offered'), 'ea_offered': g('c21_c22', 'ea_offered'),
        'ea_restrictive': g('c21_c22', 'ea_restrictive'), 'ed_applicants': g('c21_c22', 'ed_applicants'), 'ed_admits': g('c21_c22', 'ed_admits'),
        'ed_admit_rate': g('c21_c22', 'ed_admit_rate'), 'c21_note': g('c21_c22', 'note'),
        'h6_need_based_available': g('h6', 'need_based_available'), 'h6_non_need_available': g('h6', 'non_need_available'),
        'h6_aided_count': g('h6', 'aided_count'), 'h6_avg_award': g('h6', 'avg_award'), 'h6_total_aid': g('h6', 'total_aid'),
        'h7_forms': '; '.join(g('h6', 'h7_forms') or []), 'h6_note': g('h6', 'note'),
        'g1_cost_year': g('g1', 'year_of_costs'), 'tuition': g('g1', 'tuition'), 'fees': g('g1', 'fees'), 'room_board': g('g1', 'room_board'),
        'coa_tuition_fees_rb': g('g1', 'coa'), 'gap_coa_minus_avg_h6': g('g1', 'gap'), 'g1_note': g('g1', 'note'),
        'need_status_intl': g('policy', 'need_status'), 'meets_full_need_intl': g('policy', 'meets_full_need_intl'),
        'policy_quotes': qs(('policy', 'quotes')), 'policy_quote_urls': us(('policy', 'quotes')),
        'round_category': g('round_guidance', 'category'), 'recommends_rd_over_ed2': g('round_guidance', 'recommends_rd_over_ed2'),
        'round_applies_to': g('round_guidance', 'applies_to'),
        'rounds_covered': '; '.join(g('round_guidance', 'rounds_covered') or []), 'ed2_specific': g('round_guidance', 'ed2_specific'),
        'round_quotes': qs(('round_guidance', 'quotes')), 'round_quote_urls': us(('round_guidance', 'quotes')),
        'round_summary': g('round_guidance', 'summary'),
        'deadline_cycle': g('deadlines', 'cycle'), 'ed1_deadline': g('deadlines', 'ed1'), 'ed2_deadline': g('deadlines', 'ed2'),
        'ea_deadline': g('deadlines', 'ea'), 'rd_deadline': g('deadlines', 'rd'), 'aid_deadline_ed2': g('deadlines', 'aid_deadline_ed2'),
        'aid_forms': '; '.join(g('deadlines', 'aid_forms') or []), 'css_code': g('deadlines', 'css_code'),
        'deadline_quotes': qs(('deadlines', 'quotes')), 'deadline_quote_urls': us(('deadlines', 'quotes')),
        'min_family_contribution': g('min_family_contribution', 'amount'), 'mfc_quotes': qs(('min_family_contribution', 'quotes')),
        'mfc_quote_urls': us(('min_family_contribution', 'quotes')),
        'flags': ' | '.join(r.get('flags') or []),
        'machine_check': 'FAIL: ' + '; '.join(errs) if errs else 'PASS',
        'verification': v.get('verdict', 'not sampled'), 'verification_notes': v.get('notes', ''),
        'sources_checked': ' '.join(r.get('sources_checked') or []), 'batch': r.get('_batch'),
    }


def _get(d, ks):
    for k in ks:
        if not isinstance(d, dict): return None
        d = d.get(k)
    return d


def section_row(r):
    return (f"| {r['name']} | {pct(r['intl_admit_rate'])} | {val(r['h6_aided_count'])} | {money(r['h6_avg_award'])} | "
            f"{money(r['coa_tuition_fees_rb'])} | {money(r['gap_coa_minus_avg_h6'])} | {val(r['ed2_offered'])} | {dl(r['ed2_deadline'])} |")


def dl(v):
    if v is None or (isinstance(v, float) and v != v) or str(v).strip().upper() in ('NONE', 'N/A', ''): return '—'
    return str(v)


def quote_block(r):
    out = []
    qs = [q for q in r['round_quotes'].split(' || ') if q]
    us = [u for u in r['round_quote_urls'].split(' || ') if u]
    for q, u in zip(qs, us):
        out.append(f'  > "{q}"  \n  > — {u}')
    return '\n'.join(out)


def main():
    recs, ver = load()
    rows = [flat(r, ver) for r in recs]
    df = pd.DataFrame(rows).sort_values('name')
    df.to_csv(os.path.join(BASE, 'international_aid_rounds.csv'), index=False)
    hdr = '| School | Intl admit rate | Intl aided (H6) | Avg H6 award | COA (tuition+fees+R&B) | Gap | ED II? | ED II deadline |\n|---|---|---|---|---|---|---|---|'
    L = []
    rd2 = df[df.recommends_rd_over_ed2 == True]
    L.append(f'## Schools that tell aided internationals to use RD (or not ED / ED II)\n\n{len(rd2)} schools.\n')
    for r in rd2.to_dict('records'):
        L.append(f"- **{r['name']}** ({r['round_category']}; about: {r['round_applies_to']}; rounds: {r['rounds_covered'] or '—'}). {r['round_summary']}\n{quote_block(r)}")
    df['closing'] = df['flags'].str.contains('IS CLOSING', na=False)
    # "aid only in certain rounds": favours ED II only if ED II is covered and RD is not; neutral for the ED II choice
    # if both ED and RD are covered (Babson: ED or RD, only EA excluded); against ED II if ED II is not covered.
    g = df.round_category == 'AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS'
    rc = df.rounds_covered.fillna('')
    covers_ed = rc.str.contains('ED II') | rc.str.contains('ED \\(unspecified\\)')
    covers_rd = rc.str.contains('RD')
    g_ed2 = g & covers_ed & ~covers_rd
    g_neutral = g & covers_ed & covers_rd
    g_not = g & ~covers_ed
    A = df[(df.round_category.isin(A_CATS) | g_ed2) & ~df.closing]
    B = df[(df.round_category.isin(B_CATS) | g_not) & ~df.closing]
    CF = df[df.round_category == 'CONFLICT']
    for title, part in [('(A) Schools that favor ED / ED II for aided internationals', A),
                        ('(B) Schools that favor RD / EA, or say ED does not help aided internationals', B),
                        ('(B2) Schools whose own pages conflict', CF)]:
        L.append(f'\n## {title}\n\n{len(part)} schools.\n\n{hdr}')
        L += [section_row(r) for r in part.to_dict('records')]
        L.append('')
        for r in part.to_dict('records'):
            L.append(f"**{r['name']}** — `{r['round_category']}` (about: {r['round_applies_to']}), rounds: {r['rounds_covered'] or '—'}; need: {r['need_status_intl']}, "
                     f"meets full need: {r['meets_full_need_intl']}. {r['round_summary']}\n{quote_block(r)}\n")
    C = df[(df.round_category.isin({'AID_SAME_ALL_ROUNDS', 'NEUTRAL_NO_STATEMENT'}) | g_neutral) & ~df.closing]
    X = df[df.closing]
    L.append(f'\n## (C) Schools that are neutral or say nothing\n\n{len(C)} schools. "Same" = the school says aid is the same in every round.\n')
    L.append('| School | Stance | H6 aided | H6 avg award | Gap | Need policy | Full need? | ED II? |\n|---|---|---|---|---|---|---|---|')
    for r in C.sort_values('h6_avg_award', key=lambda s: pd.to_numeric(s, errors='coerce'), ascending=False).to_dict('records'):
        st = {'AID_SAME_ALL_ROUNDS': 'same in all rounds', 'AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS': 'aid in ED or RD, not EA'}.get(r['round_category'], 'no statement')
        d2 = str(r['ed2_deadline'] or '').strip().upper()
        has_dl = d2 not in ('', 'NAN', 'NONE', 'N/A') and not d2.startswith(('NOT', 'NO ', 'NONE'))
        ed2 = 'yes' if str(r['ed2_offered']).upper().startswith('YES') or has_dl else 'no'
        L.append(f"| {r['name']} | {st} | {val(r['h6_aided_count'])} | {money(r['h6_avg_award'])} | {money(r['gap_coa_minus_avg_h6'])} | {r['need_status_intl']} | {r['meets_full_need_intl']} | {ed2} |")
    if len(X):
        L.append(f'\n**Removed — closing, no Fall 2027 entry:** ' + ', '.join(X.name) + '.\n')
    D = df[~df.cds_status.isin(['FOUND'])]
    L.append(f'\n## (D) Schools whose CDS could not be found or fully read\n\n{len(D)} schools.\n')
    L.append('| School | CDS status | Year used | Why |\n|---|---|---|---|')
    for r in D.to_dict('records'):
        L.append(f"| {r['name']} | {r['cds_status']} | {r['cds_year'] or '—'} | {str(r['cds_note'] or '').replace('|', '/')[:220]} |")
    open(os.path.join(BASE, 'report_sections.md'), 'w').write('\n'.join(L) + '\n')
    print(f'{len(df)} schools; machine check PASS {int((df.machine_check == "PASS").sum())}; A={len(A)} B={len(B)} conflict={len(CF)} C={len(C)} D={len(D)} rd_over_ed2={len(rd2)}')


if __name__ == '__main__':
    main()
