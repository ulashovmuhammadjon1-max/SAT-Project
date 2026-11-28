#!/usr/bin/env python3
"""Build REPORT.md = computed header + report_sections.md (from assemble.py) + REPORT_E.md (hand-written ranking).

  python3 tools/assemble.py && python3 tools/build_report.py
"""
import os, json, glob
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(BASE, 'international_aid_rounds.csv'))
ver = [v for f in sorted(glob.glob(os.path.join(BASE, 'verification', 'verify_*.json'))) for v in json.load(open(f))]
vc = pd.Series([v['verdict'] for v in ver]).value_counts().to_dict()
cds = d.cds_status.value_counts().to_dict()
cats = d.round_category.value_counts().to_dict()
stated = len(d) - cats.get('NEUTRAL_NO_STATEMENT', 0)
ed2 = d.ed2_offered.astype(str).str.upper().str.startswith('YES').sum()
rd2 = d[d.recommends_rd_over_ed2 == True].name.tolist()
yrs = d.cds_year.astype(str).value_counts()
y2526 = int(yrs.get('2025-26', 0)); y2425 = int(yrs.get('2024-25', 0))

head = f"""# US colleges: international financial aid and application rounds

Prepared {pd.Timestamp('2026-11-28').strftime('%B %d, %Y')} for an aid-seeking international applicant (Uzbekistan, Fall 2027, Economics). Data files:
`international_aid_rounds.csv` (one row per school, every field and source URL) and `batches/batch_XX.json` (full records
with every quote).

## Read first
- **Top-5 ED II picks (section E):** 1 Macalester, 2 Rhodes, 3 Loyola Maryland (only after written confirmation),
  4 Union (only if the family can pay at least $7,500 a year), 5 University of Chicago (a long shot). If you weigh odds
  above prestige, the realistic alternatives are Grinnell, W&L, Bowdoin and Davidson.
- **Two deadlines within days that do not conflict with ED II:**
  - **Berea (Nov 30):** all admitted internationals receive 100% of tuition, housing, food and fees.
  - **Centre's Lincoln Scholars (Dec 1):** Centre's own "best path forward" for families who cannot pay about $25,000.
- **{len(rd2)} schools tell aided internationals to use RD, or bar or defer them from ED:** {', '.join(rd2)}. Quotes
  are in the first section below.

## What was done
- **Step 1:**
  - **Hard filter:** 5,810 IPEDS institutions → 1,532 four-year non-profit candidates. The filter uses official IPEDS
    sector, level and Carnegie fields; every row's reason is in `step1_all_decisions.csv`.
  - **Evidence screen:** the candidates were screened against the Kent & Levy compilation of CDS 2022-23 H6 data,
    leaving 168 schools (`step1_shortlist.csv`).
  - Method: `STEP1_METHOD.md`.
- **Step 2:** 12 researchers each took a batch of 14 schools.
  - Every CDS and web page they read was saved.
  - `tools/check_batch.py` re-finds every CDS number inside its own CDS section, and every quote word for word in the
    saved page it cites. **All {len(d)} records pass.** The checker's positive and negative controls pass and fail as
    expected (`tests/`).
  - **CDS status:** {cds.get('FOUND', 0)} read in full, {cds.get('PARTIAL', 0)} partially, {cds.get('UNREADABLE', 0)}
    unreadable, {cds.get('NOT FOUND', 0)} not found, {cds.get('NOT PUBLISHED', 0)} not published.
  - **CDS years:** {y2526} are 2025-26 and {y2425} are 2024-25; the rest are other years. See section (D).
- **Step 3:** 5 independent verifiers re-opened the sources for **{len(ver)} schools**: every school with a round
  statement, a random 20%+ sample, and every top-5 candidate.
  - **Results:** {vc.get('CONFIRMED', 0)} confirmed, {vc.get('CORRECTED', 0)} corrected, {vc.get('FLAGGED', 0)} flagged.
  - Every correction was re-run through the checker before it was applied (logged in each record's `verification_log`).
  - **The high correction rate is the main caution in this report.** Most fixes were interpretive: which rounds a
    statement covers, who it is about, or a quote that meant something different in context (one "don't apply ED"
    line was a myth the page goes on to debunk). Others fixed deadlines. Unverified records are numerically checked but
    may carry the same kind of interpretive error. Every school named in section (E) was verified.

## How to read the numbers
- **H6** counts all nonresident undergraduates given institutional aid (need-based *or* merit), not only first-years.
- **Gap** = COA (tuition + required fees + room and board from G1) − the *average* H6 award. It is not your package:
  at a full-need school a family contributing $4K would receive much more than the average.
- **ED applicants and admits** in C21 combine ED I and ED II, and include domestic applicants.
- **International admit rate** comes from the C1 residency table and includes full-pay internationals. Many schools
  leave it blank.
- **"NOT FROM CDS"** marks figures taken from a school's own pages because its CDS viewer was unreadable (Pomona,
  Brown).
- **Colby** publishes no CDS. Its round quote is user-supplied and not machine-verified, because colby.edu blocks
  automated access.
- **Blocked sites:** some sites block every automated request, so their policy and round fields are NOT FOUND. These
  include Williams, Wellesley, Haverford, Stetson, Juniata, Wartburg, and parts of Tulane, American, NYU and Johns
  Hopkins. No attempt was made to get around the blocks.
- **Round statements:** {stated} of {len(d)} schools say something about rounds; {ed2} offer ED II.

"""
body = open(os.path.join(BASE, 'report_sections.md')).read()
e = open(os.path.join(BASE, 'REPORT_E.md')).read()
open(os.path.join(BASE, 'REPORT.md'), 'w').write(head + body + '\n' + e)
print('REPORT.md written:', len(head + body + e), 'chars;', f'verified {len(ver)}', vc, cds)
