"""Project 12. Reconstruct Ghana aggregates and the Mexican rollout contrast.

Default: original aggregate inputs only. With --raw-dir, provide the unchanged
Lee/Shaikh ls-files.zip or ls-data.csv and verify the frozen sufficient statistics.
No Ghana microdata, household IDs, village keys or pupil records are exported.
"""
import argparse
import csv
import hashlib
import hmac
import io
import json
import math
import secrets
import zipfile
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
CSV_SHA = "073a459926ba1a26e6491200ef81545bc5c02930c07444031eda2d48f1e84fb5"
HEADER = ("wave", "sooloca", "indivill_seq", "villsize_t", "progresa1",
          "sooind_id", "sex1", "age1", "hgc1", "poor1", "school")
WAVES = {1: "1997-10", 2: "1998-03", 3: "1998-10", 4: "1999-05", 5: "1999-11"}
# Lee and Shaikh Table I, p.623. The arm labels refer to rollout assignment.
PUBLISHED = {1: (5608, 9388, .856, .857), 2: (4650, 7718, .873, .875),
             3: (5783, 9672, .815, .845), 4: (5843, 9767, .792, .829),
             5: (5839, 9763, .744, .785)}
D = Decimal


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def ghana():
    effect_rows = []
    for row in read_csv(DATA / "ghana_consumption.csv"):
        assert (row["table"], row["printed_page"]) == ("4.4.1", "57")
        n = sum(int(row[field]) for field in (
            "baseline_eligible_n", "baseline_comparison_n", "endline_eligible_n", "endline_comparison_n"))
        assert n == int(row["model_n"]) == 4566
        e = D(row["endline_eligible"]) - D(row["baseline_eligible"])
        c = D(row["endline_comparison"]) - D(row["baseline_comparison"])
        b, se = D(row["adjusted_did"]), D(row["adjusted_se"])
        margin = D("1.96") * se
        effect_rows.append(dict(outcome=row["outcome"], eligible_change=e,
                                comparison_change=c, printed_means_did=e-c, published_did=b,
                                published_se=se, normal_lower=b-margin, normal_upper=b+margin,
                                ghana_model_n=n, source="2018 endline Table 4.4.1 p.57"))
    total = effect_rows[0]
    assert total["outcome"] == "total" and total["printed_means_did"] == D("8.522")
    assert total["published_did"] == D("8.466")
    write_csv(OUT / "ghana_effects.csv", effect_rows)

    n0 = n1 = 0
    retention_rows = []
    for row in read_csv(DATA / "ghana_retention.csv"):
        assert (row["table"], row["printed_page"]) == ("4.1.1", "33")
        before, kept = int(row["baseline"]), int(row["retained"])
        n0 += before
        n1 += kept
        retention_rows.append(dict(group=row["assignment"], baseline=before, retained=kept,
                                   lost=before-kept, retention_pct=f"{100*kept/before:.4f}",
                                   source="2018 endline Table 4.1.1 p.33"))
    assert (n0, n1) == (2497, 2331)
    write_csv(OUT / "ghana_sample_flow.csv", retention_rows)

    scenarios = []
    for advantage in map(D, ("-4", "0", "3", "6", "8.466", "10")):
        point = total["published_did"] - advantage
        se_margin = D("1.96") * total["published_se"]
        scenarios.append(dict(assumed_untreated_trend_advantage=advantage,
                              eligible_minus_comparison=point, normal_lower=point-se_margin,
                              normal_upper=point+se_margin, unit="real GHS/month/adult equivalent",
                              basis="Scenario conditional on fixed bias, Table 4.4.1 p.57"))
    assert scenarios[1]["eligible_minus_comparison"] == D("8.466")
    assert scenarios[4]["eligible_minus_comparison"] == 0
    write_csv(OUT / "ghana_trend_sensitivity.csv", scenarios)


def mexico_data_bytes(raw_dir):
    package = raw_dir / "ls-files.zip"
    if package.is_file():
        with zipfile.ZipFile(package) as archive:
            content = archive.read("ls-data.csv")
    else:
        content = (raw_dir / "ls-data.csv").read_bytes()
    # Some legitimate extraction tools normalize line endings. Authenticated
    # checksum here covers the exact original bytes from the publisher ZIP.
    if hashlib.sha256(content).hexdigest() != CSV_SHA:
        raise ValueError("Expected original ls-data.csv bytes from the publisher archive")
    return content


def private_moments(raw_dir):
    """Collapse original rows to arm-level cluster moments, without writing IDs."""
    rows = csv.DictReader(io.StringIO(mexico_data_bytes(raw_dir).decode("ascii")))
    if tuple(rows.fieldnames or ()) != HEADER:
        raise ValueError("Unexpected Lee/Shaikh columns")
    salt = secrets.token_bytes(32)

    def token(domain, *components):
        payload = "|".join(("P12", "Mexico", domain, *(str(n) for n in components)))
        return hmac.digest(salt, payload.encode("ascii"), "sha256")

    # Separate domains prevent a project's village and pupil keys from linking
    # outside this run. The ephemeral secret and linkage maps never leave memory.
    villages, pupils, assignment = {}, {}, {}
    observations = defaultdict(dict)
    for row in rows:
        village, child = int(row["sooloca"]), int(row["sooind_id"])
        if village not in villages:
            villages[village] = token("village", village)
        if (village, child) not in pupils:
            pupils[village, child] = token("pupil", village, child)
        location, person = villages[village], pupils[village, child]
        wave, arm, poor, enrolled = (int(row[k]) for k in (
            "wave", "progresa1", "poor1", "school"))
        assert wave in WAVES and arm in (0, 1) and poor == 1 and enrolled in (0, 1)
        assert assignment.setdefault(location, arm) == arm
        if wave in observations[person]:
            raise ValueError("Repeated village/pupil/wave key")
        observations[person][wave] = (location, arm, enrolled, int(row["age1"]))

    grouped = defaultdict(lambda: defaultdict(lambda: [0, 0]))

    def add(label, location, arm, value):
        cell = grouped[label, arm][location]
        cell[0] += 1
        cell[1] += value

    base_ok = paired_n = complete_age_n = 0
    for records in observations.values():
        for wave, (location, arm, y, age) in records.items():
            add(WAVES[wave], location, arm, y)
        baseline = records.get(1)
        if baseline is None or not 6 <= baseline[3] <= 16:
            continue
        base_ok += 1
        if 3 not in records:
            continue
        paired_n += 1
        location, arm, y, _ = records[3]
        add("1998-10 linked age 6-16", location, arm, y)
        add("1997-10 to 1998-10 linked change", location, arm, y-baseline[2])
        if len(records) == len(WAVES):
            complete_age_n += 1
            add("1998-10 all five waves age 6-16", location, arm, y)
    flow = dict(source_rows=sum(len(v) for v in observations.values()),
                unique_village_pupil_pairs=len(observations), available_villages=len(assignment),
                baseline_1997_observed=sum(1 in v for v in observations.values()),
                baseline_1997_age_6_16=base_ok, both_1997_and_october_1998_age_6_16=paired_n,
                all_five_waves_age_6_16=complete_age_n,
                all_five_waves_any_recorded_age=sum(len(v) == 5 for v in observations.values()),
                rows_missing_enrollment=0, assignment_consistent_within_village=True)
    moments = []
    for (label, arm), locations in sorted(grouped.items()):
        counts = list(locations.values())
        # Moments contain information about clustering but identify no locality.
        moments.append(dict(period_or_sample=label, early=str(arm), clusters=str(len(counts)),
                            n=str(sum(n for n, y in counts)), y=str(sum(y for n, y in counts)),
                            sum_n2=str(sum(n*n for n, y in counts)),
                            sum_ny=str(sum(n*y for n, y in counts)),
                            sum_y2=str(sum(y*y for n, y in counts)),
                            sum_village_mean=f"{math.fsum(y/n for n, y in counts):.12f}",
                            sum_village_mean2=f"{math.fsum((y/n)**2 for n, y in counts):.12f}"))
    return moments, flow


def analyse_mexico(moments):
    panels = defaultdict(dict)
    for row in moments:
        arm = int(row["early"])
        g, n, y, n2, ny, y2 = (int(row[v]) for v in (
            "clusters", "n", "y", "sum_n2", "sum_ny", "sum_y2"))
        assert g > 1 and n >= g
        mean = y/n
        # Sandwich linearization for a ratio of clustered outcome and count
        # totals, with an arm-specific finite-cluster degrees-of-freedom factor.
        squared = y2 - 2*mean*ny + mean**2*n2
        var = g/(g-1) * squared/(n*n)
        p_sum, p_square = float(row["sum_village_mean"]), float(row["sum_village_mean2"])
        village_mean = p_sum/g
        village_var = (p_square - p_sum**2/g) / (g*(g-1))
        panels[row["period_or_sample"]][arm] = (n, y, g, mean, var, village_mean, village_var)
    results = []
    for key, groups in panels.items():
        late, early = groups[0], groups[1]
        for unit, pos, var in (("child", 3, 4), ("equal village", 5, 6)):
            contrast = early[pos] - late[pos]
            se = math.sqrt(early[var] + late[var])
            results.append(dict(period_or_sample=key, weighting=unit,
                        early_observations=early[0], delayed_observations=late[0],
                        early_clusters=early[2], delayed_clusters=late[2],
                        early_pct=f"{100*early[pos]:.6f}", delayed_pct=f"{100*late[pos]:.6f}",
                        early_minus_delayed_pp=f"{100*contrast:.6f}", cluster_se_pp=f"{100*se:.6f}",
                        normal_low_pp=f"{100*(contrast-1.96*se):.6f}",
                        normal_high_pp=f"{100*(contrast+1.96*se):.6f}"))
    for wave, (n0, n1, p0, p1) in PUBLISHED.items():
        late, early = panels[WAVES[wave]][0], panels[WAVES[wave]][1]
        assert (late[0], early[0]) == (n0, n1)
        assert abs(late[3]-p0) <= .0005 and abs(early[3]-p1) <= .0005
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path,
                        help="private directory with unchanged Lee/Shaikh ls-files.zip or CSV")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    ghana()
    moments = read_csv(DATA / "mexico_cluster_moments.csv")
    flow = json.loads((DATA / "mexico_flow.json").read_text(encoding="utf-8"))
    if args.raw_dir:
        rebuilt, observed_flow = private_moments(args.raw_dir)
        if rebuilt != moments or observed_flow != flow:
            raise ValueError("Private raw calculation diverged from frozen aggregate inputs")
        moments = rebuilt
    assert sum(int(r["n"]) for r in moments if r["period_or_sample"] in WAVES.values()) == flow["source_rows"]
    write_csv(OUT / "mexico_enrollment.csv", analyse_mexico(moments))
    print("Ghana reported aggregates and Mexican rollout contrasts reconciled.")


if __name__ == "__main__":
    main()
