"""Reproduce public statistics and the four-household FGT exercise offline.

An optional, authorised, one-row-per-household extract can be analysed
locally. It remains external to the distribution. See SOURCES.md.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
METRICS = ["p0_pct", "p1_pct", "p2_pct"]


def save(rows, name, out=OUT):
    path = out / name
    pd.DataFrame(rows).to_csv(path, index=False, float_format="%.12g")


def scoring(frame, line):
    if not np.isfinite(line) or line <= 0:
        raise ValueError("Poverty line must be a positive finite amount")
    y = frame.welfare.to_numpy(float)
    if not np.isfinite(y).all() or (y < 0).any():
        raise ValueError("Document and resolve invalid welfare before estimation")
    gap = np.maximum(1.0 - y / line, 0.0)
    return np.column_stack((y < line, gap, gap**2))


def validate(frame):
    cols = ["weight", "size", "welfare"]
    if frame.empty or frame.isna().any().any() or not frame.hh_id.is_unique:
        raise ValueError("Require complete household keys, no empty file or duplicate key")
    x = frame[cols].to_numpy(float)
    if not np.isfinite(x).all() or (x[:, :2] <= 0).any() or (x[:, 2] < 0).any():
        raise ValueError("Require positive finite weights and size, nonnegative welfare")
    if not np.equal(x[:, 1], np.floor(x[:, 1])).all():
        raise ValueError("Household size must count whole people")


def estimates(frame, line, use_design=False):
    validate(frame)
    scores = scoring(frame, line)
    strata = None
    if use_design:
        strata = frame[["stratum", "psu"]].drop_duplicates().groupby("stratum").size()
        if (strata < 2).any():
            raise ValueError("Singleton PSU stratum: supply documented variance treatment")
    result = []
    for unit, mass in (("households", frame.weight), ("persons", frame.weight * frame["size"])):
        weight = mass.to_numpy(float)
        estimate = np.average(scores, weights=weight, axis=0)
        for j, metric in enumerate(METRICS):
            row = dict(unit=unit, line=line, metric=metric, households=len(frame),
                       represented_mass=weight.sum(), estimate_pct=100.0 * estimate[j])
            if use_design:
                residual = pd.Series(weight * (scores[:, j] - estimate[j]) / weight.sum(),
                                     index=frame.index)
                psu = residual.groupby([frame.stratum, frame.psu]).sum()
                variance = np.sum(strata * psu.groupby(level=0).var(ddof=1))
                se = 100 * np.sqrt(variance)
                df = int(strata.sum() - len(strata))
                delta = t.ppf(0.975, df) * se
                row.update(psus=int(strata.sum()), strata=len(strata), df=df, se_pp=se,
                           lower95_pct=row["estimate_pct"]-delta,
                           upper95_pct=row["estimate_pct"]+delta)
            result.append(row)
    return result


def optional(raw):
    """Output to the analyst's private directory, never into the public package."""
    manifest = json.loads((raw / "manifest.json").read_text())
    for name in ("survey", "welfare_unit", "price_basis", "line_source", "design_source",
                 "weight_source", "missingness", "eligible_population"):
        if not str(manifest.get(name, "")).strip():
            raise ValueError("Missing release-specific metadata: " + name)
    if manifest["survey"] != "Ghana GLSS7 2016/17" or manifest["line"] != 1314.0:
        raise ValueError("This adapter is for the GLSS7 upper line at 2012/13 prices")
    if manifest["welfare_unit"] != "GHS per adult equivalent per year" or manifest["price_basis"] != "2012/13":
        raise ValueError("Input and poverty line must share currency, unit and base")
    cols = ["hh_id","welfare","weight","size","stratum","psu"]
    data = pd.read_csv(raw / "households.csv", usecols=cols,
                       dtype={k:"string" for k in ("hh_id","stratum","psu")})
    rows = []
    for multiplier in (0.9, 1.0, 1.1):
        rows.extend(estimates(data, manifest["line"] * multiplier, use_design=True))
    dest = raw / "results"
    dest.mkdir(exist_ok=True)
    save(rows, "glss7_local_fgt.csv", dest)
    print("Authorised input run: household and person FGT estimates in", dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, help="authorised externally prepared GLSS7 extract")
    args = parser.parse_args()
    if args.raw_dir:
        optional(args.raw_dir.resolve())
        return
    OUT.mkdir(exist_ok=True)
    profile = pd.read_csv(HERE / "data/ghana_profile.csv")
    ci = pd.read_csv(HERE / "data/ghana_direct_ci.csv")
    data = pd.read_csv(HERE / "data/ch25_teaching.csv")
    upper = profile.query("period == '2016/17' and line == 'upper'").set_index("domain")
    nat = upper.loc["Ghana", METRICS].to_numpy(float)
    lower = profile.query("line == 'extreme'")[METRICS].iloc[0].to_numpy(float)
    urban, rural = upper.loc["Urban", METRICS].to_numpy(float), upper.loc["Rural", METRICS].to_numpy(float)
    share = upper.loc["Rural", "person_share_pct"] / 100
    reconstructed = urban * (1-share) + rural * share
    assert np.max(np.abs(nat-reconstructed)) < 0.1
    assert np.isclose(nat[0], ci.loc[ci.domain=="Ghana","p0_pct"].item())
    assert ((ci.lower95_pct < ci.p0_pct) & (ci.p0_pct < ci.upper95_pct)).all()
    older = profile.query("period == '2012/13'")[METRICS].iloc[0].to_numpy(float)
    comparisons = [
        ("rural_minus_urban_pp", rural-urban),
        ("2016_17_minus_2012_13_national_pp", nat-older),
        ("upper_minus_extreme_national_pp", nat-lower),
        ("reconstructed_from_rounded_locality_values_pct", reconstructed),
        ("reconstructed_minus_published_pp", reconstructed-nat),
    ]
    save([{"comparison":label, **dict(zip(METRICS, vals))}
          for label,vals in comparisons], "published_comparisons.csv")
    save(ci.assign(width_pp=ci.upper95_pct-ci.lower95_pct), "reported_uncertainty.csv")
    rows = [r for line in (90,100,110) for r in estimates(data,line)]
    tab = pd.DataFrame(rows)
    assert np.allclose(tab.query("line == 100 and unit == 'persons'").estimate_pct,
                       [100/3,80/9,59/18])
    assert np.allclose(tab.query("line == 100 and unit == 'households'").estimate_pct,
                       [37.5,14.375,6.53125])
    save(tab, "constructed_threshold_sensitivity.csv")
    flow = {
        "ghana_provider_fieldwork":{"allocated_households":15000,"interviewed_households":14009,
                                "allocated_areas":1000,"welfare_complete_records_in_tables":None},
        "ghana_release_mode":{"unit_records_read":0,"published_profile_rows":len(profile),
                              "published_headcount_ci_rows":len(ci),
                              "nationally_representative_claim":"provider's person estimates only"},
        "constructed_fixture":{"households_read":len(data),"households_retained":len(data),
                               "household_weight_mass":float(data.weight.sum()),
                               "person_weight_mass":float((data.weight*data["size"]).sum()),
                               "geographical_inference":False},
    }
    (OUT / "sample_flow.json").write_text(json.dumps(flow, indent=2) + "\n")
    print("GSS direct national headcount: 23.4% (published 95% CI 21.7–25.2%).")
    print("GSS national gap 8.4%, squared gap 4.3%. Four teaching records kept separate.")


if __name__ == "__main__":
    main()
