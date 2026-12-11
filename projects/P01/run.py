"""Revised-vintage Ghana GDP backtest. Run from any working directory."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
MODELS = ("Last observation", "Expanding mean", "AR(1)")


def predict(history):
    x = np.column_stack((np.ones(len(history) - 1), history[:-1]))
    intercept, slope = np.linalg.lstsq(x, history[1:], rcond=None)[0]
    return np.array([history[-1], history.mean(), intercept + slope * history[-1]])


def score(block):
    e = block.error_pp.to_numpy()
    return dict(n=len(e), mae=np.mean(abs(e)), rmse=np.sqrt(np.mean(e**2)),
                bias=e.mean(), covered=int(block.covered.sum()), coverage=block.covered.mean(),
                mean_width=np.mean(block.upper_pct - block.lower_pct))


def main():
    df = pd.read_csv(HERE / "data/ghana_gdp_growth.csv")
    assert df.year.tolist() == list(range(1995, 2025))
    growth = df.growth_pct.to_numpy()
    assert np.isfinite(growth).all()
    prior_errors, results = [], []
    for i in range(8, len(df)):
        target = int(df.year.iloc[i])
        forecasts = predict(growth[:i])
        errors = growth[i] - forecasts
        if target >= 2015:
            widths = np.quantile(np.abs(prior_errors), 0.8, axis=0, method="higher")
            for model, pred, err, width in zip(MODELS, forecasts, errors, widths):
                results.append(dict(origin=target-1, target=target, training_years=i, calibration_origins=len(prior_errors),
                                    model=model, actual_pct=growth[i], forecast_pct=pred, error_pp=err,
                                    lower_pct=pred-width, upper_pct=pred+width, covered=int(abs(err)<=width)))
        prior_errors.append(errors)
    out = HERE / "outputs"
    out.mkdir(exist_ok=True)
    origins = pd.DataFrame(results)
    assert len(origins) == 30 and origins.calibration_origins.min() == 12
    metrics = []
    periods = {"2015–2024": origins, "2015–2019": origins[origins.target<2020],
               "2020–2024": origins[origins.target>=2020],
               "2015–2024 excluding 2020": origins[origins.target!=2020]}
    for period, rows in periods.items():
        for model in MODELS:
            metrics.append(dict(period=period, model=model, **score(rows[rows.model==model])))
    metrics = pd.DataFrame(metrics)
    origins.to_csv(out/"origins.csv", index=False, float_format="%.10f")
    metrics.to_csv(out/"scores.csv", index=False, float_format="%.10f")
    snapshot = {"first_target":2015,"last_target":2024,"total_years":len(df),
                "vintage_updated":"2026-11-11","scored_origins":10,"full_sample":metrics.iloc[:3].to_dict("records")}
    (out/"summary.json").write_text(json.dumps(snapshot, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
