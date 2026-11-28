#!/usr/bin/env python3
"""Print the CDS sections this project needs from a cached CDS file.

  python3 tools/cds.py <unitid> <cds_url>            # sections C1, C21-C22, G1, H6-H7
  python3 tools/cds.py <unitid> <cds_url> --grep REGEX  # search the whole CDS text

The URL must already have been fetched with tools/fetch.py. The checker uses the same section boundaries,
so a number you report for H6 must appear inside the H6 text printed here.
"""
import sys, os, re, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (name, start regex, must-appear-soon regex, end regex)
SECTIONS = [
    ('C1', r'(?<![A-Z0-9.])C\s?1(?![0-9])', r'appl|first-time|first-year|freshm', r'(?<![A-Z0-9.])C\s?2(?![0-9])'),
    ('C21-C22', r'(?<![A-Z0-9.])C\s?21(?![0-9])', r'early decision', r'(?<![A-Z0-9.])(C\s?23|D\s?1)(?![0-9])'),
    ('G1', r'(?<![A-Z0-9.])G\s?1(?![0-9])', r'tuition', r'(?<![A-Z0-9.])G\s?(2|3)(?![0-9])'),
    ('H6-H7', r'(?<![A-Z0-9.])H\s?6(?![0-9])', r'non-?resident|nonresident|alien|international', r'(?<![A-Z0-9.])(H\s?8|H\s?9|H\s?10|H\s?11|H\s?14)(?![0-9])'),
]
MAXCH = {'C1': 9000, 'C21-C22': 6000, 'G1': 7000, 'H6-H7': 5000}


def load(uid, url):
    idx = json.load(open(os.path.join(BASE, 'cache', uid, 'index.json')))
    if url not in idx:
        raise SystemExit(f'URL not cached for {uid}; run tools/fetch.py {uid} "{url}" first')
    return open(os.path.join(BASE, 'cache', uid, idx[url]['file'])).read()


def find_sections(text):
    out = {}
    for name, start, soon, end in SECTIONS:
        best = None
        toc = None
        for m in re.finditer(start, text):
            window = text[m.start(): m.start() + 900]
            if re.search(soon, window, re.I):
                # a table-of-contents line has a dotted leader ("C1-C2: Applications ........ 15"); prefer a real heading
                if re.search(r'\.{6,}|…{3,}', text[m.start(): m.start() + 200].split('\n')[0]):
                    toc = toc if toc is not None else m.start()
                    continue
                # skip table-of-contents style hits: require some digits or Yes/No/X nearby
                if not re.search(r'\d{2,}|\bX\b|Yes|No', text[m.start(): m.start() + 2500]):
                    continue
                best = m.start(); break
        if best is None:
            best = toc
        if best is None:
            out[name] = None; continue
        em = None
        for e in re.finditer(end, text[best + 20:]):
            em = best + 20 + e.start(); break
        stop = em if em and em - best < MAXCH[name] else best + MAXCH[name]
        out[name] = text[best:stop]
    return out


def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(2)
    uid, url = a[0], a[1]
    text = load(uid, url)
    if '--grep' in a:
        pat = re.compile(a[a.index('--grep') + 1], re.I)
        lines = text.splitlines()
        n = 0
        for i, l in enumerate(lines):
            if pat.search(l):
                print(f'{i:5d}: {l.rstrip()[:220]}'); n += 1
                if n > 80: print('... more'); break
        return
    yr = re.search(r'(20\d\d)\s*[-–/]\s*(20)?(\d\d)', text[:3000])
    print(f'[cds] chars={len(text)} header year guess: {yr.group(0) if yr else "?"}')
    secs = find_sections(text)
    for name, body in secs.items():
        print(f'\n======== {name} ========')
        if body is None:
            print('[NOT LOCATED - try --grep, e.g. --grep "nonresident|early decision|tuition"]')
            continue
        lines = [l.rstrip() for l in body.splitlines() if l.strip()]
        print('\n'.join(l[:200] for l in lines))


if __name__ == '__main__':
    main()
