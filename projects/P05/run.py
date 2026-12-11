"""Reconstruct Project 05 outputs from edition aggregates or two local NHANES files."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.stats import t

BASE = Path(__file__).resolve().parent
AGES = ("18–39", "40–59", "60 and older", "All adults")
RULES = ("repeat", "first")
COLUMNS = tuple(f"{age}: {rule}" for age in AGES for rule in RULES)
FILE_NAMES = ("DEMO_J.XPT", "BPX_J.XPT")


def csv_write(path, headings, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(headings)
        # Round only published output. Keep integer counts and model inputs intact.
        for row in rows:
            writer.writerow([f"{value:.9f}" if isinstance(value, (float, np.floating))
                             else value for value in row])


def raw_aggregates(directory):
    paths = [directory / name for name in FILE_NAMES]
    digests = {p.name: sha256(p.read_bytes()).hexdigest() for p in paths}
    demo_vars = ["SEQN", "RIDSTATR", "RIDAGEYR", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]
    bp_vars = ["BPXSY1", "BPXSY2", "BPXSY3"]
    demo = pd.read_sas(paths[0], format="xport")[demo_vars]
    bp = pd.read_sas(paths[1], format="xport")[["SEQN", *bp_vars]]
    if not set(bp.SEQN).issubset(demo.SEQN):
        raise ValueError("Blood-pressure identifiers absent from the demographics file")
    linked = demo.merge(bp, on="SEQN", how="left", validate="one_to_one",
                        indicator=True)
    exam = linked.loc[(linked.RIDSTATR == 2) & (linked.WTMEC2YR > 0)].copy()
    if not exam["_merge"].eq("both").all():
        raise ValueError("Examined respondents missing the BP component record")
    readings = exam[bp_vars].where(np.isfinite(exam[bp_vars]) & (exam[bp_vars]>=1))
    first = readings.iloc[:, 0].notna().to_numpy()
    other = readings.iloc[:, 1:].notna().any(axis=1).to_numpy()
    adult = exam.RIDAGEYR.ge(18).to_numpy()
    pair = first & other & adult
    age = exam.RIDAGEYR.to_numpy()
    w = exam.WTMEC2YR.to_numpy()
    masks = [(age < 40), (age >= 40) & (age < 60), (age >= 60), adult]
    events = [(readings.mean(axis=1) >= 130).to_numpy(),
              (readings.iloc[:, 0] >= 130).to_numpy()]
    rows, influences = [], []
    for group, mask in zip(AGES, masks):
        eligible = pair & mask
        den = w[eligible].sum()
        row = {"age": group, "eligible_records": int(eligible.sum()),
               "weight_den": float(den)}
        for rule, event in zip(RULES, events):
            num = np.sum(w[eligible] * event[eligible])
            row[f"{rule}_weight_num"] = float(num)
            z = np.zeros(len(exam))
            z[eligible] = w[eligible]*(event[eligible]-num/den)/den
            influences.append(z)
        rows.append(row)

    design = pd.DataFrame(np.array(influences).T, columns=COLUMNS)
    design["stratum"] = exam.SDMVSTRA.to_numpy()
    design["psu"] = exam.SDMVPSU.to_numpy()
    totals = design.groupby(["stratum", "psu"])[list(COLUMNS)].sum()
    cov = np.zeros((len(COLUMNS), len(COLUMNS)))
    for _, group in totals.groupby(level=0):
        m = len(group)
        if m < 2:
            raise ValueError("Single-PSU stratum in the released design")
        centered = group.to_numpy()-group.to_numpy().mean(axis=0)
        cov += m/(m-1) * centered.T @ centered
    return {
        "source": "CDC/NCHS, NHANES 2017–2018, DEMO_J and BPX_J, February 2020",
        "input_sha256": digests, "covariance_order": list(COLUMNS),
        "linearised_covariance": cov.tolist(), "domains": rows,
        "flow": {"demographic_records": len(demo), "bp_records": len(bp),
                 "interview_only": int((linked.RIDSTATR == 1).sum()),
                 "examined": len(exam), "examined_under_18": int((~adult).sum()),
                 "examined_adults": int(adult.sum()),
                 "adults_without_first": int((adult & ~first).sum()),
                 "adults_with_first_only": int((adult & first & ~other).sum()),
                 "paired_adults": int(pair.sum()),
                 "paired_two_readings": int((pair & readings.notna().sum(axis=1).eq(2)).sum()),
                 "paired_three_readings": int((pair & readings.notna().sum(axis=1).eq(3)).sum())},
        "adult_exam_weight_total": float(w[adult].sum()),
        "design_strata": int(totals.index.get_level_values(0).nunique()),
        "design_psus": len(totals)}


def calculate(aggregates, out):
    out.mkdir(parents=True, exist_ok=True)
    a = aggregates
    flow = a["flow"]
    assert flow["demographic_records"] == flow["interview_only"]+flow["examined"]
    assert flow["examined"] == flow["examined_under_18"]+flow["examined_adults"]
    assert flow["examined_adults"] == (flow["adults_without_first"]+
        flow["adults_with_first_only"]+flow["paired_adults"])
    assert flow["paired_adults"] == flow["paired_two_readings"]+flow["paired_three_readings"]
    d = a["domains"]
    assert sum(row["eligible_records"] for row in d[:3]) == d[3]["eligible_records"]
    cov = np.asarray(a["linearised_covariance"])
    assert a["covariance_order"] == list(COLUMNS) and np.allclose(cov, cov.T)
    assert np.linalg.eigvalsh(cov).min() > -1e-12
    df = a["design_psus"]-a["design_strata"]
    crit = t.ppf(.975, df)
    means = np.array([row[rule+"_weight_num"]/row["weight_den"]
                      for row in d for rule in RULES])
    def contrast(i, j):
        diff = means[i]-means[j]
        se = np.sqrt(cov[i,i]+cov[j,j]-2*cov[i,j])
        return 100*np.array([diff, se, diff-crit*se, diff+crit*se])
    output, changes = [], []
    for i, row in enumerate(d):
        for k, rule in enumerate(RULES):
            pos = 2*i+k
            p = means[pos]
            se = np.sqrt(cov[pos,pos])
            half = crit*se/(p*(1-p))
            low, high = expit(logit(p)+np.array([-half, half]))
            output.append([row["age"], rule, row["eligible_records"], 100*p,
                           100*se, 100*low, 100*high, df])
        changes.append([row["age"], "first minus repeat", *contrast(2*i+1, 2*i)])
    changes.append(["60 and older minus 18–39", "repeat rule", *contrast(4,0)])
    csv_write(out/"prevalence.csv",
              ["age", "rule", "n", "percent", "se_points", "low_percent",
               "high_percent", "df"], output)
    csv_write(out/"contrasts.csv",
              ["domain", "contrast", "difference_points", "se_points",
               "low_points", "high_points"], changes)
    csv_write(out/"sample_flow.csv", ["audit_item", "records"], flow.items())
    eligible_share = d[3]["weight_den"]/a["adult_exam_weight_total"]
    lower = d[3]["repeat_weight_num"]/a["adult_exam_weight_total"]
    csv_write(out/"missingness.csv",
              ["quantity", "percent"],
              [["Adult exam weight in paired domain", 100*eligible_share],
               ["If no excluded adult meets repeat threshold", 100*lower],
               ["If every excluded adult meets repeat threshold",100*(lower+1-eligible_share)]])
    summary = {"source": a["source"], "input_sha256": a["input_sha256"],
               "strata": a["design_strata"], "psus": a["design_psus"], "df": df,
               "sampling": "Probability sample with examination weights; complete-reading domain",
               "ci": "95% t interval on logit scale; paired differences use design covariance",
               "missingness_bounds": "Missing outcome assignments, without sampling uncertainty"}
    (out/"method.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, help="Directory containing DEMO_J.XPT and BPX_J.XPT")
    parser.add_argument("--output-dir", type=Path, default=BASE/"outputs")
    args = parser.parse_args()
    if args.raw_dir:
        a = raw_aggregates(args.raw_dir)
    else:
        a = json.loads((BASE/"data/frozen_aggregates.json").read_text())
    calculate(a, args.output_dir)
    print(f"Project 05: {('local survey records' if args.raw_dir else 'frozen aggregate totals and covariance')}; {a['flow']['paired_adults']} paired adult examinations.")
