"""Run the private CSV adapter on a fabricated cohort, including failure checks."""
import copy
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

sys.dont_write_bytecode = True
from private_targeting import SCHEMAS, apply_cutoff, calibrate_cutoff, evaluate
from run import cap

HERE = Path(__file__).resolve().parent


def make_inputs():
    intake, welfare, areas = [], [], []
    for a in range(12):
        area = f"verification-area-{a:02}"
        part = "train" if a < 6 else "validation" if a < 9 else "test"
        areas.append({"area_id":area,"split":part})
        for k in range(10):
            household = f"verification-household-{a:02}-{k:02}"
            occupancy = 1 + (k+a) % 5
            roof = int((k+a) % 3 > 0)
            minutes = 7 + ((3*k+a) % 12)
            consumption = 900 if (k+2*a) % 4 == 0 or (k+a) % 7 == 0 else 1650
            if k==0:
                consumption = 1314
            intake.append({"household_id":household,"area_id":area,
                           "residence":"urban" if a%3==0 else "rural",
                           "household_weight":1.0+(k%3)*0.25,
                           "feature_as_of":"2016-10-01","application_time":"2016-10-02",
                           "occupancy_count":occupancy,"roof_indicator":roof,"walk_minutes":minutes})
            welfare.append({"household_id":household,"real_consumption":consumption})
    metadata = {"release_id":"fabricated-self-test","welfare_source":"generated reference for test",
                "welfare_unit":"GHS per adult equivalent per year","price_basis":"2012/13",
                "line_source":"prespecified historical line for mechanical illustration only",
                "poverty_line":1314.0,"weight_source":"generated positive weights",
                "eligibility":"all 120 generated verification households",
                "geography_definition":"twelve artificial areas",
                "split_protocol":"six training, three validation, three test areas assigned before fitting",
                "tie_salt":"fixed-verification-seed",
                "feature_definitions":{"occupancy_count":"constructed count",
                                       "roof_indicator":"constructed binary indicator",
                                       "walk_minutes":"constructed time in minutes"},
                "coverage_fractions":[0.15,0.25,0.35]}
    return {"intake.csv":intake,"welfare.csv":welfare,"areas.csv":areas}, metadata


def materialise(directory, tables, manifest):
    digests = {}
    for name, rows in tables.items():
        path = directory/name
        cols = list(rows[0])
        with path.open("w",encoding="utf-8",newline="") as f:
            w = csv.DictWriter(f,fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        digests[name] = sha256(path.read_bytes()).hexdigest()
    (directory/"manifest.json").write_text(json.dumps(dict(manifest,input_sha256=digests)))


def expect_error(directory, expected):
    try:
        evaluate(directory,cap)
    except ValueError as exc:
        if expected not in str(exc):
            raise AssertionError(f"Wrong rejection: {exc}") from exc
    else:
        raise AssertionError("Invalid input passed: "+expected)


def compare_models(result, tables):
    assert result["split_flow"]["test"]["households"] == 30
    assert [result["split_flow"][s]["areas"] for s in ("train","validation","test")]==[6,3,3]
    poor = {r["household_id"]: r["real_consumption"] < 1314 for r in tables["welfare.csv"]}
    test_areas = {r["area_id"] for r in tables["areas.csv"] if r["split"] == "test"}
    eligible = [r for r in tables["intake.csv"] if r["area_id"] in test_areas]
    positive_mass = sum(r["household_weight"] for r in eligible if poor[r["household_id"]])
    for r in result["holdout_aggregates"]:
        if r["residence"]=="all":
            assert r["positive_weight"]==positive_mass
        if r["residence"]=="all" and r["policy"]=="exact_test_budget":
            assert r["invited_households"]==int(30*Fraction(str(r["coverage_fraction"])))
        assert np.isclose(r["positive_weight"],r["tp_weight"]+r["fn_weight"])
        if r["positive_weight"]:
            assert np.isclose(r["exclusion"],r["fn_weight"]/r["positive_weight"])
        if r["invited_weight"]:
            assert np.isclose(r["inclusion_error"],r["fp_weight"]/r["invited_weight"])
    for first in (r for r in result["holdout_aggregates"] if r["residence"]=="all"):
        subgroup=[r for r in result["holdout_aggregates"] if r["residence"]!="all" and
                  all(r[k]==first[k] for k in ("policy","rule","coverage_fraction"))]
        for k in ("households","invited_households","tp_weight","fp_weight","fn_weight","tn_weight"):
            assert np.isclose(first[k],sum(r[k] for r in subgroup))
    # A development-selected probability cutoff can fill a different holdout budget.
    assert any(r["invited_households"]!=r["test_capacity"] for r in result["holdout_aggregates"]
               if r["policy"]=="validation_cutoff" and r["residence"]=="all")


def main():
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        tables, manifest = make_inputs()
        materialise(directory,tables,manifest)
        subprocess.run([sys.executable,str(HERE/"run.py"),"--raw-dir",str(directory)],
                       cwd=directory,check=True,capture_output=True,text=True)
        dest=directory/"results/targeting_evaluation.json"
        raw_text = dest.read_text()
        assert "verification-household-" not in raw_text and "verification-area-" not in raw_text
        assert [f.name for f in dest.parent.iterdir()]==[dest.name]
        first=json.loads(raw_text)
        compare_models(first,tables)
        assert first["households_complete"]==120 and len(first["holdout_aggregates"])==36
        shuffled={name:list(reversed(rows)) for name,rows in tables.items()}
        materialise(directory,shuffled,manifest)
        permuted=evaluate(directory,cap)
        assert permuted["holdout_aggregates"]==first["holdout_aggregates"]
        assert permuted["development_cutoffs"]==first["development_cutoffs"]
        changed=copy.deepcopy(tables)
        test_ids={r["household_id"] for r in changed["intake.csv"]
                  if int(r["area_id"][-2:])>=9}
        for row in changed["welfare.csv"]:
            if row["household_id"] in test_ids: row["real_consumption"]=1600
        materialise(directory,changed,manifest)
        counterfactual=evaluate(directory,cap)
        assert counterfactual["selected_C"]==first["selected_C"]
        assert counterfactual["development_cutoffs"]==first["development_cutoffs"]
        assert all(r["exclusion"] is None for r in counterfactual["holdout_aggregates"])
        assert [r["invited_households"] for r in first["holdout_aggregates"]]==[
            r["invited_households"] for r in counterfactual["holdout_aggregates"]]
        for fault, msg in (("overlap_area","Nonunique area_id"),("duplicate_household","Nonunique household_id"),
                           ("future_feature","before application"),("extra_predictor","Unexpected or missing column"),
                           ("missing_welfare","key sets differ"),("digest","digest mismatch")):
            changed=copy.deepcopy(tables)
            if fault=="overlap_area":
                changed["areas.csv"].append(dict(changed["areas.csv"][0],split="test"))
            if fault=="duplicate_household":
                changed["intake.csv"][-1]["household_id"]=changed["intake.csv"][0]["household_id"]
            if fault=="future_feature":
                changed["intake.csv"][0]["feature_as_of"]="2016-10-03"
            if fault=="extra_predictor":
                for row in changed["intake.csv"]: row["postdecision_benefit"]=1
            if fault=="missing_welfare":
                changed["welfare.csv"].pop()
            materialise(directory,changed,manifest)
            if fault=="digest":
                with (directory/"intake.csv").open("a") as f:f.write("\n")
            expect_error(directory,msg)
        for k in (0,1,3,5):
            values=np.ones(5);cut,frac=calibrate_cutoff(values,k)
            assert apply_cutoff(values,np.arange(5),cut,frac).sum()==k
    print("PASS. Fabricated 120-household cohort; 12 disjoint areas, 36 aggregate holdout rows.")
    print("PASS. Budget parity, cutoff transfer, strict welfare line, weighted denominators, "
          "row permutations, holdout-label isolation, all-score ties and six negative cases.")


if __name__=="__main__":
    main()
