#!/usr/bin/env python3
"""Choose the schools a verifier must re-open: EVERY school with a round statement (any category other than
NEUTRAL_NO_STATEMENT, or recommends_rd_over_ed2) plus a seeded random 20% of all schools in the given batches.

  python3 tools/pick_verification.py <out.json> batches/batch_01.json batches/batch_02.json ...
"""
import sys, json, random, math
out, files = sys.argv[1], sys.argv[2:]
recs = [r for f in files for r in json.load(open(f))]
rnd = random.Random(20261128)
sample = set(str(r['unitid']) for r in rnd.sample(recs, math.ceil(0.2 * len(recs))))
picked = []
for r in recs:
    rg = r.get('round_guidance', {})
    why = []
    if rg.get('category') not in (None, 'NEUTRAL_NO_STATEMENT') or rg.get('recommends_rd_over_ed2'):
        why.append(f"round statement: {rg.get('category')}")
    if str(r['unitid']) in sample:
        why.append('random 20% sample')
    if why:
        picked.append({'name': r['name'], 'unitid': r['unitid'], 'reason': '; '.join(why)})
json.dump(picked, open(out, 'w'), indent=1)
print(f'{len(picked)} of {len(recs)} schools picked ({sum("round" in p["reason"] for p in picked)} with round statements)')
