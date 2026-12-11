"""Offline validation of two invitation rules on an authored synthetic population.

No outputs contain household identifiers, profiles, predictions or rankings.
"""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
source = HERE / "data/ch34_capstone.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("offline_capstone", source)
cap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cap)


def save_csv(name, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def appeals_experiment():
    key, area, rural, x, y, w = cap.fixture()
    train, valid, test = area < 18, (area >= 18) & (area < 24), area >= 24
    scaler, model, _, _ = cap.freeze_model(x, y, w, train, valid)
    key, rural, x, y, w = (v[test] for v in (key, rural, x, y, w))
    scores = {"learned": model.predict_proba(scaler.transform(x))[:, 1],
              "points": 2 * x[:, 1] + (x[:, 0] >= 4)}
    rng = np.random.default_rng(3412)
    would_file = rng.random(len(y)) < 0.20
    lottery = rng.random(len(y))
    results = []
    for rule, score in scores.items():
        for capacity in cap.BUDGETS:
            baseline = cap.selected(score, key, capacity)
            for reserve in (0, 3, 6):
                direct = cap.selected(score, key, capacity-reserve)
                filed = ~direct & would_file
                pool = np.flatnonzero(filed)
                order = np.lexsort((key[pool], lottery[pool]))
                appeal = np.zeros(len(y), dtype=bool)
                appeal[pool[order[:reserve]]] = True
                invited = direct | appeal
                unfilled = capacity - int(invited.sum())
                assert unfilled >= 0 and not (direct & appeal).any()
                audit = cap.error_table(y, invited, w)
                row = {"rule":rule,"capacity":capacity,"reserved":reserve,
                       "direct_count":int(direct.sum()),"not_direct_count":int((~direct).sum()),
                       "requests":int(filed.sum()),"appeal_appointments":int(appeal.sum()),
                       "waiting_requests":int((filed & ~appeal).sum()),"unfilled":unfilled,
                       "added_vs_all_direct":int((invited & ~baseline).sum()),
                       "lost_vs_all_direct":int((baseline & ~invited).sum()),
                       "simulated_positive_in_appeal_appointments":int(y[appeal].sum()),
                       "weighted_coverage_pct":100*audit["coverage"],
                       "weighted_exclusion_pct":100*audit["exclusion"],
                       "weighted_inclusion_error_pct":100*audit["inclusion"],
                       "harm":audit["harm"],
                       "rural_requests":int((filed & (rural==1)).sum()),
                       "urban_requests":int((filed & (rural==0)).sum()),
                       "illustrative_scheduled_cost":300+100*int(invited.sum()),
                       "illustrative_request_triage_cost":25*int(filed.sum())}
                assert row["requests"] == row["rural_requests"]+row["urban_requests"]
                results.append(row)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path,
                        help="private directory containing three frozen CSV inputs and manifest.json")
    args = parser.parse_args()
    if args.raw_dir is not None:
        from private_targeting import run_private
        destination = run_private(args.raw_dir, cap)
        print("Private evaluation complete. Aggregate report:", destination)
        return
    OUT.mkdir(exist_ok=True)
    result = cap.experiment()
    assert result["fixture"]=="synthetic-3411-v1" and result["selected_C"]==10
    (OUT/"capstone_results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    assert result["splits"]["test"]=={"households":120,"areas":6,"positives":37,
                                     "weight":150.0,"positive_weight":46.5}
    rows=[]
    for rule,budgets in result["rules"].items():
        for slots, m in budgets.items():
            assert slots == m["chosen_count"] and m["tp_w"]+m["fn_w"]==46.5
            assert np.isclose(m["exclusion"]+m["coverage"],1)
            rows.append(dict(rule=rule,capacity=slots,appointment_cost_planning_units=300+100*slots,**m))
    save_csv("budget_comparison.csv",rows)
    groups=[dict(settlement=g,rule=rule,capacity=30,**v) for g,r in result["subgroups_at_30"].items()
            for rule,v in r.items()]
    save_csv("settlement_at_30.csv",groups)
    assert np.isclose(result["rules"]["learned"][30]["harm"],111/150)
    assert np.isclose(result["rules"]["points"][30]["harm"],121.5/150)
    assert result["overlap_at_30"]==22
    assert result["stress_plus_15_minutes"]["enter"]==result["stress_plus_15_minutes"]["exit"]==0
    save_csv("appeal_capacity_scenarios.csv",appeals_experiment())
    print("Synthetic only: 360/120/120 households; 6 direct-rule and 18 appeals scenarios.")
    print("At 30 slots: learned weighted loss 0.740, points 0.810; no rankings exported.")


if __name__=="__main__":
    main()
