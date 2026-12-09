"""What building permits already say about the next few years of new growth.

Taxable building permits (estimated cost, summed once per permit, by calendar year issued, on parcels
that are not mostly tax-exempt on the FY2025 roll: Town schools, fire stations, churches and the like
add no new growth) against the REAL ESTATE part of the certified new growth valuation three fiscal
years later. Business equipment (personal property) is part of certified new growth but is not built
under building permits, so it is taken out: its new growth tax for FY2022-FY2025 is the Board of
Assessors' share of the prior levy limit (classification hearings, as in new_growth_scenario_forecast),
turned into value at that year's commercial rate (commercial new growth tax over value, DLS); FY2026
and FY2027 are the hearings' own figures. Fit: permits 2019-2024 against real estate new growth
FY2022-FY2027 (DLS new growth, data/2026 MA state new growth for all towns 20 years.xlsx, plus FY2027
from the DLS New Growth Analysis, certified 2026-12). Applied to the 2025 permits, that gives expected
real estate new growth for FY2028, compared with the base case's real estate new growth (its total less
business equipment, which keeps its own trend in both).

FY2027 was the first test (2026-12-08): the 2024 permits had pointed to about $188M of real estate new
growth (fit 2019-2023, published Oct-Nov 2026); the state certified $195.6M. Kept in the output as
check_fy2027.

New growth is taxed at the prior year's rate; the conversion uses FY2027's ratio of real estate new
growth tax to value (FY2026 rates). The effect on the base case is the levy those dollars carry forward
(2.5% a year), FY2028 only, with new growth returning to the trend after that.

The current year's permits are annualized seasonally: divided by the median share of a year's taxable
permit dollars issued by the same day in 2018-2025 (2026-11-30), not by the share of days elapsed.

Writes output/permit_leading_indicator.json and .csv."""
import json
import statistics
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "output"
FIT_YEARS = range(2019, 2025)      # permit years whose new growth (FY2022-27) has a business-equipment split
PP_SHARE_OF_PRIOR_LIMIT = {2022: 0.002374, 2023: 0.002164, 2024: 0.002629, 2025: 0.002011}
PP_FY2026 = (50_570_310, 837_444)  # value, tax: FY2026 classification hearing, slide 6
PP_FY2027 = (54_591_790, 936_795)  # value, tax: FY2027 classification hearing (Nov 10, 2026), slide 6
# FY2027 certified (DLS New Growth Analysis, 2026-12-08): residential value, residential applied, total value,
# total applied, prior-year levy limit
NG_FY2027 = (178_724_325, 1_830_137, 250_188_386, 3_056_460, 303_973_332)
# what the 2024 permits pointed to before FY2027 was certified (fit 2019-2023; as published Oct-Nov 2026)
FY2027_EXPECTED = dict(mid=188_457_324, low=172_697_788, high=237_638_881)


def main():
    f = pd.read_csv(DATA / "permits_cache" / "foia_joined.csv", low_memory=False).drop_duplicates("RECORD ID")
    f["d"] = pd.to_datetime(f["DATE ISSUED"], errors="coerce")
    f["c"] = pd.to_numeric(f["Estimated Cost"], errors="coerce").fillna(0)
    roll = pd.read_csv(ROOT / "land-value-map/output/parcel_history_fy17_25.csv")
    r25 = roll[roll.fy == 2025].groupby("block_lot")[["tot_value", "exm_value"]].sum()
    exempt = set(r25[r25.exm_value > 0.5 * r25.tot_value].index)
    f["taxable"] = ~f.block_lot.isin(exempt)
    last = f.d.max()

    ng = pd.read_excel(DATA / "2026 MA state new growth for all towns 20 years.xlsx", sheet_name="data", header=None)
    ng = ng[ng[1].astype(str).str.strip() == "Brookline"]
    col = lambda k: pd.Series(ng[k].astype(float).values, index=ng[2].astype(int).values)
    val, applied, res_val, res_app, py_limit = col(5), col(6), col(3), col(4), col(8)
    for ser, v in zip((res_val, res_app, val, applied, py_limit), NG_FY2027):
        ser.loc[2027] = v
    pp_val, pp_tax = {2026: PP_FY2026[0], 2027: PP_FY2027[0]}, {2026: PP_FY2026[1], 2027: PP_FY2027[1]}
    for fy, sh in PP_SHARE_OF_PRIOR_LIMIT.items():
        com_rate = (applied[fy] - res_app[fy]) / (val[fy] - res_val[fy])
        pp_tax[fy] = sh * py_limit[fy]
        pp_val[fy] = pp_tax[fy] / com_rate
    re_val = {fy: val[fy] - pp_val[fy] for fy in pp_val}

    rows = []
    for y in range(2018, last.year + 1):
        a = f[f.d.dt.year == y]
        rows.append(dict(permit_year=y, all_permits=a.c.sum(), exempt_permits=a[~a.taxable].c.sum(),
                         taxable_permits=a[a.taxable].c.sum(), new_growth_fy=y + 3,
                         certified_valuation=val.get(y + 3), business_equipment=pp_val.get(y + 3),
                         real_estate_valuation=re_val.get(y + 3), partial_year=(y == last.year)))
    t = pd.DataFrame(rows)
    fit = t[t.permit_year.isin(FIT_YEARS)]
    ratios = (fit.real_estate_valuation / fit.taxable_permits).tolist()
    med, lo, hi = statistics.median(ratios), min(ratios), max(ratios)

    import new_growth_scenario_forecast as ngs
    ngs.USE_PERMITS = False   # compare the permits with the trend, not with themselves
    import expense_driver_forecast as edf
    g = edf.chca_growth_frame("approved")
    g = g[g.scenario == "trend_continues"].set_index("fiscal_year")
    cols = ["new_growth_res_new_dollars", "new_growth_res_reno_dollars", "new_growth_com_new_dollars",
            "new_growth_com_reno_dollars", "new_growth_com_personal_property_dollars"]
    base_ng = g[cols[:4]].sum(axis=1)                      # real estate only; business equipment keeps its trend
    conv = (applied[2027] - pp_tax[2027]) / re_val[2027]   # tax per dollar of real estate new growth, FY2027
    out = dict(last_permit=str(last.date()), ratio_median=round(med, 3), ratio_min=round(lo, 3),
               ratio_max=round(hi, 3), conversion_fy2027=round(conv, 6), fit_years=[min(FIT_YEARS), max(FIT_YEARS)],
               certified=dict(fy=2027, valuation=float(val[2027]), applied=float(applied[2027]),
                              real_estate_valuation=float(re_val[2027]),
                              business_equipment_share={str(k): round(pp_val[k] / val[k], 3) for k in sorted(pp_val)},
                              pct_of_prior_limit=round(float(applied[2027] / py_limit[2027]), 4)),
               check_fy2027=dict(expected_valuation=FY2027_EXPECTED, certified_real_estate=float(re_val[2027]),
                                 taxable_permits_2024=float(t.loc[t.new_growth_fy == 2027, "taxable_permits"].iloc[0])),
               years={})
    ytd = t[t.partial_year]
    if len(ytd):
        # seasonal: the median share of a full year's taxable permit dollars issued by this day, 2018-2025
        tx = f[f.taxable]
        shares = []
        for yy in range(2018, last.year):
            full = tx[tx.d.dt.year == yy].c.sum()
            cut = pd.Timestamp(year=yy, month=last.month, day=last.day)
            shares.append(tx[(tx.d.dt.year == yy) & (tx.d <= cut)].c.sum() / full)
        share = statistics.median(shares)
        out["partial_year"] = dict(year=int(ytd.permit_year.iloc[0]), taxable_to_date=float(ytd.taxable_permits.iloc[0]),
                                   share_by_this_day=round(share, 3), share_range=[round(min(shares), 3), round(max(shares), 3)],
                                   annualized=float(ytd.taxable_permits.iloc[0]) / share)
    # FY2028 from the 2025 permits, FY2029 from the 2026 permits annualized (Ben, 2026-12-09; the full year
    # replaces it in January). Each year's tax at that year's rates: new growth pays the prior year's rate.
    for fy in (2028, 2029):
        row = t.loc[t.new_growth_fy == fy].iloc[0]
        tx = out["partial_year"]["annualized"] if bool(row.partial_year) else float(row.taxable_permits)
        conv_fy = conv * ngs.res_tax_rate(fy) / ngs.res_tax_rate(2027)
        e = {k: tx * r for k, r in (("mid", med), ("low", lo), ("high", hi))}
        base = float(base_ng[fy])
        out["years"][str(fy)] = dict(taxable_permits=tx, partial=bool(row.partial_year), expected_valuation=e,
                                     conversion=conv_fy, expected_applied={k: v * conv_fy for k, v in e.items()},
                                     base_applied=base, base_valuation=base / conv_fy,
                                     shortfall={k: base - v * conv_fy for k, v in e.items()})
    # each year's shortfall carried forward at 2.5% a year
    for k in ("mid", "low", "high"):
        s28, s29 = (out["years"][y]["shortfall"][k] for y in ("2028", "2029"))
        out.setdefault("effect_fy2028", {})[k] = s28
        out.setdefault("effect_fy2029", {})[k] = s28 * 1.025 + s29
        out.setdefault("effect_fy2040", {})[k] = s28 * 1.025 ** 12 + s29 * 1.025 ** 11
    t.to_csv(OUT / "permit_leading_indicator.csv", index=False)
    (OUT / "permit_leading_indicator.json").write_text(json.dumps(out, indent=1))
    y = out["years"]
    print(f"real estate ratio {med:.2f} ({lo:.2f}-{hi:.2f}); FY2027 certified ${re_val[2027]/1e6:.1f}M real estate "
          f"(2024 permits had pointed to ${FY2027_EXPECTED['mid']/1e6:.0f}M); FY2028 ${y['2028']['expected_valuation']['mid']/1e6:.0f}M "
          f"vs ${y['2028']['base_valuation']/1e6:.0f}M; FY2029 ${y['2029']['expected_valuation']['mid']/1e6:.0f}M vs ${y['2029']['base_valuation']/1e6:.0f}M; FY2040 effect ${out['effect_fy2040']['mid']/1e6:.1f}M "
          f"(${out['effect_fy2040']['high']/1e6:.1f}M-${out['effect_fy2040']['low']/1e6:.1f}M)")


if __name__ == "__main__":
    main()
