# US colleges: international financial aid and application rounds

Prepared November 28, 2026 for an aid-seeking international applicant (Uzbekistan, Fall 2027, Economics). Data files:
`international_aid_rounds.csv` (one row per school, every field and source URL) and `batches/batch_XX.json` (full records
with every quote).

## Read first
- **Top-5 ED II picks (section E):** 1 Macalester, 2 Rhodes, 3 Loyola Maryland (only after written confirmation),
  4 Union (only if the family can pay at least $7,500 a year), 5 University of Chicago (a long shot). If you weigh odds
  above prestige, the realistic alternatives are Grinnell, W&L, Bowdoin and Davidson.
- **Two deadlines within days that do not conflict with ED II:**
  - **Berea (Nov 30):** all admitted internationals receive 100% of tuition, housing, food and fees.
  - **Centre's Lincoln Scholars (Dec 1):** Centre's own "best path forward" for families who cannot pay about $25,000.
- **11 schools tell aided internationals to use RD, or bar or defer them from ED:** Carleton College, Centre College, Colorado College, Columbia University in the City of New York, Emory University, Emory University-Oxford College, Randolph-Macon College, Saint Anselm College, University of Miami, University of Richmond, Whitman College. Quotes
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
    saved page it cites. **All 168 records pass.** The checker's positive and negative controls pass and fail as
    expected (`tests/`).
  - **CDS status:** 120 read in full, 24 partially, 12
    unreadable, 11 not found, 1 not published.
  - **CDS years:** 128 are 2025-26 and 16 are 2024-25; the rest are other years. See section (D).
- **Step 3:** 5 independent verifiers re-opened the sources for **84 schools**: every school with a round
  statement, a random 20%+ sample, and every top-5 candidate.
  - **Results:** 34 confirmed, 45 corrected, 5 flagged.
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
- **Round statements:** 55 of 168 schools say something about rounds; 88 offer ED II.

## Schools that tell aided internationals to use RD (or not ED / ED II)

11 schools.

- **Carleton College** (RECOMMENDS_RD; about: aided internationals; rounds: ED I; ED II). Carleton traditionally asks internationals who need scholarships to use RD; only a few exceptionally qualified aided internationals are considered in ED and very few scholarships go out in ED. Statement says 'Early Decision' without naming fall vs winter.
  > "However, we have traditionally asked students applying for international scholarships to use our Regular Decision option to allow all applicants to be considered at one time for scholarship assistance."  
  > — https://www.carleton.edu/international/applying/
  > "During Early Decision a very limited number of full and partial international student scholarships will be awarded."  
  > — https://www.carleton.edu/international/applying/
  > "We may choose to admit a few exceptionally qualified international scholarship applicants for Early Decision. Our offer of admission is binding. You must withdraw all other applications when you accept our offer of admission. During Early Decision, we award a very limited number of international scholarships."  
  > — https://www.carleton.edu/admissions/apply/steps/international/
  > "We defer many highly-qualified candidates to Regular Decision."  
  > — https://www.carleton.edu/admissions/apply/steps/international/
- **Centre College** (FAVORS_EA_OR_RD; about: aided internationals; rounds: EA; RD). User note confirmed: Centre recommends EA or RD (not ED) to internationals needing significant aid, citing time to apply for scholarship programs such as Lincoln Scholars. Elsewhere Centre says it gives equal consideration to both ED plans.
  > "We recommend that international applicants who need significant financial aid should apply through our Early Action or Regular Decision application plans to allow appropriate time to apply separately for scholarship programs."  
  > — https://www.centre.edu/admission-aid/international-applicants/international-student-financial-aid
  > "Applicants may select any application plan (an early plan isn’t required) but all application materials must be submitted by December 1 to be eligible."  
  > — https://www.centre.edu/admission-aid/scholarships-fellowships/lincoln-scholars-program
  > "International students should be prepared to contribute approximately $25,000 per year toward the cost of attendance. If that is not possible, applying for the Lincoln Scholars Program is your best path forward."  
  > — https://www.centre.edu/admission-aid/international-applicants/international-student-financial-aid
- **Colorado College** (FAVORS_EA_OR_RD; about: all aid applicants; rounds: ED I; ED II). CC advises anyone worried about affordability to choose EA or RD rather than binding ED, though it releases aided ED admits whose award is inadequate. General to all aid applicants, not internationals specifically; the international page separately warns aided internationals are its most competitive group.
  > "If you or your family have concerns about affordability after reviewing these estimates or meeting with Student Financial Services, we recommend that you consider applying Early Action or Regular Action rather than the binding Early Decision route."  
  > — https://www.coloradocollege.edu/admission/for-students/admission-requirements/first-year-students/early.html
  > "Should you apply for financial aid and not be offered an award that makes attendance possible, you may decline the offer of admission and be released from the Early Decision commitment."  
  > — https://www.coloradocollege.edu/admission/for-students/admission-requirements/first-year-students/early.html
  > "Admission criteria are the same across all rounds. Admit rates vary because each round draws a different applicant pool."  
  > — https://www.coloradocollege.edu/admission/for-students/admission-requirements/first-year-students/early.html
- **Columbia University in the City of New York** (AIDED_INTL_NOT_CONSIDERED_IN_ED; about: aided internationals; rounds: ED I). Columbia says aid-seeking internationals may be deferred from ED to RD even if very competitive, so ED is a disadvantage for this group; aid amounts are the same in either round if admitted. Columbia has no ED II. Marked recommends_rd_over_ed2 because the school says aided internationals can be deferred out of ED, not because it states a direct 'apply RD' instruction.
  > "International students are welcome to apply Early Decision. However, even very competitive international candidates who are applying for financial aid and fall out of the “need-blind” category may be deferred to Regular Decision so the Committee on Admissions can review the entire global applicant pool."  
  > — https://undergrad.admissions.columbia.edu/node/1065
  > "The same financial aid is available to students whether they are admitted through our Early Decision or Regular Decision program."  
  > — https://undergrad.admissions.columbia.edu/early-decision
- **Emory University** (RECOMMENDS_RD; about: aided internationals; rounds: ED I; ED II). Emory's international aid page tells internationals who want need-based aid to apply Regular Decision, which effectively excludes ED I/ED II for aid seekers.
  > "To be considered for need-based financial aid, please apply under our Regular Decision plan."  
  > — https://studentaid.emory.edu/undergraduate/apply/new-students/international.html
  > "If your ability to enroll depends on receiving a specific amount of merit scholarships or need-based financial aid, we strongly encourage you to apply Regular Decision."  
  > — https://apply.emory.edu/apply/faqs
- **Emory University-Oxford College** (RECOMMENDS_RD; about: aided internationals; rounds: ED I; ED II). Emory's international aid page tells internationals to apply RD to be considered for need-based aid, and the FAQ strongly encourages RD if enrollment depends on aid. Applies to Emory College and Oxford (same application); ED II is not named explicitly.
  > "To be considered for need-based financial aid, please apply under our Regular Decision plan."  
  > — https://studentaid.emory.edu/undergraduate/apply/new-students/international.html
  > "If your ability to enroll depends on receiving a specific amount of merit scholarships or need-based financial aid, we strongly encourage you to apply Regular Decision."  
  > — https://apply.emory.edu/apply/faqs
- **Randolph-Macon College** (AIDED_INTL_NOT_CONSIDERED_IN_ED; about: all internationals; rounds: ED (unspecified)). RMC bars all international students from Early Decision; internationals choose Early Action or Regular Decision. No ED II exists.
  > "International students are not eligible to apply under our Early Decision application plan."  
  > — https://www.rmc.edu/admissions-and-aid/how-to-apply/international/
  > "This plan is not available to international students."  
  > — https://www.rmc.edu/admissions-and-aid/how-to-apply/
- **Saint Anselm College** (AIDED_INTL_NOT_CONSIDERED_IN_ED; about: aided internationals; rounds: ED (unspecified)). The 2026-27 catalog bars internationals who need aid from Early Decision; an older catalog edition also barred Early Action. Saint Anselm has no ED II in any case. Not a viable ED II choice.
  > "International applicants who need financial aid are not eligible to apply using the Early Decision plan."  
  > — https://catalog.anselm.edu/content.php?catoid=13&navoid=435
  > "International applicants who need financial aid are precluded from applying for the Early Action or Early Decision programs."  
  > — https://catalog.anselm.edu/content.php?catoid=8&navoid=280
- **University of Miami** (RECOMMENDS_RD; about: all aid applicants; rounds: ED I; ED II; EA; RD). Miami explicitly tells anyone whose decision depends on financial aid to apply EA (Nov) or RD rather than ED I/ED II; the advice is for all aid applicants, not specific to internationals, but internationals are need-aware.
  > "The biggest factor in whether you apply Early Decision II or Regular Decision is whether or not the decision depends on financial aid. If financial aid is not a factor, apply Early Decision II. If financial aid is a factor, apply Regular Decision."  
  > — https://news.miami.edu/admissions/stories/2026/07/should-you-apply-early-decision-i-or-early-action.html
  > "If financial aid is a factor in your college plans, apply Early Action."  
  > — https://news.miami.edu/admissions/stories/2026/07/should-you-apply-early-decision-i-or-early-action.html
  > "Students applying EDII are considered for merit scholarships."  
  > — https://admissions.miami.edu/undergraduate/application-process/options-and-deadlines/index.html
- **University of Richmond** (AIDED_INTL_NOT_CONSIDERED_IN_ED; about: aided internationals; rounds: ED I; ED II; EA; RD). For aid-seeking internationals only the most competitive ED applicants are admitted with aid; others are deferred to RD. The same page also says earlier application gives stronger chances for aid and encourages early plans, so the page is internally mixed; the specific ED statement is a disadvantage. Domestic ED page says ED does not disadvantage aid, but that is not about internationals.
  > "While the most competitive Early Decision applicants may be admitted and offered financial aid, other applicants may be deferred to Regular Decision to ensure that, if admitted, Richmond is able to meet 100% of demonstrated financial need."  
  > — https://admission.richmond.edu/process/international/
  > "Please note that the earlier you apply, the stronger your chances are of receiving need-based financial aid. We encourage you to consider our early admission plans for top consideration."  
  > — https://admission.richmond.edu/process/international/
- **Whitman College** (RECOMMENDS_RD; about: aided internationals; rounds: ED I; ED II; RD). User note confirmed: Whitman tells aid-seeking internationals to apply Regular Decision and warns that ED applications may be deferred to RD to be read with the whole international pool. ED I/ED II are not distinguished.
  > "International students seeking financial aid are encouraged to apply for Regular Decision."  
  > — https://www.whitman.edu/admission-and-aid/financial-aid-and-costs/international-and-daca-students
  > "it is possible that your application will be deferred to Regular Decision for consideration with the entire international applicant pool."  
  > — https://www.whitman.edu/admission-and-aid/applying-to-whitman/early-decision

## (A) Schools that favor ED / ED II for aided internationals

9 schools.

| School | Intl admit rate | Intl aided (H6) | Avg H6 award | COA (tuition+fees+R&B) | Gap | ED II? | ED II deadline |
|---|---|---|---|---|---|---|---|
| Augustana College | 50.7% | 506 | $39,902 | $66,208 | $26,306 | NO | — |
| Lewis & Clark College | 22.1% | 126 | $53,236 | $87,983 | $34,747 | YES | January 15 |
| Loyola University Maryland | 27.0% | 79 | $54,967 | $81,440 | $26,473 | YES | January 15 |
| Macalester College | — | 287 | $59,839 | $87,338 | $27,499 | YES | January 1, 2027 |
| Occidental College | 16.2% | 51 | $36,111 | $92,125 | $56,014 | YES | January 10 |
| Rhodes College | 12.0% | 154 | $51,370 | $76,256 | $24,886 | YES | January 15 |
| The College of Wooster | 26.0% | 181 | $43,844 | $82,340 | $38,496 | YES | January 15, 2027 |
| Union College | 16.4% | 206 | $57,884 | $89,316 | $31,432 | YES | January 15 |
| University of Denver | 62.8% | 160 | $51,838 | $84,119 | $32,281 | YES | Jan. 15 |

**Augustana College** — `FAVORS_ED_FOR_AIDED_INTL` (about: all internationals), rounds: ED I; need: need-aware, meets full need: NOT STATED. On the international procedure page ED (Nov. 1, only ED plan) carries priority scholarship consideration and a $35,500 minimum scholarship; EA is recommended for everyone else. No ED II exists.
  > "Priority scholarship consideration and minimum scholarship of $35,500 annually for campus residents with a full meal plan"  
  > — https://www.augustana.edu/admissions/apply/international/procedure
  > "Our recommended pathway for all non-Early Decision applicants"  
  > — https://www.augustana.edu/admissions/apply/international/procedure

**Lewis & Clark College** — `AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS` (about: all aid applicants), rounds: ED I; ED II; need: NOT FOUND, meets full need: PARTIAL. L&C promises ED 1 and ED 2 admits 100% of demonstrated need (computed from the FAFSA) plus a $35,000 minimum merit scholarship. No page extends this to internationals: the admissions FAQ that repeats it says it 'mainly applies to first-year students applying as U.S. citizens', and the international admissions page lists only one Early Decision round (Nov 1) with international aid deadlines only for ED/EA (Nov 1) and RD (Jan 15). Treat the guarantee as unconfirmed for internationals and ED 2 as unconfirmed for internationals; ask admissions in writing.
  > "For Early Decision applicants, we guarantee that your financial aid offer will meet 100% of your demonstrated financial need"  
  > — https://college.lclark.edu/offices/admissions/apply/early-decision-benefits/
  > "In other words, applying Early Decision guarantees you will receive our strongest financial aid offer."  
  > — https://college.lclark.edu/offices/admissions/apply/early-decision-benefits/
  > "While much of this information may apply to transfer students and international students, this FAQ mainly applies to first-year students applying as U.S. citizens."  
  > — https://college.lclark.edu/offices/admissions/apply/FAQs/
  > "If admitted under Early Decision, you will receive a guaranteed minimum $35,000/year scholarship, 100% of your demonstrated financial need met (using the FAFSA)"  
  > — https://college.lclark.edu/offices/admissions/apply/FAQs/

**Loyola University Maryland** — `AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS` (about: all internationals), rounds: ED I; ED II; need: need-aware, meets full need: PARTIAL. Full-need (toward direct costs) commitment plus a $40,000/yr scholarship floor applies to ED I and ED II admits, explicitly including international CSS Profile filers; it is a feature of ED only. ED and international applicants are also reviewed need-aware.
  > "Beginning with students entering Loyola in Fall 2027, Loyola will meet 100% of demonstrated financial need for students admitted through Early Decision I or Early Decision II who submit the FAFSA (or CSS Profile for international students) and all required financial aid materials by the published deadlines."  
  > — https://www.loyola.edu/admission/undergraduate/application-process/first-year/early-decision/
  > "Regardless of demonstrated financial need, every student admitted through Early Decision I or Early Decision II will receive at least $40,000 annually in scholarships and grants."  
  > — https://www.loyola.edu/admission/undergraduate/application-process/first-year/early-decision/
  > "Yes. International students are welcome to apply through Early Decision I or Early Decision II. International applicants seeking financial aid must submit the CSS Profile by the financial aid application deadline for their chosen Early Decision plan."  
  > — https://www.loyola.edu/admission/undergraduate/application-process/first-year/early-decision/
  > "Students who are deferred or waitlisted during Early Decision and later admitted are not eligible for the Early Decision Commitment, including the commitment to meet 100% of demonstrated financial need."  
  > — https://www.loyola.edu/admission/undergraduate/application-process/first-year/early-decision/
  > "Direct charges include the published annual tuition and food and housing costs."  
  > — https://www.loyola.edu/admission/undergraduate/application-process/first-year/early-decision/

**Macalester College** — `ED_SMALL_EDGE_FOR_AIDED_INTL` (about: aided internationals), rounds: ED I; ED II; need: need-aware, meets full need: YES. User note confirmed: Macalester's international FAQ says it has given extra consideration to internationals needing significant aid who apply ED, a small edge. It says 'an Early Decision round' without naming ED I or ED II.
  > "In recent years, Macalester has given extra consideration to international students needing significant financial aid who apply in an Early Decision round. While competition for admission remains quite high, Early Decision can provide a small edge."  
  > — https://www.macalester.edu/admissions/international/faq/
  > "acceptance rates for international students tend to be a bit higher in the binding early decision rounds due to the relatively small size of the ED pool and the knowledge that Macalester is a first-choice school."  
  > — https://www.macalester.edu/admissions/international/faq/

**Occidental College** — `FAVORS_ED_FOR_AIDED_INTL` (about: all aid applicants), rounds: ED I; ED II; need: need-aware, meets full need: NO. Occidental gives every ED I and ED II admit a guaranteed Commitment Scholarship of at least $20,000 a year (new minimum from Fall 2027 entry), available only in the ED rounds, and says ED interest 'can strengthen your application'; the first-year page adds that EA/RD give flexibility to compare offers and that every round gets 'the same level of care'. No citizenship limit is stated on the scholarship. For an international, whose need is not guaranteed to be met and for whom need-based aid goes to only a handful, the $20K floor is a real ED-only aid advantage; for a high-need applicant it is the minimum institutional award, not an addition to need-based aid.
  > "But if you’re still exploring your options or need to compare financial aid offers, Early Action and Regular Decision offer more flexibility. Either way, you’ll be considered for admission and financial aid with the same level of care and attention."  
  > — https://www.oxy.edu/admission-aid/first-year
  > "All students admitted through Early Decision I or Early Decision II will receive the Occidental Commitment Scholarship—a guaranteed minimum $20,000 annual scholarship, renewable for a total of four years ($80,000 total)."  
  > — https://www.oxy.edu/admission-aid/affordability/scholarship
  > "Unfortunately, only applicants admitted in the Early Decision rounds will qualify for the Commitment Scholarship."  
  > — https://www.oxy.edu/admission-aid/affordability/scholarship
  > "The Commitment Scholarship is the minimum amount you would receive in institutional funds."  
  > — https://www.oxy.edu/admission-aid/affordability/scholarship

**Rhodes College** — `FAVORS_ED_FOR_AIDED_INTL` (about: all applicants), rounds: ED I; ED II; need: need-aware, meets full need: YES. Rhodes gives all ED applicants priority consideration for admission, scholarships and aid, plus a $3,000 ED grant. Stated for all applicants, not just aided internationals; the international page says aided internationals face a need-aware, very competitive process.
  > "Early Decision applicants will have priority consideration for admission, scholarships, and financial aid."  
  > — https://www.rhodes.edu/admission-aid/apply-rhodes/early-decision
  > "Rhodes offers an additional $3,000 Early Decision Grant to admitted ED students."  
  > — https://www.rhodes.edu/admission-aid/apply-rhodes/early-decision

**The College of Wooster** — `FAVORS_ED_FOR_AIDED_INTL` (about: aided internationals), rounds: ED I; EA; ED II; need: need-aware, meets full need: PARTIAL. Wooster says international applicants who show strong affinity and apply in an earlier round are considered for the maximum scholarship; it does not name ED II specifically. Binding ED also releases you only if aid is insufficient for domestic FAFSA filers.
  > "Applicants who indicate strong affinity and complete the application process in an earlier round will be considered for the maximum amount of scholarships."  
  > — https://wooster.edu/admissions/international/financial-aid-for-international-students/
  > "International Early Decision applicants will be considered for the Wooster International Scholarship and are also eligible to apply for select interest-based scholarships."  
  > — https://wooster.edu/apply/early-decision/

**Union College** — `FAVORS_ED_FOR_AIDED_INTL` (about: all internationals), rounds: ED I; ED II; need: need-aware, meets full need: NOT STATED. User note confirmed: Union gives preference in admission, scholarships and need-based aid to internationals who apply in a binding ED round and strongly encourages ED. Statement says 'one of our binding Early Decision rounds' so it covers ED I and ED II without naming ED II.
  > "Preference for admission, scholarships and need-based financial aid is given to international students who apply in one of our binding Early Decision rounds, so international students who know Union is their first choice are strongly encouraged to apply Early Decision."  
  > — https://www.union.edu/admissions/apply/international

**University of Denver** — `ED_SMALL_EDGE_FOR_AIDED_INTL` (about: all internationals), rounds: ED I; ED II; need: no need-based aid for internationals, meets full need: NO. ED's financial incentives (extra $5,000 merit; full need met for top performers) reach internationals only as the merit piece; internationals get no need-based aid in any round, so ED gives an aid-seeking international nothing for need.
  > "Athletes receiving athletic aid as well as music majors are welcome to apply Early Decision but are not eligible for the financial incentives. International students are eligible for the additional merit aid but not for need-based aid."  
  > — https://www.du.edu/admission-aid/undergraduate/how-to-apply
  > "Students admitted during Early Decision rounds of admission receive an additional $5,000 merit aid award, and top academic performers will have their full demonstrated financial need met. Early Decision applicants enjoy stronger consideration for admission, and benefit from earlier admission and financial aid notifications."  
  > — https://www.du.edu/admission-aid/undergraduate/how-to-apply


## (B) Schools that favor RD / EA, or say ED does not help aided internationals

15 schools.

| School | Intl admit rate | Intl aided (H6) | Avg H6 award | COA (tuition+fees+R&B) | Gap | ED II? | ED II deadline |
|---|---|---|---|---|---|---|---|
| Bard College | — | 211 | $58,322 | $83,542 | $25,220 | YES | January 15 (international page); January 1 on aid page for international regular decision |
| Carleton College | 4.0% | 63 | $81,596 | $94,986 | $13,390 | YES | January 15, 2027 |
| Centre College | — | NOT FOUND | NOT FOUND | — | — | YES | January 15 |
| Colorado College | 6.9% | 73 | $52,713 | $93,590 | $40,877 | YES | January 15 |
| Columbia University in the City of New York | 2.6% | 248 | $92,699 | $96,610 | $3,911 | NO | — |
| Earlham College | 39.9% | 120 | $42,042 | $73,526 | $31,484 | NO | — |
| Elon University | 63.9% | BLANK IN CDS | BLANK IN CDS | $68,495 | — | YES | January 15 |
| Emory University | 6.3% | 101 | $62,950 | $93,854 | $30,904 | YES | January 1 |
| Emory University-Oxford College | 6.3% | 101 | $62,950 | $93,854 | $30,904 | YES | January 1, 2027 |
| Randolph-Macon College | 53.6% | 16 | $32,525 | $65,930 | $33,405 | NO | — |
| Saint Anselm College | — | NOT FOUND | NOT FOUND | — | — | NO | — |
| University of Miami | — | NOT FOUND | NOT FOUND | — | — | YES | January 5, 2027 |
| University of Richmond | 6.8% | 187 | $67,911 | $89,540 | $21,629 | YES | January 1, 2027 |
| Wesleyan University | 4.9% | 91 | $96,349 | $93,796 | $-2,553 | YES | January 1, 2027 |
| Whitman College | 7.8% | 201 | $51,730 | — | — | YES | January 5 |

**Bard College** — `AID_GUARANTEE_ONLY_IN_CERTAIN_ROUNDS` (about: all applicants), rounds: ED I; Immediate Decision Plan; EA; need: need-aware, meets full need: PARTIAL. User note confirmed: full need is guaranteed only for ED I, the Immediate Decision Plan and EA; ED II and RD have no guarantee. ED II is therefore a risky round for an aid-dependent applicant (binding, no full-need promise). ED I (Nov 1, 2026) has already passed.
  > "Bard guarantees to meet full demonstrated financial need for all students admitted via the Early Decision I, the Immediate Decision Plan or the Early Action application rounds, regardless of citizenship."  
  > — https://www.bard.edu/sfs/international
  > "Bard does not guarantee to meet full demonstrated need for students admitted via the ED II or Regular Decision rounds."  
  > — https://www.bard.edu/sfs/international

**Carleton College** — `RECOMMENDS_RD` (about: aided internationals), rounds: ED I; ED II; need: NOT FOUND, meets full need: YES. Carleton traditionally asks internationals who need scholarships to use RD; only a few exceptionally qualified aided internationals are considered in ED and very few scholarships go out in ED. Statement says 'Early Decision' without naming fall vs winter.
  > "However, we have traditionally asked students applying for international scholarships to use our Regular Decision option to allow all applicants to be considered at one time for scholarship assistance."  
  > — https://www.carleton.edu/international/applying/
  > "During Early Decision a very limited number of full and partial international student scholarships will be awarded."  
  > — https://www.carleton.edu/international/applying/
  > "We may choose to admit a few exceptionally qualified international scholarship applicants for Early Decision. Our offer of admission is binding. You must withdraw all other applications when you accept our offer of admission. During Early Decision, we award a very limited number of international scholarships."  
  > — https://www.carleton.edu/admissions/apply/steps/international/
  > "We defer many highly-qualified candidates to Regular Decision."  
  > — https://www.carleton.edu/admissions/apply/steps/international/

**Centre College** — `FAVORS_EA_OR_RD` (about: aided internationals), rounds: EA; RD; need: NOT FOUND, meets full need: NOT STATED. User note confirmed: Centre recommends EA or RD (not ED) to internationals needing significant aid, citing time to apply for scholarship programs such as Lincoln Scholars. Elsewhere Centre says it gives equal consideration to both ED plans.
  > "We recommend that international applicants who need significant financial aid should apply through our Early Action or Regular Decision application plans to allow appropriate time to apply separately for scholarship programs."  
  > — https://www.centre.edu/admission-aid/international-applicants/international-student-financial-aid
  > "Applicants may select any application plan (an early plan isn’t required) but all application materials must be submitted by December 1 to be eligible."  
  > — https://www.centre.edu/admission-aid/scholarships-fellowships/lincoln-scholars-program
  > "International students should be prepared to contribute approximately $25,000 per year toward the cost of attendance. If that is not possible, applying for the Lincoln Scholars Program is your best path forward."  
  > — https://www.centre.edu/admission-aid/international-applicants/international-student-financial-aid

**Colorado College** — `FAVORS_EA_OR_RD` (about: all aid applicants), rounds: ED I; ED II; need: NOT FOUND, meets full need: YES. CC advises anyone worried about affordability to choose EA or RD rather than binding ED, though it releases aided ED admits whose award is inadequate. General to all aid applicants, not internationals specifically; the international page separately warns aided internationals are its most competitive group.
  > "If you or your family have concerns about affordability after reviewing these estimates or meeting with Student Financial Services, we recommend that you consider applying Early Action or Regular Action rather than the binding Early Decision route."  
  > — https://www.coloradocollege.edu/admission/for-students/admission-requirements/first-year-students/early.html
  > "Should you apply for financial aid and not be offered an award that makes attendance possible, you may decline the offer of admission and be released from the Early Decision commitment."  
  > — https://www.coloradocollege.edu/admission/for-students/admission-requirements/first-year-students/early.html
  > "Admission criteria are the same across all rounds. Admit rates vary because each round draws a different applicant pool."  
  > — https://www.coloradocollege.edu/admission/for-students/admission-requirements/first-year-students/early.html

**Columbia University in the City of New York** — `AIDED_INTL_NOT_CONSIDERED_IN_ED` (about: aided internationals), rounds: ED I; need: need-aware, meets full need: YES. Columbia says aid-seeking internationals may be deferred from ED to RD even if very competitive, so ED is a disadvantage for this group; aid amounts are the same in either round if admitted. Columbia has no ED II. Marked recommends_rd_over_ed2 because the school says aided internationals can be deferred out of ED, not because it states a direct 'apply RD' instruction.
  > "International students are welcome to apply Early Decision. However, even very competitive international candidates who are applying for financial aid and fall out of the “need-blind” category may be deferred to Regular Decision so the Committee on Admissions can review the entire global applicant pool."  
  > — https://undergrad.admissions.columbia.edu/node/1065
  > "The same financial aid is available to students whether they are admitted through our Early Decision or Regular Decision program."  
  > — https://undergrad.admissions.columbia.edu/early-decision

**Earlham College** — `FAVORS_EA_OR_RD` (about: all aid applicants), rounds: ED (unspecified); EA; need: need-aware, meets full need: NO. Earlham's ED page (not international-specific) says ED is not right if you need to compare aid offers and points those students to non-binding EA. There is no ED II at all; ED is Nov 1/Nov 15 only.
  > "It’s not the right fit if you’ll need to compare financial aid offers from several colleges — in that case, Early Action keeps you eligible for most Earlham scholarships without the binding commitment."  
  > — https://earlham.edu/admissions/how-to-apply/undergraduate-admissions/early-decision/

**Elon University** — `FAVORS_EA_OR_RD` (about: all aid applicants), rounds: ED I; need: no need-based aid for internationals, meets full need: NO. General (not international-specific) note about Honors/Fellows merit decisions arriving after the ED enrollment date; Elon gives internationals no need-based aid at all, so it is moot for need but relevant if you need award information before committing.
  > "Students who need scholarship information prior to making their enrollment commitment should not apply Early Decision."  
  > — https://www.elon.edu/u/admissions/undergraduate/financial-aid/fellows-and-scholars-programs/
  > "Note: Decisions for the Honors and Fellows programs will not be available until after January 10, which is the enrollment commitment date for Early Decision applicants."  
  > — https://www.elon.edu/u/admissions/undergraduate/financial-aid/fellows-and-scholars-programs/
  > "A $3,000 Elon Experiences grant"  
  > — https://www.elon.edu/u/admissions/undergraduate/apply/dates-and-deadlines/

**Emory University** — `RECOMMENDS_RD` (about: aided internationals), rounds: ED I; ED II; need: need-aware, meets full need: NOT STATED. Emory's international aid page tells internationals who want need-based aid to apply Regular Decision, which effectively excludes ED I/ED II for aid seekers.
  > "To be considered for need-based financial aid, please apply under our Regular Decision plan."  
  > — https://studentaid.emory.edu/undergraduate/apply/new-students/international.html
  > "If your ability to enroll depends on receiving a specific amount of merit scholarships or need-based financial aid, we strongly encourage you to apply Regular Decision."  
  > — https://apply.emory.edu/apply/faqs

**Emory University-Oxford College** — `RECOMMENDS_RD` (about: aided internationals), rounds: ED I; ED II; need: NOT FOUND, meets full need: NOT STATED. Emory's international aid page tells internationals to apply RD to be considered for need-based aid, and the FAQ strongly encourages RD if enrollment depends on aid. Applies to Emory College and Oxford (same application); ED II is not named explicitly.
  > "To be considered for need-based financial aid, please apply under our Regular Decision plan."  
  > — https://studentaid.emory.edu/undergraduate/apply/new-students/international.html
  > "If your ability to enroll depends on receiving a specific amount of merit scholarships or need-based financial aid, we strongly encourage you to apply Regular Decision."  
  > — https://apply.emory.edu/apply/faqs

**Randolph-Macon College** — `AIDED_INTL_NOT_CONSIDERED_IN_ED` (about: all internationals), rounds: ED (unspecified); need: NOT FOUND, meets full need: NO. RMC bars all international students from Early Decision; internationals choose Early Action or Regular Decision. No ED II exists.
  > "International students are not eligible to apply under our Early Decision application plan."  
  > — https://www.rmc.edu/admissions-and-aid/how-to-apply/international/
  > "This plan is not available to international students."  
  > — https://www.rmc.edu/admissions-and-aid/how-to-apply/

**Saint Anselm College** — `AIDED_INTL_NOT_CONSIDERED_IN_ED` (about: aided internationals), rounds: ED (unspecified); need: NOT FOUND, meets full need: NO. The 2026-27 catalog bars internationals who need aid from Early Decision; an older catalog edition also barred Early Action. Saint Anselm has no ED II in any case. Not a viable ED II choice.
  > "International applicants who need financial aid are not eligible to apply using the Early Decision plan."  
  > — https://catalog.anselm.edu/content.php?catoid=13&navoid=435
  > "International applicants who need financial aid are precluded from applying for the Early Action or Early Decision programs."  
  > — https://catalog.anselm.edu/content.php?catoid=8&navoid=280

**University of Miami** — `RECOMMENDS_RD` (about: all aid applicants), rounds: ED I; ED II; EA; RD; need: need-aware, meets full need: NOT STATED. Miami explicitly tells anyone whose decision depends on financial aid to apply EA (Nov) or RD rather than ED I/ED II; the advice is for all aid applicants, not specific to internationals, but internationals are need-aware.
  > "The biggest factor in whether you apply Early Decision II or Regular Decision is whether or not the decision depends on financial aid. If financial aid is not a factor, apply Early Decision II. If financial aid is a factor, apply Regular Decision."  
  > — https://news.miami.edu/admissions/stories/2026/07/should-you-apply-early-decision-i-or-early-action.html
  > "If financial aid is a factor in your college plans, apply Early Action."  
  > — https://news.miami.edu/admissions/stories/2026/07/should-you-apply-early-decision-i-or-early-action.html
  > "Students applying EDII are considered for merit scholarships."  
  > — https://admissions.miami.edu/undergraduate/application-process/options-and-deadlines/index.html

**University of Richmond** — `AIDED_INTL_NOT_CONSIDERED_IN_ED` (about: aided internationals), rounds: ED I; ED II; EA; RD; need: need-aware, meets full need: YES. For aid-seeking internationals only the most competitive ED applicants are admitted with aid; others are deferred to RD. The same page also says earlier application gives stronger chances for aid and encourages early plans, so the page is internally mixed; the specific ED statement is a disadvantage. Domestic ED page says ED does not disadvantage aid, but that is not about internationals.
  > "While the most competitive Early Decision applicants may be admitted and offered financial aid, other applicants may be deferred to Regular Decision to ensure that, if admitted, Richmond is able to meet 100% of demonstrated financial need."  
  > — https://admission.richmond.edu/process/international/
  > "Please note that the earlier you apply, the stronger your chances are of receiving need-based financial aid. We encourage you to consider our early admission plans for top consideration."  
  > — https://admission.richmond.edu/process/international/

**Wesleyan University** — `ED_NO_ADVANTAGE` (about: aided internationals), rounds: ED I; ED II; RD; need: NOT FOUND, meets full need: YES. Current pages say aid-seeking internationals ARE considered in ED, but that most offers to this group come through RD. No ED advantage is claimed. The user's note (aided internationals deferred from ED to RD, pages conflict) was NOT confirmed: no currently fetched page says aided internationals are deferred or barred from ED. A web-search summary suggested an older page (international_students/early_decision.html) said so, but that URL now 404s and Wayback was unreachable, so it could not be quoted.
  > "International citizens are welcome to apply through our Early Decision rounds."  
  > — https://www.wesleyan.edu/admission/undergraduate-admission/first-year.html
  > "While most admission offers made to international students applying for financial aid are through Regular Decision, we will also consider aid-seeking international students through Early Decision."  
  > — https://www.wesleyan.edu/admission/undergraduate-admission/first-year.html
  > "While most admission offers made to international students applying for financial aid are through Regular Decision, we will also consider aid-seeking international students through Early Decision."  
  > — https://wesleyan.edu/admission/undergraduate-admission/international/index.html

**Whitman College** — `RECOMMENDS_RD` (about: aided internationals), rounds: ED I; ED II; RD; need: need-aware, meets full need: YES. User note confirmed: Whitman tells aid-seeking internationals to apply Regular Decision and warns that ED applications may be deferred to RD to be read with the whole international pool. ED I/ED II are not distinguished.
  > "International students seeking financial aid are encouraged to apply for Regular Decision."  
  > — https://www.whitman.edu/admission-and-aid/financial-aid-and-costs/international-and-daca-students
  > "it is possible that your application will be deferred to Regular Decision for consideration with the entire international applicant pool."  
  > — https://www.whitman.edu/admission-and-aid/applying-to-whitman/early-decision


## (B2) Schools whose own pages conflict

0 schools.

| School | Intl admit rate | Intl aided (H6) | Avg H6 award | COA (tuition+fees+R&B) | Gap | ED II? | ED II deadline |
|---|---|---|---|---|---|---|---|


## (C) Schools that are neutral or say nothing

143 schools. "Same" = the school says aid is the same in every round.

| School | Stance | H6 aided | H6 avg award | Gap | Need policy | Full need? | ED II? |
|---|---|---|---|---|---|---|---|
| Wellesley College | no statement | 71 | $94,053 | — | NOT FOUND | NOT STATED | yes |
| Haverford College | no statement | 55 | $92,126 | $4,221 | NOT FOUND | NOT STATED | yes |
| Washington and Lee University | same in all rounds | 160 | $90,617 | $4,818 | need-blind | YES | yes |
| Smith College | no statement | 155 | $89,103 | $6,185 | NOT FOUND | YES | yes |
| Vassar College | no statement | 57 | $88,709 | $8,251 | need-aware | YES | yes |
| Cornell University | no statement | 318 | $88,263 | $8,055 | need-aware | YES | no |
| Duke University | same in all rounds | 215 | $87,841 | $8,756 | need-aware | YES | no |
| Dartmouth College | same in all rounds | 483 | $87,562 | $4,883 | need-blind | YES | no |
| Swarthmore College | no statement | 75 | $87,434 | $3,258 | need-aware | YES | yes |
| Colgate University | same in all rounds | 119 | $86,649 | $5,443 | need-aware | YES | yes |
| California Institute of Technology | same in all rounds | 59 | $85,696 | $8,129 | need-aware | YES | no |
| Stanford University | no statement | 260 | $85,424 | $6,094 | need-aware | YES | no |
| Bates College | same in all rounds | 106 | $84,952 | $10,083 | need-aware | YES | yes |
| Bowdoin College | no statement | 102 | $84,882 | $6,418 | need-blind | YES | yes |
| Amherst College | no statement | 204 | $84,590 | — | need-blind | YES | no |
| Yale University | no statement | 459 | $84,185 | — | need-blind | YES | no |
| Tufts University | same in all rounds | 214 | $83,901 | $13,251 | NOT FOUND | YES | yes |
| Middlebury College | no statement | 198 | $83,697 | $7,059 | need-aware | YES | yes |
| Harvard University | same in all rounds | 805 | $83,013 | — | need-blind | YES | no |
| Massachusetts Institute of Technology | no statement | 411 | $81,991 | $7,343 | need-blind | YES | no |
| Pitzer College | no statement | 46 | $81,824 | $8,894 | NOT FOUND | PARTIAL | yes |
| Skidmore College | no statement | 97 | $81,400 | $8,000 | NOT FOUND | YES | yes |
| University of Pennsylvania | no statement | 448 | $80,607 | $13,975 | need-aware | YES | no |
| Barnard College | same in all rounds | 31 | $80,574 | $18,276 | need-aware | YES | no |
| Vanderbilt University | same in all rounds | 266 | $79,879 | $17,017 | need-aware | YES | yes |
| Rice University | no statement | 164 | $79,444 | $13,240 | need-aware | NOT STATED | yes |
| Princeton University | no statement | 551 | $75,600 | — | need-blind | YES | no |
| Georgetown University | no statement | 48 | $75,050 | $21,862 | NOT FOUND | NO | no |
| University of Chicago | no statement | 269 | $74,765 | $25,324 | NOT FOUND | YES | yes |
| Hamilton College | same in all rounds | 71 | $74,400 | $20,850 | need-aware | YES | yes |
| Northwestern University | same in all rounds | 297 | $74,186 | $21,817 | need-aware | YES | no |
| Pomona College | no statement | NOT REPORTED | $74,000 | $21,670 | need-aware | YES | yes |
| Kenyon College | same in all rounds | 149 | $73,082 | — | NOT FOUND | NOT STATED | yes |
| Bryn Mawr College | no statement | 99 | $72,352 | — | need-aware | YES | yes |
| Claremont McKenna College | no statement | 50 | $72,273 | $26,717 | need-aware | YES | yes |
| Providence College | same in all rounds | 83 | $72,095 | — | need-aware | NO | yes |
| Bucknell University | no statement | 130 | $71,387 | $20,493 | need-aware | NOT STATED | yes |
| Washington University in St Louis | same in all rounds | 30 | $71,003 | $25,991 | need-aware | YES | yes |
| Bennington College | same in all rounds | 87 | $70,598 | $22,902 | need-aware | NO | yes |
| Trinity College | no statement | 295 | $70,437 | $26,043 | need-aware | YES | yes |
| Connecticut College | same in all rounds | 111 | $69,638 | — | NOT FOUND | YES | yes |
| University of Notre Dame | no statement | 363 | $68,653 | $20,133 | need-blind | YES | no |
| Villanova University | no statement | 82 | $67,815 | $25,553 | need-aware | NO | yes |
| Reed College | same in all rounds | 71 | $65,475 | $27,265 | need-aware | YES | yes |
| Lafayette College | no statement | 111 | $64,791 | $27,701 | need-aware | YES | yes |
| The University of the South | same in all rounds | 57 | $63,559 | $14,121 | NOT FOUND | NOT STATED | yes |
| Gettysburg College | no statement | 345 | $61,565 | $27,505 | NOT FOUND | PARTIAL | yes |
| Furman University | same in all rounds | 140 | $61,462 | $19,814 | no need-based aid for internationals | NO | yes |
| Scripps College | no statement | 15 | $60,832 | $30,356 | need-aware | NOT STATED | yes |
| Davidson College | no statement | 201 | $60,298 | $32,472 | need-aware | YES | yes |
| Hobart William Smith Colleges | no statement | 104 | $60,266 | — | need-aware | NOT STATED | yes |
| University of Portland | no statement | 78 | $59,163 | $22,112 | NOT FOUND | NO | no |
| Brandeis University | no statement | 146 | $57,906 | $36,482 | NOT FOUND | NOT STATED | yes |
| Texas Christian University | no statement | 419 | $57,638 | $27,752 | NOT FOUND | NO | yes |
| Fairfield University | no statement | 97 | $56,866 | $24,734 | NOT FOUND | NOT STATED | yes |
| Grinnell College | same in all rounds | 243 | $56,853 | $32,841 | need-aware | YES | yes |
| Boston University | no statement | 231 | $56,639 | $34,703 | no need-based aid for internationals | NO | yes |
| Franklin and Marshall College | same in all rounds | 276 | $56,601 | $33,529 | need-aware | YES | yes |
| Santa Clara University | no statement | 57 | $55,941 | $31,029 | no need-based aid for internationals | NO | yes |
| Mount Holyoke College | no statement | 246 | $54,530 | $33,863 | NOT FOUND | YES | yes |
| Wheaton College (Massachusetts) | no statement | 68 | $54,073 | $31,527 | NOT FOUND | NO | yes |
| Dickinson College | no statement | 268 | $53,650 | $32,805 | need-aware | NO | yes |
| Ithaca College | no statement | 96 | $53,020 | $23,565 | NOT FOUND | NOT STATED | no |
| Westmont College | no statement | 23 | $52,980 | $23,320 | NOT FOUND | NOT STATED | no |
| Denison University | no statement | 400 | $51,633 | $36,767 | need-aware | YES | yes |
| Oberlin College | no statement | 292 | $51,631 | $39,927 | need-aware | YES | yes |
| Saint Mary's College of California | no statement | 64 | $51,482 | $23,921 | NOT FOUND | NOT STATED | no |
| St Lawrence University | same in all rounds | 191 | $51,198 | $36,767 | NOT FOUND | NO | yes |
| Goucher College | no statement | 88 | $50,411 | $25,539 | NOT FOUND | NOT STATED | no |
| Sarah Lawrence College | no statement | 69 | $50,153 | $43,863 | NOT FOUND | NO | yes |
| Yeshiva University | no statement | 172 | $50,050 | — | NOT FOUND | NOT STATED | no |
| Beloit College | same in all rounds | 123 | $49,714 | $27,818 | need-aware | NO | no |
| Tulane University of Louisiana | no statement | 74 | $49,005 | $42,623 | NOT FOUND | NOT STATED | yes |
| Allegheny College | no statement | 67 | $48,272 | $27,278 | need-aware | NO | yes |
| Kalamazoo College | no statement | 51 | $48,063 | $22,785 | need-aware | NO | no |
| Spelman College | no statement | 10 | $48,041 | $3,353 | no need-based aid for internationals | NO | no |
| Albion College | no statement | 74 | $46,849 | $26,806 | NOT FOUND | NO | no |
| Knox College | no statement | 323 | $46,793 | — | need-aware | NOT STATED | no |
| Cornell College | no statement | 35 | $46,396 | $20,444 | NOT FOUND | NOT STATED | no |
| Ohio Wesleyan University | no statement | 76 | $46,281 | $25,641 | need-aware | NO | no |
| Michigan Technological University | no statement | 48 | $45,456 | $15,541 | NOT FOUND | NOT STATED | no |
| Southern Methodist University | no statement | 198 | $45,354 | $47,412 | no need-based aid for internationals | NO | yes |
| Wabash College | no statement | 67 | $44,685 | $25,415 | no need-based aid for internationals | NO | no |
| Illinois Wesleyan University | no statement | 72 | $44,338 | $31,310 | need-aware | NO | no |
| Saint Michael's College | no statement | 40 | $43,399 | $27,591 | no need-based aid for internationals | NO | no |
| Case Western Reserve University | no statement | 275 | $43,200 | — | NOT FOUND | NOT STATED | yes |
| St. Mary's University | no statement | 55 | $42,263 | $11,057 | NOT FOUND | NOT STATED | no |
| Alma College | no statement | 62 | $41,505 | $27,807 | NOT FOUND | NOT STATED | no |
| Creighton University | no statement | 75 | $41,313 | $26,519 | no need-based aid for internationals | NO | no |
| DePauw University | no statement | 385 | $41,241 | — | need-aware | PARTIAL | yes |
| Lawrence University | no statement | 153 | $40,919 | $30,847 | need-aware | NOT STATED | yes |
| University of Rochester | same in all rounds | 510 | $40,057 | $54,887 | need-aware | YES | yes |
| University of New Hampshire-Main Campus | no statement | 90 | $39,852 | $17,046 | NOT FOUND | NO | no |
| University of Vermont | no statement | 119 | $39,655 | $24,712 | need-blind | NO | yes |
| George Washington University | no statement | 157 | $39,344 | $51,586 | no need-based aid for internationals | NO | yes |
| Catawba College | no statement | 84 | $38,972 | — | NOT FOUND | NOT STATED | no |
| Bradley University | no statement | 79 | $37,680 | $17,980 | no need-based aid for internationals | NO | no |
| Rollins College | no statement | 168 | $36,627 | $44,313 | need-aware | NO | yes |
| Agnes Scott College | no statement | 12 | $36,568 | $31,367 | no need-based aid for internationals | NO | no |
| New York University | no statement | 342 | $36,562 | — | NOT FOUND | NOT STATED | yes |
| Lake Forest College | no statement | 362 | $35,840 | $38,862 | need-aware | NOT STATED | yes |
| American University | no statement | 56 | $35,353 | $48,995 | no need-based aid for internationals | NO | yes |
| Mercer University | no statement | 60 | $34,375 | $24,540 | no need-based aid for internationals | NO | no |
| Trinity University | no statement | 109 | $33,971 | — | need-aware | NO | yes |
| The University of Alabama | no statement | 213 | $33,933 | $15,025 | no need-based aid for internationals | NO | no |
| Clark University | same in all rounds | 113 | $31,085 | — | need-aware | NO | yes |
| San Diego State University | no statement | 73 | $29,537 | $19,004 | NOT FOUND | NOT STATED | no |
| Calvin University | no statement | 478 | $29,234 | $25,966 | need-blind | NOT STATED | no |
| University of Mississippi | no statement | 167 | $28,611 | — | no need-based aid for internationals | NO | no |
| Ramapo College of New Jersey | no statement | 35 | $26,086 | $19,909 | NOT FOUND | NOT STATED | no |
| University of Maine | no statement | 136 | $25,787 | $28,289 | NOT FOUND | NOT STATED | no |
| Alfred University | no statement | 129 | $25,387 | $31,249 | NOT FOUND | NOT STATED | no |
| University of Dayton | no statement | 97 | $18,607 | $51,093 | NOT FOUND | NO | no |
| Washington & Jefferson College | no statement | 19 | $17,166 | $28,265 | no need-based aid for internationals | NO | no |
| Southeastern Louisiana University | no statement | 229 | $15,939 | $15,782 | no need-based aid for internationals | NO | no |
| James Madison University | no statement | 36 | $5,523 | — | NOT FOUND | NOT STATED | no |
| University of North Carolina Asheville | no statement | 0 | $0 | $39,245 | NOT FOUND | NOT STATED | no |
| Babson College | aid in ED or RD, not EA | NOT FOUND | NOT FOUND | — | need-aware | PARTIAL | yes |
| Berea College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | YES | no |
| Brown University | no statement | NOT REPORTED | NOT REPORTED | — | need-blind | YES | no |
| Coe College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NO | no |
| Colby College | same in all rounds | NOT PUBLISHED | NOT PUBLISHED | — | NOT FOUND | NOT STATED | no |
| College of the Atlantic | no statement | BLANK IN CDS | BLANK IN CDS | — | NOT FOUND | NOT STATED | yes |
| Columbia College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Goshen College | no statement | NOT FOUND | NOT FOUND | — | need-aware | NO | no |
| Gustavus Adolphus College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Hollins University | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Hood College | no statement | NOT FOUND | NOT FOUND | — | no need-based aid for internationals | NO | no |
| Johns Hopkins University | same in all rounds | NOT FOUND | NOT FOUND | — | need-aware | YES | yes |
| Juniata College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Lehigh University | no statement | NOT REPORTED | NOT REPORTED | — | need-aware | PARTIAL | yes |
| Lycoming College | no statement | 23 | NOT REPORTED | — | no need-based aid for internationals | NO | no |
| Minerva University | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| New College of Florida | no statement | NOT FOUND | NOT FOUND | — | no need-based aid for internationals | NO | no |
| Queens University of Charlotte | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Robert Morris University | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Salve Regina University | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Soka University of America | no statement | NOT FOUND | NOT FOUND | — | need-blind | PARTIAL | no |
| St Olaf College | same in all rounds | BLANK IN CDS | BLANK IN CDS | — | NOT FOUND | NO | yes |
| Stetson University | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| Wartburg College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |
| West Texas A & M University | no statement | BLANK IN CDS | BLANK IN CDS | — | no need-based aid for internationals | NO | no |
| Williams College | no statement | NOT FOUND | NOT FOUND | — | NOT FOUND | NOT STATED | no |

**Removed — closing, no Fall 2027 entry:** Hampshire College.


## (D) Schools whose CDS could not be found or fully read

48 schools.

| School | CDS status | Year used | Why |
|---|---|---|---|
| Alfred University | PARTIAL | 2023-24 | Newest CDS on alfred.edu/about/institutional-research/common-data-sets.cfm is 2023-24 (Fall 2023 data; file dated 2024-02-12); no 2024-25 or 2025-26 CDS posted. The PDF text has garbled letter-spaced fonts; numbers read  |
| Amherst College | PARTIAL | 2025-26 | Amherst publishes its CDS as separate per-section PDFs (landing page https://www.amherst.edu/about/facts/common_data_sets/2025). I fetched section C (admission) and section H (financial aid) and joined them in the cache  |
| Babson College | UNREADABLE | 2025-26 | VISUAL READING ONLY (the 2025-26 CDS PDF renders its answers as drawn text that no text extractor returns, so the checker cannot verify them; read by eye from page images, treat as unverified): C1 applied 6655 men + 3896 |
| Bard College | PARTIAL | 2022-23 | Newest Bard CDS posted is 2022-23 (Fall 2022 data; Google Sheet linked from bard.edu/about/disclosures, fetched via the sheet's xlsx export). The IR common-data-set page lists only 2011-16 PDFs; no 2023-24, 2024-25 or 20 |
| Berea College | NOT FOUND | NOT FOUND | Berea's Office of Institutional Research and Assessment lists data reports and a Fact Book but no Common Data Set file; web search also found none. |
| Brown University | UNREADABLE | 2025-26 | oir.brown.edu/institutional-data/common-data-set embeds a Tableau viz (tableau.brown.edu), no PDF link; the 2024-25 PDF path seen in search (oir.brown.edu/sites/default/files/2020-04/CDS_2024_2025.pdf) now returns 404; W |
| Bryn Mawr College | PARTIAL | 2024-25 | The 2025-26 CDS (https://www.brynmawr.edu/sites/default/files/media/documents/2026-04/CDS%202025-26%20Bryn%20Mawr%20Read%20Only.pdf) exists but its filled-in values are drawn as images, so the text layer has only labels  |
| Case Western Reserve University | PARTIAL | 2025-26 | 2025-26 CDS (adjusted final, Feb 2026). G1 required fees and food and housing rows are blank in the PDF. Costs listed are 2026-27. CDS shows only one ED closing date (11/1); 'other ED' blank although the school site list |
| Centre College | UNREADABLE | 2025-26 | Centre's CDS page lists a 2025-2026 CDS, but the file URL is behind a CloudFront WAF challenge (HTTP 202, empty body) for curl and the headless browser; Wayback returned 502; 2022-23 CDS has the same block. I did not try |
| Clark University | PARTIAL | 2024-25 | Newest CDS found (2024-25) on clarku.edu/stair; the 2025-26 file URL guesses returned 404 and the STAIR page lists no link. In this file the residency table values, ED counts and G1 values are empty in the text. |
| Coe College | NOT FOUND | NOT FOUND | No Coe College Common Data Set found: coe.edu institutional-research URLs tried returned 404, the Consumer Information page (https://www.coe.edu/why-coe/consumer-information) has no CDS link, and web searches returned no |
| Colby College | NOT PUBLISHED | NOT PUBLISHED | Per the applicant: Colby does not publish a Common Data Set. colby.edu also returns HTTP 403 to automated fetches (curl and headless Chromium), so no Colby page could be read. |
| Columbia College | NOT FOUND | NOT FOUND | School's IR pages (IR home, quick-facts) carry no CDS link; guessed _files/directory/institutional-research/cds-YYYY-YYYY(-pdf).pdf paths for 2023-24 to 2025-26 all 404. Search only surfaced 2013-14 and 2015-16 CDS files |
| DePauw University | PARTIAL | 2025-26 | Published as section PDFs (C, G, H) from the CDS page. The all-sections PDF has slightly different C1 counts (males 3343 / females 3423 / unknown 6 applied) than the revised Section C file (3347 / 3426 / 0); Section C (- |
| Emory University-Oxford College | PARTIAL | 2025-26 | Emory publishes ONE CDS for the whole university (Atlanta campus + Oxford College). No Oxford-only CDS found. All CDS numbers below are university-wide, not Oxford-specific. |
| Goshen College | NOT FOUND | NOT FOUND | Goshen's Fact Book page (goshen.edu/about/gc-fact-book-institutional-research/) offers only a 2024 Fact Book PDF; goshen.edu/ir/?p=407 redirects to a news story; searches found no Goshen CDS. |
| Gustavus Adolphus College | NOT FOUND | NOT FOUND | Institutional Research page (gustavus.edu/about/administrative-offices/institutional-research) lists 'Institutional Facts' but no Common Data Set link; guessed CDS URLs returned 404; search found no Gustavus CDS; Wayback |
| Hampshire College | PARTIAL | 2021-22 | The IR page lists CDS files only back from 2021-22; nothing newer found (searched). All CDS figures are 2021-22 (Fall 2021 entering class) and costs are for 2022-23, so they are stale. |
| Hobart William Smith Colleges | PARTIAL | 2025-26 | 2025-26 CDS read, but G1 values (tuition/fees/room and board) and the C21/C22/H6/H7 checkbox marks are blank in the PDF text, so they could not be read. ED counts are labelled 'Fall 2024 entering class' in this file. |
| Hollins University | UNREADABLE | NOT FOUND | Hollins posts 2025-26 and 2024-25 CDS PDFs on registrar.press.hollins.edu (e.g. .../wp-content/uploads/sites/47/2025/04/CDS-2024-2025-Hollins.pdf), but every request to that host failed in this session (connection reset  |
| Hood College | NOT FOUND | NOT FOUND | The Institutional Research factbook page and facts-and-figures page link no Common Data Set, and a web search for a Hood CDS PDF found none (only older fact sheets, which are not CDS fields). No CDS numbers recorded. |
| James Madison University | PARTIAL | 2025-26 | 2025-26 CDS (Word file). G1 values are blank in the extracted text, so costs are NOT FOUND. |
| Johns Hopkins University | UNREADABLE | 2025-26 | oira.jhu.edu returned a bot-verification page (403) to tools/fetch.py, including in browser mode; the Wayback Machine attempt returned 502. No workaround attempted, per brief rule 7. The CDS was not read, so all CDS numb |
| Juniata College | UNREADABLE | NOT FOUND | juniata.edu returns 403 to tools/fetch.py (curl and browser fallback) for every page and PDF tried; Wayback returned 502. Not worked around. |
| Kalamazoo College | PARTIAL | 2022-23 | Newest CDS on ir.kzoo.edu is 2022-23 (page lists nothing later). Numbers are three years old. G1 lists 2023-24 costs. Residency table is blank. |
| Lehigh University | PARTIAL | 2025-26 | Sections C and E-J present. In the PDF text G1 cost cells are empty and no section H (financial aid) text appears at all, so G1 and H6 could not be read. |
| Minerva University | NOT FOUND | NOT FOUND | No Common Data Set found on minerva.edu or by web search. |
| Mount Holyoke College | PARTIAL | 2024-25 | School's IR page links the CDS only via Google Drive (404 to fetch, Wayback 502). Read a third-party mirror of the school's 2024-25 CDS; 2025-26 not obtained. G1 in this file lists 2025-26 costs. |
| New College of Florida | PARTIAL | 2025-26 | The 2025-26 NCF Fact Book reproduces CDS items in its own layout. It has no C1 international residency table and no G1 required-fees line (tuition and fees are bundled), so intl admit figures and COA are not available. R |
| New York University | PARTIAL | 2025-26 | The 'FINAL (including G July_2026)' CDS file returned 403 (bot block) and was not worked around; the sibling 'FINAL (no G)' file on the same official page was readable (data is Fall 2025; headers still say 2024-2025). It |
| Pomona College | UNREADABLE | 2025-26 | Pomona's IR page (pomona.edu/administration/institutional-research/information-center/common-data-set) links 2025-26 and 2024-25 only as Tableau dashboards (tableau.campus.pomona.edu/views/CDS2025-26/...), whose values a |
| Providence College | PARTIAL | 2024-25 | No Providence CDS newer than 2019-20 is linked from providence.edu pages I could reach (academic-affairs.providence.edu campus-data page lists none). The 2024-25 file is a THIRD-PARTY MIRROR (nationaltestprep.org archive |
| Queens University of Charlotte | UNREADABLE | NOT FOUND | 2025-26 CDS is linked only on a Queens SharePoint site that redirects to a Microsoft login (not publicly readable; not bypassed). The public Fall-2024 CDS PDF (queens.edu/president/wp-content/uploads/.../Fall-2024-CDS.pd |
| Randolph-Macon College | PARTIAL | 2024-25 | Newest CDS posted on the Consumer Information page: section PDFs named CDS_2023_2024_* but headed 'Common Data Set 2024-2025' (Fall 2024 entering class). Section H data is flagged '2024-2025 Estimated' but its page foote |
| Robert Morris University | NOT FOUND | NOT FOUND | No Common Data Set found: searched the web, the RMU institutional research pages (retention, NSSE, job placement only), guessed common-data-set paths (404) and ir.rmu.edu. RMU does not appear to publish a CDS. |
| Saint Anselm College | NOT FOUND | NOT FOUND | The IR page describes the CDS but posts no file; the legacy page returned HTTP 502; search found no Saint Anselm CDS PDF. Per the IR page, CDS copies are available only by emailing the IR office. |
| Saint Mary's College of California | PARTIAL | 2023-24 | The IR page lists 2025-2026 and 2024-2025 CDS only as Google Drive links that require a Google sign-in, so they could not be read; 2023-24 is the newest readable PDF. H6/H7 checkboxes are not extractable from the PDF tex |
| Saint Michael's College | PARTIAL | 2025-26 | School publishes a 'Highlights' CDS: C21-C22 is shown only as 'n/a' and the C1 residency table is absent. |
| Salve Regina University | NOT FOUND | NOT FOUND | Salve's Institutional Research and Effectiveness page publishes annual 'University Profile' fact sheets but no Common Data Set; web searches found none. Profile figures were not used because they are not CDS data. |
| Soka University of America | UNREADABLE | 2025-26 | CDS is only on a Box viewer (soka.box.com) that shows page 1 text; the Box direct-download link returned 403 and the Wayback copy returned 502, so I did not go further. Page 1 of the file titled 2025-2026 reads 'Common D |
| Southeastern Louisiana University | PARTIAL | 2025-26 | Published as separate section PDFs. C is Fall 2025, G is 2025-26 costs; the posted H file is for 2024-2025 (its own header), so H6 figures are one year older. |
| Stetson University | UNREADABLE | NOT FOUND | All stetson.edu and www2.stetson.edu URLs returned a bot-verification page (HTTP 403, 'Performing security verification') to curl and the headless browser; Wayback returned 502; catalog.stetson.edu PDF also 502. Search l |
| University of Miami | UNREADABLE | 2025-26 | The 2025-26 CDS PDF extracts as text with every number and checkbox missing (tools/fetch.py, cds.py and pdftotext all return only labels; 2024-25 file has the same problem). The values are visible only on the rendered pa |
| University of Mississippi | PARTIAL | 2025-26 | CDS is a fillable PDF; text extraction drops many form fields. From the PDF's own form fields: AD_EDEC=No (no early decision), AD_EACT=No (no early action), INTL_NN checked and INTL_NB unchecked (H6 non-need-based only), |
| Wartburg College | UNREADABLE | NOT FOUND | wartburg.edu serves a 'confirm you are human' security check to tools/fetch.py; Wayback returned 502; web search found no CDS file. Not worked around. Needs manual check. |
| West Texas A & M University | PARTIAL | 2025-26 | File listed as 'Common Data Set 2025-2026' on the IR page, but its running header says 'Common Data Set 2024-2025' while C1 reports Fall 2025 and G1 reports 2026-27. H6 counts/amounts are blank. |
| Williams College | NOT FOUND | — | Every williams.edu, catalog.williams.edu and communications.williams.edu URL (2025-26 and 2023-24 CDS PDFs, IR page, international admission page, deadlines page, fast facts) returned a Cloudflare 'Performing security ve |
| Yeshiva University | PARTIAL | 2023-24 | Newest CDS on yu.edu/oir is 2023-24 (xlsx); no 2024-25 or 2025-26 posted. The workbook leaves the residency table, G1 and the H6 count blank. Figures below are Fall 2023 and two years stale. |

## (E) Top-5 ED II recommendation for this applicant

**Applicant:** Uzbekistan, Fall 2027, Economics. SAT 1580, IELTS 7.5, GPA 4.0 (rank 1/50), APs Macro 5, Micro 4, Calc AB 4.
The family can pay $4,000 a year (the figure on the Common App); $20–25K with grandparents' help is unconfirmed.
NYU Abu Dhabi ED I is assumed rejected. The ED II choice must be made by **Dec 15, 2026**.

**How the ranking was done** (your order): (1) the school explicitly favours aided internationals in ED II;
(2) it meets full need; (3) number of internationals aided (CDS H6); (4) strength of economics.
Only schools that offer ED II for Fall 2027 were considered. Every school below was re-checked by an independent
verifier (Step 3), and every number is machine-checked against the cited CDS or page.

**Read this before the list: the honest picture.**
- **You are in the most expensive group to admit.** At a $4,000 contribution you need about $80–95K a year. Every
  school below is *need-aware* for internationals, so your need counts against you in the admission decision. Macalester
  says so outright: internationals contributing under $40,000 "face the greatest levels of competition".
- **The published admit rates overstate your odds.** The international admit rates include full-pay students, and
  the ED rates (ED I + ED II combined) include domestic applicants. Treat each figure as a ceiling, not an estimate.
- **Of the round statements found across all 168 schools, only four tick criterion (1) and still give enough aid for you:** Macalester, Rhodes,
  Loyola Maryland and Union. Others favour ED but cannot fund a $4K family: Occidental, Wooster, Augustana and Denver.
  Lewis & Clark's ED guarantee is for U.S. citizens.
- An ED II admit whose aid offer is not enough to attend can normally be released from the commitment. Confirm this
  in writing with whichever school you choose.

| Rank | School | Round statement (criterion 1) | Full need for internationals? | Intl aided (H6) / avg award / COA / gap | Intl admit rate · ED rate | ED II app / aid deadline |
|---|---|---|---|---|---|---|
| 1 | **Macalester College** | Yes, about aided internationals, ED I and ED II | Yes | 287 / $59,839 / $87,338 / $27,499 | not reported · 42% | Jan 1, 2027 / Jan 8 |
| 2 | **Rhodes College** | Yes, all ED applicants (ED I and ED II) | Yes ("meets"; the catalog says "strives to meet") | 154 / $51,370 / $76,256 / $24,886 | 12.0% · 44% | Jan 15 / Jan 15 |
| 3 | **Loyola University Maryland** | Yes: ED I and ED II carry a 100%-of-need guarantee that names international CSS filers | Only through the ED guarantee. **CONFLICT** with its international aid page | 79 / $54,967 / $81,440 / $26,473 | 27.0% · 39% | Jan 15 / Jan 15 |
| 4 | **Union College** | Yes, about internationals, ED I and ED II | Not stated; aid "limited". **Minimum $7,500 a year** | 206 / $57,884 / $89,316 / $31,432 | 16.4% · 42% | Jan 15 / Jan 15 |
| 5 | **University of Chicago** | No (general wording only) | Yes, loan-free | 269 / $74,765 / $100,089 / $25,324 | not reported · not reported (overall 4.5%) | Jan 4, 2027 / Jan 15, 2027 |

*COA = tuition + required fees + room and board from CDS G1 (Rhodes' file labels its costs 2027-28; Union's are
2025-26). Gap = COA − the average H6 award to all aided internationals. It is not your package: at a full-need school
a $4K family would receive far more than the average.*

### 1. Macalester College (St. Paul, MN): the best fit on all four criteria
- **Round statement (international FAQ):** "In recent years, Macalester has given extra consideration to international
  students needing significant financial aid who apply in an Early Decision round. While competition for admission
  remains quite high, Early Decision can provide a small edge." It adds that "acceptance rates for international students
  tend to be a bit higher in the binding early decision rounds".
  <https://www.macalester.edu/admissions/international/faq/>. The verifier confirmed that "an Early Decision round"
  covers both ED I and ED II.
- **Need:** need-aware, and meets 100% of demonstrated need. "This is necessary in order for Macalester to make sure our
  financial aid budget meets our promise of meeting 100% of demonstrated need for every student we admit." (same page)
- **Numbers (CDS 2025-26):**
  - 287 international undergraduates aided, averaging $59,839. IPEDS 2023 counted about 290 international
    undergraduates, so nearly all of them receive aid.
  - Overall admit rate 28.1%. ED I + ED II together: 479 applied, 201 admitted (42%).
  - The CDS leaves the international admit counts blank.
- **Odds, honestly:** the edge is "small", and Macalester also says internationals contributing under $40,000 "face
  the greatest levels of competition in the selection process". You are in that group. This is the most favourable ED II
  statement in the dataset for someone like you, but it is still a reach.
- **Economics:** one of Macalester's largest and strongest departments, and well regarded for an undergraduate liberal
  arts college. This is my judgement, not a ranking.
- **Deadlines and forms:**
  - ED II application: Jan 1, 2027.
  - ED II aid: Jan 8, 2027.
  - Forms: CSS Profile (code 6390) or Macalester's ISAFA.

### 2. Rhodes College (Memphis, TN): favours ED for aid and meets need, but the statement is general
- **Round statement (ED page):** "Early Decision applicants will have priority consideration for admission,
  scholarships, and financial aid." and "Rhodes offers an additional $3,000 Early Decision Grant to admitted ED
  students." <https://www.rhodes.edu/admission-aid/apply-rhodes/early-decision>. The verifier confirmed the page says
  there are two ED rounds, so both quotes cover ED II. The statement is for all applicants, not internationals in
  particular.
- **Need:** "Rhodes meets demonstrated need for admitted international students on student visas… Our international
  admission process is need-aware and admission is extremely competitive for international students seeking significant
  financial aid."
  <https://www.rhodes.edu/admission-aid/international-student-admission/international-student-financial-aid>. The
  catalog's wording is softer: "strives to meet" (<https://catalog.rhodes.edu/general-information/admission>).
- **Numbers (CDS 2026-27, the newest posted):**
  - 2,141 international applicants, 257 admitted (12.0%), 26 enrolled.
  - ED: 398 applied, 177 admitted (44%).
  - H6: 154 aided, averaging $51,370.
  - Caution: 154 aided looks high next to about 26 international first-years a year and IPEDS' 2023 count of 55
    international undergraduates. Ask Rhodes what the H6 figure counts.
- **Economics:** solid, but a smaller department than Macalester's (my judgement).
- **Deadlines and forms:**
  - ED II application: Jan 15.
  - ED II aid: Jan 15.
  - Forms: the Rhodes Non-Citizen Financial Supplement and a bank statement. No CSS Profile is needed.

### 3. Loyola University Maryland (Baltimore): the strongest written ED II aid promise, but get it confirmed
- **Round statement (ED page, new for Fall 2027):** "Beginning with students entering Loyola in Fall 2027, Loyola will
  meet 100% of demonstrated financial need for students admitted through Early Decision I or Early Decision II who
  submit the FAFSA (or CSS Profile for international students) and all required financial aid materials by the published
  deadlines."
  - The same page adds: "every student admitted through Early Decision I or Early Decision II will receive at least
    $40,000 annually in scholarships and grants."
  - Source: <https://www.loyola.edu/admission/undergraduate/application-process/first-year/early-decision/>
- **Limits stated on the same page:**
  - Need is met only toward "direct charges", which it defines as tuition plus food and housing.
  - Students deferred from ED and admitted later do not get the commitment.
  - The verifier found that the sample ED packages include $5,500 in U.S. federal loans, which internationals cannot
    take.
- **CONFLICT.** The international aid page says Loyola provides "a limited amount of need-based aid to international
  students… Our need-based awards can cover up to the cost of full tuition, though these cases are extremely rare."
  It also says it is "unable to guarantee that we will meet 100% of a student's financial need".
  <https://www.loyola.edu/department/financial-aid/undergraduate/process/international.html>. That page may simply
  predate the Fall 2027 policy. **Do not apply ED II here without written confirmation** that the ED commitment
  applies to you, and of how the loan portion would be replaced.
- **Numbers (CDS 2025-26):**
  - 1,143 international applicants, 308 admitted (27.0%), 35 enrolled.
  - ED: 157 applied, 62 admitted (39%).
  - H6: 79 aided, averaging $54,967.
  - The admit odds are far better than at schools 1, 2 and 5, but very few internationals are funded (criterion 3).
- **Economics:** offered inside a business-oriented Jesuit university, with a modest reputation in economics (my
  judgement).
- **Deadlines and forms:** ED II application Jan 15; CSS Profile (code 5370) also due Jan 15.

### 4. Union College (Schenectady, NY): an explicit ED preference for internationals, but only if you can pay $7,500
- **Round statement (international admissions page):** "Preference for admission, scholarships and need-based
  financial aid is given to international students who apply in one of our binding Early Decision rounds, so
  international students who know Union is their first choice are strongly encouraged to apply Early Decision."
  <https://www.union.edu/admissions/apply/international>
- **Why it is only 4th:**
  - Union does not promise full need: "Limited financial aid is available to non-U.S. citizens, and therefore,
    competition for funding is selective."
  - It sets a floor above your $4,000: "Union expects international applicants to contribute a minimum of $7,500 (USD)
    per year toward the cost of attendance." This comes from the current 2026-27 catalog,
    <https://catalog.union.edu/content.php?catoid=29&navoid=1334>.
  - If the grandparents' $20–25K is confirmed, Union becomes a serious option. At $4,000 it is not.
- **Numbers (CDS 2024-25; the 2025-26 file was garbled):**
  - 3,204 international applicants, 524 admitted (16.4%), 75 enrolled.
  - ED: 389 applied, 164 admitted (42%).
  - H6: 206 aided, averaging $57,884, which leaves an average gap of $31,432.
- **Economics:** a respectable department at a college better known for engineering (my judgement).
- **Deadlines and forms:**
  - ED II application: Jan 15.
  - ED II aid: Jan 15.
  - Forms: CSS Profile (code 2920) and the Certification of Finances.

### 5. University of Chicago: on your criteria 2–4 it leads, but it is a long shot
- **Round statement:** none aimed at internationals. The only round wording is general: "Your application will go
  through the same careful review process no matter which of these plans you choose."
  <https://collegeadmissions.uchicago.edu/apply/application/>
- **Need:** "We are committed to meeting 100% of your demonstrated need with a loan-free financial aid package if you
  are admitted and applied for funding."
  <https://collegeadmissions.uchicago.edu/financial-support/international-financial-aid/>. The verifier could not
  confirm from readable text whether UChicago is need-blind or need-aware for internationals; its FAQ answers are
  collapsed. Treat it as need-aware.
- **Numbers (CDS 2025-26):**
  - H6: 269 aided, averaging $74,765. That is the largest aided-international count of any ED II school here.
  - But that is only about 21% of its roughly 1,280 international undergraduates (IPEDS 2023). Most internationals
    there pay full price.
  - Overall admit rate 4.5%. The CDS leaves the international and ED counts blank.
- **Economics:** among the strongest economics departments anywhere (my judgement).
- **Deadlines and forms:**
  - ED II application: Jan 4, 2027.
  - ED II aid: Jan 15, 2027.
  - Forms: UChicago's own forms (Student Financial Aid Worksheet, income documentation, Asset Verification Form).
    International aid applicants do not file the CSS Profile.

### If you weigh odds above prestige: alternatives to #5 (all verified)
- **Grinnell:**
  - Says "the aid package you receive under Early Decision at Grinnell is the same as you would receive if admitted
    under the Regular Decision plan"
    (<https://www.grinnell.edu/admission/apply/first-year/early-decision>).
  - Meets full need without loans.
  - H6: 243 aided, about 74% of its international undergraduates.
  - ED II application and aid: Jan 5.
  - Of the full-need ED II schools, this is the one where an aided international most likely gets funded.
- **Washington and Lee and Bowdoin:** the only ED II schools in the dataset that are **need-blind for
  internationals**, so your $4K does not count against you.
  - W&L: "W&L is need-blind in its admissions decisions and meets 100% of demonstrated financial need without loans for
    every admitted student." 160 aided. International admit rate 1.8%. ED II Jan 5, aid Jan 15.
  - Bowdoin: "Bowdoin College is need blind for international students." 102 aided. International admit rate 1.3%.
    ED II Jan 5.
  - Both are extremely selective, but need-blind ED II is the one place where ED's admission bump is not cancelled by
    your need.
- **Davidson:**
  - Meets 100% of need and is need-aware.
  - H6: 201 aided.
  - It accepts an alternative to the CSS Profile when the "total financial contribution is less than USD $5,000 per
    year", i.e. your case.
  - International admit rate 2.4%. ED II Jan 4.
- **Vanderbilt and Tufts:** both meet full need and say ED aid equals RD aid.
  - Tufts: "your financial aid package will be identical to the one you would have received during the Regular
    Decision process".
  - Vanderbilt: 266 aided. Tufts: 214 aided.
  - Only about 37% (Vanderbilt) and 26% (Tufts) of their international undergraduates are aided.

### Do not use your ED II here (each is quoted in the RD list above)
- **Told to use RD, or not considered in ED:**
  - Emory, including Oxford College: "To be considered for need-based financial aid, please apply under our Regular
    Decision plan."
  - Carleton (Winter ED included).
  - Whitman.
  - Richmond: aided internationals may be deferred to RD.
  - Miami: "If financial aid is a factor, apply Regular Decision."
  - Colorado College: EA or RD if affordability is a concern.
  - Columbia, Randolph-Macon and Saint Anselm have no ED II in any case.
- **ED II gets no aid edge or guarantee:**
  - Wesleyan: most offers to aided internationals come through RD.
  - Bard: its full-need guarantee covered only ED I, the Immediate Decision Plan and EA, and it expects about
    $30,000 a year.
- **Family minimums above $25K:** Bennington ($30,000), Oberlin ($35,000 "most competitive"), Trinity University TX
  ($45,000), Clark (about $40,000 typical).
- **Closing:** Hampshire (no Fall 2027 entry).

### Before Dec 15: concrete steps
1. **Macalester:** email international admissions. Ask whether the "small edge" applies in ED II for a family
   contribution of about $4,000, and whether ED II aid uses the same full-need promise.
2. **Loyola Maryland:** ask for written confirmation that the Fall 2027 ED commitment covers an international CSS
   Profile filer in ED II. Ask how the $5,500 federal-loan part of a package is replaced for an international student.
3. **Fix the real family contribution before filing any ED II aid form.** The CSS Profile, ISAFA or school form must
   match the Common App. If the grandparents' help is real, it changes your options (Union becomes feasible, and
   need-aware schools weigh it), but it must be reported the same way everywhere.
4. **Two deadlines that do not conflict with ED II, both within days:**
   - Berea (Nov 30): it says "All admitted international students receive financial aid and scholarships that cover
     100% of tuition, housing, food, and fees". The page prints no year.
   - Centre's Lincoln Scholars (Dec 1): Centre's "best path forward" for families who cannot pay about $25,000.
5. **Plan a broad RD list alongside ED II.** That means the need-blind-for-internationals schools with no ED II (Harvard,
   Yale, Princeton, MIT, Dartmouth, Brown, Amherst, Notre Dame) and the generous full-need colleges in section (C).
   Harvard and Dartmouth were verified; the need-blind label for the others comes from the researchers' records and was
   not in the verification sample.
