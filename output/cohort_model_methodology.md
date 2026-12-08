# Rebuilding Cropper-McKibben's forecast: method, checks and results

Script: `scripts/cohort_component_model.py` (run from the project root). Written 2026-11-03.
Purpose: rebuild the School Department's 2023 demographic study (Cropper-McKibben, *Public Schools of
Brookline Demographic Study 2023*, revised 04/03/2024) with its own method, check that it reproduces their
numbers from their inputs, then swap in what has happened since, one input at a time. Town-wide only; they
also forecast each school district, which this does not.

## Method

**Population**, five-year age groups by sex, 2020 → 2025 → 2030 → 2035, starting from the 2020 Census
(their launch year; their 2020 total, 63,190, is the Census's 63,191).

| Piece | What we use | Their method |
|---|---|---|
| Survival | Massachusetts 2019 life tables by sex (NCHS), with the chance of dying scaled by 0.634 so 2020-25 deaths are 1,730. That is their figure, and it matches the Town Clerk's 337 deaths in 2024. The unscaled state tables give 2,729. | "mortality data" from DPH |
| Net migration | Residual, 2010 → 2020: the 2020 Census divided by what the 2010 Census plus the decade's births, aged and survived, would have left. One factor per age group and sex, solved so that projecting 2010 forward reproduces 2020 exactly (the script checks this). | The same residual method, "then adjusted using demographic and economic factors" |
| Births | Women by age × a birth-rate pattern by age, from ACS 2020-24 table B13016 pooled over Brookline and eight similar towns (Brookline alone shows 0 births at 25-29, ±32). The pattern peaks at 35-39. Its level is set to a births target. | Age-specific fertility; total fertility rate 1.07 |

**Enrollment**, by their method:
- Kindergarten and grade 1 = the population aged 5-9 that fall × a ratio.
- Grades 2-12 = last year's grade below × a grade-to-grade ratio.
- PK is held level.
- Population between the five-year points is linear, as they annualize.

## Replication

Their child-migration adjustment is measured, not assumed. These multipliers on the 2010s factors reproduce
their 0-4, 5-9 and 10-14 counts for 2025-2035 from their births:

| Move | Multiplier on the 2010s pattern |
|---|---|
| births → 0-4 | 1.07 |
| 0-4 → 5-9 | 1.12 |
| 5-9 → 10-14 | 0.90 |

So their forecast has about 7% and 12% more net in-migration of young children than Brookline saw from 2010 to
2020, offset by more out-migration at 5-9 to 10-14.

With those multipliers, their births and the grade ratios their own table implies, run 1 gives K-8 within
about 10 students of theirs every year through FY2034 (5,080 vs 5,075).

The total population runs 700-1,000 above theirs. The gap is in adults, whose migration they also adjusted,
and in their method adult migration doesn't reach enrollment: only the 5-9 population does.

## Results: K-8 enrollment, each run changing one thing

| Run | Change | FY2030 | FY2034 |
|---|---|---|---|
| Cropper-McKibben | (published) | 4,684 | 5,075 |
| 1 replication | their inputs | 4,676 | 5,080 |
| 2 | start from the October 1, 2026 grades | 4,644 | 5,051 |
| 3 | actual births 2020-24 (2,325, not 2,940); then their 2020-25 birth rate, 21% lower than theirs, applied to the women the model projects | 4,351 | 4,185 |
| 4 | the 2010s child migration instead of their adjusted rates | 4,097 | 3,623 |
| 5 | grade-to-grade, K and grade 1 ratios from the last five years of actual grades | 4,130 | 3,656 |
| 6 | arrivals a number falling with elasticity 0.63, departures a rate (below) | 4,247 | 3,959 |
| 7 | arrivals a fixed number | 4,434 | 4,380 |
| Base case (NESDEC adjusted for births), for comparison | | 4,057 | 3,595 |

PK-12 in FY2034: run 5 gives 5,937 and the base case 5,941.

Of the 1,420-student gap in FY2034:
- births are about 870;
- the extra child in-migration they assumed is about 560;
- the starting point and grade ratios net to almost nothing.

## Arrivals and departures (runs 6 and 7)

The Census residual is net migration. Applied as a rate, it makes arrivals shrink with the children already in
town. Departures do come from those children, but arrivals come from homes opening up and from many places: of
the students who joined the schools in summer 2024, 2025 and 2026, 339 of 423, 289 of 391 and 233 of the 315
classified came from outside Massachusetts (PSB Enrollment Report, October 28, 2026, slide 17). Brookline's
births fell 21% from 2015-19 to 2020-23.

**Measured flows.** DESE publishes, for each grade, the share of students enrolled at the end of one year who are
not enrolled in the district on October 1 of the next (`data/dese_enrollment/attrition_brookline.csv`). Departures
= that share × last year's grade; arrivals = this October's next grade − (last year's grade − departures). Grades
K-7 → 1-8:

| | Enrolled | Departures | Arrivals |
|---|---|---|---|
| 2010-2019 average | 4,661 | 417 (8.9%) | 384 (8.2%) |
| 2023-2025 average | 4,121 | 356 (8.6%) | 356 (8.6%) |
| Change | -12% | -15% | -7% |

Arrivals fell with an elasticity of 0.63 to enrollment (0 = a fixed number, 1 = a rate). Fall 2020 (792 left,
126 arrived) is the pandemic. The derived arrivals also include students repeating a grade and returns from
out-of-district placements. The School Department's own summer counts (new students 454, 423, 391, 370 for fall
2023-2026) run below the derived figures, which are an upper measure; its withdrawals (325, 460, 417, 242) include
transfers to private schools by families who stay in town, as DESE's do.

**Model.** For births → 0-4, 0-4 → 5-9 and 5-9 → 10-14, net migrants = arrivals − departures. Departures are
37.4% of the survivors over five years (the 2010s yearly rate, 8.9%, compounded). Arrivals are the number the
2010s factor implies in the 2015-20 step, scaled by (survivors / 2015-20 survivors) ^ elasticity. Elasticity 1
gives back run D exactly. Grades 2-12 use the same split: departures at each grade's DESE rate (2022-25), arrivals
as what the recent net ratio leaves, as a number scaled the same way. K and grade 1 use run 5's ratios.

| Run | FY2030 K-8 | FY2034 K-8 | FY2034 PK-12 |
|---|---|---|---|
| 5 rates | 4,130 | 3,656 | 5,937 |
| 6 arrivals, elasticity 0.63 | 4,247 | 3,959 | 6,255 |
| 7 arrivals a fixed number | 4,434 | 4,380 | 6,695 |

Sensitivity of run 6 in FY2034 K-8: departures half as large (if half of them are families staying in town and
switching to private school), 3,845; elasticity 0.44 (an earlier, rougher window), 4,098.

Backtest, K + grade 1, fall 2024-2026, actual 943, 944, 878: run D's population misses by -56, -53, -33; run
E's by -42, -35, -7; run F's by -17, -3, +40; Cropper-McKibben's rates on actual births by +26, +52, +77. Run E
fits best, but three years are not enough to choose. Fall 2027 (482 births in 2022) and fall 2028 (422 in 2023)
will test it.

## Checks and caveats

**Backtest, kindergarten and grade 1, fall 2024-2026** (actual K/G1 against the model):

| Fall | Actual | Their migration (run 3) | 2010s migration (run 4) |
|---|---|---|---|
| 2024 | 473/470 | 499/470 | 457/430 |
| 2025 | 453/491 | 494/502 | 442/449 |
| 2026 | 410/468 | 483/472 | 427/418 |

Both runs are within about 5%. Run 3's miss grows each year (+26, +52, +77 in K + G1), while run 4's shrinks
(-56, -53, -33). The split runs (above) fit better than either.

**Their births rise faster than their birth rate implies.** Holding their 2020-25 rate gives about 2,900 births
in 2025-30 and 2,910 in 2030-35, against their 3,080 and 3,140. The extra comes from a rising birth rate or from
more women than this model projects.

**Fertility pattern.** The age pattern comes from peer towns, not Brookline alone. Only its shape matters for
how births respond to a changing age mix; the level is set to the births target.

**Housing** is not added separately. The 2010s migration factors carry the 2010s pace: 1,513 more housing
units, 2010 to 2020 Census, about 150 a year. Their 1,500 units over 2020-34 is a slightly slower pace. Our
pipeline is faster, and the base case adds its students separately.

## Outputs

| File | Contents |
|---|---|
| `output/cohort_model_population.csv` | population by run, year, sex and age group |
| `output/cohort_model_components.csv` | births, deaths and net migration per five years, by run, beside theirs |
| `output/cohort_model_migration.csv` | the 2010s migration factors, their child adjustment, survival scaled and unscaled, the Census counts |
| `output/cohort_model_enrollment.csv` | enrollment by grade, K-8, 9-12 and PK-12, by run, with theirs and the actual counts |
| `output/cohort_model_report.txt` | the printed summary |
