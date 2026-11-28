# Verification brief

You are the independent verifier for a research team. Researchers filled `batches/batch_XX.json` with data on US colleges'
international financial aid: CDS numbers, and quotes about which round (ED I / ED II / EA / RD) aid-seeking internationals
should use. A script has already confirmed that each number appears somewhere in the right CDS section and each quote
appears in a saved copy of the page. **Your job is what a script cannot do**: re-open the sources yourself and judge
whether the researcher read them correctly.

Work from `/home/user/SAT-Project/college-research`. Read `RESEARCH_BRIEF.md` once for the field definitions and tools.
Your list of schools is in the file named in your instructions. Each entry says why it was picked.

## For each school
1. **Re-open the CDS** with `python3 tools/fetch.py <unitid> "<cds url>"` (re-fetch it; do not trust the cache) and
   `python3 tools/cds.py <unitid> "<cds url>"`. For every number in the record, confirm it came from the **right row and
   column**. The script only proved the number is somewhere in the section. Watch for:
   * International column vs. Out-of-state or Total in the C1 residency table;
   * admitted vs. enrolled;
   * H6 count vs. average vs. total;
   * first-year vs. undergraduate costs in G1;
   * a CDS that is older than the newest one available. Search once for a newer year.
2. **Re-open every quote URL** with `tools/fetch.py` (live re-fetch) and confirm the quote is still on the page and says what
   the record claims. Then judge the **category**: does the quote really support `FAVORS_ED…`, `RECOMMENDS_RD`, etc.? Is
   `recommends_rd_over_ed2` right? Read the surrounding text (`--grep` around the quote) so a sentence is not taken out of
   context. Also make one quick search for a contradicting official statement, e.g. an FAQ that says the opposite. If you
   find one, it is a CONFLICT.
3. **If the record says NOT FOUND / NEUTRAL_NO_STATEMENT**, spend a few calls trying to find what was missed: the
   international FAQ, the aid FAQ, and a `site:` search for "early decision" plus international.
4. Check the ED II deadline and the aid-form deadline against the deadline page.

## Output
Write `verification/verify_XX.json` (XX = the number in your instructions) as a JSON list, **appending after every school**
(read the file, add your entry, write it back). Entry format:
```json
{"unitid": 123456, "name": "Example College", "picked_because": "round statement: RECOMMENDS_RD",
 "verdict": "CONFIRMED | CORRECTED | FLAGGED",
 "checked": ["c1 numbers", "h6", "g1", "round quote + category", "deadlines"],
 "corrections": [{"path": "h6.avg_award", "old": 61234, "new": 62134,
                  "evidence": "H6 row 'Average dollar amount...' reads $62,134 in the 2025-26 CDS"}],
 "new_quotes": [{"path": "round_guidance.quotes", "text": "exact words", "url": "https://..."}],
 "category_change": {"from": "NEUTRAL_NO_STATEMENT", "to": "AID_SAME_ALL_ROUNDS", "recommends_rd_over_ed2": false, "why": "..."},
 "notes": "One or two sentences."}
```
* `CONFIRMED`: everything you checked matches.
* `CORRECTED`: you found an error and you are giving the fix. Each correction is a dotted path into the record, with the
  old and new values. Every new number must appear in the CDS text and every new quote verbatim in a page you fetched.
  The coordinator re-runs the checker on your fixes.
* `FLAGGED`: something is wrong or doubtful and you cannot settle it, e.g. two official pages disagree.

Omit `corrections`, `new_quotes` or `category_change` when they are empty. Do not edit the batch files yourself. Do not run git.
Finish with a short reply (under 200 words): counts of CONFIRMED / CORRECTED / FLAGGED and one line per correction or flag.
