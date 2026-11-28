# Step 1 — how the shortlist was built

Input: `us_institutions_all.csv`, 5,810 rows. 5,802 matched to IPEDS HD2024 by unitid; the other 8 have closed or merged.

## 1a. Hard filter → `step1_candidates.csv` (1,532 kept)

The filter uses each school's official IPEDS fields, not name guessing. Every input row and its reason are in
`step1_all_decisions.csv`. The script is `tools/step1_filter.py`.

| reason excluded | rows |
|---|---|
| 2-year or less (community/junior/trade) | 1,215 |
| for-profit | 1,153 |
| beauty/barber (input flag) | 976 |
| primarily associate-degree institution | 332 |
| graduate-only | 245 |
| Carnegie: faith-related 118, health professions 56, medical 12, associate 5, tribal 3 | 194 |
| branch campus (OPEID branch suffix ≠ 00) | 65 |
| online-only (IPEDS "all programs via distance ed" 22, name 8) | 30 |
| closed / inactive / not in IPEDS 2024 / not degree-granting | 44 |
| name: seminary 15, medical-only 8, nursing-only 1 | 24 |
| **kept** | **1,532** |

Two corrections were made after reading the output:
- IPEDS codes Spelman, Utah State, Weber State and others as "not primarily baccalaureate". So those schools are only
  dropped when Carnegie also puts them in an associate or mixed baccalaureate/associate class.
- Emory's Oxford College (a 2-year entry college into the Emory BA, with its own ED I/II) and Bard College at Simon's
  Rock are kept as exceptions. Yeshiva University is kept; the seminary name pattern had caught it.

## 1b. Evidence screen → `step1_shortlist.csv` (168)

Source for the screen: Jennie Kent & Jeff Levy, *Financial Aid for International Noncitizens, Class of 2026*
(August 2023). It is compiled from each school's **CDS 2022-23 H6** and covers 427 schools
(`sources/kent_levy_intl_aid_class2026.pdf`, matched to IPEDS in `sources/kent_levy_matched_to_ipeds.csv`).
This is the newest edition I could find. **It is two years old, so it is only used to screen. Step 2 re-reads every
school's current CDS.** "Aided" here means full-time internationals × % receiving aid, so it is an approximation of H6.

Shortlist rules (`tools/step1_narrow.py`):
- **Q1 (137 schools):** at least 10 internationals aided **and** the average award is at least 50% of cost of attendance.
- **Q2 (17 schools):** need-based or need-and-merit policy, at least 10 aided, and the average award is at least 40% of cost.
- **K (14 schools):** missing or blank in the sheet, but the school publicly states it meets full need, gives
  need-based aid, or offers a full scholarship to internationals: UChicago, Oberlin, Occidental, Babson, Sarah Lawrence,
  Soka, Wheaton (MA), Centre, Berea, Minerva, Kalamazoo, Emory-Oxford. Barnard (43%, policy cell blank) and NYU (36%,
  need-based, has ED II) were added by hand. **The K statements are provisional until Step 2 cites the school's own page.**

**Why there is a 50% line on top of your ≥10-aided rule:** applied alone, the ≥10-aided rule passes 320 schools.
Many of them give $5–20K to hundreds of internationals; Arizona State, for example, gave ~2,300 internationals about
$10K each. A family paying $4K (or even $25K) cannot close a $40K+ gap. Those 158 schools are not discarded. They are
in `step1_near_miss.csv` with their numbers, and any of them can be moved into Step 2.

Also excluded despite aid evidence, because they have no economics major: Harvey Mudd, Olin, and both St. John's
College campuses.

Not checked one by one in Step 1: the ~1,200 candidates that are missing from the sheet and have no known statement
(`step1_candidates_screened.csv`, reason "no evidence found"). Most are regional publics and small privates with very
few internationals.
