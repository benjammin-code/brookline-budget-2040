"""
A cohort-component population and enrollment model built the way Cropper-McKibben built theirs
(Public Schools of Brookline Demographic Study 2023, revised 04/03/2024, "Methodology"), town-wide.

Purpose: learn what drives their forecast by rebuilding it, check that we can reproduce their
numbers from their own inputs, then swap in what has happened since, one input at a time.

Population (five-year age groups by sex, 2020 -> 2025 -> 2030 -> 2035):
  survivors  = population x five-year survival ratio (Massachusetts 2019 life tables, by sex)
  migrants   = survivors x a net migration factor for that age and sex. The factors are the
               residual from 2010 to 2020: what the 2020 Census counted, divided by what the 2010
               Census plus the decade's births, aged and survived, would have left. That is the
               residual method Cropper-McKibben describe ("net migration models were calculated
               using decennial Census (2010 and 2020), age-specific fertility and mortality data").
  births     = women by age x age-specific birth rates. The age pattern is the 2020-2024 ACS
               (table B13016) for Brookline and eight similar towns pooled (Brookline's own
               figures are too thin to use alone); the level is set so births match a target.
Enrollment (Cropper-McKibben's method):
  K and grade 1 = the population aged 5-9 x a ratio;
  grades 2-12   = last year's grade below x a grade-to-grade ratio;
  PK            = held level.

Runs (each changes one thing from the one above it):
  1 replicate     their births (2,940 / 3,080 / 3,140 per five years), their grade ratios, their
                  K and grade 1 ratios, from their FY2024 starting grades
  2 start fall 2026  the same, but starting from the October 1, 2026 grades
  3 actual births births 2020-2024 as counted (2,325), and from 2025 the birth rates of 2020-2024
                  applied to the women the model projects
  4 2010s child migration  the 2010s child migration factors instead of their adjusted ones
  5 recent ratios grade-to-grade, K and grade 1 ratios from the last five years of actual grades
  6 arrivals partly a count   run 5, but net child migration split into departures (a share of the
                  children here) and arrivals (a number of children, falling only as fast as DESE's
                  summer arrivals have fallen against the children here: an elasticity measured below)
  7 arrivals a fixed count    the same with arrivals that don't shrink at all as cohorts shrink

Arrivals and departures (runs 6 and 7). The Census gives only net migration. DESE's attrition rates
(the share of each grade not back on October 1) give summer departures; this October's grade minus the
part of last year's grade below that stayed gives summer arrivals. Grades 1-8, 2010-2019 against
2023-2025: arrivals fell less than the number of children enrolled, departures about in step.

Outputs:
  output/cohort_model_population.csv    population by age and sex, every run and year
  output/cohort_model_components.csv    births, deaths and net migration per period, every run
  output/cohort_model_enrollment.csv    enrollment by grade, every run, FY2025-FY2035
  output/cohort_model_migration.csv     the fitted 2010-2020 migration factors by age and sex
  output/cohort_model_methodology.md    the method, the checks and the results

Run from the project root:  python3 scripts/cohort_component_model.py
"""
import csv
import math
import os
import sys

import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import brookline_population_by_age as bpa  # noqa: E402

DEM = os.path.join(ROOT, "data", "demographics")
OUT = os.path.join(ROOT, "output")
G = bpa.FIVE_YR                      # 18 groups, 0-4 ... 85+
N = len(G)
SEXES = ("male", "female")
MALE_SHARE_AT_BIRTH = 0.512          # 105 boys per 100 girls, the usual human sex ratio at birth

# ------------------------------------------------------------------ inputs
def census_by_sex(year):
    """Five-year groups by sex from the P12 rows bpa already reads and validates."""
    p, sep, off, _ = {
        2010: ("census2010_sf1/brookline_2010_seg04.txt", ",", 144, ""),
        2020: ("census2020_dhc/brookline_2020_seg06.txt", "|", 144, ""),
    }[year]
    v = bpa.p12_from_row(os.path.join(DEM, p), sep, off)
    out = {}
    for s, base in (("male", 2), ("female", 26)):
        det = {a: v[base + i] for i, a in enumerate(bpa.P12_AGES)}
        out[s] = [sum(det[c] for c in bpa.FIVE_FROM_P12.get(g, [g])) for g in G]
    assert sum(out["male"]) + sum(out["female"]) == bpa.KNOWN_TOTALS[year]
    return out


def life_table(sex):
    """Single-year Lx (0..99) and the open 100+ Tx, Massachusetts 2019 (NCHS, NVSR 70-18)."""
    f = os.path.join(DEM, "life_tables", "MA_2019_%s.xlsx" % sex)
    rows = list(openpyxl.load_workbook(f, read_only=True).active.iter_rows(values_only=True))
    assert "2019" in rows[0][0] and sex in rows[0][0]
    data = [r for r in rows if isinstance(r[0], str) and (r[0][0].isdigit()) and r[4] is not None]
    assert len(data) == 101 and data[-1][0].startswith("100")
    L = [float(r[4]) for r in data[:100]] + [float(data[100][5])]   # last = T100
    l0 = float(data[0][2])
    return L, l0


def survival(sex, k=1.0):
    """Five-year survival ratios: S[g] carries group g into g+1; S[16] is the open 80+ -> 85+ ratio;
    sb carries births in a five-year period to ages 0-4 at its end. k scales the chance of dying
    (Brookline's deaths run well below what the state tables give for its age mix)."""
    L, l0 = life_table(sex)
    L5 = [sum(L[5 * g:5 * g + 5]) for g in range(17)]
    T85 = sum(L[85:])
    S = [L5[g + 1] / L5[g] for g in range(16)]
    S.append(T85 / (L5[16] + T85))          # 80-84 and 85+ -> 85+
    sb = L5[0] / (5 * l0)
    return [1 - k * (1 - x) for x in S], 1 - k * (1 - sb)


def births_by_year():
    b = {}
    with open(os.path.join(OUT, "brookline_resident_births.csv")) as fh:
        for r in csv.DictReader(fh):
            b[int(r["year"])] = int(r["resident_births"])
    b[2024] = 443   # Town Clerk, 2024 Annual Town Report, p.37
    b[2025] = 423   # Town Clerk, 2025 Annual Town Report, p.30
    return b


PEERS = ("Brookline", "Newton", "Cambridge", "Somerville", "Arlington", "Belmont", "Lexington",
         "Wellesley", "Needham")


def fertility_shape():
    """Births per woman per year by five-year age, 15-19 ... 45-49, pooled over the peer towns
    (ACS 2020-2024, B13016: women 15 to 50 who had a birth in the past 12 months, by age).
    Only the shape is used; the level is set to a births target."""
    acs = os.path.join(DEM, "acs5yr")
    names = {r["GEO_ID"]: r["name"] for r in csv.DictReader(open(os.path.join(acs, "ma_towns_geos_2024.csv")))}
    rows = [r for r in csv.DictReader(open(os.path.join(acs, "ma_towns_b13016_2024.csv")), delimiter="|")
            if names.get(r["GEO_ID"]) in PEERS]
    assert len(rows) == len(PEERS)
    rate = []
    for i in range(7):
        b = sum(int(r["B13016_E%03d" % (3 + i)]) for r in rows)
        n = sum(int(r["B13016_E%03d" % (11 + i)]) for r in rows)
        rate.append(b / (b + n))
    return rate                       # index 0 = 15-19 (group 3) ... 6 = 45-50 (group 9)


FERT_GROUPS = range(3, 10)

# ------------------------------------------------------------------ engine
def women_weighted(fem, shape):
    return sum(shape[i] * fem[g] for i, g in enumerate(FERT_GROUPS))


def step(pop, S, sb, mig, births_rule):
    """One five-year step. births_rule(women_start, women_end) -> births in the period."""
    new = {}
    for s in SEXES:
        p = pop[s]
        q = [0.0] * N
        for g in range(1, N - 1):
            q[g] = p[g - 1] * S[s][g - 1] * mig[s][g]
        q[N - 1] = (p[N - 2] + p[N - 1]) * S[s][-1] * mig[s][N - 1]
        new[s] = q
    B = births_rule(pop["female"], new["female"])
    for s in SEXES:
        share = MALE_SHARE_AT_BIRTH if s == "male" else 1 - MALE_SHARE_AT_BIRTH
        new[s][0] = B * share * sb[s] * mig[s][0]
    deaths = sum(pop[s][g] * (1 - S[s][g]) for s in SEXES for g in range(N - 2)) \
        + sum((pop[s][N - 2] + pop[s][N - 1]) * (1 - S[s][-1]) for s in SEXES) \
        + sum(B * (MALE_SHARE_AT_BIRTH if s == "male" else 1 - MALE_SHARE_AT_BIRTH) * (1 - sb[s]) for s in SEXES)
    return new, B, deaths


def fit_migration(p10, p20, S, sb, births):
    """Exact residual migration factors, 2010 -> 2020, one per age group and sex, solved in age
    order so that projecting 2010 forward with them reproduces the 2020 Census."""
    b1014 = sum(births[y] for y in range(2010, 2015))
    b1519 = sum(births[y] for y in range(2015, 2020))
    mig = {}
    for s in SEXES:
        share = MALE_SHARE_AT_BIRTH if s == "male" else 1 - MALE_SHARE_AT_BIRTH
        Ss, a, b = S[s], p10[s], p20[s]
        m = [1.0] * N
        m[0] = b[0] / (b1519 * share * sb[s])
        m[1] = b[1] / (b1014 * share * sb[s] * m[0] * Ss[0])
        for g in range(2, N - 1):          # cohort aged g-2 in 2010 is aged g in 2020
            m[g] = b[g] / (a[g - 2] * Ss[g - 2] * m[g - 1] * Ss[g - 1])
        # 85+: 2015's 80-84 and 85+ both survive into 2020's 85+ at the open ratio:
        #   b85 = So*m*( a75*S15*m16 + So*m*(a80+a85) )  -> quadratic in m
        So = Ss[-1]
        A = So * So * (a[N - 2] + a[N - 1])
        Bq = So * a[N - 3] * Ss[N - 3] * m[N - 2]
        m[N - 1] = (-Bq + math.sqrt(Bq * Bq + 4 * A * b[N - 1])) / (2 * A)
        mig[s] = m
    # check: projecting 2010 with these factors and the actual births reproduces 2020
    pop, it = {s: list(p10[s]) for s in SEXES}, iter([b1014, b1519])
    for _ in range(2):
        nb = next(it)
        pop, _, _ = step(pop, S, sb, mig, lambda w0, w1, nb=nb: nb)
    for s in SEXES:
        assert all(abs(x - y) < 1e-6 for x, y in zip(pop[s], p20[s])), "migration fit does not reproduce 2020"
    return mig


def project(p20, S, sb, mig, births_rule_for_period, periods=3):
    pops, comps = [p20], []
    pop = p20
    for k in range(periods):
        nxt, B, D = step(pop, S, sb, mig, births_rule_for_period(k))
        net = sum(sum(nxt[s]) for s in SEXES) - sum(sum(pop[s]) for s in SEXES) - B + D
        comps.append((B, D, net))
        pops.append(nxt)
        pop = nxt
    return pops, comps


def total(p):
    return sum(sum(p[s]) for s in SEXES)


def grp(p, g):
    return sum(p[s][g] for s in SEXES)


# ------------------------------------------------------------------ enrollment
GRADES = ["PK", "K"] + [str(g) for g in range(1, 13)]


def pop59_by_fall(pops):
    """Population aged 5-9 in each fall (year y = fall of FY y+1), linear between the 2020/25/30/35
    points, as Cropper-McKibben annualize ('all demographic trends ... are assumed to be linear')."""
    pts = {2020 + 5 * k: grp(p, 1) for k, p in enumerate(pops)}
    out = {}
    for y in range(2020, 2036):
        k0 = min(2030, 2020 + 5 * ((y - 2020) // 5))
        w = (y - k0) / 5
        out[y] = pts[k0] * (1 - w) + pts[k0 + 5] * w
    return out


def roll(start_fy, start_grades, last_fy, p59, kr, g1r, ratio_for):
    """kr, g1r: K and grade 1 per child aged 5-9 in the fall; ratio_for(fy, gi, n): ratio carrying
    grade gi-1 in fy-1 (n students) to grade gi in fy (gi = 3..13 for grades 2..12)."""
    out = {start_fy: list(start_grades)}
    for fy in range(start_fy + 1, last_fy + 1):
        prev = out[fy - 1]
        row = [prev[0], kr(fy) * p59[fy - 1], g1r(fy) * p59[fy - 1]]
        for gi in range(3, 14):
            row.append(prev[gi - 1] * ratio_for(fy, gi, prev[gi - 1]))
        out[fy] = row
    return out


def grade_tables():
    """HIST (actual grades, FY2014-FY2027) and CM_GRADES (Cropper-McKibben Appendix D) as literals
    from build_enrollment_workbook.py, read without running it (running it rewrites the workbook)."""
    import ast
    src = open(os.path.join(ROOT, "scripts", "build_enrollment_workbook.py")).read()
    found = {}
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ("HIST", "CM_GRADES"):
            found[node.targets[0].id] = ast.literal_eval(node.value)
    return found["HIST"], found["CM_GRADES"]


def dese_flows():
    """Summer departures and arrivals by grade, from DESE attrition rates and October 1 grade counts.
    Returns {fall: {grade_from: (enrolled_before, departures, arrivals)}} for grade_from 0 (K) .. 11;
    fall = the October the students are counted in (school year sy = fall + 1)."""
    d = os.path.join(ROOT, "data", "dese_enrollment")
    att = {int(r["sy"]): r for r in csv.DictReader(open(os.path.join(d, "attrition_brookline.csv")))
           if r["stu_grp"] == "All Students"}
    enr = {int(r["sy"]): r for r in csv.DictReader(open(os.path.join(d, "district_grade_enrollment.csv")))
           if r["dist_code"] == "00460000"}
    cols = ["k"] + ["g%d" % i for i in range(1, 13)]
    acol = ["gk"] + ["g%02d" % i for i in range(1, 12)]
    out = {}
    for sy in sorted(att):
        if sy - 1 not in enr or sy not in enr:
            continue
        row = {}
        for i in range(12):
            v = att[sy].get(acol[i] + "_pct")
            if not v:
                continue
            before = int(enr[sy - 1][cols[i] + "_cnt"])
            dep = float(v) * before
            row[i] = (before, dep, int(enr[sy][cols[i + 1] + "_cnt"]) - (before - dep))
        out[sy - 1] = row
    return out


def flow_summary(flows, falls, grades=range(0, 8)):
    """Average yearly enrolled, departures and arrivals over the falls, for moves out of the grades."""
    n = len(falls)
    tot = [sum(flows[f][g][j] for f in falls for g in grades) / n for j in range(3)]
    return tot


def project_split(p20, S, sb, mig, births_rule_for_period, d5, elast, ref, periods=3):
    """Like project(), but for the child groups (births -> 0-4, 0-4 -> 5-9, 5-9 -> 10-14) net
    migration = arrivals - departures, with departures a share d5 of the survivors and arrivals a
    number: the 2015-20 arrivals implied by the 2010s factor, scaled by (survivors / 2015-20
    survivors) ** elast. elast = 1 gives back project(); elast = 0 holds arrivals fixed."""
    pops, comps, pop = [p20], [], p20
    for k in range(periods):
        _, B, _ = step(pop, S, sb, mig, births_rule_for_period(k))   # births don't depend on child migration
        m2 = {s: list(mig[s]) for s in SEXES}
        for s in SEXES:
            share = MALE_SHARE_AT_BIRTH if s == "male" else 1 - MALE_SHARE_AT_BIRTH
            surv = [B * share * sb[s], pop[s][0] * S[s][0], pop[s][1] * S[s][1]]
            for g in range(3):
                arrivals = ref[s][g] * (mig[s][g] - 1 + d5) * (surv[g] / ref[s][g]) ** elast
                m2[s][g] = 1 - d5 + arrivals / surv[g]
        nxt, B, D = step(pop, S, sb, m2, births_rule_for_period(k))
        net = total(nxt) - total(pop) - B + D
        comps.append((B, D, net))
        pops.append(nxt)
        pop = nxt
    return pops, comps


def split_reference(p10, S, sb, mig, births):
    """Child survivors in the 2015 -> 2020 step of the 2010s fit (the reference for arrivals)."""
    b1014 = sum(births[y] for y in range(2010, 2015))
    b1519 = sum(births[y] for y in range(2015, 2020))
    p15, _, _ = step({s: list(p10[s]) for s in SEXES}, S, sb, mig, lambda a, b: b1014)
    ref = {}
    for s in SEXES:
        share = MALE_SHARE_AT_BIRTH if s == "male" else 1 - MALE_SHARE_AT_BIRTH
        ref[s] = [b1519 * share * sb[s], p15[s][0] * S[s][0], p15[s][1] * S[s][1]]
    return ref


CM_BIRTHS = [2940, 3080, 3140]               # Appendix C, district: births 2020-25, 2025-30, 2030-35
CM_DEATHS = [1730, 1830, 1980]
CM_NETMIG = [1230, 1540, 1310]
CM_TOTAL = {2020: 63190, 2025: 65630, 2030: 68430, 2035: 70920}
CM_AGE = {0: {2020: 3080, 2025: 3230, 2030: 3450, 2035: 3440},     # 0-4
          1: {2020: 3460, 2025: 3320, 2030: 3490, 2035: 3660},     # 5-9
          2: {2020: 3640, 2025: 3610, 2030: 3520, 2035: 3710}}     # 10-14


def build(k, p10, p20, births):
    S, sb = {}, {}
    for s in SEXES:
        S[s], sb[s] = survival(s, k)
    return S, sb, fit_migration(p10, p20, S, sb, births)


def adjusted(mig, adj):
    """Multiply the child migration factors (births -> 0-4, 0-4 -> 5-9, 5-9 -> 10-14) by adj."""
    return {s: [m * (adj[g] if g < len(adj) else 1.0) for g, m in enumerate(mig[s])] for s in SEXES}


def fit_1d(f, lo=0.5, hi=2.0):
    """Minimise a unimodal f on [lo, hi] (golden section)."""
    r = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    for _ in range(80):
        c, d = b - r * (b - a), a + r * (b - a)
        if f(c) < f(d):
            b = d
        else:
            a = c
    return (a + b) / 2


def main():
    HIST, CM = grade_tables()
    p10, p20 = census_by_sex(2010), census_by_sex(2020)
    births = births_by_year()
    shape = fertility_shape()
    actual_2020_24 = sum(births[y] for y in range(2020, 2025))

    def fixed(seq):
        return lambda k: (lambda a, b, B=seq[k]: B)

    # 1. mortality: scale the state tables so 2020-25 deaths match theirs (1,730; the Town Clerk
    #    recorded 337 in 2024, about the same rate)
    def deaths_gap(k):
        S, sb, mig = build(k, p10, p20, births)
        _, comps = project(p20, S, sb, mig, fixed(CM_BIRTHS), periods=1)
        return comps[0][1] - CM_DEATHS[0]
    lo, hi = 0.2, 1.2
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if deaths_gap(mid) < 0 else (lo, mid)
    MORT_K = (lo + hi) / 2
    S, sb, mig = build(MORT_K, p10, p20, births)
    S1, sb1, mig1 = build(1.0, p10, p20, births)   # unscaled, for the record

    # 2. their child migration: the multipliers on the 2010s child factors that reproduce their
    #    0-4, 5-9 and 10-14 counts in 2025-2035 from their births
    adj = [1.0, 1.0, 1.0]
    for g in range(3):
        def err(x, g=g):
            a = adj[:g] + [x] + adj[g + 1:]
            pops, _ = project(p20, S, sb, adjusted(mig, a), fixed(CM_BIRTHS))
            return sum((grp(pops[k], g) - CM_AGE[g][2020 + 5 * k]) ** 2 for k in (1, 2, 3))
        adj[g] = fit_1d(err)
    mig_cm = adjusted(mig, adj)

    # 3. birth-rate levels: theirs (2020-25) and the actual 2020-24 count, on the peer age pattern
    w0 = women_weighted(p20["female"], shape)

    def level_for(births_5yr, m):
        pops, _ = project(p20, S, sb, m, fixed([births_5yr] * 3), periods=1)
        return births_5yr / 5 / ((w0 + women_weighted(pops[1]["female"], shape)) / 2)

    def level_rule(level, first=None):
        def rule(k):
            if k == 0 and first is not None:
                return lambda a, b: first
            return lambda a, b: 5 * level * (women_weighted(a, shape) + women_weighted(b, shape)) / 2
        return rule

    lvl_cm = level_for(CM_BIRTHS[0], mig_cm)
    lvl_act = level_for(actual_2020_24, mig)

    pop_runs = {
        "A their births, 2010s migration": project(p20, S, sb, mig, fixed(CM_BIRTHS)),
        "B their births, their child migration (replication)": project(p20, S, sb, mig_cm, fixed(CM_BIRTHS)),
        "C actual births, their child migration": project(p20, S, sb, mig_cm, level_rule(lvl_act, actual_2020_24)),
        "D actual births, 2010s migration": project(p20, S, sb, mig, level_rule(lvl_act, actual_2020_24)),
    }

    # arrivals and departures: DESE summer flows, grades K-7 -> 1-8
    flows = dese_flows()
    F10, F_recent = list(range(2010, 2020)), [2023, 2024, 2025]
    e10, dep10, arr10 = flow_summary(flows, F10)
    er, depr, arrr = flow_summary(flows, F_recent)
    ELAST = math.log(arrr / arr10) / math.log(er / e10)
    D5 = 1 - (1 - dep10 / e10) ** 5          # share of a cohort leaving over five years, 2010s rate
    ref = split_reference(p10, S, sb, mig, births)
    pop_runs["E actual births, arrivals partly a count"] = project_split(
        p20, S, sb, mig, level_rule(lvl_act, actual_2020_24), D5, ELAST, ref)
    pop_runs["F actual births, arrivals a fixed count"] = project_split(
        p20, S, sb, mig, level_rule(lvl_act, actual_2020_24), D5, 0.0, ref)
    p59 = {n: pop59_by_fall(v[0]) for n, v in pop_runs.items()}

    # ---- enrollment
    cm_p59_fall = {}
    for y in range(2020, 2036):
        k0 = min(2030, 2020 + 5 * ((y - 2020) // 5))
        w = (y - k0) / 5
        cm_p59_fall[y] = CM_AGE[1][k0] * (1 - w) + CM_AGE[1][k0 + 5] * w
    cm_kr = {fy: CM[fy][1] / cm_p59_fall[fy - 1] for fy in range(2025, 2035)}
    cm_g1r = {fy: CM[fy][2] / cm_p59_fall[fy - 1] for fy in range(2025, 2035)}

    def clamp(d, fy):
        return d[max(min(fy, max(d)), min(d))]

    def cm_ratio(fy, gi, n=None):        # the grade-to-grade ratio their own table implies, year by year
        f = min(fy, 2034)
        return CM[f][gi] / CM[f - 1][gi - 1]


    rec = {gi: sum(HIST[y][gi] / HIST[y - 1][gi - 1] for y in range(2023, 2028)) / 5 for gi in range(3, 14)}
    pD = p59["D actual births, 2010s migration"]
    rec_kr = sum(HIST[fy][1] / pD[fy - 1] for fy in range(2023, 2028)) / 5
    rec_g1r = sum(HIST[fy][2] / pD[fy - 1] for fy in range(2023, 2028)) / 5

    # grade-to-grade with arrivals partly a count: departures at DESE's recent rate for that grade,
    # arrivals = what the recent net ratio leaves, as a number scaled by (cohort / recent cohort) ** e
    split_g = {}
    for gi in range(3, 14):
        gfrom = gi - 2                      # DESE grade index of the grade below (1 = grade 1)
        fs = [f for f in range(2022, 2026) if gfrom in flows.get(f, {})]
        a = sum(flows[f][gfrom][1] / flows[f][gfrom][0] for f in fs) / len(fs)
        refn = sum(HIST[y - 1][gi - 1] for y in range(2023, 2028)) / 5
        split_g[gi] = (a, (rec[gi] - 1 + a) * refn, refn)

    def split_ratio(e):
        def r(fy, gi, n):
            a, arr, refn = split_g[gi]
            return 1 - a + arr * (n / refn) ** e / n
        return r
    their_k = (lambda fy: clamp(cm_kr, fy)), (lambda fy: clamp(cm_g1r, fy))

    B_, C_, D_, E_, F_ = (p59[n] for n in list(pop_runs)[1:])
    runs = {
        "1 replication": roll(2024, CM[2024], 2035, B_, *their_k, cm_ratio),
        "2 start from fall 2026": roll(2027, HIST[2027], 2035, B_, *their_k, cm_ratio),
        "3 actual births": roll(2027, HIST[2027], 2035, C_, *their_k, cm_ratio),
        "4 2010s child migration": roll(2027, HIST[2027], 2035, D_, *their_k, cm_ratio),
        "5 recent grade ratios": roll(2027, HIST[2027], 2035, D_, lambda fy: rec_kr, lambda fy: rec_g1r,
                                      lambda fy, gi, n: rec[gi]),
        "6 arrivals partly a count": roll(2027, HIST[2027], 2035, E_, lambda fy: rec_kr, lambda fy: rec_g1r,
                                          split_ratio(ELAST)),
        "7 arrivals a fixed count": roll(2027, HIST[2027], 2035, F_, lambda fy: rec_kr, lambda fy: rec_g1r,
                                         split_ratio(0.0)),
    }

    # ---- write outputs
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "cohort_model_population.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["run", "year", "sex", "age_group", "population"])
        for name, (pops, _) in pop_runs.items():
            for k, p in enumerate(pops):
                for s in SEXES:
                    for g in range(N):
                        w.writerow([name, 2020 + 5 * k, s, G[g], round(p[s][g], 1)])
    with open(os.path.join(OUT, "cohort_model_components.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["run", "period", "births", "deaths", "net_migration", "population_end"])
        for name, (pops, comps) in pop_runs.items():
            for k, (B, D, M) in enumerate(comps):
                w.writerow([name, "%d-%d" % (2020 + 5 * k, 2025 + 5 * k), round(B), round(D), round(M),
                            round(total(pops[k + 1]))])
        for k in range(3):
            w.writerow(["Cropper-McKibben Appendix C", "%d-%d" % (2020 + 5 * k, 2025 + 5 * k), CM_BIRTHS[k],
                        CM_DEATHS[k], CM_NETMIG[k], CM_TOTAL[2025 + 5 * k]])
    with open(os.path.join(OUT, "cohort_model_migration.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["age_group_entered", "sex", "net_migration_factor_2010s", "their_child_adjustment",
                    "survival_into_group", "survival_unscaled_MA_2019", "census_2010", "census_2020"])
        for s in SEXES:
            for g in range(N):
                sv = sb[s] if g == 0 else S[s][g - 1] if g < N - 1 else S[s][-1]
                sv1 = sb1[s] if g == 0 else S1[s][g - 1] if g < N - 1 else S1[s][-1]
                w.writerow([G[g], s, round(mig[s][g], 4), round(adj[g], 4) if g < 3 else "",
                            round(sv, 4), round(sv1, 4), p10[s][g], p20[s][g]])
    with open(os.path.join(OUT, "cohort_model_enrollment.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["run", "fiscal_year", "K-8", "9-12", "PK-12"] + GRADES)
        for name, r in list(runs.items()) + [("Cropper-McKibben", CM), ("actual", HIST)]:
            for fy in sorted(r):
                if fy >= 2024:
                    row = r[fy]
                    w.writerow([name, fy, round(sum(row[1:10])), round(sum(row[10:14])), round(sum(row))]
                               + [round(x) for x in row])

    # ---- report
    L = []
    P = L.append
    P("Mortality scale on MA 2019 life tables: %.3f (unscaled 2020-25 deaths would be %.0f)"
      % (MORT_K, project(p20, S1, sb1, mig1, fixed(CM_BIRTHS), 1)[1][0][1]))
    P("Their child migration vs the 2010s pattern (multipliers): births->0-4 %.3f, 0-4->5-9 %.3f, 5-9->10-14 %.3f"
      % tuple(adj))
    P("Birth-rate level: theirs %.3f, actual 2020-24 %.3f (%.0f%% lower). Implied TFR on the peer pattern: %.2f vs %.2f"
      % (lvl_cm, lvl_act, 100 * (1 - lvl_act / lvl_cm), 5 * sum(shape) * lvl_cm, 5 * sum(shape) * lvl_act))
    P("")
    P("Population, total and by age")
    P("  %-52s %7s %7s %7s %7s" % ("", 2020, 2025, 2030, 2035))
    P("  %-52s %7d %7d %7d %7d" % (("Cropper-McKibben, total",) + tuple(CM_TOTAL[y] for y in (2020, 2025, 2030, 2035))))
    for n, (pops, _) in pop_runs.items():
        P("  %-52s %7.0f %7.0f %7.0f %7.0f" % ((n,) + tuple(total(p) for p in pops)))
    for g, lab in ((0, "0-4"), (1, "5-9"), (2, "10-14")):
        P("  %-52s %7d %7d %7d %7d" % (("Cropper-McKibben, " + lab,) + tuple(CM_AGE[g][y] for y in (2020, 2025, 2030, 2035))))
        for n, (pops, _) in pop_runs.items():
            P("  %-52s %7.0f %7.0f %7.0f %7.0f" % ((n[:44] + ", " + lab,) + tuple(grp(p, g) for p in pops)))
    P("")
    P("Components per five years (births / deaths / net migration)")
    P("  %-52s %s" % ("Cropper-McKibben", "   ".join("%5d %5d %5d" % (CM_BIRTHS[k], CM_DEATHS[k], CM_NETMIG[k]) for k in range(3))))
    for n, (_, comps) in pop_runs.items():
        P("  %-52s %s" % (n, "   ".join("%5.0f %5.0f %5.0f" % c for c in comps)))
    P("")
    P("Backtest, kindergarten and grade 1 (fall 2024-2026) from each population x their ratios")
    for fy in (2025, 2026, 2027):
        cells = ["actual %d/%d" % (HIST[fy][1], HIST[fy][2]), "theirs %d/%d" % (CM[fy][1], CM[fy][2])]
        for n in list(pop_runs)[1:]:
            cells.append("%s %.0f/%.0f" % (n[0], clamp(cm_kr, fy) * p59[n][fy - 1], clamp(cm_g1r, fy) * p59[n][fy - 1]))
        P("  FY%d  " % fy + "   ".join(cells))
    P("")
    P("K-8 enrollment by run")
    names = list(runs) + ["Cropper-McKibben", "actual"]
    P("  FY    " + "".join("%-26s" % n for n in names))
    for fy in range(2025, 2036):
        cells = [sum(r[fy][1:10]) if fy in r else None for r in list(runs.values()) + [CM, HIST]]
        P("  %d  " % fy + "".join("%-26s" % ("" if c is None else "%.0f" % c) for c in cells))
    P("")
    P("High school (9-12) by run")
    for fy in (2028, 2030, 2032, 2034):
        cells = [sum(r[fy][10:14]) if fy in r else None for r in list(runs.values()) + [CM]]
        P("  %d  " % fy + "".join("%-26s" % ("" if c is None else "%.0f" % c) for c in cells))
    P("")
    P("Grade-to-grade ratios: theirs FY2028 / FY2033 vs actual average FY2023-27")
    for gi in range(3, 14):
        P("  %s->%s  %.3f / %.3f   %.3f" % (GRADES[gi - 1], GRADES[gi], cm_ratio(2028, gi), cm_ratio(2033, gi), rec[gi]))
    P("")
    P("Summer flows, grades K-7 -> 1-8 (DESE attrition x October 1 counts); arrivals = this October's grade")
    P("  minus the part of last year's grade below that stayed")
    P("  fall   enrolled  departures  arrivals   dep%   arr%")
    for f in sorted(flows):
        e_, d_, a_ = flow_summary(flows, [f])
        P("  %d   %6.0f   %8.0f   %8.0f   %4.1f   %4.1f" % (f, e_, d_, a_, 100 * d_ / e_, 100 * a_ / e_))
    P("  2010-19 average: enrolled %.0f, departures %.0f, arrivals %.0f; 2023-25: %.0f, %.0f, %.0f"
      % (e10, dep10, arr10, er, depr, arrr))
    P("  Arrivals elasticity to enrolled (0 = a fixed count, 1 = a rate): %.2f. Departures over five years: %.1f%%"
      % (ELAST, 100 * D5))
    P("  Grades 1-12 from DESE, 2010-19 vs 2023-25:")
    a1, b1, c1 = flow_summary(flows, F10, range(12)); a2, b2, c2 = flow_summary(flows, F_recent, range(12))
    P("    enrolled %.0f -> %.0f (%+.0f%%), departures %.0f -> %.0f (%+.0f%%), arrivals %.0f -> %.0f (%+.0f%%)"
      % (a1, a2, 100 * (a2 / a1 - 1), b1, b2, 100 * (b2 / b1 - 1), c1, c2, 100 * (c2 / c1 - 1)))
    P("K per child 5-9: theirs %.3f-%.3f; ours on run D %.3f. Grade 1: theirs %.3f-%.3f; ours %.3f"
      % (min(cm_kr.values()), max(cm_kr.values()), rec_kr, min(cm_g1r.values()), max(cm_g1r.values()), rec_g1r))
    # The budget forecast carries runs 6 and 7 as its "Families moving in" setting (an adjustment to
    # NESDEC's rates, as Cropper-McKibben adjusted the 2010s rates). Check that the settings it uses
    # are still the nearest fit to these runs' PK-12 gain over run 5, FY2028-35.
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import expense_driver_forecast as edf
    e0 = edf.enrollment_path(0.0)
    pk12 = {n: {fy: sum(r[fy]) for fy in r} for n, r in runs.items()}
    P("")
    P("Families moving in, the budget forecast's setting nearest each run (PK-12 gain over run 5, FY2028-35)")
    for n, used in (("6 arrivals partly a count", edf.MIGRATION_MEASURED), ("7 arrivals a fixed count", edf.MIGRATION_FIXED_COUNT)):
        def err(m, n=n):
            e = edf.enrollment_path(m)
            return sum((e[fy] - e0[fy] - (pk12[n][fy] - pk12["5 recent grade ratios"][fy])) ** 2 for fy in range(2028, 2036))
        best = min((err(i / 10000), i / 10000) for i in range(-100, 400))[1]
        e = edf.enrollment_path(used)
        worst = max(abs(e[fy] - e0[fy] - (pk12[n][fy] - pk12["5 recent grade ratios"][fy])) for fy in range(2028, 2036))
        P("  %s: best fit %.2f point a year; the forecast uses %.2f, at most %.0f students off a year"
          % (n, 100 * best, 100 * used, worst))
        assert abs(best - used) <= 0.001, "update MIGRATION_* in expense_driver_forecast.py: best fit %.4f" % best
    print("\n".join(L))
    with open(os.path.join(OUT, "cohort_model_report.txt"), "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
