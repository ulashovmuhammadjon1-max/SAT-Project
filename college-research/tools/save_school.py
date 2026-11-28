#!/usr/bin/env python3
"""Upsert one school record into a batch file, atomically, and run the checker on it.

  python3 tools/save_school.py batches/batch_03.json /path/to/school.json

The record is keyed by unitid; saving again replaces the earlier record. Run this after EVERY school so a
stopped agent loses at most the school it was working on.
"""
import sys, os, json, tempfile, subprocess

batch, rec = sys.argv[1], sys.argv[2]
r = json.load(open(rec))
data = json.load(open(batch)) if os.path.exists(batch) else []
data = [x for x in data if str(x.get('unitid')) != str(r.get('unitid'))] + [r]
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(batch)), suffix='.tmp')
with os.fdopen(fd, 'w') as f:
    json.dump(data, f, indent=1, ensure_ascii=False)
os.replace(tmp, batch)
print(f'[save] {r.get("name")} saved; {len(data)} schools now in {batch}')
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, 'check_batch.py'), batch, '--only', str(r.get('unitid'))])
