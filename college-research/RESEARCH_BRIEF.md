# Research brief — international financial aid and application rounds

You are one researcher on a team. Each researcher has one batch of about 14 US colleges. Read this whole file first.

## Who this is for
An applicant from Uzbekistan, applying for Fall 2027, intended major Economics. SAT 1580, IELTS 7.5, GPA 4.0, ranked 1/50.
They need near-full need-based aid: the family can pay $4,000 a year, possibly $20–25K. They must pick an **Early Decision II**
school by Dec 15, 2026. Today is Nov 28, 2026, so the Fall 2027 cycle is the current one. The question that matters most:
**what does each school say about which round (ED I / ED II / EA / RD) an aid-seeking international should use?**

## The rules that matter most
1. **Never invent a number or a quote.** Every number must come from a CDS file you fetched with `tools/fetch.py`. Every quote
   must be copied character-for-character from `tools/fetch.py` / `tools/cds.py` output for the URL you cite. A checker
   (`tools/check_batch.py`) re-finds each number inside the right CDS section and each quote inside the saved page. If it
   cannot, the school FAILS. Do not paraphrase inside a quote. Use `...` to join two exact pieces from the same page.
2. If something is missing, write `"NOT FOUND"` (you looked and could not find it), `"BLANK IN CDS"` (the CDS has the row
   but the school left it empty) or `"NOT REPORTED"`. Say why in the block's `note`. A short, honest record beats a full
   one with a guess in it.
3. If two official sources disagree, set the field to `"CONFLICT"`, quote both, and add a line to `flags`.
4. **Save after every school** with `tools/save_school.py` (see below). Never hold several schools in memory to save later.
   If you are stopped, only the school in progress is lost.
5. Do **not** run git. Do not edit any file except your own `batches/batch_XX.json` and your temporary record files.
   Use `/tmp/claude-0/-home-user-SAT-Project/59701d79-40f4-557a-a564-90bb79f29042/scratchpad/rec_<unitid>.json` for those.
7. **Never work around a site's blocking.** If a site returns 403 / Cloudflare to `tools/fetch.py` (which already tries a
   normal browser), do not spoof headers, use proxies, reader services or caches to get past it. Record what you could
   not read, try the Wayback Machine once, and move on. Search-result snippets are not quotable evidence.
6. Time box: roughly 12–20 tool calls per school. If a source is truly unreachable after trying the fallbacks below, record
   NOT FOUND with what you tried and move on. Finishing every school matters more than perfecting one.

## Tools (run from `/home/user/SAT-Project/college-research`)
```
python3 tools/fetch.py <unitid> "<url>"                 # saves page/PDF; prints keyword lines + relevant links
python3 tools/fetch.py <unitid> "<url>" --grep "early decision|ED II|need-aware"   # custom search of the page
python3 tools/fetch.py <unitid> "<url>" --all           # whole page text
python3 tools/fetch.py <unitid> "<url>" --browser       # render with Chromium (JS pages, 403s); tried automatically when curl fails
python3 tools/cds.py   <unitid> "<cds_url>"             # prints CDS sections C1, C21-C22, G1, H6-H7
python3 tools/cds.py   <unitid> "<cds_url>" --grep "nonresident|international"
python3 tools/save_school.py batches/batch_XX.json <record.json>   # upsert + check this school
python3 tools/check_batch.py batches/batch_XX.json      # check the whole batch
```
Use the **unitid** given in your assignment as the first argument every time; the cache is per unitid.
Use the WebSearch tool to find URLs (load it with ToolSearch `select:WebSearch` if it is not already available).
Do **not** use WebFetch for quotes or numbers: its output is a summary, not the page, and the checker cannot see it.

## Per-school procedure

### A. Common Data Set (most recent: 2025-26, else 2024-25, else the latest one that exists)
1. Search `"<school> common data set 2025-2026"`, or open the institutional research (IR) page. Fetch the PDF/XLSX URL.
2. Run `tools/cds.py`. Confirm the year from the header.
3. If the CDS is a Tableau/Box/Google viewer or a JavaScript page: try `--browser`; look for a direct download link on the IR
   page; try the Wayback Machine (`https://web.archive.org/web/2026/<pdf url>`); try a section-by-section HTML CDS (some
   schools publish C, G, H as separate pages or PDFs: fetch each one and list each URL in `cds.section_urls`; the checker
   reads `cds.url` plus every section URL, so record the numbers in the normal fields). If it is
   still unreadable, use the newest year you *can* read and say so in `cds.note`. If nothing is readable, `status:"UNREADABLE"`.
4. Record:
   * **C1**: total first-year applied / admitted; the **International** column of the residency table (applied, admitted,
     enrolled). Many schools leave the residency table blank: then `"BLANK IN CDS"`. If C1 gives only men/women rows and
     no total, add them, put the sum in `total_applied`/`total_admitted`, and list the parts as `total_applied_parts` /
     `total_admitted_parts` (lists of numbers exactly as they appear in C1). The checker verifies each part and the sum.
   * **C21/C22**: is there ED (Yes/No)? Is there an "Other early decision plan" closing date (that is ED II)? Number of ED
     applications and ED admits (these include ED I + ED II together). Is there EA, and is it restrictive?
   * **H6**: need-based available? non-need available? number of nonresident undergrads awarded aid, average award, total.
     H6 covers all undergraduates, not just first-years. Also note the H7 forms.
   * **G1**: tuition, required fees, food and housing (room and board). CDS 2025-26 lists **2026-27** costs; record which
     year in `g1.year_of_costs`. If the school only gives a comprehensive fee, put it in `tuition`, `0` in the others, and
     explain in `note`.
5. Compute (rounded to 4 decimals; the checker recomputes them): `intl_admit_rate`, `overall_admit_rate`, `ed_admit_rate`,
   `g1.coa` = tuition + fees + room_board, `g1.gap` = coa − h6.avg_award. Leave them `null` if an input is missing.

### B. The school's own pages (current Fall 2027 cycle)
Fetch, at minimum: the **international applicants** admissions page, the **international financial aid** page, and any
**international FAQ** / aid FAQ. Also the **application deadlines / dates** page. Search terms that find the key sentences:
`"<school> international students early decision financial aid"`, `"<school> need-aware international early decision"`,
`site:<domain> "early decision" international aid`. Use `--grep "early|round|ED|defer|binding|need"` on each page.

6. Need-blind or need-aware for internationals? Meets 100% of demonstrated need for internationals? Quote it.
7. **Any statement about which round aid-seeking internationals should use.** This is the most important field. Quote it word
   for word with its URL. Read the international admission page, the international aid page and the FAQs fully (`--all`)
   before deciding there is no statement. Typical statements:
   "we give extra consideration to aided internationals in ED"; "aided internationals are not considered in ED / are deferred
   to RD"; "financial aid policies are the same regardless of round"; "we recommend international students apply RD";
   "full need is guaranteed only for ED I/EA". Check whether the statement covers ED I, ED II or both.
8. ED II deadline and the financial-aid-form deadline for ED II applicants, for Fall 2027. Which aid forms: CSS Profile (and
   its CSS code), ISFAA, the school's own form, IDOC, certification of finances. If the page still shows last year's dates,
   use them and set `deadlines.cycle` to `"Fall 2026 (2027 dates not yet posted)"`.
9. Minimum family contribution for internationals, if stated (e.g. "at least $7,500 a year"). Quote it.

### Round-guidance categories (pick the one that fits best; explain in `summary`)
| category | use when the school says... |
|---|---|
| `FAVORS_ED_FOR_AIDED_INTL` | aided internationals get an advantage / extra consideration / preference if they apply ED |
| `ED_SMALL_EDGE_FOR_AIDED_INTL` | ED gives aided internationals a *small* or modest edge |
| `AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS` | full aid / meeting need is promised only in some rounds (say which in `rounds_covered`) |
| `AIDED_INTL_NOT_CONSIDERED_IN_ED` | aided internationals are deferred from ED to RD, or cannot be admitted in ED |
| `RECOMMENDS_RD` | it recommends that aided internationals apply RD |
| `FAVORS_EA_OR_RD` | it recommends EA (or EA/RD) for aided internationals |
| `ED_NO_ADVANTAGE` | applying ED does not help aided internationals (without saying aid is the same in every round) |
| `AID_SAME_ALL_ROUNDS` | aid / consideration is the same in every round |
| `NEUTRAL_NO_STATEMENT` | you read the pages and there is no statement about rounds for aided internationals |
| `CONFLICT` | official pages disagree: quote both |

Set `recommends_rd_over_ed2: true` when the school tells aided internationals to apply RD rather than ED (or ED II), or
says they are not considered / are disadvantaged in ED. The applicant specifically wants every such school listed.
`applies_to` (required): who the statement is about. One of `"aided internationals"` (internationals applying for aid),
`"all internationals"`, `"all aid applicants"` (not specific to internationals), `"all applicants"`. A general
statement such as "if you need to compare aid offers, consider EA" is still worth recording, but mark it
`"all aid applicants"`. The report ranks statements aimed at aided internationals above general ones.
`rounds_covered`: the rounds the statement names, e.g. `["ED I","ED II"]`, or `["ED (unspecified)"]`.
`ed2_specific`: true only if the statement mentions ED II itself.

## Record format (one JSON object per school)
```json
{
 "name": "Example College", "unitid": 123456, "state": "XX",
 "cds": {"year": "2025-26", "url": "https://.../CDS_2025-26.pdf", "status": "FOUND", "section_urls": [], "note": ""},
 "c1": {"total_applied": 9876, "total_admitted": 1234, "intl_applied": 2100, "intl_admitted": 150, "intl_enrolled": 60,
        "intl_admit_rate": 0.0714, "overall_admit_rate": 0.1249, "note": ""},
 "c21_c22": {"ed_offered": "YES", "ed2_offered": "YES", "ea_offered": "NO", "ea_restrictive": "N/A",
             "ed_applicants": 900, "ed_admits": 300, "ed_admit_rate": 0.3333, "note": "ED counts combine ED I + ED II"},
 "h6": {"need_based_available": true, "non_need_available": false, "aided_count": 120, "avg_award": 70000,
        "total_aid": 8400000, "h7_forms": ["CSS Profile", "ISFAA"], "note": ""},
 "g1": {"year_of_costs": "2026-27", "tuition": 70000, "fees": 500, "room_board": 18000, "coa": 88500, "gap": 18500, "note": ""},
 "policy": {"need_status": "need-aware", "meets_full_need_intl": "YES",
            "quotes": [{"text": "exact words from the page", "url": "https://..."}], "note": ""},
 "round_guidance": {"category": "AID_SAME_ALL_ROUNDS", "recommends_rd_over_ed2": false, "rounds_covered": ["ED I","ED II","RD"],
                    "ed2_specific": false, "quotes": [{"text": "exact words", "url": "https://..."}],
                    "summary": "One or two sentences in your own words."},
 "deadlines": {"cycle": "Fall 2027", "ed1": "November 15, 2026", "ed2": "January 1, 2027", "ea": "None", "rd": "January 15, 2027",
               "aid_deadline_ed2": "January 15, 2027", "aid_forms": ["CSS Profile", "Certification of Finances"],
               "css_code": "1234", "quotes": [{"text": "exact words stating the ED II deadline", "url": "https://..."}], "note": ""},
 "min_family_contribution": {"amount": "NOT STATED", "quotes": []},
 "sources_checked": ["every URL you opened"],
 "flags": []
}
```
Allowed values. `cds.status`: FOUND / PARTIAL / NOT FOUND / UNREADABLE. `policy.need_status`: need-blind / need-aware /
no need-based aid for internationals / NOT FOUND / CONFLICT. `policy.meets_full_need_intl`: YES / NO / PARTIAL /
NOT STATED / CONFLICT. Numbers are plain JSON numbers (no `$`, no commas). Rates are fractions (0.1249, not 12.49%).
If a deadline is given, `deadlines.quotes` must quote the line stating it.

## Finishing
Run `python3 tools/check_batch.py batches/batch_XX.json` and fix every FAIL. Then reply with a **short** report (under 250
words): how many schools PASS, any you could not finish and why, every school with a round statement (category + one
line), and any CONFLICT. The coordinator reads only that reply plus your JSON.
