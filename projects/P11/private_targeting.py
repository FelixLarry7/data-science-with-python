"""Private offline targeting evaluation. Only aggregate results are written."""
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import pandas as pd

FEATURES = ("occupancy_count", "roof_indicator", "walk_minutes")
SCHEMAS = {
    "intake.csv": ("household_id", "area_id", "residence", "household_weight",
                   "feature_as_of", "application_time", *FEATURES),
    "welfare.csv": ("household_id", "real_consumption"),
    "areas.csv": ("area_id", "split"),
}
SPLITS = ("train", "validation", "test")


def load_frozen_input(raw):
    manifest_bytes = (raw / "manifest.json").read_bytes()
    meta = json.loads(manifest_bytes)
    for name in ("release_id", "welfare_source", "line_source", "weight_source",
                 "eligibility", "geography_definition", "split_protocol", "tie_salt"):
        if not isinstance(meta.get(name), str) or not meta[name].strip():
            raise ValueError(f"Document the release field {name} in manifest.json")
    if meta.get("welfare_unit") != "GHS per adult equivalent per year" or meta.get("price_basis") != "2012/13":
        raise ValueError("The welfare extract and upper line must use the documented GLSS7 unit and base")
    if meta.get("poverty_line") != 1314.0:
        raise ValueError("This adapter prespecifies the GLSS7 upper line of 1314.0")
    definitions = meta.get("feature_definitions", {})
    if set(definitions) != set(FEATURES) or not all(
        isinstance(v, str) and v.strip() for v in definitions.values()
    ):
        raise ValueError("Document the exact definitions of all three pre-application features")
    shares = [Fraction(str(value)) for value in meta.get("coverage_fractions", [])]
    if not shares or shares != sorted(set(shares)) or not all(0 < x < 1 for x in shares):
        raise ValueError("Specify distinct increasing coverage fractions between zero and one")
    tables = {}
    digests = meta.get("input_sha256", {})
    for filename, required in SCHEMAS.items():
        content = (raw / filename).read_bytes()
        if sha256(content).hexdigest() != digests.get(filename):
            raise ValueError(f"Frozen input digest mismatch for {filename}")
        data = pd.read_csv(BytesIO(content), dtype=str, keep_default_na=False)
        if set(data.columns) != set(required):
            raise ValueError(f"Unexpected or missing column in {filename}")
        if data.empty or data.apply(lambda c: c.str.strip().eq("").any()).any():
            raise ValueError(f"Empty file or missing field in {filename}")
        if data.apply(lambda c: c.ne(c.str.strip()).any()).any():
            raise ValueError(f"Remove surrounding whitespace in {filename}")
        if data[required[0]].duplicated().any():
            raise ValueError(f"Nonunique {required[0]} in {filename}")
        tables[filename] = data
    return meta, shares, tables, sha256(manifest_bytes).hexdigest()


def analysis_frame(tables, line):
    intake, welfare, areas = (tables[name] for name in SCHEMAS)
    if set(intake.household_id) != set(welfare.household_id):
        raise ValueError("Eligible intake and independent welfare key sets differ")
    if set(intake.area_id) != set(areas.area_id) or set(areas.split) != set(SPLITS):
        raise ValueError("Preassigned areas must partition the cohort into all three splits")
    frame = intake.merge(areas, on="area_id", validate="many_to_one")
    frame = frame.merge(welfare, on="household_id", validate="one_to_one")
    frame = frame.sort_values("household_id").reset_index(drop=True)
    if not set(frame.residence).issubset({"rural", "urban"}):
        raise ValueError("Residence must use the documented rural or urban categories")
    feature_time = pd.to_datetime(frame.feature_as_of, format="ISO8601", utc=True, errors="raise")
    application_time = pd.to_datetime(frame.application_time, format="ISO8601", utc=True, errors="raise")
    if not (feature_time < application_time).all():
        raise ValueError("Every feature must have been available before application")
    for name in (*FEATURES, "household_weight", "real_consumption"):
        frame[name] = pd.to_numeric(frame[name], errors="raise")
        if not np.isfinite(frame[name]).all():
            raise ValueError(f"Non-finite values in {name}")
    if (frame.household_weight <= 0).any() or (frame.real_consumption < 0).any():
        raise ValueError("Require positive household weights and nonnegative real consumption")
    if ((frame.occupancy_count < 1) | (frame.occupancy_count % 1 != 0)).any():
        raise ValueError("Occupancy count must be a positive integer")
    if not frame.roof_indicator.isin((0, 1)).all() or (frame.walk_minutes < 0).any():
        raise ValueError("Require binary roof indicator and nonnegative journey time")
    # The outcome uses an independent file and the committed threshold only.
    frame["poor"] = frame.real_consumption < line
    if frame.loc[frame.split == "train", "poor"].nunique() != 2:
        raise ValueError("Training requires households on both sides of the line")
    return frame


def slots(n, share):
    return n * share.numerator // share.denominator


def top_k(scores, ties, k):
    selected = np.zeros(len(scores), dtype=bool)
    order = np.lexsort((ties, -scores))
    selected[order[:k]] = True
    return selected


def calibrate_cutoff(scores, k):
    """Choose the marginal score and the proportion accepted among exact ties."""
    if k == 0:
        return None, Fraction(0)
    boundary = float(np.sort(scores)[-k])
    above = int((scores > boundary).sum())
    tied = int((scores == boundary).sum())
    return boundary, Fraction(k-above, tied)


def apply_cutoff(scores, ties, cutoff, fraction):
    if cutoff is None:
        return np.zeros(len(scores), dtype=bool)
    accepted = scores > cutoff
    pool = np.flatnonzero(scores == cutoff)
    order = np.argsort(ties[pool], kind="stable")
    accepted[pool[order[:slots(len(pool), fraction)]]] = True
    return accepted


def aggregate(y, invited, weight):
    weight = np.asarray(weight, dtype=float)
    tp = float(weight[y & invited].sum())
    fp = float(weight[~y & invited].sum())
    fn = float(weight[y & ~invited].sum())
    tn = float(weight[~y & ~invited].sum())
    def ratio(a, b):
        return a / b if b else None
    return {
        "households":len(y), "positive_households":int(y.sum()),
        "invited_households":int(invited.sum()), "total_weight":float(weight.sum()),
        "positive_weight":tp+fn, "invited_weight":tp+fp,
        "tp_weight":tp, "fp_weight":fp, "fn_weight":fn, "tn_weight":tn,
        "coverage":ratio(tp,tp+fn), "exclusion":ratio(fn,tp+fn),
        "inclusion_error":ratio(fp,tp+fp), "loss_3fn_plus_fp":ratio(3*fn+fp,tp+fp+fn+tn)
    }


def evaluate(raw, capstone):
    meta, shares, tables, manifest_hash = load_frozen_input(raw)
    frame = analysis_frame(tables, meta["poverty_line"])
    train, valid, test = (frame.split.eq(part).to_numpy() for part in SPLITS)
    x = frame[list(FEATURES)].to_numpy(float)
    y = frame.poor.to_numpy(bool)
    weight = frame.household_weight.to_numpy(float)
    development = train | valid
    scaler, model, choice, losses = capstone.freeze_model(
        x[development], y[development].astype(int), weight[development],
        train[development], valid[development]
    )
    # No holdout labels enter fitting, calibration, tie-breaking or ranking.
    scores = {"learned":(model.predict_proba(scaler.transform(x[valid]))[:, 1],
                         model.predict_proba(scaler.transform(x[test]))[:, 1]),
              "points":(2*x[valid,1]+(x[valid,0]>=4), 2*x[test,1]+(x[test,0]>=4))}
    ties = np.array([sha256((meta["tie_salt"]+"\0"+key).encode()).hexdigest()
                     for key in frame.household_id])
    split_flow = {}
    for part, mask in zip(SPLITS, (train, valid, test)):
        split_flow[part] = {"households":int(mask.sum()),"areas":int(frame.loc[mask, "area_id"].nunique()),
                            "weight":float(weight[mask].sum()),"positive_count":int(y[mask].sum()),
                            "positive_weight":float(weight[mask & y].sum())}
    residence = frame.loc[test, "residence"].to_numpy()
    groups = {"all":np.ones(test.sum(),dtype=bool),"rural":residence=="rural","urban":residence=="urban"}
    evaluation, cutoffs = [], []
    for rule, (vscore, tscore) in scores.items():
        for share in shares:
            vslots = slots(len(vscore), share)
            tslots = slots(len(tscore), share)
            cutoff, fraction = calibrate_cutoff(vscore, vslots)
            if int(apply_cutoff(vscore,ties[valid],cutoff,fraction).sum()) != vslots:
                raise RuntimeError("Validation cutoff did not reproduce its budget")
            cutoffs.append({"rule":rule,"coverage_fraction":float(share),
                            "validation_slots":vslots,"score_cutoff":cutoff,
                            "equal_score_fraction":str(fraction)})
            policies = {"exact_test_budget":top_k(tscore,ties[test],tslots),
                        "validation_cutoff":apply_cutoff(tscore,ties[test],cutoff,fraction)}
            for policy, flags in policies.items():
                for group, mask in groups.items():
                    values = aggregate(y[test][mask],flags[mask],weight[test][mask])
                    evaluation.append({"rule":rule,"policy":policy,"residence":group,
                                       "coverage_fraction":float(share),"test_capacity":tslots,**values})
    return {"scope":"Private linked household extract; inference is limited to this held-out cohort.",
            "welfare_unit":meta["welfare_unit"],"price_basis":meta["price_basis"],
            "poverty_line_strictly_below":meta["poverty_line"],"manifest_sha256":manifest_hash,
            "fitted_features":list(FEATURES),"release_id":meta["release_id"],
            "households_received":len(frame),"households_complete":len(frame),
            "split_flow":split_flow,"selected_C":choice,"validation_log_loss":losses,
            "development_cutoffs":cutoffs,"holdout_aggregates":evaluation}


def run_private(raw, capstone):
    raw = Path(raw).resolve()
    if raw.is_relative_to(Path(__file__).resolve().parent.parent):
        raise ValueError("Use a private input directory outside the distributable projects tree")
    result = evaluate(raw, capstone)
    directory = raw / "results"
    directory.mkdir(exist_ok=True)
    dest = directory / "targeting_evaluation.json"
    with NamedTemporaryFile("w", dir=directory, delete=False, encoding="utf-8") as out:
        temporary = Path(out.name)
        try:
            json.dump(result, out, indent=2, allow_nan=False)
            out.write("\n")
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest
