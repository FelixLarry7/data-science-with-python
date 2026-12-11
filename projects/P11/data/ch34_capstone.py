"""Rebuild the Chapter 34 offline welfare decision-support experiment.

Run with Python, NumPy, and scikit-learn. By default stdout contains
aggregate results only. Use --out PATH to save the same JSON to a file.
Every input is generated here; this program reads no household records.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


SEED = 3411
BUDGETS = (18, 30, 42)
PENALTIES = (0.1, 1.0, 10.0)


def fixture():
    rng = np.random.default_rng(SEED)
    key = np.arange(600)
    area = key // 20
    rural = (area % 3 != 0).astype(int)
    crowd = rng.poisson(1.6 + 0.65 * rural) + 1
    roof = rng.binomial(1, 0.22 + 0.24 * rural)
    walk = np.rint(np.maximum(1, rng.normal(14 + 16 * rural, 8)))
    shock = rng.normal(0, 0.3, 30)[area]
    eta = -2.45 + 0.32 * crowd + roof + 0.016 * walk + shock
    poor = rng.binomial(1, 1 / (1 + np.exp(-eta)))
    weight = np.where(key % 2 == 0, 1.0, 1.5)
    features = np.column_stack((crowd, roof, walk))
    assert len(np.unique(key)) == len(key) and np.isfinite(features).all()
    assert np.isin(poor, [0, 1]).all() and np.all(weight > 0)
    return key, area, rural, features, poor, weight


def wmean(values, weight):
    return float(np.average(values, weights=weight))


def logarithmic_loss(y, p, weight):
    p = np.clip(p, 1.e-15, 1 - 1.e-15)
    return -wmean(y * np.log(p) + (1 - y) * np.log1p(-p), weight)


def freeze_model(features, poor, weight, train, valid):
    scaler = StandardScaler().fit(features[train], sample_weight=weight[train])
    x_train = scaler.transform(features[train])
    x_valid = scaler.transform(features[valid])
    models, losses = {}, {}
    for strength in PENALTIES:
        model = LogisticRegression(C=strength, solver="lbfgs",
                                   tol=1.e-10, max_iter=1000)
        model.fit(x_train, poor[train], sample_weight=weight[train])
        p_valid = model.predict_proba(x_valid)[:, 1]
        models[strength] = model
        losses[strength] = logarithmic_loss(poor[valid], p_valid, weight[valid])
    chosen = min(PENALTIES, key=lambda c: (losses[c], c))
    return scaler, models[chosen], chosen, losses


def selected(score, key, slots):
    if not 0 <= slots <= len(key):
        raise ValueError("slots exceed the available households")
    flags = np.zeros(len(key), dtype=bool)
    order = np.lexsort((key, -score))
    flags[order[:slots]] = True
    return flags


def error_table(y, flag, weight):
    yes = y == 1
    tp = float(weight[flag & yes].sum())
    fp = float(weight[flag & ~yes].sum())
    fn = float(weight[~flag & yes].sum())
    tn = float(weight[~flag & ~yes].sum())
    assert tp + fp + fn + tn == weight.sum()
    return {
        "households": len(y), "poor_count": int(yes.sum()),
        "chosen_count": int(flag.sum()), "poor_chosen_count": int((yes & flag).sum()),
        "weight": float(weight.sum()), "tp_w": tp, "fp_w": fp, "fn_w": fn, "tn_w": tn,
        "coverage": tp / (tp + fn) if tp + fn else None,
        "exclusion": fn / (tp + fn) if tp + fn else None,
        "inclusion": fp / (tp + fp) if tp + fp else None,
        "harm": (3 * fn + fp) / weight.sum(),
    }


def score_diagnostics(y, p, weight):
    cuts = (0.0, 0.3, 0.5, 0.7, 1.0)
    bins = []
    for low, high in zip(cuts, cuts[1:]):
        group = (p >= low) & ((p < high) if high < 1 else (p <= high))
        if group.any():
            bins.append({"low": low, "high": high, "n": int(group.sum()),
                         "mean_score": wmean(p[group], weight[group]),
                         "observed": wmean(y[group], weight[group])})
    return {"mean_score": wmean(p, weight), "observed": wmean(y, weight),
            "brier": wmean((y - p)**2, weight),
            "log_loss": logarithmic_loss(y, p, weight), "bins": bins}


def experiment():
    key, area, rural, features, poor, weight = fixture()
    train, valid, test = area < 18, (area >= 18) & (area < 24), area >= 24
    split = {}
    for name, mask in (("train", train), ("validation", valid), ("test", test)):
        split[name] = {"households": int(mask.sum()), "areas": len(np.unique(area[mask])),
                       "positives": int(poor[mask].sum()), "weight": float(weight[mask].sum()),
                       "positive_weight": float(weight[mask & (poor == 1)].sum())}
    scaler, model, chosen, losses = freeze_model(features, poor, weight, train, valid)
    x, y, w, keys, areas, rural_test = (
        a[test] for a in (features, poor, weight, key, area, rural)
    )
    learned = model.predict_proba(scaler.transform(x))[:, 1]
    simple = 2 * x[:, 1] + (x[:, 0] >= 4)
    tables, flags = {}, {}
    for name, scores in (("learned", learned), ("points", simple)):
        tables[name] = {}
        for slots in BUDGETS:
            flag = selected(scores, keys, slots)
            assert flag.sum() == slots
            tables[name][slots] = error_table(y, flag, w)
            if slots == 30:
                flags[name] = flag
    subgroups = {}
    for group, mask in (("urban", rural_test == 0), ("rural", rural_test == 1)):
        subgroups[group] = {name: error_table(y[mask], flag[mask], w[mask])
                            for name, flag in flags.items()}
    stressed_x = x.copy()
    stressed_x[:, 2] += 15
    stressed = model.predict_proba(scaler.transform(stressed_x))[:, 1]
    stressed_flag = selected(stressed, keys, 30)
    flip = int((stressed_flag & ~flags["learned"]).sum())
    assert flip == int((~stressed_flag & flags["learned"]).sum())
    leave_area = []
    for held_area in np.unique(areas):
        keep = areas != held_area
        values = {name: error_table(y[keep], flag[keep], w[keep])["harm"]
                  for name, flag in flags.items()}
        leave_area.append({"omitted": int(held_area),
                           "learned_minus_points": values["learned"] - values["points"]})
    ref = flags["learned"]
    points = flags["points"]
    boundary_score = np.min(simple[points])
    return {
        "fixture": "synthetic-3411-v1", "seed": SEED, "splits": split,
        "validation_log_loss": losses, "selected_C": chosen,
        "diagnostics": score_diagnostics(y, learned, w),
        "rules": tables, "subgroups_at_30": subgroups,
        "overlap_at_30": int((ref & points).sum()),
        "points_tie_at_30": {"score": float(boundary_score),
            "at_boundary": int((simple == boundary_score).sum()),
            "accepted_at_boundary": int(((simple == boundary_score) & points).sum())},
        "mean_raw_walk_effect_logit": float(model.coef_[0, 2] / scaler.scale_[2]),
        "stress_plus_15_minutes": {
            "enter": flip, "exit": flip, "mean_score_change": wmean(stressed - learned, w),
            "diagnostics": score_diagnostics(y, stressed, w),
            "at_30": error_table(y, stressed_flag, w)},
        "held_decision_leave_area_out": leave_area,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write aggregate JSON to this path")
    args = parser.parse_args()
    result = json.dumps(experiment(), indent=2, allow_nan=False) + "\n"
    if args.out:
        args.out.write_text(result, encoding="utf-8")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
