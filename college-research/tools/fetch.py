#!/usr/bin/env python3
"""Fetch a URL, save it to the evidence cache, and print a compact view.

  python3 tools/fetch.py <unitid> <url> [--browser] [--all] [--grep REGEX]

Saves the raw bytes to $RAW/<unitid>/ and plain text to cache/<unitid>/<hash>.txt, and records
url -> file in cache/<unitid>/index.json. The checker reads that index, so a quote or number is only
accepted if it appears in text saved here.

Output:
  PDF / Excel  -> one status line. Then run tools/cds.py <unitid> to see the CDS sections.
  HTML         -> lines matching admission/aid keywords (or --grep REGEX), plus relevant links.
                  --all prints the whole page text (capped at 400 lines).
--browser renders the page in headless Chromium. Use it when curl gets 403/blocked or the page text is
empty because it is built by JavaScript. It is tried automatically when that happens.
"""
import sys, os, re, json, hashlib, subprocess, datetime, html as htmlmod, io
from urllib.parse import urljoin

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.environ.get('RAW_CACHE', '/tmp/claude-0/-home-user-SAT-Project/59701d79-40f4-557a-a564-90bb79f29042/scratchpad/rawcache')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
KEYWORDS = (r'early decision|early action|\bED ?(I{1,2}|1|2)\b|regular decision|restrictive|single.choice|'
            r'international|non-?resident|non-?citizen|need.blind|need.aware|need.sensitive|demonstrated need|full need|'
            r'100%|financial aid|scholarship|deadline|CSS|ISFAA|IDOC|certification of finance|family contribution|'
            r'expected contribution|minimum contribution|at least \$|binding|defer|round|application plan')
LINKPAT = r'common.data|\bcds\b|institutional.research|international|financial.aid|aid|deadline|dates|apply|faq|cost|tuition'


def norm_ws(s):
    return re.sub(r'[ \t\r\f\v]+', ' ', s)


def html_to_text(raw, base_url):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(raw, 'lxml')
    for t in soup(['script', 'style', 'noscript', 'svg']):
        t.decompose()
    links = []
    for a in soup.find_all('a', href=True):
        txt = ' '.join(a.get_text(' ').split())
        links.append((txt[:100], urljoin(base_url, a['href'])))
    BLOCK = ['p','div','li','h1','h2','h3','h4','h5','h6','br','tr','td','th','section','article','ul','ol','table',
             'header','footer','dd','dt','blockquote','summary','details','nav','main','aside','form','option','hr']
    for t in soup.find_all(BLOCK):
        t.insert_before('\n'); t.append('\n')
    text = soup.get_text('')
    lines = [norm_ws(l).strip() for l in text.splitlines()]
    out, blank = [], 0
    for l in lines:
        if not l:
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        out.append(l)
    return htmlmod.unescape('\n'.join(out)).strip(), links


def pdf_to_text(path):
    r = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, timeout=120)
    return r.stdout.decode('utf-8', 'ignore')


def excel_to_text(path):
    import pandas as pd
    parts = []
    try:
        sheets = pd.read_excel(path, sheet_name=None, header=None)
    except Exception as e:
        return f'[EXCEL READ ERROR: {e}]'
    for name, df in sheets.items():
        parts.append(f'===== SHEET: {name} =====')
        for row in df.itertuples(index=False):
            cells = [str(c).strip() for c in row if str(c).strip() not in ('', 'nan', 'NaT')]
            if cells:
                parts.append('  |  '.join(cells))
    return '\n'.join(parts)


def docx_to_text(path):
    import zipfile
    with zipfile.ZipFile(path) as z:
        x = z.read('word/document.xml').decode('utf-8', 'ignore')
    x = re.sub(r'</w:p>', '\n', x); x = re.sub(r'</w:tc>', '  |  ', x)
    return htmlmod.unescape(re.sub(r'<[^>]+>', '', x))


def curl(url, out):
    r = subprocess.run(['curl', '-sL', '--compressed', '--max-time', '90', '-A', UA, '-H', 'Accept-Language: en-US,en;q=0.9',
                        '-o', out, '-w', '%{http_code}\t%{content_type}\t%{url_effective}', url], capture_output=True, text=True)
    parts = (r.stdout or '000\t\t').split('\t', 2)
    return parts[0], (parts[1] if len(parts) > 1 else ''), (parts[2] if len(parts) > 2 else url)


def browser(url, out):
    js = os.path.join(BASE, 'tools', 'render.js')
    r = subprocess.run(['node', js, url, out], capture_output=True, text=True, timeout=150)
    try:
        info = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        info = {'status': '000', 'type': '', 'final': url, 'error': (r.stderr or r.stdout)[-300:]}
    return str(info.get('status')), info.get('type', ''), info.get('final', url), info.get('error')


def kind_of(path, ctype, url):
    with open(path, 'rb') as f:
        head = f.read(8)
    if head.startswith(b'%PDF'):
        return 'pdf'
    if head.startswith(b'PK'):
        import zipfile
        try:
            names = zipfile.ZipFile(path).namelist()
            if any(n.startswith('xl/') for n in names): return 'xlsx'
            if any(n.startswith('word/') for n in names): return 'docx'
        except Exception:
            pass
    if head.startswith(b'\xd0\xcf\x11\xe0'):
        return 'xls'
    return 'html'


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__); sys.exit(2)
    uid, url = args[0], args[1]
    force_browser = '--browser' in args
    show_all = '--all' in args
    grep = args[args.index('--grep') + 1] if '--grep' in args else None
    h = hashlib.sha1(url.encode()).hexdigest()[:10]
    rawdir = os.path.join(RAW, uid); os.makedirs(rawdir, exist_ok=True)
    txtdir = os.path.join(BASE, 'cache', uid); os.makedirs(txtdir, exist_ok=True)
    rawpath = os.path.join(rawdir, h + '.raw')
    method = 'browser' if force_browser else 'curl'
    if force_browser:
        code, ctype, final, err = browser(url, rawpath)
    else:
        code, ctype, final = curl(url, rawpath); err = None
    size = os.path.getsize(rawpath) if os.path.exists(rawpath) else 0
    k = kind_of(rawpath, ctype, url) if size else 'none'
    text, links = '', []
    def extract():
        nonlocal text, links, k
        k = kind_of(rawpath, ctype, url) if os.path.exists(rawpath) and os.path.getsize(rawpath) else 'none'
        if k == 'pdf': text = pdf_to_text(rawpath)
        elif k in ('xlsx', 'xls'): text = excel_to_text(rawpath)
        elif k == 'docx': text = docx_to_text(rawpath)
        elif k == 'html':
            raw = open(rawpath, 'rb').read().decode('utf-8', 'ignore')
            if raw.startswith('BROWSER_TEXT\n'):
                parts = raw.split('\n@@LINKS@@\n')
                text = parts[0][len('BROWSER_TEXT\n'):]
                links = json.loads(parts[1]) if len(parts) > 1 else []
            else:
                text, links = html_to_text(raw, final)
    if size:
        extract()
    blocked = (not code.startswith('2')) or size == 0 or (k == 'html' and len(text) < 600) or \
              re.search(r'Just a moment|Attention Required|Access denied|enable JavaScript and cookies|captcha', text[:3000], re.I)
    if blocked and not force_browser:
        code2, ctype2, final2, err = browser(url, rawpath)
        method = 'browser'
        if os.path.exists(rawpath) and os.path.getsize(rawpath):
            code, ctype, final = code2, ctype2, final2
            extract()
    txtpath = os.path.join(txtdir, h + '.txt')
    with open(txtpath, 'w') as f:
        f.write(text)
    idxp = os.path.join(txtdir, 'index.json')
    idx = json.load(open(idxp)) if os.path.exists(idxp) else {}
    idx[url] = {'file': h + '.txt', 'kind': k, 'http': code, 'final_url': final, 'method': method,
                'chars': len(text), 'fetched': datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat(timespec='seconds') + 'Z'}
    json.dump(idx, open(idxp, 'w'), indent=1)
    print(f'[fetch] http={code} kind={k} method={method} chars={len(text)} saved=cache/{uid}/{h}.txt final={final}')
    if err: print(f'[fetch] browser note: {str(err)[:200]}')
    if len(text) < 200:
        print('[fetch] WARNING: little or no text extracted (blocked, empty, Tableau/Box viewer, or scanned PDF).')
    if k in ('pdf', 'xlsx', 'xls', 'docx'):
        first = ' '.join(text[:600].split())
        print(f'[fetch] starts: {first[:300]}')
        print(f'[fetch] for a CDS run: python3 tools/cds.py {uid} "{url}"')
        return
    lines = text.splitlines()
    if show_all:
        print('\n'.join(lines[:400]));
        if len(lines) > 400: print(f'... [{len(lines)-400} more lines; use --grep]')
    else:
        pat = re.compile(grep or KEYWORDS, re.I)
        hits = [i for i, l in enumerate(lines) if pat.search(l)]
        shown, last = 0, -5
        for i in hits:
            if shown >= 140: print(f'... [{len(hits)-shown} more matching lines; narrow with --grep]'); break
            lo = max(0, i - 1, last + 1)
            for j in range(lo, min(len(lines), i + 2)):
                if j > last:
                    print(f'{j:5d}: {lines[j][:400]}'); last = j
            shown += 1
    rel = [(t, u) for t, u in links if re.search(LINKPAT, t + ' ' + u, re.I) and u.startswith('http')]
    seen, out = set(), []
    for t, u in rel:
        if u not in seen: seen.add(u); out.append((t, u))
    if out:
        print(f'[links] {min(len(out),45)} of {len(out)} relevant links:')
        for t, u in out[:45]: print(f'   - {t[:70]} -> {u}')


if __name__ == '__main__':
    main()
