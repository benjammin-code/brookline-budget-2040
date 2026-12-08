# Data Sources

A live catalog of every external data source used in this project, kept current as
sources are added rather than reconstructed at the end — this is the bibliography
for whatever we eventually publish. If you add or pull a new file into `data/`,
add an entry here in the same pass.

Every entry needs the public URL the file was downloaded from, so published work can link
its primary sources. For a file someone else supplied, ask where it came from; if it has no
public link, say so in the entry (and find a public copy before citing it).

## Property assessment & parcel data

Full sourcing detail (MassGIS, Town GIS FeatureServer, Assessor CAMA extracts,
parcel-ID reconciliation) is documented in `../land-value-map/METHODOLOGY.md` §1 —
not duplicated here. Files:

- `2026-01 Brookline assessment data analysis.xlsx` — Ben's own parcel-ID
  crosswalk between CAMA and GIS schemes ("all years data" tab).
- `2026-04 Brookline assessments consolidated.xlsx` — consolidated multi-year
  Assessor extract.
- `FY2020%20PROPERTY%20ASSESSMENTS_....xlsx` — Town Assessor FY2020 CAMA extract
  (added 2026-08-27).
- `FY2025 2ROPERTY ASSESSMENTS.xlsx` — Town Assessor FY2025 CAMA extract
  (added 2026-08-30, Ben; sic on the filename — Town's own typo). Full
  175-column schema, same as the FY17-24 extracts above — extends
  `land-value-map`'s classification pipeline through FY2025.
- `FY2026 Property Assessments_data update 2001.02.26_202603130814527665.xlsx`
  — Town Assessor FY2026 extract (added 2026-08-30, Ben). Narrower
  33-column schema — has Year Built and Total Finished Area (an
  improvement over the existing FY26 "lighter extract" tab) but still
  missing DESCRIPTION/GRADE/CONDITION and the residential/commercial value
  split. **Not yet used** — left out of the classification pipeline for
  now (Ben's call, 2026-08-30); see `land-value-map/METHODOLOGY.md` §3c.
- `gis/brookline_parcels_2026-07-10.geojson` — Brookline Town GIS Parcels
  FeatureServer (`services1.arcgis.com/Oknk0tvfHOElpgGU/.../Parcels/FeatureServer/0`),
  pulled 2026-07-10.
  Carries a real `LAND_VALUE`/`BLDG_VALUE` split per parcel — used by
  `land-value-map/scripts/land_vs_building_value.py` (added 2026-09-07) to
  establish that **building value is 60% of Brookline's taxable base
  ($20.0B of $33.2B)**, which is the correct denominator for §3d's
  reinvestment comparison. Caveat carried in that script: this file's
  `TOT_VALUE` undercounts condominiums ($0.68B against $10.36B in the CAMA
  roll), because a condo master parcel does not carry its units' summed
  value — the same gap documented for §3b's per-square-foot work. Condo
  land/building is therefore apportioned from the CAMA total at the GIS
  condo records' own 71.7% building share, which is the one assumption in
  that file.

## Town financial history (levy, revenue, expenditure)

- **`Brookline property tax revenue over 20 years.xlsx`** — Ben-built model,
  actual (not budget) levy-limit history FY2005–2026 plus the Town's own
  FY27–31 forecast. Its `sources` tab cites the specific Town Financial
  Plan / Long-Range Financial Plan document backing each fiscal year, all
  from brooklinema.gov's DocumentCenter archive:
  | Years covered | Document | URL |
  |---|---|---|
  | FY2005–06 | FY2006–FY2010 Long-Range Financial Plan | `DocumentCenter/View/5723` |
  | FY2007 | FY2007–FY2012 Long-Range Financial Plan | `DocumentCenter/View/5556` |
  | FY2007–08 | FY10 plan, Section III Revenue | `DocumentCenter/View/5747` |
  | FY2009–10 | FY12 plan, Section III Revenue | `DocumentCenter/View/5482` |
  | FY2011–12 | FY14 plan, Section III Revenue | `DocumentCenter/View/5426` |
  | FY2013–14 | FY16 plan, Section III Revenue | `DocumentCenter/View/7065` |
  | FY2015–16 | FY18 plan, Section III Revenue | `DocumentCenter/View/11165` |
  | FY2017–18 | FY20 plan, Section III Revenue | `DocumentCenter/View/18632` |
  | FY2019–21 | FY23 Budget (final) | `DocumentCenter/View/29074` |
  | FY2022–23 | FY2025 Financial Plan | `DocumentCenter/View/48355` |
  | FY2024–25 | FY2027 Financial Plan | `DocumentCenter/View/61643` |
  | FY2026–31 (forecast) | FY27–31 Long-Range Financial Plan (presented to Advisory Committee 1/13/26) | `DocumentCenter/View/60730` |

  Full document index: [Budget Central](https://www.brooklinema.gov/851/Budget-Central)
  (Financial Plans FY01–27, Long-Range Financial Plans FY01–31, Audited
  Financial Statements FY01–24, CIP, bond/rating docs, special reports).

- **`FY27-FY29 Brookline property tax & impact of new growth.xlsx`** —
  Ben-built model: confirmed override amounts (FY27 $9,852,330 / FY28
  $5,602,871 / FY29 $7,799,238) and an existing-vs-new-property tax burden
  decomposition. Sources: FY27–31 Long-Range Financial Plan p.8
  (`DocumentCenter/View/60730`); [FY 2027-2029 Override
  Guide](https://www.brooklinema.gov/3590/FY-2027-2029-Override-Guide) for the
  override amounts. Includes a [video walkthrough](https://youtu.be/80Tal2ew2iM).
  **The Override Guide page itself (read in full 2026-08-28, not just cited
  secondhand) confirms**: this is the final, official ballot structure — a
  single combined Town+Schools override question (not two separate
  questions), permanent (not phased-in like Brookline's historical norm,
  per the page's own text), 3-year total $23,254,439 split $5,310,000
  Town / $17,944,439 Schools. The Town's $5.31M ask is identical to the
  Feb 2026 Financial Plan's preliminary proposal; the Schools' ask was
  refined down from a preliminary $19,842,217 (Feb 12 School Committee
  estimate) to the final $17,944,439 — a real ~$1.9M (9.6%) reduction.
  The exact year-by-year Town-vs-Schools split isn't stated on this page
  (only 3-year totals per recipient and per-year totals combined) — not
  yet confirmed from any source.

- **`data/brookline_overrides_debt_exclusions_history.csv`** — hand-
  transcribed 2026-08-28 from
  [affordablebrookline.com/past-overrides](https://www.affordablebrookline.com/past-overrides):
  full history of both operating overrides (1995, 2009, 2016, 2019, 2024)
  and debt exclusions (2000 x2, 2016, 2019, 2021, 2022, 2024, 2025), with
  vote dates, yes/no counts, purpose, and department. **Cross-validated**:
  4 of the 5 operating-override dollar amounts (all except 1995, which
  predates our data) match our own `override` column in
  `output/brookline_historical_financials_fy05_25.csv` exactly (FY2009
  $6,200,000; FY2016 $7,665,000; FY2019 $6,575,425; FY2024 $11,983,367).
  **Caveat**: the page gives no dollar amounts for debt exclusions
  (purpose/department/vote only) — for those, our own `debt_exclusions`
  column (the Schedule A/levy-history model) is the only $ source, and it's
  a *cumulative* annual levy add-on across all currently-active exclusions,
  not a per-project authorization amount, so individual project costs
  can't be cleanly isolated from it. Debt exclusions have been frequent
  recently — a new one roughly every 1.5-2 years since 2015, almost always
  school-building-driven (Devotion, HS, Driscoll, Pierce) plus one general-
  government exception (Newbury College land, 2022) — a pattern flagged
  in the Phase 1 baseline forecast's methodology doc as a real limitation
  of assuming zero *new* debt exclusions past FY2031.

## MA DLS (Division of Local Services) statewide data

- **`2026 MA state new growth for all towns 20 years.xlsx`** — all 351 MA
  municipalities, FY2003–2026, new-growth value and % applied to the levy
  limit. Pulled via DLS Gateway
  (`dls-gw.dor.state.ma.us/reports/rdPage.aspx?rdReport=NewGrowth.NewGrowth_dash_v2_test`).
- **`revenue & expenditures all MA/GenFundRevenues{YYYY}.xlsx`** and
  **`GenFundExpenditures{YYYY}.xlsx`** — Schedule A general-fund revenue/
  expenditure by function, all 351 municipalities, one file per (fiscal year
  × Revenues/Expenditures). Pulled via DLS Gateway
  (`dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=ScheduleA.GenFund_MAIN`).
  Note: that report's fiscal-year selector only allows one year per export
  despite its checkbox styling — confirmed by testing, no bulk multi-year
  export exists. General Fund scope (excludes Enterprise funds). **Complete
  as of 2026-08-28: FY2005–2025, all 42 files (21 years × Revenues/
  Expenditures), validated — no gaps, consistent file sizes, Brookline
  present and trending sensibly in every year.**
  Background: [Revenue and Expenditure Data](https://www.mass.gov/service-details/revenue-and-expenditure-data),
  [DLS Databank Reports](https://www.mass.gov/collections/DLS-databank-reports).

## MA DLS personnel & benefits data

- **`revenue & expenditures all MA/{YYYY} FTEs and salaries.xls`** — Schedule A
  Personnel Expenditures, all 351 municipalities, Total Employees and Total
  Salaries & Wages, one file per fiscal year, FY2005–2025 (21 files,
  complete). Pulled via DLS Gateway
  (`dls-gw.dor.state.ma.us/reports/rdPage.aspx?rdReport=ScheduleA.PesonnelExpenditures.PersonnelExpenditures`
  — note the "Pesonnel" typo is in DLS's own URL). Old `.xls` format, needs
  `xlrd` (not `openpyxl`) to read. Validated: Brookline FY2025 = 3,593
  employees, $171,782,997 total salaries & wages.
- **`revenue & expenditures all MA/health_exp 2005-2025.xlsx`** — Schedule A
  Health Insurance Expenditures, all municipalities, wide format (one column
  per fiscal year FY2005–2026, 2026 not yet reported). Pulled via DLS
  Gateway
  (`dls-gw.dor.state.ma.us/reports/rdPage.aspx?rdReport=ScheduleA.HealthInsurance.HealthInsExpenditures`).
  Validated: Brookline health insurance spend grew $17.4M (FY2005) →
  $43.7M (FY2025), a real driver worth isolating in the Phase 3/4
  fixed-vs-variable expense model.

- **`revenue & expenditures all MA/RevBySource 2005-2025.xlsx`** — DOR
  Recap-Sheet-based Revenue by Source: Tax Levy, State Aid, Local Receipts,
  All Other, each with and without Enterprise & CPA funds, all
  municipalities, FY2005–2025 (complete). Pulled via DLS Gateway
  (`dls-gw.dor.state.ma.us/reports/rdPage.aspx?rdReport=RevenueBySource.RBS.RevbySourceMAIN`).
  Validated: Brookline's "Tax Levy" column matches the levy-history file's
  `total_levy` almost to the dollar every year — strong cross-validation.
  Its "Local Receipts" figure is a single lump category (not split into
  excise/hotel/meals/PILOT) and is the Recap Sheet's **estimated** Local
  Receipts (confirmed — see the Local Receipts Act-vs-Est entry below),
  not the actual. Don't use this column as a real trend line on its own.
- **`revenue & expenditures all MA/LocalReciptesActVsEst {YYYY}.xls`** —
  category-level Local Receipts, Estimate vs. Actual, 34 distinct receipt
  types (Motor Vehicle Excise, Meals, Room, Cannabis, Penalties & Interest,
  PILOT, Building Permits, Investment Income, etc.), FY2017–2025 (complete
  — DLS Gateway only supports this report back to 2017). Pulled via DLS
  Gateway
  (`dls-gw.dor.state.ma.us/reports/rdPage.aspx?rdReport=TaxRateRecap.PAGE3.LocalReceiptsAct_vs_Est`).
  **Confirms `RevBySource`'s "Local Receipts" column is the Recap Sheet's
  conservative estimate, not the actual** — the sum of this file's
  Estimate column matches `RevBySource`'s Local Receipts exactly every
  year checked. Brookline's actual Local Receipts have run 18–48% above
  the estimate every year FY2017–2025, and the gap has been widening, not
  flat. Folded into `consolidate_financials.py`'s output as
  `local_receipts_est_total` / `local_receipts_act_total` (FY2017-2025
  only, blank for earlier years) plus a separate category-level file,
  `output/brookline_local_receipts_detail_fy17_25.csv`.

## Town's own budget/forecast documents (revenue & expense category detail)

- **`FY2027-Financial-Plan.pdf`** — the full annual Financial Plan (466pp),
  sourced from [Budget Central](https://www.brooklinema.gov/851/Budget-Central)
  (`DocumentCenter/View/61643`). References an OpenGov interactive version
  at stories.opengov.com/brooklinema — not yet explored, may be easier to
  parse than the PDF for future years. Key exhibits found (see
  `.claude/memorialized.md`, 2026-08-28 entry, for full detail and page
  numbers): a "Detailed Revenue Summary" table (p.81) with FY23-27
  actual/budget for every revenue sub-category (Property Taxes, Local
  Receipts split into MVE/Local Option Taxes/Licenses/Fines/PILOTs/Refuse
  Fee/etc., State Aid split into General Gov't Aid/School Aid/etc., Free
  Cash split by use); and a "Non-Departmental Benefits" breakdown (p.79)
  that fully decomposes the Schedule A "Fixed Costs" black box into
  Pensions, Group Health, Retiree Group Health (OPEB), Life Insurance,
  Workers Comp, Medicare Tax. Also resolves the earlier CAFR-actual-vs-levy
  property tax question: this document's own footnote states its "Property
  Tax Actual" figures ARE the total levy, not GAAP-recognized collections —
  confirming the CAFR's higher figure is a different (modified-accrual)
  accounting concept, not extra collected dollars.
- **`FY2025-Financial-Plan.pdf`** and **`FY2026-Financial-Plan.pdf`** —
  prior-year editions of the same annual Financial Plan, added 2026-08-30
  (Ben, from [Budget Central](https://www.brooklinema.gov/851/Budget-Central),
  `DocumentCenter/View/48355` and `/54192`). Initial pass (2026-08-30)
  checked for anything not already captured via `FY2027-Financial-
  Plan.pdf`: the FY2026 edition's own "Median Per Parcel Values and Tax
  Bills" table extends the Residential/Commercial Tax Rate history two
  years further back — otherwise found consistent with, not additive to,
  FY2027's edition, and concluded "no unaudited actuals found beyond
  what's already sourced from the audited statements."
  **That conclusion was revised 2026-09-02**, once actually read for the
  "Personnel Benefits Detailed" table each edition carries (same page/
  format as FY2027's own, p.330 and p.296 respectively) — each edition's
  own "ACTUAL" column is a **real, fiscal-year-basis actual** for the
  prior year, not previously extracted: FY2025's edition gives FY2023
  actuals (Pensions $30,553,078, Group Health $33,971,831, OPEB
  $4,431,980, plus Group Life/Medical Disabilities/Medicare/Workers Comp/
  Public Safety IOD/Unemployment/Non-Contributory Retirement); FY2026's
  gives FY2024 actuals (Pensions $33,103,579, Group Health $34,756,062,
  OPEB $4,681,980, same sub-categories). Combined with FY2027's own FY2025
  actuals, this gives a real 3-year actual-basis window for every benefits
  sub-category — used directly in `scripts/benefits_category_forecast.py`
  (see `output/benefits_category_forecast_fy26_40_methodology.md`).
  FY2027's own p.334 "RATE CHANGE" table (Group Health budgeted $ change,
  FY2001-2027) was also used there for a 25-year Group Health
  reconstruction — see that methodology doc for the full accuracy caveat.
- **`FY2006-Financial-Plan.pdf`, `FY2008-`, `FY2010-`, `FY2012-`,
  `FY2015-`, `FY2018-`, `FY2020-Financial-Plan.pdf`** — seven historical
  Financial Plans, added 2026-09-02 (Ben: "I'd love town FTEs back to
  2005 - I think there has been some concern about actual staffing
  levels"), fetched from [Budget Central](https://www.brooklinema.gov/851/Budget-Central)
  (which archives back to FY2001; `DocumentCenter/View/5565`, `/5708`,
  `/5690`, `/5479`, `/5334`, `/12368`, `/18641` respectively). Each
  carries the same "Full-Time Equivalent (FTE) Positions Funded" table
  as the modern plans, in the pre-OpenGov format (GENERAL FUND and
  NON-GENERAL FUND reported separately, trailing 3-6 year windows).
  Together these seven give real, overlapping annual coverage FY2004-
  2020 — see `scripts/department_fte_history_fy04_20.py` and `output/
  department_fte_history_fy04_20_notes.md` for the full build, including
  two real structural findings caught along the way: "Finance" and
  "Public Works" are themselves subtotal-header rows in every one of
  these documents (double-counting risk if summed naively with their own
  sub-departments), and a genuine ~23-25 FTE discontinuity at the
  FY2006-2007 boundary between the FY2006/2008 Plans and the FY2010/2012
  Plans (Library, Public Works, and Police account for nearly all of
  it) — flagged as likely a reporting-convention change (the FY2010
  Plan's own budget message describes a hiring freeze and retirement-
  incentive program that year), not a real one-year staffing jump.
- **`FY27-FY31-Long-Range-Financial-Plan.pdf`** — the Town's own 5-year
  forecast (33-slide deck presented to Advisory Committee, Jan 2026),
  sourced from `DocumentCenter/View/60730`. **The single most directly
  useful document found for Phase 1/3** — it's essentially a rough draft
  of the "baseline Town-wide financial scenario" this project's Phase 1
  aims to build, just only to FY2031 not FY2040. Extracted in full to
  `output/town_own_forecast_fy26_31.csv`: FY26-31 revenue and expenditure
  by category, the Town's own cumulative surplus/deficit projection
  (-$42.7M by FY31, -9.2% of operating revenue), Town-vs-School split of
  that deficit (Town -$6.7M, Schools -$36.0M by FY31 — schools are the
  dominant driver), full Benefits sub-category detail through FY31, and a
  bond-by-bond debt exclusion schedule. See memorialized.md for the key
  assumptions (flat $2.5M/yr new growth, 12% health insurance FY27-29,
  pension funding schedule reaching full funding in 2030) and a real
  structural nuance: pension appropriations drop sharply after reaching
  full funding in FY2030, with that funding largely redirected to OPEB —
  a naive trend extrapolation of either line alone would badly misproject
  post-2030.

- **`FY2024-Audited-Financial-Statements.pdf`** (and prior-year editions
  `FY2021-` / `FY2022-Audited-Financial-Statements.pdf`) — the Town's
  annual audited financial statements. Already used for net pension/OPEB
  *liability* history (see `.claude/memorialized.md`, 2026-08-30). Used
  again 2026-09-02 for a different, GASB-required exhibit within the same
  document — the **Schedule of Contributions** (p.96 for pensions, p.104
  for OPEB, FY2024 edition): a real, audited annual *contribution* $
  history, not just the liability balance. Pension contributions,
  calendar-year basis, CY2014-2023 (10 years); OPEB contributions,
  fiscal-year basis, FY2017-2024 (8 years). The pension series
  independently cross-validates the Financial Plan's own narrative anchor
  ("$9.9M in FY07 to $37M in FY25") — both imply ~7.2-7.3%/yr, despite
  being differently-based (calendar vs. fiscal year) and independently
  sourced. Used in `scripts/benefits_category_forecast.py` — see that
  script's own methodology doc.

## Town committee reports & planning documents

- **`2030 Brookline Roadmap_Final.pdf`** — Town of Brookline Draft 2030
  Roadmap, approved by the Select Board May 19, 2026 (developed
  July 2025-May 2026 via department-head/Select Board interviews and
  four workshops, facilitated by the Consensus Building Institute). The
  Select Board's own 7-goal, 5-year strategic plan with KPIs; added to
  the project 2026-09-04. **Goal 3 ("Increase the Town's fiscal
  health and stability")** is the most directly relevant section — its
  own framing ("a structural deficit driven by rising fixed costs,
  limited revenue growth under Proposition 2-1/2... and growing service
  demands") closely echoes this project's own Part 2 finding. Names the
  Expenditures & Revenues Study Committee (ERSC) directly and leaves its
  future as a standing committee an open Select Board decision (3.A.1/
  3.A.2). Sets a real, citable KPI — **$15M-$20M of new growth revenue
  between FY26 and FY30** — checked against this project's own Phase 2
  scenarios 2026-09-04: `trend_continues` implies $23.9M and the
  peer-target scenarios $35.2M over the same window, both above the
  Town's own stated target (see `.claude/memorialized.md`, 2026-09-04).
  Strategy 3.B ("increase revenue through development" — streamlined
  permitting, a 5-year economic development plan) is the Roadmap's own
  version of this project's still-unmodeled "permitting/zoning reform"
  lever; 3.C ("revenue from non-development sources" — local-option
  taxes, fee/fine review, PILOT agreements, personal-property
  assessment gaps) connects to the local-receipts-growth finding in
  Part 2; 3.D.3 (revising the Unfunded Liabilities Policy to set a real
  OPEB full-funding deadline) and the "AAA bond rating maintained" KPI
  connect directly to `scripts/balance_sheet_liabilities_forecast.py`.
- **`ERSC Final Report FINAL 031326.pdf`** — Town of Brookline Expenditures
  and Revenues Study Committee Final Report, March 13, 2026. Contains RKG
  Associates' Town-wide marginal fiscal-impact model (~pp. 540–560),
  department FTE/salary history (p. 106), the Town/School fixed-cost split
  table (p. 30), the FY27–29 override recommendation and PSB MOU conditions,
  and the Economic Development Plan pipeline (pp. 137–157). Public source per
  the levy-history file's citation: brooklinema.gov `DocumentCenter/View/61986`.
  (An earlier attempt to pull the RKG section via a CivicClerk file-stream
  link resolved to the wrong document — a Feb 2020 Advisory Committee
  meeting notice — and was abandoned in favor of this full report, which
  Ben sourced directly.)
- **`2019-09-09-School-Building-Facility-Planning-Staff-Notes.pdf`** —
  Brookline Public Schools internal "Staff NOTES – PRIVILEDGED" DRAFT,
  authored by the Deputy Superintendent for Administration and Finance,
  dated 2019-09-04/09 (two draft dates appear across pages). Sourced from
  a Brookline K-8 finalsite.net resources link, provided by Ben
  2026-08-28. **Important caveats**: this is a 6+ year old internal draft
  staff memo, not a current or Town-adopted facilities master plan — it
  post-dates the failed May 2019 debt exclusion override and documents the
  resulting "no new funding" contingency planning. Treat as historical
  context and a lead worth verifying against something more current, not
  as the Town's current position.
  - **Baker School**: "We anticipate that by 2028 the Baker School will
    reach its current lifecycle and require renovation and/or expansion,
    especially if enrollment continues to climb or flattens out at a
    higher level than the capacity the district has available" (p.8).
    Originally built as a 3-section school, operating as 4-section. As of
    this document, "The School Committee has not discussed the Baker
    School renovation/expansion beyond the above" (p.9) — i.e. no funding
    plan or debt exclusion had been developed for Baker at the time of
    writing, unlike Pierce and Driscoll which already had named projects
    underway.
  - **Other schools, as of 2019**: "Currently all schools, with the
    exceptions of Coolidge Corner School and Heath, are experiencing
    overcrowding" (p.9). Named facility projects in progress at the time:
    Pierce (5-section rebuild, MSBA Statement of Interest, debt exclusion
    vote then expected May 2021), Driscoll (4-section expansion,
    submitted for Nov 2019 Town Meeting), Old Lincoln School (reopening as
    a 2-section school), Baldwin (repurposed to a BEEP center), and a
    "TBD 9th school" site search among four candidates (Newbury College,
    Pine Manor College, Maimonides, Old Lincoln). Runkle and Lawrence show
    overcrowding-related capacity deficits in the document's inventory
    table (p.13) but no named building project, similar to Baker's
    situation at the time.
  - **Cross-check against what's actually happened since**: per
    `data/brookline_overrides_debt_exclusions_history.csv`, Driscoll
    (2021), Newbury College land (2022), and Pierce (2024) have all since
    gotten debt exclusions — i.e. 3 of the 4 in-progress-or-candidate
    projects named in this 2019 memo have since been resolved via the
    ballot mechanism it anticipated. **Baker has not** — no debt exclusion
    for Baker appears anywhere in that history through FY2025. Combined
    with the document's own "by 2028" lifecycle estimate (now only ~2
    years out from today), this makes Baker a plausible candidate for
    "the next" debt exclusion, directly relevant to the Phase 1
    baseline-forecast debt-exclusion discussion — see
    `.claude/memorialized.md`, 2026-08-28. **Not confirmed** — this
    document is old and informal; whether the Town currently has any
    active Baker planning, timeline, or funding discussion is unverified
    and worth checking against a current source (a current CIP or
    facilities master plan, if one exists) rather than relying on this
    2019 memo alone.
- **`Brookline Public Schools Construction History.pdf`** — build/renovation
  year table for all 9 K-8 + high school buildings, provided by Ben
  2026-08-28, AI-generated (Gemini) from mostly secondary sources
  (Wikipedia, "Buildings of New England," Brookline Historical Society,
  MDS Architects — not primary Town documents). Ben asked that it be
  checked for accuracy; **spot-checked, not exhaustively verified**:
  - **Cross-checked against sources this project already has**: Driscoll
    ("2020s complete teardown and new building") and Pierce ("2024-2027
    ongoing full fossil-fuel-free rebuild") both line up with the known
    2021 and 2024 debt exclusions in
    `data/brookline_overrides_debt_exclusions_history.csv` — consistent.
  - **Baker School claim independently corroborated via a live web
    search** (2026-08-28): built 1936, renovated 1938 and 1958, nothing
    since — matches this document. A search for any current Baker
    building-committee, MSBA Statement of Interest, or CIP activity found
    nothing specific to Baker; the one active-sounding hit (the B-SPACE
    committee) turned out to be a 2013-era, now-archived committee whose
    "Expand in Place" recommendation is the same strategy the 2019 staff
    memo (see entry above) said was "built out" by 2019 — not current. A
    December 2024 Brookline School Committee meeting record (119pp,
    `record524-withattachments.pdf`) mentions Baker only for
    interim-principal and French-teacher-hiring items, nothing about
    facilities — i.e., **no active Baker building project surfaces in the
    most recent primary-source document checked**, consistent with (not
    proof of, but not contradicting) the "no funding plan yet" status the
    2019 memo described.
  - **Not independently verified**: the other 7 schools' exact years
    (Runkle, Lawrence, Roland Hayes/Heath, Lincoln, Ridley/Devotion, BHS)
    — plausible and internally consistent with what's otherwise known, but
    sourced only from Wikipedia/secondary sites, not cross-checked against
    a Town primary source the way Driscoll/Pierce/Baker were.
  - **Net read**: this document, combined with the 2019 memo and the
    Dec 2024 negative-evidence check, meaningfully strengthens (two
    independent sources, five years apart, both pointing the same way)
    rather than merely repeats the "Baker is the most likely next school
    building project" read — but still short of confirmation from a
    current, authoritative Town planning document.
- **`2026-05 Brookline long-term planning framework.pdf`** — pre-project
  pitch deck to Town stakeholders, May 2026.
- **`FY2021-Audited-Financial-Statements.pdf`**, **`FY2022-Audited-
  Financial-Statements.pdf`**, and **`FY2024-Audited-Financial-
  Statements.pdf`** — Town of Brookline audited financial statements
  (CAFR), sourced from
  [Budget Central](https://www.brooklinema.gov/851/Budget-Central)
  (`DocumentCenter/View/29702`, `/41470`, and `/61644` respectively).
  Used to precisely decompose the FY2021→FY2022 jump in Schedule A's
  "Taxes" line — see `.claude/memorialized.md` (2026-08-28 entry) for the
  full reconciliation. The General Fund "Schedule of Revenues,
  Expenditures and Changes in Fund Balance – Budget and Actual" (p. 82–83
  of each) is the key exhibit: it breaks the Schedule A "Taxes" bucket
  into its exact components (real estate/personal property tax, motor
  vehicle excise, hotel/motel tax, meals/marijuana excise, penalties &
  interest, PILOT) at actual-dollar precision, and confirmed ARPA federal
  relief was tracked in a separate fund, not the General Fund (MD&A,
  p. 19). **FY2024 is the most recent audited financial statement
  available** (added 2026-08-30, Ben) — its Letter of Transmittal is
  dated January 28, 2026, ~19 months after the FY2024 fiscal year end
  (June 30, 2024); at that lag, FY2025's audit (year end June 30, 2025)
  would not be expected to publish until roughly early 2027, consistent
  with no FY2025 audited statements existing on Budget Central as of
  2026-08-30. **FY2024's own Required Supplementary Information gives
  multi-year net pension liability (Town's proportionate share, Dec
  2014–2023, 10 years) and net OPEB liability (FY2017–2024, 8 years,
  full roll-forward: service cost, interest, assumption changes, benefit
  payments, investment income) tables** — see `.claude/memorialized.md`,
  2026-08-30 entry, for the full extracted series; this is the richest
  liability-history source found so far, well beyond the FY2021/2022-only
  2-year window used for the original OPEB brief. The full Audited
  Financial Statements series covers FY2001–2024 on Budget Central; only
  FY2021, FY2022, and FY2024 pulled so far (FY2023 not yet pulled — the
  FY2024 statement's own comparative/multi-year schedules cover most of
  what it would add).


## Residential exemption (owner-occupied) research (web sources)

Confirming whether Brookline's residential exemption (MGL c.59 §5C) needs
to be modeled for new-growth revenue forecasting — see `.claude/
memorialized.md` (2026-08-30) for the full finding (it doesn't, revenue-neutral
by design, confirmed directly by the Town's own memo below).

- [Residential Exemptions | Brookline, MA](https://www.brooklinema.gov/161/Residential-Exemptions) —
  program overview, eligibility, FY2026 dollar exemption ($354,974).
- [Town of Brookline, 2024.11.27 Tax Classification Summary Memo](https://brookline.news/wp-content/uploads/2024/12/2024.11.27-Tax-Classification-Summary-Memo.pdf) —
  Town Administrator Charles Carey's memo to the Select Board; the
  authoritative source for "these mechanisms merely shift tax burdens...
  they do not raise revenues," Brookline's exemption rate (20%, one of 18
  MA communities, second-lowest of 10 in Greater Boston region), and the
  separate Residential Factor/CIP-shift mechanism (1.75x max commercial
  multiplier, distinct from the residential exemption).
- Brookline's raw assessment workbook (`data/2026-04 Brookline assessments
  consolidated.xlsx`, `RESEXEMPT` field, FY17-24) — primary-source
  confirmation of participation rate and its declining trend (59.4% FY17
  -> 55.2% FY23), and (joined to the land-value-map classifier's
  new-construction events) that new construction specifically runs more
  non-owner-occupied (59.7%) than the existing stock.

## Pension actuarial valuation (the real funding-schedule source)

- **`Brookline-Retirement-System-2024-Actuarial-Valuation.pdf`** — Town of
  Brookline Contributory Retirement System, Actuarial Valuation and
  Review as of January 1, 2024 (added 2026-08-30, Ben asked directly
  whether we could find the Town's actual liability-balance forecast to
  2030). Sourced from mass.gov
  (`www.mass.gov/doc/brookline-retirement-board-valuation-report-2024/download`)
  — Massachusetts public pension valuation reports (prepared by Segal,
  regulated by PERAC) are filed with the state and published there, not
  on Brookline's own Budget Central page. This is the actual document
  that sets the Town's pension funding schedule — the Financial Plan's
  "full funding in 2030" claim traces directly to this report, not to a
  Town-internal projection. **Its "Funding schedule" table (p.26) gives
  the real year-by-year projected path**, not just the funding-schedule
  contribution dollars already extracted elsewhere:

  | FY | Employer Normal Cost | Amortization payment | Total ADC | Unfunded liability (start of year) |
  |---|---|---|---|---|
  | 2025 | $7,307,785 | $29,782,072 | $37,089,857 | $173,231,820 |
  | 2026 | $7,588,981 | $32,412,430 | $40,001,411 | $153,723,184 |
  | 2027 | $7,880,948 | $35,260,574 | $43,141,522 | $130,124,564 |
  | 2028 | $8,184,098 | $38,344,033 | $46,528,131 | $101,929,039 |
  | 2029 | $8,498,857 | $41,681,732 | $50,180,589 | $68,576,803 |
  | 2030 | $8,825,666 | $29,938,470 | $38,764,136 | $29,450,101 |
  | 2031 | $9,164,987 | $0 | $9,164,987 | $0 |

  FY2031's ADC is **entirely** Normal Cost, $0 amortization — direct,
  precise confirmation that the "large decrease in FY31" the Financial
  Plan mentions is the amortization payment dropping to zero, not the
  Normal Cost (ongoing cost of newly-earned benefits) going away. Assumed
  rate of return: 6.80% (lowered from 6.90% in this valuation). Next
  formal valuation: January 1, 2026 (biennial). **No equivalent
  Town-published year-by-year liability-balance projection exists for
  OPEB** — OPEB isn't subject to the same PERAC-mandated full-funding
  schedule pension is (the Town funds it voluntarily), so there's no
  analogous document to look for.

## Personal property research (Town classification hearing presentations)

Investigating whether "commercial new growth" in this project's model
conflates real estate with personal property (business equipment,
furniture, fixtures) - see `.claude/memorialized.md` (2026-08-30) for the
full finding (yes, substantially - personal property is 61% of pooled
FY22-25 CIP new-growth tax dollars, more than commercial real estate).

- [Town of Brookline FY2022 Tax Classification Hearing Presentation](https://brooklinema.gov/DocumentCenter/View/28076/FY2022_Classification_Hearing_Presentation)
- [Town of Brookline FY2023 Tax Classification Hearing Presentation](https://brooklinema.gov/DocumentCenter/View/37282/FY2023-Classification-Hearing-Presentation)
- [Town of Brookline FY2024 Tax Classification Hearing Presentation](https://brooklinema.gov/DocumentCenter/View/46707/FY2024-Classification-Hearing-Presentation-Online)
- [Town of Brookline FY2025 Tax Classification Hearing Presentation](https://www.brooklinema.gov/DocumentCenter/View/53636/FY2025-Classification-Hearing-Presentation---Revised)

Each has a "Value Comparison" slide (Residential/Commercial/Industrial/
Personal Property/Total, prior FY vs. current FY) and a "New Growth" slide
(Single Family Permits/Res. Condominiums/Multi-Family & Apts./Commercial/
Personal Property/Total, each with $ value growth and $ tax growth) -
these are the Board of Assessors' own authoritative class-level totals,
cross-validated exactly against `classify.py`'s `DOR_CIP_VALUE` dict
(Commercial + Personal Property new-growth value sums to the same figure
for both FY2022 and FY2025, the two years checked).


## Town building permit history (Building Department, 2026-09-15)

Supplied directly by the Town Building Department on request. Two exports
from two successive permitting systems, together covering 20 years:

- `data/Copy of GeoTMSData_1.xlsx` — legacy GeoTMS system, 68,354 rows,
  2006-01-04 to 2018-06-07 (effectively ends 2017-06). Fields: issue date,
  permit type, permit number, work description, address, status, owner and
  contractor/applicant location. **No construction-cost field.**
- `data/Copy of FOIA_BuildingWParcelv3_1.xlsx` — current system, 58,907
  rows, 2017-06-12 to 2026-09-08. Adds **`Estimated Cost`** (the
  self-reported construction value the permit fee is assessed on) and
  **`TOTAL INVOICED`** (the fee charged).

Handling notes that matter for any citation drawn from these: the current
export **repeats each permit once per contact row** (58,907 rows are 51,854
distinct permits, one id appearing 26 times; cost is consistent within an
id, so deduping on `RECORD ID` is safe). Despite the `BuildingWParcel`
filename there is **no parcel identifier** — the eight unnamed columns are
contractor address fields — so parcels are joined by street address via the
FY2026 assessment roll, matching 85.2% of permits and 81.9% of permit
dollars, with the unmatched remainder concentrated in large rental
complexes (Gerry Rd, which has zero rows in the roll, plus Thornton Rd,
Independence Dr, Sherman Rd). `Estimated Cost` is self-reported by the
applicant, which adds variance to any value-per-permit-dollar ratio built
on it.

Analysis: `scripts/permit_analysis.py` (read its header first). Findings
are in `.claude/memorialized.md` under 2026-09-15, and the fee-schedule
corroboration is worth noting here as a source in its own right: the
**median permit pays exactly $20.00 per $1,000** in every year FY2018–FY2026,
and the increase to $21 shows month by month across the FY2027 boundary
(2026-06 $20.00, 07 $20.10, 08 $20.63, 09 $21.00). That is primary
transactional confirmation of a rate change previously sourced only to a
dated alert on `brooklinema.gov/172/Building-Department`, while the Town's
own fee-schedule page still showed the old $20 rate.

## Housing pipeline (Town web pages, October 2026)

`data/Brookline Housing Active Development Pipeline 2026-10-15.xlsx` — every
project adding homes that the Town's web pages show as under construction,
permitted, in review or awaiting a zoning vote, compiled 10/15/2026 from the
Town's Chapter 40B, Site Plan Review, Major Impact Project and Zoning Board
pages and the Building Department's permit portal. Gross and net new homes, stage, permit path
and housing type per project; a sheet of small Zoning Board cases; and projects
completed 2023–2026. Completion dates in the file are rough estimates except
where the Town or a developer published one, and existing homes removed are
blank (counted as 0) where the Town doesn't state them. The workbook itself is
not republished. Its project names and statuses come from the Town's public pages, so since
2026-10-31 (Ben) the homes page names projects, citing those pages; used in totals for the 2,400 homes article
(`articles/2400-homes/pipeline.py`), together with the Housing Plan 2024's
Table 1.1 (Chapter 40B approvals 2014–2023) for how earlier approvals turned out.



## School seats map sources (October 2026)

Used by `school-seats-map/` (private working map; method in `school-seats-map/METHODOLOGY.md`):

- `data/Superintendent Report_9.16.26.pdf`, last two pages: K-8 sections and average class size by school
  and grade, September 11, 2026, and the class-size guidelines.
- `data/ERSC Schools Subcommittee packet 2025-12-01 (space and capacity).pdf` (49 pages; CivicClerk fileId
  27360): Cliff Brown's space and capacity analysis for the Expenditures and Revenues Study Committee's
  Schools Subcommittee: floor plans of each K-8 building with room uses (pp. 8-43), the draft "School
  Capacity Information" table with past PSB capacity figures (p. 44), and open seats by section as of
  March 6, 2025 (pp. 45-46). Minutes: `data/ERSC Schools Subcommittee minutes 2025-12-01.pdf` (fileId 27290).
- `data/Pierce School FAS presentation 2022-02 (educational program).pdf`: the Pierce design's educational
  program against the MSBA standard (p. 3); from the Wayback Machine copy of the PSB site.
- `data/GIS-CoreSchoolDistricts11x17_202608131433147293.pdf` and
  `data/GIS-SchoolDistrictsWithBufferZones11X17_202608131428193893.pdf`: the Town GIS maps of the K-8
  districts and buffer zones, August 13, 2026 (Ben added them 2026-10-17). From the Town's Schools page,
  https://www.brooklinema.gov/723/Schools: core districts
  https://www.brooklinema.gov/DocumentCenter/View/28438/Core-School-Districts---11x17 and districts with
  buffer zones https://www.brooklinema.gov/DocumentCenter/View/28437/School-Districts-and-Buffer-Zones---11X17
  (links may serve a newer version of the map).
- District boundaries: the Town's hosted ArcGIS layer (URL in the methodology), saved in
  `school-seats-map/data/`.
- Public links (found and md5-checked against the local copies 2026-10-25, unless noted):
  - Superintendent's Report 9/16/26: https://brooklinema.portal.civicclerk.com/event/16515/files/attachment/18920
    (CivicClerk attachment 18920; linked from https://www.psbma.org/district/school-committee/meeting-materials).
    The cost-of-a-student article links a Google Drive copy instead.
  - ERSC Schools Subcommittee packet 12/1/2025: https://brooklinema.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=27360,plainText=false)
    (portal: https://brooklinema.portal.civicclerk.com/event/14550/files/agenda/27360); minutes: https://brooklinema.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=27290,plainText=false).
  - Pierce FAS presentation 2022-02: https://web.archive.org/web/20240701060858/https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/722/Pierce%20FAS%20Meeting%20Presentation%20-%20FINAL.pdf
    (the 20230207 capture is truncated). Its p. 2 is the source of "plus 48 Pre-K".
  - Pierce project page ("4-sections per grade plus 3 BEEP classrooms"): https://www.psbma.org/district-projects/pierce-school-building-project
  - MSBA Pierce memo (dated Feb 18, 2022, for the March 2, 2022 Board meeting; design enrollment 725 K-8, no pre-K figure):
    https://www.massschoolbuildings.org/sites/default/files/edit-contentfiles/About_Us/Board_Meetings/2022_Board/3_2_2022/1.%20Brookline_Pierce_PS%20Memo_Final.pdf
  - Driscoll Schematic Design Report, May 22, 2019 (four sections; not saved locally):
    https://resources.finalsite.net/images/v1745567888/brooklinek12maus/khmgvwifrsh6qizorcha/1_driscollsdreport.pdf;
    project page (36 classrooms): https://www.psbma.org/district-projects/driscoll-school-building-project
  - Devotion/Ridley MSBA memo, Nov 12, 2014 (design enrollment 1,010 K-8; not saved locally):
    https://www.massschoolbuildings.org/sites/default/files/edit-contentfiles/About_Us/Board_Meetings/2014_Board/11_19_14/Brookline_Devotion_PS_11_19_14.pdf;
    "5-section school ... 1,050 students" (with pre-K): PSB Internal School Facility Assessment Summary, archived:
    https://web.archive.org/web/20201124125105/https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/62/Internal%20School%20Facility%20Assessment%20Summary.pdf
  - AdvCom FY27 write-up: attachment 15590 above is the 37-page write-up; the local 39-page file adds a 2-page agenda.

## Development Look-Ahead (Planning Department, Select Board workshop 2026-06-16)

`data/Development Look-Ahead June 2026.pdf` — "Potential Development
Opportunities," presented to the Select Board June 16, 2026. Sixteen slides,
mostly priority-setting; three carry figures used here. Two slides carry the
Town's own printed corrections, both noted on the slides themselves (slide 5's
Coolidge Corner box omitted "JFK"; slide 6's box read "40 Kent St." where it
should have read the Kent/Webster lots, 20 and 32 Kent St.).

- **Slide 7, "Estimated FY26 Net Fiscal Revenue Impact"** — annual net fiscal
  impact by use type for recent development projects: condominium
  $13,000–$16,000 per home, apartment $1,750–$5,400 per home, 1 & 2 Brookline
  Place $7,300 per 1,000 sqft of building, hotels $7,000–$22,700 per 1,000
  sqft. Both residential rows are explicitly labelled **"no deduction for
  pre-development value"**, so they are gross of the tax the parcel already
  paid, not incremental.
- **Slide 8, "Estimated $25-28 Million for Future Override"** — the same
  impacts converted into the quantity needed over three years to fill a
  $25–28M override: 1,563–2,154 condos, 4,630–16,000 apartments, 10–11 office
  campuses of the 1 & 2 Brookline Place type, or 14–16 hotels.
- **Slide 9, "Building Permits for Net New Homes"** — net new units by
  calendar year: 2022 = 252, 2023 = 190, 2024 = 57, three-year total 499.

Verified 2026-09-22: every figure on slide 8 reproduces exactly from slide 7's
impacts and the $25–28M range (low dollars over high impact to high dollars
over low impact). Reverse-engineering slide 7 through this project's own
marginal-cost constants implies $1.62M–$1.91M of assessed value per condo,
$478k–$835k per apartment, and $492/sqft for 1 & 2 Brookline Place, the last
within 5% of this project's independently derived `COM_VALUE_PER_SQFT` of
$518.

Two cautions for anyone citing this deck. The hotel row's top end implies
about $1,389/sqft of assessed value, roughly 2.8x the town-wide taxable
commercial average, which is more than the property tax alone comfortably
supports; the rooms excise is the likely additional component, and it is a
local receipt rather than levy-limit capacity. And the third column
(impact per sqft of land) cannot be cross-multiplied with the second: the
apartment row's endpoints imply 2,917 and 557 sqft of land per unit, so each
row's two ranges come from different underlying projects.

Slide 9 is used in `scripts/new_growth_scenario_forecast.py` as the physical
denominator behind `RES_VALUE_PER_UNIT` (see that script's docstring) — it is
the only net-new-housing count available that does not depend on the
assessment roll's unit-count field, which carries recording changes that make
a roll-derived count unusable for this purpose.

## School enrollment & staffing history (DESE)

- **`output/school_enrollment_staffing_fy05_25.csv`** — added 2026-09-02,
  expanded same day (Ben: what's driving school budget growth → is there
  a real year-by-year series or just a few spot-checked years? → do we
  have total school employee count, and what else is available?). Pulled
  directly from the Massachusetts Department of Elementary and Secondary
  Education's own School and District Profiles site
  (profiles.doe.mass.edu), which publishes one stable, year-specific page
  per district per fiscal year (a `fycode` URL parameter, e.g.
  `?orgcode=00460000&orgtypecode=5&fycode=2015` = Brookline's 2014-15
  school year) — not an API, but a real per-year scrape via
  `scripts/fetch_school_staffing_history.py`, FY2005-2025, 21 years, five
  series:
  - **Total enrollment** — `profiles/student.aspx`, "Enrollment by
    Gender" table's Total row. FY2005+.
  - **Teacher FTE** — `profiles/teacher.aspx`, "Total # of Teachers
    (FTE)" row. FY2005+. **Teachers only, not total district staff** -
    see the next bullet for that.
  - **Total staff FTE (all district employees)** —
    `profiles/teacher.aspx?...&leftNavId=817` ("Staffing Data by Race,
    Ethnicity, Gender by FTE," the "FTE Count" row) - found by tracing
    the exact URL the ERSC report's own Table 5 footnote cited, then
    independently confirmed: this report's FY24-25 figure (1,249.4)
    matches ERSC's Table 5 FY24-25 entry exactly. **This is the real
    "total school employees" series** teacher.aspx alone understates
    (FY19-20: 1,378.4 total vs. 645.8 teachers-only, same year). Only
    available FY2008+ ("No Data Reported" for FY2005-2007, confirmed
    directly, not a scrape gap). One flagged discrepancy: ERSC's own
    Table 5 footnote says FY22-23's DESE figure (1,270.77) is itself
    wrong ("a request for correction was submitted and never completed
    by DESE") - this project's independently-scraped FY22-23 figure
    (1,345.8) differs from ERSC's, consistent with ERSC's own caveat that
    the underlying DESE figure for that one year is unreliable.
  - **Selected Populations (4 metrics in one fetch)** —
    `profiles/student.aspx?...&leftNavId=305`: Students with Disabilities
    %, English Learners %, Low Income %, First Language Not English % of
    enrollment. FY2005+, though Low Income % has a real gap FY2015-2021
    (DESE reporting-methodology transition, not a scrape failure - "High
    Needs," a newer composite metric, appears only after that gap).
    **Students with Disabilities % here uses a different DESE
    methodology than the Indicator-5 IEP count below and the two series
    don't agree closely** (e.g. FY2005: 18.4% here vs. no Indicator-5
    data published that year at all) - both are kept, not reconciled,
    since they're genuinely different DESE definitions.
  - **Students with IEPs (raw count, Indicator 5)** —
    `gis/sped_map.aspx`, "Enrolled students with IEPs" row. FY2007+ (not
    FY2005-2006, confirmed directly).

  **Real findings**: enrollment grew 31% from FY2005 to its actual peak
  (FY2019, 7,855 - not FY2019-20/7,777 as an earlier spot-check implied;
  FY2019-20 was already down slightly from the true FY2019 peak), then
  fell 12.2% in a single year (FY2021, 7,855→6,891) before partially
  stabilizing (~7,020-7,060 by FY23-25). **Total staff FTE grew *faster*
  than enrollment through the growth phase** (968.4→1,378.4, FY2008-2020,
  +42.3% vs. enrollment's +26.1% over the same window) but then **fell
  almost exactly in proportion to enrollment's own decline**
  (1,378.4→1,249.4, -9.4%, vs. enrollment's -9.7%, FY2020-2025) - a much
  more precise, and less alarming, picture than teacher-FTE-alone
  suggested (teachers specifically fell disproportionately, -19.3% over
  the same window, while total staff barely diverged from enrollment at
  all - meaning it's specifically classroom-teacher headcount that was
  cut hardest post-COVID, not overall district staffing, which tracked
  enrollment closely in both directions once the fuller total-staff
  figure is used instead of teachers alone).

- **`output/school_spending_by_category_fy09_25.csv`,
  `output/school_teacher_salary_fy09_25.csv`,
  `output/school_staff_by_role_fy09_25.csv`** — added 2026-09-02 (Ben:
  "please also try to find a high level breakdown of the budget between
  categories"). Pulled via `scripts/fetch_school_budget_categories.py`
  from the Massachusetts Education-to-Career Research and Data Hub's
  "District Expenditures by Spending Category" dataset
  (educationtocareer.data.mass.gov, dataset `er3w-dyti`) — a genuine
  Socrata open-data API (`/resource/er3w-dyti.json?dist_code=00460000`),
  not a page scrape, one call returns all years/categories for Brookline
  at once. This is DESE's own End-of-Year Financial Report function
  categorization (Administration, Guidance/Counseling/Testing,
  Instructional Leadership, Instructional Materials/Equipment/Tech,
  Insurance/Retirement/Other, Operations & Maintenance, Other Teaching
  Services, Professional Development, Pupil Services, Teachers) - the
  same categories DESE uses statewide, so directly peer-comparable if
  ever wanted. FY2009-2025 (17 years - DESE's own dataset start point,
  4 years short of this project's FY2005 floor elsewhere). Category $
  sum to "Total In-District Expenditures" (confirmed: FY2025 sum $27,587
  vs. reported $27,589, $2 rounding); "Total Expenditures" additionally
  includes out-of-district special-education placements, not broken out
  further. Average Teacher Salary only available FY2018+ within this
  dataset (blank FY2009-2017 - a real gap, not a scrape failure).
  See `output/school_budget_drivers_summary.md` for the full synthesis:
  Pupil Services (+151.4%), Guidance (+105.4%), Benefits (+102.5%), and
  Other Teaching Services (+96.2%) all grew far faster than the 70.0%
  blended total FY2009-2025, while Professional Development actually
  *fell* 29.2% - and Special Education Instructional Support FTE more
  than doubled (+117.4%) over the same window.

## Credit ratings

- **MA DLS Municipal Bond Ratings database** —
  `dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=DLS_bond_ratings`
  (Moody's only; export to Excel rather than reading the paginated page).
  Confirms **Brookline Aaa continuously 2006–2026**, and that only **14**
  Massachusetts communities hold a Moody's Aaa. **Three traps, all verified
  2026-09-13 — read before reusing this source:** (1) column years lag actual
  rating actions by up to two years (Sharon's July 2013 downgrade appears in
  the "2015" column), so never date an action from a column header; (2)
  Moody's Massachusetts coverage fell from **245 rated communities in 2011 to
  119 in 2026**, so an apparent downgrade is frequently a *withdrawal* or a
  stale value — Brockton (Oct 2024) and Holyoke (Oct 2024) are confirmed
  withdrawals; (3) the April 2010 global-scale recalibration lifted most local
  GOs about two notches, so any comparison spanning 2010 shows phantom
  upgrades.
- **Moody's credit opinion, Town of Brookline, 2026-02-23** —
  `brooklinema.gov/DocumentCenter/View/50252/Moodys-Rating-Report-2-23-24`.
  Aaa/stable. Names two credit challenges directly relevant to this project:
  "below-average available reserves as a % of revenue for the rating
  category" (**23.1%** against a Aaa median of **61.7%**) and "elevated
  leverage… due to recent large capital projects including schools"
  (long-term liabilities 308% of revenue vs. a 263% median; fixed costs 17.0%
  vs. 11.6%). Explicit downgrade trigger: **"decline in available reserves to
  below 20% of revenue."**
  **Note:** S&P's AAA on Brookline is last confirmed February 2021 and was not
  verifiable for 2022–2026 — always name the agency, since S&P's AAA is far
  more common in Massachusetts than Moody's Aaa and towns holding both often
  market themselves as simply "AAA-rated."

## Prior Town committee reports

- **`BFAC Report FINAL 2020-02-05.pdf`** — Brookline Fiscal Advisory
  Committee, Final Report, **February 5, 2020** (135pp, 18 recommendations,
  chaired by David Kirshner). Retrieved 2026-09-13 from
  brooklinema.gov/DocumentCenter/View/21168. **Note the date**: the file is
  titled "February-5-Final-BFAC-Report" on the Town site and is six years
  old — it predates COVID, both recent overrides, the ERSC report and the
  2030 Roadmap.
  Most useful material: the constraint on its own charge (p2 — "BFAC was
  concurrently told not to examine cost reduction opportunities," which its
  own reproduced charge at p74 arguably contradicts by asking "What steps
  should the Town take to control year-over-year increases in expenses?");
  the AAA-rating frame and the cost of a downgrade (~$2.4–2.5M PV per $100M
  25-yr borrowing, pp3/18); Appendix G's estimate that **465,000 sq ft** of
  new commercial development would service the debt on a $100M school
  (p100); Table 3's ranking of Brookline against twelve peer AAA
  communities (p23); and Chart 1, which preserves the Town's **December
  2019** long-range forecast and is therefore scoreable against actuals.
  **Two headline findings are no longer true** — see `.claude/memorialized.md`
  2026-09-13 on reserves. **Cite carefully**: the report contains at least
  eight internal inconsistencies and at least one arithmetic error (PSB
  growth of 115% over FY05–FY20 reported as "8% per year"; compounded it is
  5.2%).

## Whitepaper / public framing

- [How does construction impact Brookline's town finances?](https://www.brooklinefuture.org/post/how-does-construction-impact-brookline-s-town-finances) —
  Ben's original whitepaper; thesis and peer-town framing this project extends.

## Expense driver tree sources (added 2026-09-28)

- `Brookline-Retirement-System-2014-Actuarial-Valuation.pdf` — Town DocumentCenter
  View/6540. Prior-valuation column gives FY2013 employer normal cost $3,432,407
  (5.48% of payroll). Used for the FY2011 normal cost in `expense_drivers_tree.py`.
- `qcew_cache/` — BLS QCEW open-data API (`data.bls.gov/cew/data/api/{year}/a/area/{25000|US000}.csv`),
  2014-2024, local government (own_code 3) average annual pay. Fetched by
  `scripts/fetch_qcew_local_gov_pay.py`.
- ERSC Final Report (already listed) p.567: Town/Schools chart of enrolled K-12
  students per unit in 8+ unit developments built since 2015, Fall 2025.

## 2030 Roadmap, current web copy and Goal 3 tracker (downloaded 2026-09-29)
- `data/2030_Roadmap_web.pdf`: Town DocumentCenter View/63347, linked from https://www.brooklinema.gov/4102/2030-Roadmap. Same text as `2030 Brookline Roadmap_Final.pdf` (word-level diff: formatting and page labels only; "Draft" removed from the title).
- `data/2030_Roadmap_Goal3_Tracker.html`: DocumentCenter View/63172, "2030 Roadmap Tracker Public - Goal 3 Action Tracking" (Excel published as HTML). Lists each Goal 3 action with departments and a start date (7/1/27 to 7/1/30); the status bar is empty. The page says the tracker is updated quarterly (March, June, September, December).


## Births by municipality (added 2026-10-06)

- `data/MA-DPH-2020-Birth-Report.docx`, `data/MA-DPH-2023-Birth-Report.docx`: Massachusetts Department of Public Health, Registry of Vital Records and Statistics, "Massachusetts Births 2020" and "Massachusetts Births 2023", from https://www.mass.gov/lists/annual-massachusetts-birth-reports (downloaded through Chrome; mass.gov returns 403 to scripts). Table 17, resident births by municipality, parsed to `output/ma_resident_births_by_town_2020_2023.csv` (351 towns; 2023 total matches the state's 67,068). Brookline: 487 (2020, matches the earlier series), 422 (2023). The 2024 report was not yet published in October 2026.

## School Department enrollment report and the ERSC enrollment draft (2025-26)

- `data/School Committee minutes 2025-11-06 (PSB Enrollment Report).pdf` (107 pages): minutes of
  the November 6, 2025 School Committee meeting, with the "PSB Enrollment Report" slides (about
  pp. 70-80; the standalone slide file's link is broken). Summer new-student registrations by
  prior school (out of state, Massachusetts public, Massachusetts private), withdrawals, and the
  FY2027 projection; the minutes record staff saying there was "nothing tangible to observe" yet
  from federal policy on in-migration. Nothing on family income or size. From
  brooklinema.api.civicclerk.com, fileId 27220.
- `data/ERSC Schools Subcommittee packet 2026-03-02 (enrollment draft).pdf` (6 pages): the
  Expenditures and Revenues Study Committee Schools Subcommittee's draft section on enrollment
  forecasting; Brookline third among DESE peer districts for student turnover, attributed to
  international graduate students and professionals on short assignments. fileId 30325.
- Checked 2026-10-16 for a reported School Department analysis of new arrivals' income and family
  size; neither document has one.

## Cropper-McKibben, Public Schools of Brookline Demographic Study 2023 (revised 04/03/2024)
- File: `data/Cropper_McKibben_PSB_Demographic_Study_2023.pdf` (57 pages), downloaded 2026-10-06 from
  https://www.psbma.org/fs/resource-manager/view/e33b9111-f183-4cb8-8bd2-10748ca98a3e
  (linked from the PSB FY27-29 budget summary, footnote 2; the 2019 study is footnote 1:
  https://www.psbma.org/fs/resource-manager/view/dd07d2e0-d914-4898-b25e-00eb975e567f).
- The forecast the School Department plans with; its Pre-K-12 totals are the model's CM_PK12
  (PSB FY27-29 summary Table 7). Exec summary: rise from new apartments, empty-nest turnover,
  in-migration of young households; assumes ~1,500 new units 2020-2034; resident TFR 1.07.
- Also: `data/McKibben_Brookline_Demographic_Study_2020-02-06.pdf`, the Feb 2020 presentation of the 2019 study.

## Debt and the CPA surcharge (added 2026-10-08, Ben)

- `Brookline_GO_Bonds_2025_Official_Statement.pdf` — official statement for the $106.3M General
  Obligation Municipal Purpose Loan of 2025 Bonds (dated 6/17/2025), from EMMA. p.17: this issue's
  principal by fund (exempt $97.8M, Pierce and fire stations, level debt service to 2050); p.55:
  annual debt service on all debt outstanding at 6/30/2024 to FY2049, with $405.9M of $466.4M
  principal excluded from Prop 2½ (the schedule itself is not split). Also lists every debt
  exclusion vote and the Devotion borrowings (2016-2018).
- `Brookline_CPA_and_Exemption_page_2026-10.pdf` — Assessors' CPA page: surcharge is 1% of the
  net tax after the residential and personal exemptions (worked FY2026 example: $1M home, $66.05);
  no $100,000 value exemption; income-based exemptions for low-income owners and
  low/moderate-income seniors.
- `Brookline_CPA_Funding_page_2026-10.pdf` — CPA program page: adopted May 4, 2021; FY25-27
  awards $16.65M across 37 projects.

## Births, 2024 (added 2026-10-08, Ben)

- `Brookline_2024_Annual_Town_Report.pdf` — Town of Brookline 2024 Annual Report. Town Clerk's
  "Vital Statistics" box (report p.37): **443 births** in 2024 (also 337 deaths, 270 marriages).
  This is the Town Clerk's count; DPH's resident-birth count for 2024 (not yet published) may
  differ slightly in definition. DPH counted 422 resident births in 2023.

## Brookline Housing Plans, 2023 and 2024 (added 2026-10-11)

`data/Brookline Housing Plan 2023-03-15.pdf` and `data/Brookline Housing Plan 2024 (state-approved
2024-11-12).pdf` (brooklinema.gov DocumentCenter 40164 and 53784; the site blocks scripted
downloads, Ben saved them). The 2024 plan's Table 1.1, "Brookline's Chapter 40B History,
2016-Present" (DPCD "Chapter 40B Status" page as of 2024-02-21), lists 19 approved comprehensive
permits totalling 1,221 homes: 396 built, 473 under construction, 352 not built. The text's "over
1,200 new units would have been added to the SHI" is that total, built and unbuilt. The 2023
plan's 1,248 counts SHI-eligible units in approved permits (the Housing Authority's senior building counted at 115 with its 60
existing). Neither is a backlog of unbuilt homes.

## Peer practice in long-term planning (added 2026-10-11)

Standards (GFOA, DLS FMRB, ICMA Financial Trend Monitoring System, Moody's), what Newton,
Arlington, Lexington and Palo Alto do, public budget tools, and a list of metrics the
standards track against what the site tracks: `docs/research_long_term_planning_practice.md`.
Background only; several items were read in secondary summaries and are marked so there.

## New growth rules and the permit count (added 2026-10-12)

- `data/DLS new growth guidelines (IGR).pdf` — DLS Informational Guideline Release, FY2021 guidelines
  for determining the levy limit increase for tax base growth. Section II.A: new growth is the increase
  in each parcel's assessment over the prior year from physical, unit or status changes; not reduced by
  decreases elsewhere.
- `data/DLS Understanding and Analyzing New Growth Part 1.pdf` — DLS article: a demolished building's
  loss of value does not reduce new growth; new growth is multiplied by the prior year's tax rate.
- `output/permit_homes_coded.csv`, `output/permit_homes_by_year.csv`, `output/permit_homes_mix.csv`,
  `output/permit_homes_methodology.md` — every Town building permit 2008-2025 that could create or
  remove a home, read and coded by hand from `data/permits_cache/` (foia_joined.csv, geotms.csv).

## Fiscal impact methods literature (added 2026-10-12)

`docs/research_fiscal_impact_methods.md` — when project-level fiscal impact models hold and when they
don't (Burchell & Listokin 1978; Paulsen 2014; Kotchen & Schulte 2009; Edwards & Huddleston 2010;
Kotval & Mullin; TischlerBise; Ladd; MAPC; Rapoza & Goodman), each entry marked read / abstract /
secondary / not read. Check entries not marked "read" before citing them publicly.

## School Department budget documents (`psb_budget/`, saved 2026-09-29)

About 35 Public Schools of Brookline budget files (FY25 to FY28 budget reports, guidelines,
slides, FAQs, Advisory Committee write-ups). Download URLs below were recovered on 2026-10-24
from the command that fetched them on 2026-09-29; files without one still need theirs.

- `FY26_sped_transportation.pdf`: one page exported from a Google Sheet, "FY26 Budget by Account
  Description", table "Special Ed-RSC Transportation" with FY23-FY26 budgets and student counts;
  FY26 total $4,479,950 for 177 students, including foster care and McKinney-Vento transportation.
  Cited in the cost-of-a-new-student article.
  https://www.psbma.org/fs/resource-manager/view/c27fd510-112b-419a-9dfa-8f85910eee4a
- `FY26_budget_closing_summary.pdf`: https://brooklinema.portal.civicclerk.com/event/16545/files/attachment/18374
- `AdvCom_Schools_Subcommittee_FY27_writeup_draft_2026-04-28_packet.pdf`: https://brooklinema.portal.civicclerk.com/event/16301/files/attachment/15590
- `2025-11_PSB_5yr_budget_projection.pdf`: https://www.psbma.org/fs/resource-manager/view/a06303c8-fe91-4656-93b2-b9184567fc6f
- `2025_PSB_forecast_spreadsheet.pdf`: https://www.psbma.org/fs/resource-manager/view/f85ff545-1e3c-4a9b-b413-d709361b904f
- `FY27-31_budget_guidelines_3rd_draft.pdf`: https://www.psbma.org/fs/resource-manager/view/a9762442-8107-4e14-8b70-f05d3dbc9001
- `FY27-31_budget_guidelines_v1.pdf`: https://www.psbma.org/fs/resource-manager/view/e05da75d-b812-4721-8346-87101ecf8127
- `FY27_budget_guidelines_voted.pdf`: https://www.psbma.org/fs/resource-manager/view/bb4af822-778b-44b4-89ae-43617af8f80c
- `FY2027_proposed_budget.pdf`: https://www.psbma.org/fs/resource-manager/view/9302441c-da76-4b5e-978b-bbf53e0b5f44
- `FY27_budget_slides_2026-02-05.pdf`: https://brooklinema.portal.civicclerk.com/event/14953/files/attachment/10830
- `FY27_budget_hearing_slides.pdf`: https://brooklinema.portal.civicclerk.com/event/14954/files/attachment/10976
- `FY27_budget_update_hearing.pdf`: https://brooklinema.portal.civicclerk.com/event/14954/files/attachment/10977
- `FY27_budget_FAQs_hearing.pdf`: https://brooklinema.portal.civicclerk.com/event/14954/files/attachment/10974
- `FY27_budget_slides_2026-02-26.pdf`: https://brooklinema.portal.civicclerk.com/event/15013/files/attachment/14183
- `FY27_budget_FAQs_2026-02-26.pdf`: https://brooklinema.portal.civicclerk.com/event/15013/files/attachment/14181
- `FY27_failed_override_impacts.pdf`: https://brooklinema.portal.civicclerk.com/event/14115/files/attachment/14307
- `FY27_budget_presentation_vote.pdf`: https://brooklinema.portal.civicclerk.com/event/14117/files/attachment/14725
- `FY27_budget_request_final.pdf`: https://brooklinema.portal.civicclerk.com/event/14116/files/attachment/14753
- `FY26_budget_updates_2026-06.pdf`: https://brooklinema.portal.civicclerk.com/event/16397/files/attachment/16248
- `FY26_superintendent_financial_update.pdf`: https://brooklinema.portal.civicclerk.com/event/14122/files/attachment/16252
- `FY26_level_service_budget.pdf`: https://www.psbma.org/fs/resource-manager/view/e7f8d2c2-80ac-492e-9120-19c18190d89b
- `FY26_level_service_cost_drivers.pdf`: https://www.psbma.org/fs/resource-manager/view/93545760-ec69-4987-b7c8-976d8ff60f70
- `FY26_initial_budget_request.pdf`: https://www.psbma.org/fs/resource-manager/view/8fba38ef-ed79-4f7b-9adc-3c45bd2e93c9
- `FY26_initial_budget_slides.pdf`: https://www.psbma.org/fs/resource-manager/view/f5beb09f-2819-4637-add2-4581f5c7e02e
- `FY25_deficit_funding_plan.pdf`: https://www.psbma.org/fs/resource-manager/view/2a9f206e-3166-4e7c-abb6-9f3c3cae92f0
- `FY25_budget_close_report.pdf`: https://www.psbma.org/fs/resource-manager/view/b1229118-9bac-4e94-911b-bee795005cf2
- `FY26_Q1_budget_report.pdf`: https://www.psbma.org/fs/resource-manager/view/da5505a9-2e31-448f-b1ef-66fe31078fad
- `FY26_budget_by_cost_center.pdf`: https://www.psbma.org/fs/resource-manager/view/6632d143-835a-4546-a154-68e2c14a2e51

## School enrollment and sections history (added 2026-10-25)

- `dese_enrollment/school_grade_enrollment.csv`: DESE enrollment by school and grade, Brookline schools,
  1994-2026 (school year = the spring it ends; each year is the October 1 count, so the latest, 2026, is October 1, 2025, a year before the Superintendent's September 2026 report). Education-to-Career data hub, "Enrollment: Grade,
  Race/Ethnicity, Gender, and Selected Populations",
  https://educationtocareer.data.mass.gov/resource/t8td-gens.csv?dist_code=00460000&org_type=School
- `psb_history/2017-01-09_9th_school_feasibility_kickoff.pdf`: PSB, 9th school feasibility phase kickoff,
  January 9, 2017; p. 10, "Our Schools Have Already Grown", intended vs. current sections per grade by school
  (Baker 3 vs. 4 1/2); p. 14, 2015-16 class sizes (average 21, 254 rooms) and the 2020-21 projection (average 24). Original link is dead since the move to psbma.org; archived copy:
  https://web.archive.org/web/20240424113341/https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/722/Feasibility_Phase_%20Kickoff_Meeting_01.09.2017.pdf
- `psb_history/2016-10-07_enrollment_report_and_boundary_update.pdf`: PSB enrollment projections and boundary
  update, October 7, 2016 ("2 modular classrooms added at Baker"). Archived:
  https://web.archive.org/web/2024/https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/722/2016_10_07_Enrollment_Report_and_Boundary_Update.pdf
- `psb_history/2016_preliminary_enrollment_projection.pdf`: PSB Enrollment Working Group, 2016 Preliminary
  Enrollment Projection (March 30, 2017): enrollment by school and grade, FY17 actual. Archived:
  https://web.archive.org/web/2024/https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/4/2016%20Enrollment%20Report.pdf

## Comprehensive plan (added 2026-10-25, Ben)

- Draft actions, October 13, 2026: https://www.brooklinema.gov/DocumentCenter/View/63508/1013-Comp-Plan-Draft-Actions-
  (Ben's link; the source of the goal of 1,600 to 2,400 new homes by 2035 cited in the listserv reply). Not saved
  locally: brooklinema.gov returns a Cloudflare 403 to scripts, so the wording and page aren't checked here.
- Working draft of the 2040 Comprehensive Plan with cover memo, 10/27/2026 (draft pages dated Oct 26), 80 PDF pages:
  `Brookline%20Comp%20Plan_Full%20Draft%20w%20Cover%20Memo_10.27_compressed.pdf`, saved by Ben 2026-10-28 from
  https://www.brooklinema.gov/DocumentCenter/View/63659 (Ben's link, 2026-10-29; the memo points to
  https://www.brooklinema.gov/3750). The memo says the draft is not
  endorsed and asks that it not be cited or circulated as Town policy; the fiscal chapter and the population
  forecast methodology appendix are unfinished. Read 2026-10-29. Figures used:
  - Goal 18 (PDF pp. 25 and 52): housing stock grows "between 6% and 9%—approximately 1,600 to 2,400 new units
    completed and occupied" "over the next 10 years". No end year is given; "by 2035" is not in the goal.
    1,600 and 2,400 are 6% and 9% of about 26,700 homes, not of the plan's own 28,535 (2022 ACS, p. 50),
    of which they are 5.6% and 8.4%.
  - PDF p. 30 (printed pp. 54-55), the two "Examples of Enhance, Expand, & Transform" 3D drawings (Putterham
    Circle and Commonwealth Ave): read onto the building-scale map as illustrations by
    `building-scale-map/trace_comp_plan_examples.py` (2026-10-31). The p. 31 drawing shows "a representative site"
    and is not placed. The draft's Future Land Use map (p. 33) is not used; the map keeps the Sept. 2026 image.
  - Current trend (PDF p. 21): "About 1,600 new units are projected by 2035, or 160 a year, including roughly
    860 already in the development pipeline"; the map callout on the same page says "1,164 units are already in
    the pipeline" (recently constructed, permitted or being permitted, developments over 10 units). The list
    behind either figure is not in the draft. 2010-2020 growth of 1,500 to 1,600 units matches the Census
    (26,448 to 27,961).
  - RKG population projection to 2035 (p. 16): +3,000 residents and +510 jobs over 10 years.
  - School capacity (p. 29): "With 9 percent total growth over the next 10 years, about 500+ spaces remain
    systemwide", citing the school demographer consultant (the ERSC figure).
- Chapter 40B Comprehensive Permit status page, https://www.brooklinema.gov/1311/Chapter-40B-Comprehensive-Permit
  ("Last Content Update: Last week"), read in Chrome 2026-10-29 (scripts get a 403) and compared with the pipeline
  workbook of 10/15/2026. New since the workbook: 1280 & 1330 Boylston has begun a special permit for 384 homes,
  a 187-room hotel, 41,284 sq ft of retail and 93,741 sq ft of medical office (workbook: 266 homes, per the Boston
  Business Journal); 209 Harvard's permit extended to 11/23/2028 (workbook: lapses 11/23/2026). Conflicts left
  open: Heath & Sheafe "appealed by abutter" (workbook: appeal dropped); 21 Crowninshield "Certificate of
  Occupancy issued Summer 2022" after a 2021 change to condominiums, while the FY2026 roll gives Year Built 2018
  and the cohort in articles/2400-homes/pipeline.py counts it finished in 2019. The page still lists the Housing Authority's senior building
  as under construction (opened 6/8/2026).

## Special education (added 2026-10-26)

- `dese_sped/direct-expenditure-trends.xlsx`: DESE RADAR, Direct Special Education Expenditures, FY08 to FY25
  (file dated May 12, 2026; page updated July 29, 2026): https://www.doe.mass.edu/research/radar/direct-expenditure-trends.xlsx
  (linked from https://www.doe.mass.edu/research/radar/). Brookline FY2025: in-district teaching $28.52M, other
  instructional $4.72M, in-district transportation $2.51M; out-of-district $10.17M (tuition to Mass. non-public
  and out-of-state schools $8.52M, Mass. public schools and collaboratives $0.08M, out-of-district transportation
  $1.57M); total operating $203.9M. All funds; PSB's FY2026 General Fund report shows only $3.0M of
  out-of-district tuition.
  FY2024's in-district total, $34.95M, matches the ERSC report's figure.
- `dese_sped/circuit-breaker-fy2025-reimbursement.xlsx`: DESE, FY2025 Circuit Breaker reimbursement (FY2024 claims),
  https://www.doe.mass.edu/finance/circuitbreaker/payments/fy2025-reimbursement.xlsx. Brookline $4,942,020 total
  (including a $607,145 supplemental payment, July 2025).
- `dese_sped/circuit-breaker-fy2026-reimbursement.xlsx`: DESE, FY2026 final Circuit Breaker reimbursement listing
  (FY2025 claims; updated June 8, 2026), https://www.doe.mass.edu/finance/circuitbreaker/payments/fy2026-reimbursement.xlsx.
  Brookline: 72 eligible students, $10,888,938 eligible cost, $5,237,567 reimbursement. Used by
  `scripts/special_education_cost_per_student.py` (the middle tier of an added student's cost).
- DESE End of Year Report instructions (FY2024 printing), Schedule 4: special education spending covers
  instructional services (2000) and tuition (9000), including Circuit Breaker spending; benefits (5000) are reported
  separately. https://www.doe.mass.edu/finance/accounting/eoy/ (read 2026-10-26; not saved).
- Students with disabilities share, DESE school and district profiles, Selected Populations: 18.6% in 2024-25,
  18.0% in 2025-26. https://profiles.doe.mass.edu/profiles/student.aspx?orgcode=00460000&orgtypecode=5&leftNavId=305&fycode=2025
  (not saved locally; read from the page).
- Students with disabilities share by year, Brookline and the state, 1994-2026 (school year = the spring it ends):
  Education-to-Career data hub, the same dataset as school_grade_enrollment.csv, queried 2026-10-27 with
  `$select=sy,org_name,total_cnt,swd_cnt,swd_pct` and `$where=(dist_code='00460000' AND org_type='District') OR org_name='State'`,
  https://educationtocareer.data.mass.gov/resource/t8td-gens.csv (not saved locally).

## PSB enrollment report, October 2026 (added 2026-10-26)

- `data/psb_enrollment/Oct 2026 PSB enrollment data.pdf` (Ben saved it; copy also at the project root):
  Public Schools of Brookline, "PSB Enrollment Report," School Committee, October 28, 2026, 18 slides.
  https://brooklinema.portal.civicclerk.com/event/16519/files/attachment/19828
  October 1, 2026 SIMS counts by school and grade (K-8 4,436; BHS 2,165; BEEP 232; total 6,833 excluding
  56 out-of-district and 15 under-3 students), class-size averages by school and grade, FY27 projection vs.
  actual, Cropper/NESDEC comparison, and the district's FY28 projection (6,737 including out-of-district
  and pre-K; K-8 4,338; BHS 2,102). The by-school totals on slide 4 for Driscoll, Hayes, Ridley and Runkle
  do not equal their grade cells (they sum to 4,536); the grade cells sum to the printed 4,436, so use
  the grade cells.

## Census blocks, 2010 and 2020 (added 2026-10-28)

Used by `scripts/block_children_per_home.py` (children 5-17 per home by kind of home).

- `data/demographics/blocks/brookline_blocks_{2010,2020}.csv`: Brookline's blocks (680 in 2010, 553 in 2020)
  pulled by `scripts/census_block_extract.py` from the statewide summary files, downloaded 2026-10-28 and
  deleted after extraction (Ben approved the downloads):
  - Census 2010 Summary File 1, Massachusetts, `ma2010.sf1.zip` (196 MB):
    https://www2.census.gov/census_2010/04-Summary_File_1/Massachusetts/ma2010.sf1.zip
    (P12 sex by age in segment 04; H3 occupancy and H4 tenure in segment 44)
  - Census 2020 Demographic and Housing Characteristics File, Massachusetts, `ma2020.dhc.zip` (201 MB):
    https://www2.census.gov/programs-surveys/decennial/2020/data/demographic-and-housing-characteristics-file/Massachusetts/ma2020.dhc.zip
    (P12 in segment 06; H1, H3 and H10 tenure in segment 01)
  Block totals match the town: 58,732 and 63,191 people; 26,448 and 27,961 housing units.
  The Census API (api.census.gov) now requires a key, which is why the full files were used.
- `data/demographics/blocks/brookline_blocks_{2010,2020}.geojson`: block outlines from the Census TIGERweb
  service, queried 2026-10-28 (Norfolk County tracts beginning 40, then trimmed to Brookline's blocks):
  https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2020/MapServer/10/query
  and https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2010/MapServer/18/query
  with `where=STATE='25' AND COUNTY='021' AND TRACT LIKE '40%'`, `outSR=4326`, `f=geojson`.

## Owners by age of householder, 2000, 2010 and 2020 (added 2026-10-28)

Used by `scripts/householder_age_turnover.py` (how many homes older owners leave each decade).

- `data/demographics/householder_age_tenure_2000_2020.csv`: Brookline town, owner and renter households by
  age of householder, extracted by the same script from the statewide files (downloaded 2026-10-28, Ben
  approved; deleted after extraction):
  - Census 2000 Summary File 1, Massachusetts, table H16, geography file and segment 37:
    https://www2.census.gov/census_2000/datasets/Summary_File_1/Massachusetts/mageo_uf1.zip and
    https://www2.census.gov/census_2000/datasets/Summary_File_1/Massachusetts/ma00037_uf1.zip
  - Census 2010 Summary File 1, table H17, segment 44 (the `ma2010.sf1.zip` above)
  - Census 2020 DHC, table H13, segment 02 (the `ma2020.dhc.zip` above)
  Occupied homes: 25,594 (2000), 25,092 (2010), 26,525 (2020).

## Census survey microdata, 2020-2024 (added 2026-10-28)

Used by `scripts/pums_children_per_home.py`. Downloaded 2026-10-28 (Ben asked for it); only PUMA 00902 kept.

- `data/demographics/pums/pums_2020_24_puma00902_{households,persons}.csv`: American Community Survey 2020-2024
  5-year public-use microdata, Massachusetts housing and person files, filtered to PUMA 00902 (Brookline,
  Dedham and Milton; all five years are coded to 2020 PUMAs), selected columns only.
  https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_hma.zip (20 MB) and
  https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_pma.zip (50 MB).
  `ACS2020_2024_PUMS_README.pdf` is from csv_hma.zip.
- PUMA membership: 2020 tract-to-PUMA file,
  https://www2.census.gov/geo/docs/maps-data/data/rel2020/2020_Census_Tract_to_2020_PUMA.txt
  (Brookline tracts 4001-4012 with Dedham 4021-4025 and Milton 4161-4164). The 2010 file,
  https://www2.census.gov/geo/docs/maps-data/data/rel/2010_Census_Tract_to_2010_PUMA.txt, put Brookline with
  Newton in PUMA 03400; not used.
- `data/demographics/acs5yr/brookline_bg_b25041_2024.txt`: ACS 2020-2024 5-year table-based summary file, table
  B25041 (bedrooms, all housing units), Brookline's 44 block groups (GEO_ID 1500000US2502140...), with margins
  of error. Downloaded 2026-10-28 (37 MB national file, deleted after filtering):
  https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b25041.dat


## Building-scale map, Coolidge Corner (added 2026-10-29)

Town GIS layers, downloaded 2026-10-29 to `data/gis/town_layers_2026-10-29/` with paginated
`query?where=1=1&outFields=*&outSR=2249&f=geojson` calls (EPSG:2249, US feet). Service URLs were read from the
Town portal web map 672614211a2346f3b8bd136811c8baae behind the Zoning Viewer
(https://gis.brooklinema.gov/portal/apps/experiencebuilder/experience/?id=d72637dc68b749918e27da77f3dd9749):
- `buildings.geojson` (13,689): AddressBuildingParcel FeatureServer layer 1 (building footprints; ELEV_GL and
  TOP_GL are roof edge and roof top in feet above ground; last edited February 2023). The same layer is public at
  https://services1.arcgis.com/Oknk0tvfHOElpgGU/arcgis/rest/services/BuildingFootprint/FeatureServer/0
- `zoning_base.geojson` (202), `zoning_overlay.geojson` (12), `parcels.geojson` (8,510),
  `historic_local.geojson` (9): the Town Planning FeatureServer layers 9, 10, 11 and 5. The HEIGHT field on the
  zoning layers is empty, so limits come from the by-law below.

Zoning By-law, eCode360 (code dated 2025-11-18), read in the browser 2026-10-29 (the site returns 403 to scripts):
Article V, Table 5.01 and § 5.06.4 (https://ecode360.com/36311797, https://ecode360.com/36313521); Article XI,
Harvard Street Form-Based Zones, downloaded as `data/zoning_bylaw/article_xi_harvard_street.pdf` from
https://ecode360.com/attachment/334180/BR2945-Z%20Article%20XI%20Harvard%20Street%20Form-Based%20Zones%20Standards.pdf

OpenStreetMap buildings for the area (`data/gis/osm_coolidge_2026-10-29/osm_buildings.json`, Overpass API,
https://overpass-api.de/api/interpreter), downloaded to fill buildings finished after February 2023. Not used:
OSM shows the same older footprints on those lots.

108 Centre St is 7 stories per Hebrew SeniorLife,
https://www.hebrewseniorlife.org/news/108-centre-street-affordable-senior-housing-building-achieves-phius-certification

### Building-scale map additions (2026-10-29, later)
- USGS 3DEP lidar, project MA_CentralEastern_1_2021, public Entwine copy: https://s3-us-west-2.amazonaws.com/usgs-lidar-public/MA_CentralEastern_1_2021/ept.json. 507 tiles covering the Coolidge Corner box saved to `data/gis/usgs_lidar_2021/laz/` (120 MB, gitignored as refetchable); project located via https://raw.githubusercontent.com/hobuinc/usgs-lidar/master/boundaries/resources.geojson. Per-building heights in `data/gis/usgs_lidar_2021/building_heights.csv` (from `building-scale-map/lidar_heights.py`).
- OpenStreetMap parks and surface parking via Overpass (https://overpass-api.de/api/interpreter), saved as `data/gis/osm_coolidge_2026-10-29/osm_parks_parking.json`.

### Building-scale map: filed proposals (2026-10-29)
All from https://www.brooklinema.gov (fetched through Chrome; the site returns 403 to scripts), saved in `data/proposals_40b/` with text extractions. Full notes per project in `building-scale-map/proposals.md`.
- 1299 Beacon St: project page https://www.brooklinema.gov/1328/1299-beacon-street; ZBA decision 2019 https://www.brooklinema.gov/DocumentCenter/View/20685; final architectural plans https://www.brooklinema.gov/DocumentCenter/View/20169
- 1223 Beacon St (Hampton Court): project page https://www.brooklinema.gov/1474/HAMPTON-COURT; architectural plans July 2018 https://www.brooklinema.gov/DocumentCenter/View/17527; Preservation Commission letter https://www.brooklinema.gov/DocumentCenter/View/14549; Planning Board letter https://www.brooklinema.gov/DocumentCenter/View/14550; extension letter https://www.brooklinema.gov/DocumentCenter/View/43244
- Waldo-Durgin: staff report to DAT Jan. 2022 https://www.brooklinema.gov/DocumentCenter/View/28448; overlay design guidelines 2019 https://www.brooklinema.gov/DocumentCenter/View/28346; pre-application program https://www.brooklinema.gov/DocumentCenter/View/21922; Zoning By-law § 5.06.4.k read on eCode360 (Article V page https://ecode360.com/36311806)
- 209 Harvard St: project page https://www.brooklinema.gov/1423/209-harvard-street-; ZBA decision Nov. 2021 https://www.brooklinema.gov/DocumentCenter/View/42679
- 429 Harvard St: project page https://www.brooklinema.gov/3799/429-HARVARD-STREET; preliminary waivers Sept. 2025 https://www.brooklinema.gov/DocumentCenter/View/59598; updated drawings Jan. 2026 https://www.brooklinema.gov/DocumentCenter/View/60722 → `data/proposals_40b/bf40b_429harvard_drawings_2026-01-15.pdf` (ZBA presentation plans, traced 2026-10-30)
- 445 Harvard St: decision with exhibits https://www.brooklinema.gov/DocumentCenter/View/20869
- Chapter 40B status page: https://www.brooklinema.gov/1311/Chapter-40B-Comprehensive-Permit

### Building-scale map: town-wide (2026-10-29)
- Town boundary: MassGIS Massachusetts Municipalities, layer 1 (polygons), TOWN = BROOKLINE: https://services1.arcgis.com/hGdibHYSPO59RG1h/arcgis/rest/services/Massachusetts_Municipalities/FeatureServer/1 → `data/gis/brookline_wide_2026-10-29/brookline_boundary.geojson`
- MassGIS Building Structures (2-D) roof outlines, Brookline box plus 600 ft (27,515 features, layer edited May 2026): https://services1.arcgis.com/hGdibHYSPO59RG1h/arcgis/rest/services/Building_Structures/FeatureServer/0 → `structures.geojson`. Used past the town line, and in Brookline for outlines captured 2022 or later that the Town layer lacks.
- MassGIS Property Tax Parcels outside Brookline in the box (31,429): https://services1.arcgis.com/hGdibHYSPO59RG1h/arcgis/rest/services/Massachusetts_Property_Tax_Parcels/FeatureServer/0 → `parcels_ma.geojson`
- USGS lidar, same project as the Coolidge tiles, extended to every tile touching the buffered town (8,326 tiles) → `data/gis/usgs_lidar_2021/laz/`; per-building results `building_heights_town.csv` (`building-scale-map/lidar_town.py`).
- OpenStreetMap parks and parking for the whole box, Overpass https://overpass-api.de/api/interpreter → `data/gis/osm_town_2026-10-29/osm_parks_parking.json`; buildings tagged with `building:levels` or `height` → `osm_buildings_levels.json` (1,435), used only for story counts of buildings finished since 2021.
- Zoning By-law Table 5.01 heights for every district, read on eCode360 (Article V, https://ecode360.com/36311806) in Chrome, 2026-10-29; GMR-2.0's 115 ft from § 5.06.4.d on the same page.

## Building-scale map: overlays and pipeline filings (2026-10-30)

- Overlay height rules: Zoning By-law § 5.06.4 (e, i, l, n, o, p) on eCode360, https://ecode360.com/36311806 (read in Chrome).
- Chestnut Hill Commercial Overlay (adopted May 2026, not yet on eCode360): Special Town Meeting Article 1 vote,
  https://www.brooklinema.gov/DocumentCenter/View/63145/STM-Article-1-Vote, saved as
  `data/zoning_2026/chc_stm_article1_vote_2026-05.pdf` (+ `.txt`). Parcel list by subdistrict and Table 5.06.4.q.5 heights.
- Pipeline filings, saved in `data/proposals_pipeline/` (Town Document Center, `https://www.brooklinema.gov/DocumentCenter/View/<id>`,
  fetched through Chrome): 217 Kent decision 34316; 83 Longwood final draft decision 28535; Heath/Sheafe waivers 54623;
  45 Bartlett waivers 31224 and building summary 26077; 40 Kent/40 Webster ZBA decision 63416; 845 Boylston 40B appeal (with decision) 40312; 264 Washington PB decision 53750; 31 Harvard decision
  63086; BHA Walnut-High zoning analysis 53078; 92 Sewall/153 St. Paul impact statement 34935; 500 Harvard HAC decision 37979;
  1280-1330 Boylston RKG feasibility 62399 and City Realty proposal v2 53233; 603-619 Boylston PB report 42947;
  Clark Road overlay article 60074. Scanned ones OCR'd with `tools/ocr_pdf.swift`.
- Centre Street Lots Exploratory Study, final report (Town of Brookline, 2025-26),
  https://www.brooklinema.gov/DocumentCenter/View/60741/Final-Centre-Street-Lots-Exploratory-Study-Report (link from Ben),
  saved as `data/centre_st_lots/centre_st_lots_final_report.pdf` (+ `report.txt`). "The Side Lot" (pp. 27-30) traced by
  `building-scale-map/trace_centre_side_lot.py`.
- Traced plans (2026-10-30), fetched through Chrome from the Town Document Center unless noted:
  - BHA Walnut-High Site Plan Review drawings, Oct. 2, 2024, doc 53070 (43.7 MB), saved as
    `data/proposals_pipeline/pl_bha_walnut_high_spr_drawings_2024-10-02.pdf`; sheet G0.30 traced. Related, not saved:
    project narrative 53071, perspectives 53077, planting plan 53073.
  - City Realty, 1280-1330 Boylston St: Memorandum of Agreement exhibits, May 12, 2026, doc 62599 (program table and
    Exhibit A ground-floor plan, Finegold Alexander, Feb. 2026), and Chestnut Hill Commercial Area Study massing test
    fits, June 2024, doc 62156; saved in `data/proposals_pipeline/chop_2026/`.
  - brookline.news, "Town Meeting approves zoning for major Chestnut Hill redevelopment project" (link from Ben),
    https://brookline.news/town-meeting-approves-zoning-for-major-chestnut-hill-redevelopment-project/ : its site plan
    (https://brookline.news/wp-content/uploads/2026/05/MapWatercolor.png, traced), rendering
    (https://brookline.news/wp-content/uploads/2026/03/Aerial-View-scaled.jpg), zoning map and the Town
    Administrator's statement, downloaded with curl to `data/proposals_pipeline/chop_2026/`. The article gives 14, 12
    and 7 stories, 266 homes and a 200-room hotel.

- OpenStreetMap named street centerlines for the map box (bbox 42.2932,-71.1843,42.3544,-71.1001; motorway through living_street and service, with a name), Overpass https://overpass-api.de/api/interpreter, OSM base 2026-10-30T18:08Z → `data/gis/osm_town_2026-10-29/osm_streets.json` (3,740 ways). Used to place the town map's street labels.

- Draft Comprehensive Plan "proposed upzone" map: `2026 Brookline Comprehensive Plan proposed upzone map.png` (project root), supplied by Ben; downloaded from the Comprehensive Plan Steering Committee page https://www.brooklinema.gov/3750/Comprehensive-Plan-Steering-Committee, file https://www.brooklinema.gov/ImageRepository/Document?documentId=63433 (per Ben, no newer version as of 2026-10-30). Used by `building-scale-map/comp_plan_areas.py`.
- Plan sets downloaded 2026-10-30 for tracing (via Chrome, from https://www.brooklinema.gov/DocumentCenter/View/<id>), in `data/proposals_pipeline/`:
  - Heath & Sheafe comprehensive permit application plans, Apr. 24, 2025: /56785 → `pl_heathsheafe_plans_2025-04-24.pdf`
  - 217 Kent St design package, June 30, 2022: /33118 → `pl_217kent_design_package_2022-06-30.pdf`
  - Waldo-Durgin preliminary Planning Board materials, Nov. 29, 2021: /27313 → `pl_waldo_pb_materials_2021-11-29.pdf` (DAT deck /28451 not downloaded)
  - 83 Longwood Ave plans, Dec. 14, 2021: /28039 → `pl_83longwood_plans_2021-12-14.pdf`
  - 92 Sewall Ave / 153 St. Paul St plans, July 12, 2022: /34937 → `pl_92sewall_153stpaul_plans_2022-07-12.pdf`
  - 845 Boylston St revised proposed floor plans, Nov. 4, 2021 (5-story version): /26384 → `pl_845boylston_floor_plans_2021-11-04.pdf`
  - 500 Harvard St architectural plans extracted from the HAC decision: /38070 → `pl_500harvard_hac_arch_plans.pdf`

- Plan sets and Town Meeting documents downloaded 2026-10-30 (later), via Chrome from https://www.brooklinema.gov/DocumentCenter/View/<id>:
  - 209 Harvard St approved ZBA plans, Aug. 13, 2021: /25239 → `data/proposals_40b/bf40b_209harvard_plans_2021-08-13.pdf`
  - 445 Harvard St design update, Sept. 17, 2019: /20189 → `data/proposals_40b/bf40b_445harvard_design_update_2019-09-17.pdf` (the approved Nov. 5, 2019 plan set was not found online)
  - Eleven80, 1180 Boylston St (project page https://www.brooklinema.gov/1294/1180-Boylston-St-40B): final drawings Sept. 2019 /20136 → `bf40b_1180boylston_final_drawings_2019-09.pdf`; modified decision Nov. 22, 2019 /20781 → `bf40b_1180boylston_modified_decision_2019-11-22.pdf` (scanned); 2017 plans /11136 and height sections /11146 (superseded); 2020 minor modification /22630, all in `data/proposals_40b/`

- BEU successor-contract bargaining documents, downloaded 2026-11-01, in `data/psb_budget/`:
  - BEU "Salary and Wage Proposal" presentation (Unit A, Unit B, para schedules; posted by Brookline.News with its June 24, 2026 article https://brookline.news/as-educator-contract-talks-continue-town-tries-to-take-on-healthcare-costs/): https://brookline.news/wp-content/uploads/2026/06/BEU-Salary-and-Wage-Presenation-REVISED.pptx.pdf → `BEU_salary_wage_proposal_2026-06.pdf`. The union's proposal, not an agreement.
  - From the School Committee's bargaining page https://www.psbma.org/district/school-committee/collective-bargaining (via https://www.psbma.org/fs/resource-manager/view/<id>): press release Oct. 30, 2026 (a68fb38c-562e-49e1-82ec-674c3bd991c8) → `SC_bargaining_press_release_2026-10-30.pdf`; primer (182e3911-e480-4dea-953d-ef1fa91c9354) → `SC_collective_bargaining_primer_2026.pdf`; Message No. 1, Jan. 12, 2026 (3b77d73d-8fd3-47fa-89bb-053100d35a39) → `SC_bargaining_message1_2026-01-12.pdf`. The School Committee's own wage proposals are not posted as documents; they exist only in the session recordings on that page.

## Cohort-component model inputs (added 2026-11-03)

Used by `scripts/cohort_component_model.py`.
- `data/demographics/life_tables/MA_2019_male.xlsx`, `MA_2019_female.xlsx`: NCHS, U.S. State Life Tables, 2019
  (NVSR vol. 70 no. 18), Massachusetts tables 2 and 3. Downloaded 2026-11-03:
  https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/NVSR/70-18/MA2.xlsx and .../MA3.xlsx
  (2019 chosen over the 2020 tables in 71-02, which carry COVID mortality).
- `data/demographics/acs5yr/ma_towns_b13016_2024.csv`: ACS 2020-2024 5-year table-based summary file, table B13016
  (women 15 to 50 years who had a birth in the past 12 months, by age), Massachusetts county subdivisions
  (GEO_ID 0600000US25...). Downloaded 2026-11-03 (national file, filtered and deleted):
  https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b13016.dat
- Deaths, 337 in 2024: Town Clerk, Vital Statistics, `data/Brookline_2024_Annual_Town_Report.pdf`.
- `data/dese_enrollment/attrition_brookline.csv`: DESE "Student Attrition", Brookline district, by grade and
  student group, school years 2010-2026 (the share of students enrolled at the end of one year, by grade, who
  are not enrolled in the district on October 1 of the next; includes moves to private schools). Education-to-Career
  data hub, dataset 4as3-w39x. Downloaded 2026-11-09:
  https://educationtocareer.data.mass.gov/resource/4as3-w39x.csv?$limit=5000&$where=dist_code='00460000' AND org_type='District'
- `data/dese_enrollment/district_grade_enrollment.csv`: DESE October 1 enrollment by district and grade, every
  Massachusetts district, school years 1992-2026, same hub, dataset t8td-gens (org_type=District). Summer
  arrivals are derived from it and the attrition file: this October's grade minus the part of last year's grade
  below that stayed.
- Summer withdrawals and new students, 2023/24 to 2026/27: PSB Enrollment Reports to the School Committee,
  November 6, 2025 (`data/School Committee minutes 2025-11-06 (PSB Enrollment Report).pdf`) and October 28, 2026
  (`data/psb_enrollment/Oct 2026 PSB enrollment data.pdf`).

## Open space plans (downloaded 2026-11-04 through Chrome; brooklinema.gov returns 403 to scripts)

Saved in `data/open_space/` with `pdftotext -layout` extractions. Findings in `notes/open_space_75_acres.md`.
- `brookline_parks_strategic_master_plan_2020.pdf` (272 pp.): 2020 Parks, Open Space, and Recreation Strategic Master Plan Update, https://www.brooklinema.gov/DocumentCenter/View/23568/Parks-Open-Space-and-Recreation-Strategic-Master-Plan-2020 (linked from https://www.brooklinema.gov/2025/Publications). Source of the "73 - 105 additional acres" target (p. 103) and "73.76 acres over the next ten years" (p. 101).
- `brookline_athletic_fields_master_plan_2020.pdf` (230 pp.): 2020 Athletic Fields Needs Assessment and Master Plan, November 2020, https://www.brooklinema.gov/DocumentCenter/View/23572/Fields-Assessment-2020
- `brookline_osrp_2025_final.pdf` (367 pp.; not backed up, re-download through a browser if lost; `brookline_osrp_2025_final.txt` is backed up): Open Space and Recreation Plan 2025, Conservation Commission, https://www.brooklinema.gov/DocumentCenter/View/60517 (page: https://www.brooklinema.gov/664/Open-Space-Recreation-Plan; per-section PDFs also listed there). Target "36-58 additional acres" (p. 38).
- `data/major_parcels/major_parcel_study_2018_{part1..4,appendix}.pdf`: Town of Brookline 2018 Major Parcel Study, from https://www.brooklinema.gov/1313/Strategic-Asset-Plan-Major-Parcel-Study (DocumentCenter/View/33033, 33034, 33030, 33035, 33032), downloaded through Chrome 2026-11-04. Part 4 has per-parcel restricted area (wetland buffers, easements, CRs, Art. 97) and the Town action options (ROFR bylaw, land bank, TDR).

## Open space map (fetched 2026-11-04 by scripts in `open-space-map/`)
- `data/gis/open_space_2026-11-04/massgis_openspace.geojson`: MassGIS Protected and Recreational OpenSpace (polygons),
  https://arcgisserver.digital.mass.gov/arcgisserver/rest/services/AGOL/openspace/FeatureServer/0 , envelope query around
  Brookline plus 0.5 mile (`fetch_open_space.py`).
- `data/gis/open_space_2026-11-04/heat/`: USGS Landsat 8/9 Collection 2 Level-2 surface temperature (ST_B10, QA_PIXEL),
  read from Microsoft Planetary Computer, https://planetarycomputer.microsoft.com/api/stac/v1 (collection
  `landsat-c2-l2`, path 12 rows 30-31); dates used listed in `scenes.csv` (`fetch_heat.py`).
- `open-space-map/site/maplibre-gl.css`: https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.css

## Zoning best practice for density-for-open-space (2026-11-04, subagent)

Downloaded to a temporary scratch folder only (not saved in the project) and read for
`notes/zoning_best_practice_open_space.md`:
- Urban Institute, "How Big Upzonings Affect Housing Supply" (April 2026): https://www.urban.org/sites/default/files/2026-04/How%20Big%20Upzonings%20Affect%20Housing%20Supply.pdf
- Urban Institute, "Influencers, Bias, and Equity in Rezoning Cases" (Nov. 2022): https://www.urban.org/sites/default/files/2022-11/Influencers,%20Bias,%20and%20Equity%20in%20Rezoning%20Cases.pdf
- Urban Institute, "Advancing Pro-Housing Land-Use Policy at the State Level" (July 2025): https://www.urban.org/sites/default/files/2025-07/Advancing_Pro-Housing_Land-Use_Policy_at_the_State_Level.pdf
- Urban Institute, "Land Use Reforms for Housing Supply" (Oct. 2020): https://www.urban.org/sites/default/files/2023-08/Land%20Use%20Reforms%20for%20Housing%20Supply.pdf
- Urban Institute, "Breaking Barriers, Boosting Supply" (Sept. 2020): https://www.urban.org/sites/default/files/publication/102963/breaking-barriers-boosting-supply_0.pdf
- Boston Indicators, "An Early Look at the MBTA Communities Permitting Pipeline" (Jan. 2026): https://www.bostonindicators.org/-/media/indicators/boston-indicators-reports/report-files/2026/mbtac_012726_v2.pdf
- Kestelman, TOC slides, JCHS (Nov. 2025): https://www.jchs.harvard.edu/sites/default/files/media-files/2025-11/kestelman_transit-oriented_incentives_slides_jchs.pdf
- Somerville Civic Space Design Guide to POPS (rev. Nov. 2024): https://s3.amazonaws.com/somervillema-live/s3fs-public/POPS-Civic-Space-Design-Guide_0.pdf
- Somerville Zoning Ordinance as of 01/02/22 (third-party host): https://www.groveplace.org/wp-content/uploads/2022/07/2021-21-31-Somerville-Zoning-Ordinance.pdf
- Somerville staff memo, 120-132 Middlesex Ave (Aug. 20, 2026): https://s3.amazonaws.com/somervillema-live/s3fs-public/2026-08/MiddlesexAve120-132_ZP26-000038_UpdatedStaffMemo_08202026.pdf
- Seattle incentive zoning overviews: https://seattle.gov/Documents/Departments/OPCD/Vault/IncentiveZoningUpdate/IncentiveZoningOverview.pdf and https://seattle.gov/documents/Departments/OPCD/OngoingInitiatives/IncentiveZoningUpdate/OPCDIncentiveZoningUpdate-Overview.pdf
- M.G.L. c.40A §§1A, 3A, 5, 9 and c.40R §§6, 9, 11 (HTML): https://malegislature.gov/Laws/GeneralLaws/PartI/TitleVII/Chapter40A/Section9 (and sibling URLs)
Blocked by bot checks or 403 (not worked around): core.ac.uk copy of Dain 2019, mercatus.org/media/181261/download,
chicago.gov NOB reports, pew.org, mass.gov, newtonma.gov, brooklinema.gov, ecode360.com.

## Zoning and permitting sources (2026-11-04)
- `data/zoning_reports/dain_2019_multifamily_zoning_greater_boston.pdf` (123 pp.): Amy Dain, "The State of Zoning for
  Multi-Family Housing in Greater Boston," June 2019, full report, from the MMA:
  https://www.mma.org/wp-content/uploads/2019/06/Multi-Family_Housing_Report_Final_June2019.pdf (linked from
  https://www.mma.org/new-study-assesses-zoning-picture-for-multi-family-housing-in-greater-boston/). 14% by right / 57%
  special permit, PDF text lines ~388-394. No per-town permitting table; Brookline is mentioned only in passing.
- Downloaded by Ben 2026-11-04 (project root): `Town of Brookline MA bylaws as of Nov 2025.pdf` (Zoning By-law, 823 pp.,
  from https://ecode360.com/BR2945); `Permitting-Reform-Paper-06132025.pdf` (Furth & Mikula, Mercatus, "How to Streamline
  Housing Permitting in Massachusetts"); `somerville zoning 7.pdf`, `somerville zoning 8.pdf`, `somerville zoning 12.pdf`
  (Somerville Zoning Ordinance articles 7, 8, 12); `newton 30 Zoning  Volume II  2017 Revise.pdf` (Newton Ordinances
  ch. 30, last amended 12-01-25).

## Building code: mass timber heights (downloaded by Ben 2026-11-04, project root)
- `10th-Edition-Chapter-5-General-Building-Heights-and-Areas.pdf` and `10th-Edition-Chapter-6-Types-of-Construction.pdf`: 780 CMR Massachusetts amendments to IBC 2021 (unofficial copies, mass.gov BBRS 780 CMR page). Ch 6: no amendments; Ch 5: none to Tables 504.3/504.4 or 510.2.
- `10th-Edition-Residential-Chapter-5/6-...Amendments.pdf`: residential code (1-2 family); not relevant to apartments.
- `CHAPTER 5 GENERAL BUILDING HEIGHTS AND AREAS - 2021 INTERNATIONAL BUILDING CODE (IBC).pdf`: from codes.iccsafe.org (IBC 2021 ch. 5). R-2 sprinklered: III-A 5 stories/85 ft; IV-C 8/85; IV-B 12/180; IV-A 18/270; 510.2 podium.
- `10th-Edition-Chapter-1-Scope-and-Administration-of-Amendments.pdf` (and residential Ch 1): 780 CMR Ch 1 amendments, mass.gov BBRS. §101.4.5 lists only M.G.L. c.148 sprinkler statutes (26A high-rise, 26G, 26G1/2, 26H, 26I); no construction-type limit. §105.9 requires independent structural peer review for high-rise buildings.

## 1270 Commonwealth Ave, Boston (added to the town 3D maps 2026-11-04)
- BPDA project page: https://www.bostonplans.org/projects/development-projects/1270-commonwealth-avenue (6 stories, about 70 ft, about 206 homes, 189,000 sq ft, 55,275 sq ft lot).
- BPDA board-approved memorandum, Aug. 17, 2023, inside the Dec. 12, 2023 ZBA recommendations packet: https://www.bostonplans.org/getattachment/6b9e0fc9-404d-408b-aa15-eabb78543859 (BCDC approval June 27, 2023; about 68 at-grade parking spaces).
- TOCCI selected as construction manager (July 2025): https://www.tocci.com/projects/1270-commonwealth-avenue

## 1168 Commonwealth Ave status (checked 2026-11-04)

- Town parcel layer (data/gis/town_layers_2026-10-29/parcels.geojson), lot 070-23-25: owner Atlanta Real Estate Holdings LLC c/o Asbury Automotive Group, class 330 auto sales, 92,489 sf lot, sold for $38,100,000 (sale date July 2025, grantor William Rapaport).
- Herb Chambers BMW of Boston at 1168 Commonwealth Ave: https://www.herbchambersbmw.com/dealership/directions.htm
- Asbury closed the Herb Chambers acquisition, including real estate, July 21, 2025: https://www.sec.gov/Archives/edgar/data/1144980/000114498025000119/ex991herbchamberspressrele.htm and the FY2025 10-K https://www.sec.gov/Archives/edgar/data/1144980/000114498026000051/abg-20251231.htm
- New Herb Chambers Porsche, 90,000 sf, at 1172 Commonwealth Ave, Boston (CM&B contract, March 2025): https://www.nerej.com/cm-b-awarded-herb-chambers-porsche-contract
- Porsche store moved temporarily to Natick from May 4, 2025 during construction: https://www.herbchambers.com/blog/2025/april/23/herb-chambers-porsche-boston-temporarily-relocates-to-natick-may-4th.htm

## School staffing by job class, FY2008-FY2026 (DESE), pulled 2026-11-07

`data/dese_staffing_history/`, built into `output/school_staffing_by_*_fy08_26.csv` and
`output/brookline_staffing_vs_peers_fy08_26.csv` by `scripts/school_staffing_history.py --fetch`.
Same 22 districts as the school peer comparison, every year DESE publishes (sy 2008-2026).
- Staffing by job class (October 1 FTE): https://educationtocareer.data.mass.gov/resource/j5ue-xkfn.csv (dataset page https://educationtocareer.data.mass.gov/d/j5ue-xkfn)
- Enrollment (October 1 headcount): https://educationtocareer.data.mass.gov/resource/t8td-gens.csv (dataset page https://educationtocareer.data.mass.gov/d/t8td-gens)
Query: `$where=org_code in(<22 codes>) AND sy >= '2008'`, `$limit=50000`.

Brookline Transportation Access Plan Guidelines (Transportation Division, effective 2018-01-01), read in Chrome 2026-11-08
(not saved locally; the site returns 403 to scripts): https://www.brooklinema.gov/documentcenter/view/13703.
Section III.C.1.a, p. 6: base-case, no-build and build scenarios; "projects planned or under construction should be listed, and
the trips generated by them should be included as 'background development.'" Used in notes/2026-11-05_wa15_usual_process.md.

- **Combined Reports, November 17, 2026 Special Town Meeting** (`Combined%20Reports%20November%202026%20Special%20Town%20Meeting.pdf`,
  repo root of brookline-finances). Supplied by Ben 2026-11-08; public URL not recorded. Art. 15 and 16 reviewed in
  `notes/2026-11-08_wa15_combined_reports_review.md`.

## Teachers by program area and PSB program budgets (fetched 2026-11-08)

- `output/dese_teachers_by_program_area_fy08_26.csv` via `scripts/fetch_dese_teachers_by_program_area.py`:
  DESE Profiles "Teachers by Program Area", https://profiles.doe.mass.edu/statereport/programareastaffing.aspx
  (year dropdown postback, District view, FTE). Teachers only (matches the teacher.aspx totals, e.g. 674.6 in FY2021).
  Brookline's program coding is unreliable: Special Ed teachers 66 (FY08) -> 6, 1, 0 (FY11-13) -> 81 (FY14) ->
  54 (FY25) -> 100 (FY26). Peers show similar breaks (Cambridge 19.7% -> 5.4% in FY22).
- `data/psb_history/FY2018_PSB_superintendent_recommended_budget_2017-03-24.pdf`: Wayback copy of
  https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/62/FY2018%20Public%20Schools%20of%20Brookline%20-%20Final%20Superintendent%20Recommended%20Budget%203-24-2017.pdf
  Program budget with FTE by program; Special Education program 32760 = 338.90 (FY16 actual), 358.62 (FY17), 358.90 (FY18), general fund, incl. OT/PT, speech, aides.
- `data/psb_history/FY2024_PSB_budget_book_v1_2023-01-17.pdf`: https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/51/FY2024%20Budget%20Book%20-%20Version%201_1.17.23.pdf
  General-fund staffing table 4d (FY23/FY24): K-8 SpEd 205.60, 9-12 SpEd 80.89, Therapeutic 49.60, Psych 22.70.
- `data/psb_history/FY22_PSB_financial_plan_ATM_2021-05.pdf`: https://www.brookline.k12.ma.us/fs/resource-manager/view/01fa65ab-461d-40b8-a510-745d6172b541
  FTE by bargaining unit only (no program split).
- PSB budget books pulled 2026-11-08 from the Wayback Machine (old site brookline.k12.ma.us, now offline), saved in
  `data/psb_history/`. Earliest captures (Jan 2022) are truncated at 1 MB; use the 2024-25 captures.
  - FY2012 book: `.../site/handlers/filedownload.ashx?moduleinstanceid=2326&dataid=2880&FileName=FY12BudgetBook03152011.pdf` (snapshot 20251016065359). General Fund Staffing FY92-FY12 by program (p.38-39), projected staffing by role (p.34).
  - FY2013 book: `...moduleinstanceid=2325&dataid=2876&FileName=FY13-Budget-Book.pdf` (20240425040939)
  - FY2015 book: `...moduleinstanceid=2322&dataid=2865&FileName=FY15Budget_BookFINAL_3-5-20143-13-2014_FINAL3-17-2014.pdf` (20240424151413)
  - FY2016 book: `http://brookline.k12.ma.us/cms/lib8/MA01907509/Centricity/Domain/4/FY16_Budget_Book_Superintendents_Recommended_Budget_5_19_2015.pdf` (20151026235405). FY94-FY16 program staffing table p.36-37.
  - FY2023 book: `https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/51/PSBBudgetBook1.1FINAL-min.pdf` (20220812180053). FY2023 LEA FTE by program p.63.
  - FY2020 staffing presentation (central/office staff only, FY05-FY20): `.../Domain/51/Staffing%20SC%20Budget%20Presentation%201.9.2020.pdf`
  - Not found in the archive: FY2008-FY2011, FY2014, FY2017 (book), FY2019-FY2022 program budgets.
  Derived: `output/psb_sped_staffing_fy08_27.csv`, `output/psb_sped_staffing_roles.csv` (see `output/psb_sped_staffing_methodology.md`).

## Washington Square ground-floor uses (fetched 2026-11-11)
- `data/washington_square/ground_floor_uses_osm_2026-11-11.csv`: 34 shops, restaurants, offices and services within 450 m of Beacon St and Washington St, from OpenStreetMap through the Overpass API (https://overpass-api.de/api/interpreter; © OpenStreetMap contributors, ODbL). OSM is volunteer-maintained and may be stale or incomplete. The `still_open` and `ground_floor` columns are for a walk-through or a Google Maps check by hand.

- `DIMENSIONAL REQUIREMENTS.pdf` (project root, supplied by Ben 2026-11-11): Brookline Zoning By-law Article 5, downloaded from https://ecode360.com/BR2945 on 2026-11-11 (eCode360 blocks automated fetches). Used for §5.09.3.c.6 transportation studies on the upzoning-process page.
- `Transportation%20Access%20Plan%20Guideline%202018_1.pdf` (project root, supplied by Ben 2026-11-11): Brookline Transportation Access Plan Guidelines, effective Jan 1, 2018 (12 pp.). Required by Zoning §5.09.3.c.6. Background development ("projects planned or under construction") pp. 5-6; transit and pedestrian analysis p. 8. URL: https://www.brooklinema.gov/DocumentCenter/View/13703/Transportation-Access-Plan-Guidelines-2018-PDF

## National tract density and rail-station comparison (added 2026-11-14)

Used by `scripts/national_tract_density.py` and `scripts/rail_station_tract_density.py` (Washington Square density
benchmarks). Downloaded 2026-11-14 to a scratch folder; the filtered results are kept, the raw files are not.
- ACS 2020-2024 5-year table-based summary files, national, tables B01003 (population), B25001 (housing units),
  B25024 (units in structure), B25035 (median year built):
  https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b01003.dat
  (same path for b25001, b25024, b25035).
- 2024 Census Gazetteer, tracts and places (land area, internal points):
  https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2024_Gazetteer/2024_Gaz_tracts_national.zip and
  .../2024_Gaz_place_national.zip
- Outputs: `data/demographics/national/tract_density_acs2024.csv` (84,291 tracts),
  `density_band_matches_2026-11-14.csv`, `density_shortlist_2026-11-14.csv` (neighborhood names from OpenStreetMap
  Nominatim reverse geocoding, https://nominatim.openstreetmap.org/reverse, tract internal points only, 1 request a
  second), `rail_station_tracts_2026-11-14.csv`.
- Rail stations: OpenStreetMap via Overpass (https://overpass-api.de/api/interpreter), nodes railway=station/halt with
  station=subway|light_rail|monorail, plus railway=tram_stop, per metro bounding box (in the script); cached in
  `data/gis/osm_rail_stations_2026-11-14/`. © OpenStreetMap contributors, ODbL.

## Aerial imagery for trees (added 2026-11-14)

USDA NAIP via Microsoft Planetary Computer (STAC collection "naip"; SAS token from
https://planetarycomputer.microsoft.com/api/sas/v1/token/naip), read in place, not saved:
- 2025-08-02, 60 cm, RGB+NIR: https://naipeuwest.blob.core.windows.net/naip/v002/ma/2025/ma_060cm_2025/42071/m_4207147_ne_19_060_20250802.tif
- 2021-08-26, 60 cm (used to check the loss patches): .../ma/2021/ma_060cm_2021/42071/m_4207147_ne_19_060_20210826.tif
- Also available: 2023-07-07, 30 cm (.../ma/2023/ma_030cm_2023/42071/m_4207147_ne_19_030_20230707_20231116.tif).
Used by `open-space-map/trees_naip_washington_square.py`.

## Traffic and car ownership, Washington Square (added 2026-11-14)

Used by `articles/washington-square-package/traffic_screen.py`.
- Driscoll School Expansion Transportation Impact Assessment, Vanasse & Associates, Dec 2018:
  https://www.brookline.k12.ma.us/cms/lib/MA01907509/Centricity/Domain/722/Driscoll%20Final%20Traffic.pdf (now 404s;
  retrieved from the Web Archive, https://web.archive.org/web/20220303120804id_/ + that URL). Saved in
  `data/traffic/driscoll_tia/`.
- ITE Trip Generation Manual, 11th ed., LU 221 Multifamily (Mid-Rise) Not Close to Rail Transit, General
  Urban/Suburban, PM peak hour of adjacent street: a TripGen printout filed with the Essex Junction, VT Development
  Review Board, https://www.essexjunction.gov/fileadmin/files/Development_Review_Board/Meetings/ITE_Trip_Gen.pdf.
  Saved in `data/traffic/ite_excerpts/`.
- ACS 2020-2024 5-year table-based summary files B25044 (tenure by vehicles available) and B08301 (means of
  transportation to work), same URL pattern as the national tract files above (acsdt5y2024-b25044.dat, -b08301.dat).
  The Census API (api.census.gov) redirected without data on 2026-11-14.

## Parks access, Washington Square (added 2026-11-14)

`articles/washington-square-package/parks_access.py` reuses MassGIS open space (`data/gis/open_space_2026-11-04/`),
OSM streets (`data/gis/osm_town_2026-10-29/`) and the 2020 census blocks (`data/demographics/blocks/`); no new
downloads.
- General By-law Art. 8.42, Tree Preservation By-law (adopted 2022 STM Art. 10, amended 2024 STM Art. 16): https://ecode360.com/50175429 (link from Ben 2026-11-16); text also in `Town of Brookline MA bylaws as of Nov 2025.pdf`. Cited in the upzoning-process permitting table.
- General By-law Art. 8.26, Stormwater Management: https://ecode360.com/41145922 (link from Ben 2026-11-16). Cited in the upzoning-process permitting table.

## Census redistricting files, `census_cache/` (downloaded 2026-09-28; URLs logged 2026-11-17)
Not backed up (listed under `@regenerable` in the root `.gitignore`); download again and unzip into
`census_cache/pl2010/` and `census_cache/pl2020/` if lost. Sizes matched the saved zips on 2026-11-17.
- `ma2010.pl.zip` (16.2 MB): 2010 Census P.L. 94-171 Redistricting Data, Massachusetts,
  https://www2.census.gov/census_2010/01-Redistricting_File--PL_94-171/Massachusetts/ma2010.pl.zip
- `ma2020.pl.zip` (21.0 MB): 2020 Census P.L. 94-171 Redistricting Data, Massachusetts,
  https://www2.census.gov/programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171/Massachusetts/ma2020.pl.zip

## Citygate LAFD Standards of Cover, `fire_reports/` (provenance traced 2026-11-17)
- `fire_reports/Citygate_2023_LAFD_Standards_of_Cover_Vol1_UHU30pct_p92.pdf` (288 pp., 225 MB):
  Citygate Associates, *LAFD Standards of Cover Analysis, Vol. 1 Technical Report*, June 2023,
  as transmitted by the LA Board of Fire Commissioners (board file 23-055) to City Council,
  **Council File 23-0601**. The PDF metadata (ABBYY scan, 2023-06-06) matches the clerk's
  attachment `23-0601_misc_6-6-06-23.pdf`, but that URL
  (https://cityclerk.lacity.org/onlinedocs/2023/23-0601_misc_6-6-06-23.pdf) now redirects to
  "no longer available"; the clerk's files moved to https://lms.lacity.gov/home (search 23-0601).
  No working download link confirmed, so this file stays backed up to iCloud.

## data/raw/bridle_path/ (Beacon Street bridle path, added 2026-11-17)
- `feasibility_2021.pdf`: Brookline Bridle Path Feasibility Study Report (2021),
  https://www.brooklinema.gov/DocumentCenter/View/38281/BrooklineBridlePath_FeasibilityStudyReport_FINAL
  (fetched from the Wayback Machine, `https://web.archive.org/web/2025id_/<that URL>`; the Town site returns 403 to scripts).
- `concept_plan_2021.pdf`: Bridle Path Concept Plan (2021), DocumentCenter/View/38282/BrooklineBridlePath_ConceptPlan_FINAL (Wayback, as above).
- `2025.10.14_Walk-Talk%20Slides.pdf`: Talk & Walk slides, Oct 14 2025,
  https://www.brooklinema.gov/DocumentCenter/View/59855/20251014_Walk-Talk-Slides (downloaded by Ben in a browser).
- `Walk and Talk Discussion Boards.pdf`: Talk & Walk discussion boards, Oct 2025,
  https://www.brooklinema.gov/DocumentCenter/View/59888/Walk-and-Talk-Discussion-Boards (downloaded by Ben in a browser).
- `storymap.json`, `img/`: Toole Design story map, https://storymaps.arcgis.com/stories/58e8a1dddf224f9aa50ef3d6711a8dbe
  (item JSON and resources from https://www.arcgis.com/sharing/rest/content/items/58e8a1dddf224f9aa50ef3d6711a8dbe).
- Green Line track geometry: `data/gis/osm_greenline_2026-11-17/` from the Overpass API (OpenStreetMap), 2026-11-17.

## 2026-11-18 Special Town Meeting, night 2 (WA 15/16 debate and votes)
- Video: https://www.youtube.com/watch?v=ucVkZ-6iL6A ("Brookline Special Town Meeting Night 2 - November 18, 2026", 4:15:04, posted 2026-11-19)
- YouTube auto-captions pulled 2026-11-19 with yt-dlp; cleaned to 30-second blocks in
  `notes/2026-11-18_stm_night2_transcript_autocaptions.txt`. WA 15/16 runs 00:34-02:14. Names and numbers are
  machine-transcribed: check against the video before quoting.

## May 28, 2026 Town Meeting video, Chestnut Hill commercial area (added 2026-11-20)
- "2026 Brookline Annual Town Meeting, Night 3 - May 28, 2026", https://www.youtube.com/watch?v=xGbUqVpMdEI (4:13:53).
  YouTube auto-captions pulled with yt-dlp, cleaned to 30-second blocks: `notes/2026-05-28_atm_night3_chca_transcript_autocaptions.txt`.
  Special Town Meeting 1, Articles 1-2 (Chestnut Hill commercial overlay and City Realty agreements), 0:20 to 1:27.
  Votes as heard in the captions: AC substitute removing the TOM sub-district failed 63-175-4; main motion (two-thirds) 217-26;
  Article 2 carried, captions read "230 666" (likely 230-6-6, unconfirmed).
- Zoning By-law full text: `Town of Brookline MA bylaws as of Nov 2025.pdf` (project root, see above) is also saved as text in
  `data/zoning_bylaw/brookline_zoning_bylaw_2025-11.txt` (pdftotext -layout, 2026-11-24) so it can be grepped. §4.08
  (affordable housing) starts near line 2446. Spring 2026 and Nov 2026 Town Meeting amendments are not in this copy
  (e.g. cash in lieu raised to under 20 homes; see notes/2026-11-stm-briefs/brief_art14.md).
- Affordable Housing Standards and Guidelines (DRAFT, approval dates blank), pursuant to §4.08: project root
  `DraftAffordableHousingGuidelines-%20HAB.pdf`, from https://www.brooklinema.gov/DocumentCenter/View/52058/Draft-Affordable-Housing-Standards--Guidelines
  (link from Ben 2026-11-24); text in `data/zoning_bylaw/affordable_housing_guidelines_draft.txt`. Cash in lieu
  (§6): contribution factor 0.5%-8% of each unit's sale price for 1-10 units; supplemental payments (§4) 4% / 6% / 8%.

- `data/gis/boston_condo_sales_extract.csv` (2026-12-01): Boston condo sales 2019-2022 (use 102, >$200k) extracted by
  `scripts/border_sales.py` from MassGIS L3 Boston M035 FY2023 (`M035Assess_CY22_FY23.dbf`, sales through Aug 2022):
  https://s3.us-east-1.amazonaws.com/download.massgis.digital.mass.gov/shapefiles/l3parcels/L3_SHP_M035_BOSTON.zip
  (Last-Modified 2026-10-30). The full zip is not kept; rerun the script with the dbf path to rebuild.

## Ground-floor retail rents (gathered 2026-12-01, for the zone / Washington Square pro formas)
- `ATB 2021 Shaws v Brookline (1717 Beacon retail rent).pdf` — Appellate Tax Board, Shaw's Supermarkets v. Brookline
  Assessors (ATB 2021-114 ff., decided 2021-03-31), from https://archives.lib.state.ma.us/handle/2452/850313.
  Board found NNN market rent $38.00/sf FY2017, $39.00 FY2018 (15,416 sf store), 4% vacancy, 6.0% cap rate; cites
  "$40.00 to $50.00" for smaller spaces in Washington Square. Checked against the PDF text.
- Town DPCD Commercial Area Vibrancy Reports (CoStar, town-wide average NNN asking): FINAL 2024 (Jan 29, 2025)
  https://www.brooklinema.gov/DocumentCenter/View/54400/2024-Commercial-Area-Vibrancy-Report p.7, $43.42;
  DRAFT 2025 (memo Dec 1, 2025) https://www.brooklinema.gov/DocumentCenter/View/63346 p.7, $31.03; p.4 storefront
  vacancy by area. Read in a browser by the research agent (Cloudflare blocks scripted download); not re-checked.
- Listings (asking, 2026): 473 Harvard St $48/sf (1,500 sf sublet, Crexi 1111302); 1035-1037 Commonwealth Ave,
  Boston, $60/sf new-construction shell (LoopNet 43378698); 1430-1440 Commonwealth Ave $39 NNN (LoopNet 33786725);
  462 Washington St Brighton $65 NNN (LoopNet 4102226); 23 Commonwealth Ave Chestnut Hill $50 (LoopNet 34973590);
  1290 Boylston Newton $50 (LoopNet 32031707); 1524 VFW Pkwy $20 NNN (LoopNet 24152301). Most Brookline storefront
  listings show "rate on request".

## Step 7: exempt and institutional lots (added 2026-12-04)

Used by `scripts/exempt_lots_comm_ave.py` and `notes/2026-12-04_step7_comm_ave_exempt_memo_DRAFT.md`. Read online
(not saved in data/; working copies in the session scratchpad only):
- M.G.L. c.40A s.3 (the Dover Amendment), https://malegislature.gov/Laws/GeneralLaws/PartI/TitleVII/Chapter40A/Section3
- M.G.L. c.59 s.5, Clause Third (charitable exemption), https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIX/Chapter59/Section5
- City of Boston PILOT program guidelines (25% of full tax, $15M threshold, up to 50% community-benefit credit),
  https://www.boston.gov/finance/payment-lieu-tax-pilot-program
- City of Boston and BU five-year PILOT agreement (July 21, 2026: $6.3M FY25 to $8.3M FY30, $104.3M over five years),
  https://www.boston.gov/news/city-boston-and-boston-university-announce-new-landmark-five-year-pilot-agreement
- Needham Select Board packet, May 27, 2020: Boston Children's Hospital PILOT Agreement tied to a zoning amendment
  (full-tax PILOT at office value, runs with the land, covers leases to exempt users),
  https://needhamma.gov/ArchiveCenter/ViewFile/Item/7870
Already in data/: Assessor extracts FY2015-FY2026 (above), MassGIS L3 FY2027, Brookline zoning by-law (Table 4.07 Use 10;
s.9.11), FY2026 and FY2027 Financial Plans (PILOT pages), BFAC Report 2020-02-05 (pp. 44-45, PILOTs and the One
Brookline Place tax-certainty agreement).

## Height and construction cost research (2026-12-07)
Findings, quotes and confidence flags in `notes/2026-12-07_height_cost_research.md`. Key sources (read online, not saved):
- 780 CMR 10th ed. Ch 2 definitions (MA high-rise = "more than 70 feet in height above grade plane"): https://www.mass.gov/doc/10th-edition-chapter-2-definitions/download
- 780 CMR 10th ed. Ch 4 and Ch 10 amendments: https://www.mass.gov/doc/10th-edition-chapter-4-special-detailed-requirements-based-on-use-and-occupancy/download , https://www.mass.gov/doc/10th-edition-chapter-10-means-of-egress/download
- IBC 2021 Ch 2, 4, 9, 10 (codes.iccsafe.org; blocks curl and headless Chrome, readable in Claude in Chrome).
- RLB Quarterly Construction Cost Report Q3 2026: https://www.rlb.com/wp-content/uploads/sites/4/2026/09/Q3-2026-QCR.pdf
- Terner Center, Hard Construction Costs (Mar 2020): https://ternercenter.berkeley.edu/wp-content/uploads/2020/08/Hard_Construction_Costs_March_2020.pdf
- BPDA Boston Mass Timber Accelerator Final Report (Apr 2024): https://www.bostonplans.org/getattachment/32d87fce-1912-4e7a-8558-9f52b9f4524a

- **DLS Tax Rates by Class** (Municipal Databank), checked 2026-12-07:
  `dls-gw.dor.state.ma.us/reports/rdPage.aspx?rdReport=PropertyTaxInformation.taxratesbyclass.taxratesbyclass&iclMuni=Brookline&iclYear=2025`
  (add more `iclYear=` params for other years). Brookline, per $1,000, residential / CIP:
  FY2021 9.80/15.99, FY2022 10.19/16.56, FY2023 9.97/16.70, FY2024 9.77/16.41, FY2025 9.87/16.56,
  FY2026 10.24/17.16, FY2027 10.71/17.94. FY2025 rates equal the per-class rates implied by the
  FY2026 classification hearing's new growth slide (new growth taxed at prior-year rates).
