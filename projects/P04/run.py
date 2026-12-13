"""Backtest a monthly portfolio. Default mode uses edition diagnostic aggregates.
For a raw rebuild, put the provider's 5_Industry_Portfolios_CSV.zip in --raw-dir.
"""
import argparse
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.stats import norm

ROOT = Path(__file__).resolve().parent
ARCHIVE = "5_Industry_Portfolios_CSV.zip"
COLUMNS = ["Cnsmr", "Manuf", "HiTec", "Hlth", "Other"]
EDITION_SHA = "670f7f8db81fb7668564f4bffbe6261e334efc97277f11b3dba15060e8f4a3ad"
START, END = "1995-01", "2024-12"
WINDOW, REPS, CONFIDENCE = 60, 2000, .95
MODELS = ("historical", "gaussian")
DIAGNOSTICS = ("exceedances", "quarterly", "tail_histograms")

def circular_indices(n, block_months, seed):
    """Moving-block bootstrap with uniform starts and circular wrapping."""
    rng = np.random.default_rng(seed)
    nblocks = (n + block_months - 1) // block_months
    starts = rng.integers(0, n, size=(REPS, nblocks, 1))
    offsets = np.arange(block_months)
    return ((starts + offsets) % n).reshape(REPS, -1)[:, :n]

def source_returns(directory):
    candidates = (ARCHIVE, "5_Industry_Portfolios.csv", "french")
    path = next((directory / name for name in candidates if (directory / name).is_file()), None)
    if path is None:
        raise FileNotFoundError(f"Supply the provider's {ARCHIVE} in {directory}.")
    contents = path.read_bytes()
    if path.suffix.lower() == ".csv":
        text = contents.decode("latin1")
    else:
        with ZipFile(BytesIO(contents)) as archive:
            members = [x for x in archive.namelist() if Path(x).name.lower() == "5_industry_portfolios.csv"]
            if len(members) != 1:
                raise ValueError("Expected one five-industry CSV in the source archive.")
            text = archive.read(members[0]).decode("latin1")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    heading = "Average Value Weighted Returns -- Monthly"
    if text.count(heading) != 1:
        raise ValueError("Cannot identify exactly one monthly value-weighted return table.")
    table = text.split(heading, 1)[1].lstrip().split("\n\n", 1)[0]
    frame = pd.read_csv(StringIO(table), index_col=0)
    frame.columns = frame.columns.str.strip()
    if list(frame.columns) != COLUMNS:
        raise ValueError(f"Unexpected industry columns {frame.columns.tolist()}.")
    months = pd.to_datetime(frame.index.astype(str), format="%Y%m").to_period("M")
    if months.has_duplicates or not months.is_monotonic_increasing:
        raise ValueError("Source dates must increase uniquely.")
    frame.index = months
    required = pd.period_range(START, END, freq="M")
    selected = frame.loc[START:END]
    if not selected.index.equals(required):
        raise ValueError("The 360-month analysis interval has missing or extra dates.")
    values = selected.to_numpy(dtype=float)
    if not np.isfinite(values).all() or np.isin(values, [-99.99, -999.0]).any():
        raise ValueError("The selected five-industry panel has a missing value; no reweighting is authorised.")
    vintage = re.search(r"using the (\d{6}) CRSP database", text)
    details = dict(source="Kenneth R. French Data Library, Five Industry Portfolios",
                   provider_url="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_5_ind_port.html",
                   file_sha256=sha256(contents).hexdigest(), crsp_vintage=vintage[1] if vintage else "not stated",
                   source_start=str(months[0]), source_end=str(months[-1]),
                   available_months=len(frame), selected_months=len(selected),
                   excluded_outside_interval=len(frame)-len(selected), excluded_within_interval=0,
                   input_start=START, input_end=END, seed_months=WINDOW,
                   testing_start=str(required[WINDOW]), testing_end=str(required[-1]))
    return -values.mean(axis=1) / 100, required, details

def tail_histograms(last_window):
    """Original distribution summaries, rounded to 25-basis-point bins."""
    records = []
    for m in (3, 6, 12):
        draws = last_window[circular_indices(len(last_window), m, 2605 + m)]
        v = np.quantile(draws, CONFIDENCE, axis=1, method="inverted_cdf")
        es = np.sort(draws, axis=1)[:, -3:].mean(axis=1)
        for measure, scores in [("historical_var", v), ("historical_es", es)]:
            ticks, counts = np.unique(np.rint(scores * 400).astype(int), return_counts=True)
            for tick, count in zip(ticks, counts):
                records.append(dict(block_months=m, measure=measure, bin_25bp=int(tick), replicates=int(count)))
    return pd.DataFrame(records)

def raw_diagnostics(directory):
    losses, months, details = source_returns(directory)
    rows = []
    for t in range(WINDOW, len(losses)):
        window = losses[t-WINDOW:t]
        actual = losses[t]
        historical = np.quantile(window, CONFIDENCE, method="inverted_cdf")
        gaussian = window.mean() + norm.ppf(CONFIDENCE) * window.std(ddof=1)
        es = np.sort(window)[-3:].mean()
        row = dict(month=str(months[t]), quarter=str(months[t].asfreq("Q")), n=1, historical_es=es)
        for name, q in zip(MODELS, (historical, gaussian)):
            row[f"{name}_var"] = q
            row[f"{name}_hit"] = int(actual > q)
            row[f"{name}_loss"] = (CONFIDENCE - int(actual < q)) * (actual - q)
        rows.append(row)
    all_rows = pd.DataFrame(rows)
    flags = all_rows[["month", "historical_hit", "gaussian_hit"]].copy()
    sums = all_rows.drop(columns="month").groupby("quarter", as_index=False, sort=True).sum()
    final = all_rows.iloc[-1]
    details.update(last_forecast=str(final["month"]),
                   last_window_start=str(months[-WINDOW-1]), last_window_end=str(months[-2]),
                   last_historical_var=float(final["historical_var"]), last_historical_es=float(final["historical_es"]),
                   last_gaussian_var=float(final["gaussian_var"]))
    hist = tail_histograms(losses[-WINDOW-1:-1])
    return {"exceedances":flags, "quarterly":sums, "tail_histograms":hist}, details

def save_diagnostics(directory, frames, details):
    directory.mkdir(parents=True, exist_ok=True)
    for name, df in frames.items():
        df.to_csv(directory / ("frozen_" + name + ".csv"), index=False, float_format="%.16g")
    (directory / "source_vintage.json").write_text(json.dumps(details, indent=2) + "\n", encoding="utf-8")

def read_diagnostics(directory):
    frames = {n:pd.read_csv(directory / ("frozen_" + n + ".csv"), float_precision="round_trip") for n in DIAGNOSTICS}
    details = json.loads((directory / "source_vintage.json").read_text(encoding="utf-8"))
    return frames, details

def validate(frames, data):
    flags, q, tails = (frames[n] for n in DIAGNOSTICS)
    expected = pd.period_range("2000-01", END, freq="M")
    if list(flags.month) != [str(v) for v in expected] or np.any(q.n.to_numpy() != 3):
        raise ValueError("Mismatch in dated diagnostic denominators.")
    quarter_key = expected.asfreq("Q").astype(str)
    if list(q.quarter) != sorted(set(quarter_key)) or int(q.n.sum()) != len(flags):
        raise ValueError("Quarter totals do not partition monthly evaluation dates.")
    for name in MODELS:
        hits = f"{name}_hit"
        if not flags[hits].isin([0, 1]).all():
            raise ValueError("An exceedance indicator is not binary.")
        by_qtr = flags.groupby(quarter_key, sort=True)[hits].sum().to_numpy()
        if not np.array_equal(by_qtr, q[hits].to_numpy()):
            raise ValueError("Quarterly and monthly exceedances disagree.")
    sizes = tails.groupby(["block_months", "measure"]).replicates.sum()
    if len(sizes) != 6 or not (sizes == REPS).all():
        raise ValueError("Incomplete final-window resampling histogram.")
    if data["selected_months"] - data["seed_months"] != len(flags):
        raise ValueError("The 60-month warm-up and evaluation months do not reconcile.")

def summaries(frames, details):
    hits, q, tails = (frames[n] for n in DIAGNOSTICS)
    count = len(hits)
    metrics, intervals, by_period, final_bands = [], [], [], []
    for label in MODELS:
        n_hit = int(hits[f"{label}_hit"].sum())
        metrics.append(dict(model=label, forecasts=count, exceedances=n_hit, nominal_expected=count * .05,
                            hit_rate=n_hit / count, mean_var=q[f"{label}_var"].sum() / count,
                            mean_pinball=q[f"{label}_loss"].sum() / count))
    for block in (6, 12, 24):
        idx = circular_indices(count, block, 2603)
        rates = {m:hits[f"{m}_hit"].to_numpy()[idx].mean(axis=1) for m in MODELS}
        rates["historical_minus_gaussian"] = rates["historical"] - rates["gaussian"]
        for m, vals in rates.items():
            lo, hi = np.quantile(vals, [.025, .975])
            intervals.append(dict(block_months=block, measure=m, replications=REPS, lower=lo, upper=hi))
    years = q.quarter.str[:4].astype(int)
    for start in range(2000, 2025, 5):
        group = q.loc[years.between(start, start + 4)]
        for m in MODELS:
            n = int(group.n.sum())
            n_hit = int(group[f"{m}_hit"].sum())
            by_period.append(dict(start_year=start, end_year=start+4, model=m, forecasts=n, hits=n_hit,
                                  hit_rate=n_hit/n, mean_var=group[f"{m}_var"].sum()/n,
                                  mean_pinball=group[f"{m}_loss"].sum()/n))
    for (block, name), group in tails.groupby(["block_months", "measure"]):
        rounded = np.repeat(group.bin_25bp.to_numpy(), group.replicates.to_numpy()) / 400
        lo, hi = np.quantile(rounded, [.025, .975], method="inverted_cdf")
        final_bands.append(dict(forecast_month=details["last_forecast"], block_months=int(block), measure=name,
                          estimate=details["last_"+name], lower_rounded=lo, upper_rounded=hi))
    results = dict(backtest_metrics=pd.DataFrame(metrics), time_block_intervals=pd.DataFrame(intervals),
                   five_year_periods=pd.DataFrame(by_period), window_tail_uncertainty=pd.DataFrame(final_bands))
    return results, q.historical_es.sum() / count

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, help="Directory containing a reader-acquired French source file")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs")
    parser.add_argument("--export-diagnostics", type=Path, help="Write only newly derived diagnostic aggregates")
    args = parser.parse_args()
    if args.export_diagnostics and not args.raw_dir:
        parser.error("--export-diagnostics requires --raw-dir")
    if args.raw_dir:
        frames, details = raw_diagnostics(args.raw_dir)
        if details["file_sha256"] != EDITION_SHA:
            import warnings
            warnings.warn("The input differs from the September 2026 CRSP archive. Label the results as a separate sensitivity analysis.", UserWarning)
    else:
        frames, details = read_diagnostics(ROOT / "data")
    validate(frames, details)
    if args.export_diagnostics:
        save_diagnostics(args.export_diagnostics, frames, details)
    tables, mean_es = summaries(frames, details)
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    for name, df in tables.items():
        df.to_csv(output / (name + ".csv"), index=False, float_format="%.10f")
    audit = dict(**details, edition_archive=details["file_sha256"] == EDITION_SHA,
                 execution_mode="reader-supplied raw file" if args.raw_dir else "edition diagnostic aggregates",
                 mean_rolling_historical_es=mean_es, return_input="provider percent", analytical_unit="decimal one-month loss",
                 significance="descriptive circular-block percentile intervals", bootstraps=REPS,
                 hits_seed=2603, window_seeds="2605 + block months", raw_returns_shipped=False)
    (output / "audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(f"{audit['execution_mode']}: {details['selected_months']} return months, 300 forecasts. Results: {output}")

if __name__ == "__main__":
    main()
