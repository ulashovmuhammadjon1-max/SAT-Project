#!/usr/bin/env python3
"""Apply a verifier's corrections to the batch files, keeping only fixes that pass the checker.

  python3 tools/apply_corrections.py verification/verify_01.json [--dry-run]

For each CORRECTED / FLAGGED entry: apply each path change, new quote and category change to the matching record,
re-run the checker on that record, and keep the change only if the record still passes (or failed before and the
fix is what makes it pass). Rejected changes are reported and recorded in the record's flags. Every applied change
is logged in record['verification_log'].
"""
import sys, os, json, glob, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_batch import check_school

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def set_path(d, path, value):
    ks = path.split('.')
    for k in ks[:-1]:
        d = d.setdefault(k, {})
    d[ks[-1]] = value


def main():
    vf = sys.argv[1]; dry = '--dry-run' in sys.argv
    ver = json.load(open(vf))
    batches = {f: json.load(open(f)) for f in sorted(glob.glob(os.path.join(BASE, 'batches', 'batch_*.json')))}
    where = {str(r['unitid']): (f, i) for f, recs in batches.items() for i, r in enumerate(recs)}
    changed = set()
    for v in ver:
        uid = str(v['unitid'])
        if uid not in where:
            print(f'?? {v.get("name")} not in any batch'); continue
        f, i = where[uid]
        rec = batches[f][i]; before_errs, _ = check_school(rec)
        new = copy.deepcopy(rec)
        log = []
        for c in v.get('corrections') or []:
            set_path(new, c['path'], c['new']); log.append(f"{c['path']}: {c.get('old')!r} -> {c['new']!r} ({c.get('evidence', '')[:120]})")
        for q in v.get('new_quotes') or []:
            ks = q['path'].split('.'); tgt = new
            for k in ks[:-1]: tgt = tgt.setdefault(k, {})
            tgt.setdefault(ks[-1], []).append({'text': q['text'], 'url': q['url']}); log.append(f"added quote to {q['path']}")
        cc = v.get('category_change')
        if cc and cc.get('to'):
            new['round_guidance']['category'] = cc['to']
            if 'recommends_rd_over_ed2' in cc: new['round_guidance']['recommends_rd_over_ed2'] = cc['recommends_rd_over_ed2']
            log.append(f"category {cc.get('from')} -> {cc['to']} ({cc.get('why', '')[:150]})")
        if v.get('verdict') == 'FLAGGED':
            new.setdefault('flags', []).append('VERIFIER FLAG: ' + v.get('notes', ''))
        errs, _ = check_school(new)
        if errs and not (before_errs and len(errs) < len(before_errs)):
            print(f'REJECTED {rec["name"]}: changes fail the checker: {errs[:3]}')
            rec.setdefault('flags', []).append('VERIFIER correction rejected by checker: ' + '; '.join(log)[:300])
            rec['verification_log'] = rec.get('verification_log', []) + [f"{v.get('verdict')} (fix rejected): {v.get('notes', '')}"]
            changed.add(f)
            continue
        new['verification_log'] = rec.get('verification_log', []) + [f"{v.get('verdict')}: {v.get('notes', '')}"] + log
        batches[f][i] = new; changed.add(f)
        if log: print(f'APPLIED  {rec["name"]}: ' + ' | '.join(log))
    if not dry:
        for f in sorted(changed):  # only files this run touched: researchers may be writing other batch files right now
            json.dump(batches[f], open(f, 'w'), indent=1, ensure_ascii=False)
        print('wrote', [os.path.basename(f) for f in sorted(changed)])
    print('dry run, nothing written' if dry else 'batch files updated')


if __name__ == '__main__':
    main()
