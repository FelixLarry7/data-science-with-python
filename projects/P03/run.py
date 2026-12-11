"""Evaluate corrected historical credits, using the archived edition data by default."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, log_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
ARCHIVE = "south_german_credit.zip"
FROZEN = "0b40d40eb7321693d559e247a556f88a6cc8df8489c3cb2ae084db7592584551"
RAW_FILE = "SouthGermanCredit.asc"
FROZEN_MEMBER = "5f363343f356ca38a0236baab849e472846399b2176ccc5bd686483dd8a7562f"
FIELDS = ["laufkont", "moral", "laufzeit"]
TARGET_PRIORS = (0.05, 0.10, 0.30)
MISS_COSTS = (1, 4, 9)
B = 2000

def read_credit(directory):
    names = (ARCHIVE, "south+german+credit.zip", "South German Credit.zip", "credit")
    input_path = next((directory / n for n in names if (directory / n).is_file()), None)
    if input_path is None:
        raise FileNotFoundError(f"Place the record-522 UCI archive in {directory} as {ARCHIVE}")
    compressed = input_path.read_bytes()
    with ZipFile(BytesIO(compressed)) as archive:
        raw = archive.read(RAW_FILE)
        code_table = archive.read("codetable.txt").decode("utf-8")
    digest = sha256(raw).hexdigest()
    if digest != FROZEN_MEMBER:
        raise ValueError("The original record order/content differs from this edition; do not reuse its row-based split.")
    if "0 : bad" not in code_table or "1 : good" not in code_table:
        raise ValueError("The accompanying outcome definitions do not match the corrected codebook.")
    df = pd.read_csv(BytesIO(raw), sep=r"\s+")
    if df.shape != (1000, 21) or df[FIELDS + ["kredit"]].isna().any().any():
        raise ValueError("Unexpected dimensions or missing analysis fields.")
    if (set(df.laufkont) != {1, 2, 3, 4} or set(df.moral) != set(range(5))
            or set(df.kredit) != {0, 1} or not df.laufzeit.between(4, 72).all()):
        raise ValueError("Unexpected analysis codes or duration.")
    return df, sha256(compressed).hexdigest(), digest

def fit_models(inputs, labels):
    row = np.arange(len(labels))
    development, test = train_test_split(row, test_size=.2, stratify=labels, random_state=2601)
    train, calibration = train_test_split(development, test_size=.25, stratify=labels[development], random_state=2602)
    if len(set(train) | set(calibration) | set(test)) != len(labels):
        raise ValueError("Training, calibration and holdout must partition all records.")
    prep = ColumnTransformer([
        ("category", OneHotEncoder(handle_unknown="ignore"), ["laufkont", "moral"]),
        ("duration", StandardScaler(), ["laufzeit"]),
    ])
    model = make_pipeline(prep, LogisticRegression(C=1, max_iter=2000))
    model.fit(inputs.iloc[train], labels[train])
    score_cal = model.decision_function(inputs.iloc[calibration]).reshape(-1, 1)
    recal = LogisticRegression(C=1e6, max_iter=2000).fit(score_cal, labels[calibration])
    score_test = model.decision_function(inputs.iloc[test]).reshape(-1, 1)
    raw = expit(score_test[:, 0])
    prob = recal.predict_proba(score_test)[:, 1]
    return (train, calibration, test), raw, prob, recal

def eval_metrics(y, pred, weights=None):
    return dict(mean_prediction=np.average(pred, weights=weights), event_rate=np.average(y, weights=weights),
                roc_auc=roc_auc_score(y, pred, sample_weight=weights),
                average_precision=average_precision_score(y, pred, sample_weight=weights),
                brier=brier_score_loss(y, pred, sample_weight=weights),
                log_loss=log_loss(y, pred, sample_weight=weights))

def credit_scenarios(y, p, source_prevalence, split_prior):
    # Use common stratified test draws across assumptions. Inference is conditional on the trained models.
    rng = np.random.default_rng(2604)
    event, nonevent = np.flatnonzero(y == 1), np.flatnonzero(y == 0)
    event_draw = rng.choice(event, (B, len(event)), replace=True)
    nonevent_draw = rng.choice(nonevent, (B, len(nonevent)), replace=True)
    lookup = np.concatenate((event_draw, nonevent_draw), axis=1)
    pooled_order = np.argsort(p, kind="stable")
    bins = np.array_split(pooled_order, 5)
    metrics, reliability, decisions = [], [], []
    auc_draw = np.array([roc_auc_score(y[idx], p[idx]) for idx in lookup])
    auc_band = np.quantile(auc_draw, [.025, .975]).tolist()
    for pi in TARGET_PRIORS:
        adjusted = expit(logit(p) + logit(pi) - logit(source_prevalence))
        weights = np.where(y == 1, pi / split_prior, (1 - pi) / (1 - split_prior))
        scores = eval_metrics(y, adjusted, weights)
        scores.update(target_prior=pi, constant_brier=pi * (1 - pi),
                      unadjusted_weighted_brier=brier_score_loss(y, p, sample_weight=weights))
        metrics.append(scores)
        for group, idx in enumerate(bins, 1):
            reliability.append(dict(target_prior=pi, rank_fifth=group, raw_n=len(idx),
                                    raw_events=int(y[idx].sum()), target_mass=weights[idx].sum() / weights.sum(),
                                    mean_prediction=np.average(adjusted[idx], weights=weights[idx]),
                                    weighted_event_rate=np.average(y[idx], weights=weights[idx])))
        for cost_fn in MISS_COSTS:
            threshold = 1 / (1 + cost_fn)
            flag = adjusted >= threshold
            fn_rate = 1 - flag[event].mean()
            fp_rate = flag[nonevent].mean()
            cost = cost_fn * pi * fn_rate + (1 - pi) * fp_rate
            resampled = cost_fn * pi * (1 - flag[event_draw].mean(axis=1)) + (1 - pi) * flag[nonevent_draw].mean(axis=1)
            lower, upper = np.quantile(resampled, [.025, .975])
            decisions.append(dict(target_prior=pi, missed_event_cost=cost_fn, false_alert_cost=1,
                                  threshold=threshold, holdout_flagged=int(flag.sum()), holdout_n=len(y),
                                  target_flag_share=np.average(flag, weights=weights), sensitivity=1-fn_rate,
                                  false_positive_rate=fp_rate, scenario_cost=cost, ci_low=lower, ci_high=upper,
                                  flag_none_cost=cost_fn*pi, flag_all_cost=1-pi))
    return metrics, reliability, decisions, auc_band

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    df, zipped_hash, data_hash = read_credit(args.raw_dir)
    y = df.kredit.eq(0).to_numpy(dtype=int)
    (fit, cal, test), raw, prob, recal = fit_models(df[FIELDS], y)
    flow = pd.DataFrame([dict(role=role, n=len(idx), noncompliant=int(y[idx].sum()),
                              compliant=len(idx)-int(y[idx].sum()))
                         for role, idx in [("fit", fit), ("calibrate", cal), ("test", test)]])
    if flow["n"].tolist() != [600,200,200] or flow["noncompliant"].tolist() != [180,60,60]:
        raise ValueError("Edition split check failed.")
    test_y = y[test]
    prior = y[fit].mean()
    models = []
    for name, preds in [("development constant", np.full(len(test_y), prior)), ("logistic", raw), ("sigmoid recalibrated", prob)]:
        models.append({"score":name, **eval_metrics(test_y, preds)})
    metrics, reliability, costs, auc_band = credit_scenarios(test_y, prob, y[cal].mean(), test_y.mean())
    if not np.isclose(models[1]["roc_auc"], models[2]["roc_auc"]) or recal.coef_[0, 0] <= 0:
        raise ValueError("Positive monotone calibration should preserve ranking on these rows.")
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    table = {"sample_flow":flow, "score_performance":pd.DataFrame(models), "scenario_performance":pd.DataFrame(metrics),
             "scenario_calibration":pd.DataFrame(reliability), "cost_grid":pd.DataFrame(costs)}
    for name, frame in table.items():
        frame.to_csv(out / (name + ".csv"), index=False, float_format="%.10f")
    summary = dict(source="UCI South German Credit, record 522, DOI 10.24432/C5X89F, 2019",
                   edition_archive=zipped_hash == FROZEN, archive_sha256=zipped_hash, data_sha256=data_hash,
                   label="kredit=0 (noncompliant)", units="historical loans", missing_analysis_rows=0, excluded_rows=0,
                   development_holdout_split_seed=2601, calibration_split_seed=2602, source_prior=prior,
                   calibration_intercept=float(recal.intercept_[0]), calibration_slope=float(recal.coef_[0,0]),
                   strata_bootstraps=B, bootstrap_seed=2604, auc_ci95=auc_band)
    (out / "audit.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Analysed {len(df)} credits with {len(test)} held out; wrote {len(table)+1} outputs to {out}.")

if __name__ == "__main__":
    main()
