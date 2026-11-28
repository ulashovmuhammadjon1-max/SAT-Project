#!/usr/bin/env python3
"""Mechanically verify a batch file against the evidence cache.

  python3 tools/check_batch.py batches/batch_03.json [--only UNITID] [--quiet]

For every school:
  * every CDS number must appear inside its own CDS section (C1 numbers in C1, H6 numbers in H6...) of the
    cached CDS text for the cited URL;
  * every quote must appear verbatim (after whitespace/quote-mark normalisation) in the cached text of the
    URL it cites;
  * derived fields (rates, COA, gap) must equal what the inputs give;
  * categories must come from the allowed list, and every non-neutral round category needs a quote.
Exit status 1 if any school FAILS.
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cds import find_sections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUND_CATS = {'FAVORS_ED_FOR_AIDED_INTL', 'ED_SMALL_EDGE_FOR_AIDED_INTL', 'FAVORS_EA_OR_RD', 'RECOMMENDS_RD',
              'AIDED_INTL_NOT_CONSIDERED_IN_ED', 'AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS', 'AID_SAME_ALL_ROUNDS',
              'ED_NO_ADVANTAGE', 'NEUTRAL_NO_STATEMENT', 'CONFLICT'}
NEED_STATUS = {'need-blind', 'need-aware', 'no need-based aid for internationals', 'NOT FOUND', 'CONFLICT'}
FULLNEED = {'YES', 'NO', 'PARTIAL', 'NOT STATED', 'CONFLICT'}
MISSING = ('NOT FOUND', 'NOT REPORTED', 'BLANK IN CDS', 'N/A', 'NOT PUBLISHED')


def nrm(s):
    s = s.replace(' ', ' ').replace('​', '').replace('’', "'").replace('‘', "'")
    s = s.replace('“', '"').replace('”', '"').replace('–', '-').replace('—', '-').replace('‑', '-')
    s = re.sub(r'\s+', ' ', s).strip().lower()
    s = re.sub(r' ([,.;:!?)])', r'\1', s).replace('( ', '(')
    return s


def load_index(uid):
    p = os.path.join(BASE, 'cache', str(uid), 'index.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def cached_text(uid, url, idx):
    ent = idx.get(url)
    if not ent:
        for u, e in idx.items():
            if e.get('final_url') == url or u.rstrip('/') == url.rstrip('/'):
                ent = e; break
    if not ent:
        return None
    return open(os.path.join(BASE, 'cache', str(uid), ent['file'])).read()


def num_regex(v):
    n = float(v)
    if abs(n - round(n)) < 1e-9:
        n = int(round(n)); s = f'{n:,}'
        body = s.replace(',', ',?')
        return re.compile(r'(?<![\d,.])\$?\s?' + body + r'(\.0+)?(?![\d,]|\.\d)')
    s = f'{n}'; return re.compile(r'(?<![\d,])' + re.escape(s) + r'(?!\d)')


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def get(d, *ks):
    for k in ks:
        if not isinstance(d, dict): return None
        d = d.get(k)
    return d


def check_school(r):
    errs, warns = [], []
    uid = str(r.get('unitid'))
    idx = load_index(uid)
    for k in ['name', 'unitid', 'cds', 'c1', 'c21_c22', 'h6', 'g1', 'policy', 'round_guidance', 'deadlines', 'min_family_contribution', 'sources_checked']:
        if k not in r: errs.append(f'missing key {k}')
    if errs: return errs, warns
    cds = r['cds']; status = cds.get('status')
    if status not in ('FOUND', 'NOT FOUND', 'UNREADABLE', 'PARTIAL', 'NOT PUBLISHED'):
        errs.append(f'cds.status must be FOUND/PARTIAL/NOT FOUND/UNREADABLE/NOT PUBLISHED, got {status}')
    secs = None
    if status in ('FOUND', 'PARTIAL'):
        text = cached_text(uid, cds.get('url', ''), idx)
        extra = []
        for su in cds.get('section_urls') or []:
            t2 = cached_text(uid, su, idx)
            if t2 is None: errs.append(f'cds.section_urls entry not in evidence cache: {su}')
            else: extra.append(t2)
        if text is None and extra:
            text = ''
        if text is None:
            errs.append(f'CDS url not in evidence cache: {cds.get("url")}')
        else:
            secs = find_sections(text)
            for t2 in extra:  # section files: fill any section the main file lacks, or extend it
                s2 = find_sections(t2)
                for k, b in s2.items():
                    if b: secs[k] = (secs.get(k) or '') + '\n' + b
            text = text + '\n'.join([''] + extra)
            secs['_ALL'] = text
            if not cds.get('year'): errs.append('cds.year missing')
    else:
        if not cds.get('note'): errs.append('CDS not found but cds.note (why / what was tried) is empty')
    fields = [('c1', ['total_applied', 'total_admitted', 'intl_applied', 'intl_admitted', 'intl_enrolled'], 'C1'),
              ('c21_c22', ['ed_applicants', 'ed_admits'], 'C21-C22'),
              ('h6', ['aided_count', 'avg_award', 'total_aid'], 'H6-H7'),
              ('g1', ['tuition', 'fees', 'room_board'], 'G1')]
    for blk, keys, sec in fields:
        for k in keys:
            v = r[blk].get(k)
            if v is None:
                errs.append(f'{blk}.{k} is null; use a number or "NOT FOUND"/"NOT REPORTED"/"BLANK IN CDS"'); continue
            if is_num(v) and v == 0 and blk == 'g1' and k in ('fees', 'room_board') and r[blk].get('note'):
                warns.append(f'g1.{k}=0 accepted on the strength of g1.note: {r[blk]["note"][:80]}'); continue
            src = (r.get('non_cds') or {}).get(f'{blk}.{k}')
            if is_num(v) and src:
                t = cached_text(uid, src.get('url', ''), idx)
                if t is None: errs.append(f'{blk}.{k}={v} (not from CDS): source URL not in cache: {src.get("url")}')
                elif nrm(src.get('text', '')) not in nrm(t): errs.append(f'{blk}.{k}={v} (not from CDS): quote not found verbatim at {src.get("url")}')
                elif not num_regex(v).search(src.get('text', '')): errs.append(f'{blk}.{k}={v} (not from CDS): number not in its quote')
                else: warns.append(f'{blk}.{k}={v} is NOT FROM CDS ({src.get("url")})')
                continue
            if is_num(v):
                if secs is None:
                    errs.append(f'{blk}.{k}={v} but no readable cached CDS to support it'); continue
                rx = num_regex(v)
                body = secs.get(sec)
                if body and rx.search(body):
                    continue
                parts = r[blk].get(f'{k}_parts')
                if isinstance(parts, list) and parts and all(is_num(x) for x in parts) and abs(sum(parts) - v) < 1:
                    hay = body or secs['_ALL']
                    missing = [x for x in parts if not num_regex(x).search(hay)]
                    if not missing:
                        continue
                    errs.append(f'{blk}.{k}={v} is a sum, but parts {missing} are not in section {sec}'); continue
                if rx.search(secs['_ALL']):
                    if body is None: warns.append(f'{blk}.{k}={v}: section {sec} not auto-located; number found elsewhere in CDS')
                    else: errs.append(f'{blk}.{k}={v} not in CDS section {sec} (appears elsewhere in the document)')
                else:
                    errs.append(f'{blk}.{k}={v} does not appear anywhere in the cached CDS text')
            elif isinstance(v, str):
                if not v.upper().startswith(MISSING): errs.append(f'{blk}.{k}: string value must be a number or NOT FOUND/NOT REPORTED/BLANK IN CDS, got {v!r}')
    # derived checks
    def chk(name, got, a, b, op):
        if is_num(got) and is_num(a) and is_num(b) and b != 0:
            want = a / b if op == '/' else a - b
            tol = 0.006 if op == '/' else 2
            if abs(got - want) > tol: errs.append(f'{name}={got} but inputs give {round(want, 4)}')
        elif is_num(got) and not (is_num(a) and is_num(b)):
            errs.append(f'{name}={got} computed from missing inputs')
    c1 = r['c1']; chk('c1.intl_admit_rate', c1.get('intl_admit_rate'), c1.get('intl_admitted'), c1.get('intl_applied'), '/')
    chk('c1.overall_admit_rate', c1.get('overall_admit_rate'), c1.get('total_admitted'), c1.get('total_applied'), '/')
    ed = r['c21_c22']; chk('c21_c22.ed_admit_rate', ed.get('ed_admit_rate'), ed.get('ed_admits'), ed.get('ed_applicants'), '/')
    g = r['g1']; parts = [g.get('tuition'), g.get('fees'), g.get('room_board')]
    if all(is_num(p) for p in parts) and is_num(g.get('coa')):
        if abs(sum(parts) - g['coa']) > 2: errs.append(f'g1.coa={g["coa"]} but tuition+fees+room_board={sum(parts)}')
    chk('g1.gap', g.get('gap'), g.get('coa'), r['h6'].get('avg_award'), '-')
    for k in ('coa', 'gap'):
        if g.get(k) is not None and not is_num(g.get(k)): errs.append(f'g1.{k} must be a number or null, got {g.get(k)!r}')
    for blk, k in (('c1', 'intl_admit_rate'), ('c1', 'overall_admit_rate'), ('c21_c22', 'ed_admit_rate')):
        if r[blk].get(k) is not None and not is_num(r[blk].get(k)): errs.append(f'{blk}.{k} must be a number or null')
    # categories
    pol, rg = r['policy'], r['round_guidance']
    if pol.get('need_status') not in NEED_STATUS: errs.append(f'policy.need_status {pol.get("need_status")!r} not in {sorted(NEED_STATUS)}')
    if pol.get('meets_full_need_intl') not in FULLNEED: errs.append(f'policy.meets_full_need_intl {pol.get("meets_full_need_intl")!r} not in {sorted(FULLNEED)}')
    if rg.get('category') not in ROUND_CATS: errs.append(f'round_guidance.category {rg.get("category")!r} not allowed')
    if rg.get('applies_to') not in ('aided internationals', 'all internationals', 'all aid applicants', 'all applicants'):
        errs.append(f'round_guidance.applies_to {rg.get("applies_to")!r} must be aided internationals / all internationals / all aid applicants / all applicants')
    if not isinstance(rg.get('recommends_rd_over_ed2'), bool): errs.append('round_guidance.recommends_rd_over_ed2 must be true/false')
    if rg.get('category') not in ('NEUTRAL_NO_STATEMENT', None) and not rg.get('quotes'):
        errs.append(f'round category {rg.get("category")} needs at least one quote')
    if rg.get('recommends_rd_over_ed2') and not rg.get('quotes'): errs.append('recommends_rd_over_ed2=true needs a quote')
    if pol.get('need_status') not in ('NOT FOUND', None) and not pol.get('quotes'):
        warns.append('policy.need_status set without a supporting quote')
    dl = r['deadlines']
    filled = [k for k in ('ed1', 'ed2', 'ea', 'rd', 'aid_deadline_ed2') if dl.get(k) and not str(dl.get(k)).upper().startswith(MISSING + ('NONE', 'NO ', 'NOT OFFERED'))]
    if filled and not dl.get('quotes'):
        errs.append(f'deadlines {filled} given without deadlines.quotes (quote the line that states them)')
    if dl.get('cycle') not in ('Fall 2027', 'Fall 2026 (2027 dates not yet posted)', 'NOT FOUND'):
        errs.append('deadlines.cycle must be "Fall 2027", "Fall 2026 (2027 dates not yet posted)" or "NOT FOUND"')
    mfc = r['min_family_contribution']
    if mfc.get('amount') and str(mfc.get('amount')).upper() not in ('NOT STATED', 'NOT FOUND') and not mfc.get('quotes'):
        errs.append('min_family_contribution.amount stated without a quote')
    uncached = [u for u in r.get('sources_checked', []) if cached_text(uid, u, idx) is None]
    if uncached: warns.append(f'{len(uncached)} sources_checked URLs not in cache (fine for search pages): {uncached[:2]}')
    # quotes
    quotes = []
    for path in [('policy', 'quotes'), ('round_guidance', 'quotes'), ('deadlines', 'quotes'), ('min_family_contribution', 'quotes')]:
        for q in (get(r, *path) or []): quotes.append(('.'.join(path), q))
    for where, q in quotes:
        if not isinstance(q, dict) or not q.get('text') or not q.get('url'):
            errs.append(f'{where}: each quote needs text and url'); continue
        if q.get('verification') == 'user-supplied, not machine-verified':
            warns.append(f'{where}: user-supplied quote, not machine-verified ({q["url"]})'); continue
        t = cached_text(uid, q['url'], idx)
        if t is None:
            errs.append(f'{where}: quote URL not in evidence cache (fetch it with tools/fetch.py): {q["url"]}'); continue
        hay = nrm(t)
        pieces = [nrm(p) for p in re.split(r'\.\.\.|…|\[\.\.\.\]', q['text']) if nrm(p).strip(' .[]')]
        pos = 0
        for p in pieces:
            p2 = p.strip(' []')
            i = hay.find(p2, pos)
            if i < 0:
                errs.append(f'{where}: quote not found verbatim at {q["url"]}: "{p2[:90]}"'); break
            pos = i + len(p2)
    return errs, warns


def main():
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    data = json.load(open(a[0]))
    only = a[a.index('--only') + 1] if '--only' in a else None
    quiet = '--quiet' in a
    nfail = 0
    for r in data:
        if only and str(r.get('unitid')) != only: continue
        errs, warns = check_school(r)
        tag = 'FAIL' if errs else 'PASS'
        nfail += bool(errs)
        print(f'{tag}  {r.get("unitid")}  {r.get("name")}' + (f'  ({len(warns)} warnings)' if warns else ''))
        if not quiet or errs:
            for e in errs: print(f'      ERROR  {e}')
            for w in warns: print(f'      warn   {w}')
    print(f'\n{len(data) - nfail if not only else ""} pass, {nfail} fail')
    sys.exit(1 if nfail else 0)


if __name__ == '__main__':
    main()
