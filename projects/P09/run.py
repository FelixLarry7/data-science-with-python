"""Evaluate frozen customer groups and their forecasts from anonymous merchant aggregates."""
import argparse
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from retail_source import GROUPS, extract, save

ROOT=Path(__file__).resolve().parent
SEED=2909
BLOCK=4
REPS=5000


def read(path):
    with path.open(encoding="utf-8") as f:return list(csv.DictReader(f))


def save_json(path,obj):
    path.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")


def moving_interval(delta,h):
    vec=np.asarray(delta);n=len(vec);rng=np.random.default_rng(SEED+h)
    # Sample contiguous overlapping blocks with replacement, retaining the paired loss contrast.
    starts=rng.integers(0,n-BLOCK+1,size=(REPS,int(np.ceil(n/BLOCK))))
    idx=(starts[:,:,None]+np.arange(BLOCK)).reshape(REPS,-1)[:,:n]
    return [float(x) for x in np.quantile(vec[idx].mean(axis=1),[.025,.975])]


def analyse(data,out):
    out.mkdir(parents=True,exist_ok=True)
    records=read(data/"vintage_week_groups.csv")
    cube={}
    for r in records:
        r={k:(v if k in ("origin","target") else int(v)) for k,v in r.items()}
        cube[r["origin_index"],r["horizon"]]=r
        assert r["gross_units"]==r["remainder_units"]+sum(r[g+"_units"] for g in GROUPS)
    weekly={t:rec for (t,h),rec in cube.items() if h==1}
    assert sorted(weekly)==list(range(104)) and len(cube)==205
    audit=json.loads((data/"acquisition.json").read_text());gross=sum(w["gross_units"] for w in weekly.values())
    outputs=[];scores=[];intervals=[];capacity=[]
    for horizon in (1,4):
        horizon_table=[]
        for t in range(52,105-horizon):
            target=t+horizon-1;row=cube[t,horizon]
            # Every calibration target j+h−1 falls before the origin t.
            ref=[cube[j,horizon] for j in range(t-horizon-3,t-horizon+1)]
            assert max(q["origin_index"]+horizon-1 for q in ref)==t-1
            seg=sum(q["remainder_units"] for q in ref)/len(ref)
            for group in GROUPS:
                n=sum(q[group+"_n"] for q in ref);assert n>0
                seg+=row[group+"_n"]*sum(q[group+"_units"] for q in ref)/n
            forecasts=dict(last=weekly[t-1]["gross_units"],seasonal=weekly[target-52]["gross_units"],rfm=seg)
            actual=row["gross_units"]
            rec=dict(horizon=horizon,origin_index=t,origin=row["origin"],target=row["target"],actual=actual)
            for method,pred in forecasts.items():
                rec[method]=round(pred,6);rec[method+"_error"]=round(actual-pred,6)
            horizon_table.append(rec)
        outputs.extend(horizon_table)
        variance=[]
        for method in ("last","seasonal","rfm"):
            err=np.array([r[method+"_error"] for r in horizon_table]);variance.append(np.abs(err))
            scores.append(dict(horizon=horizon,method=method,origins=len(err),mae=float(np.abs(err).mean()),mean_actual_minus_forecast=float(err.mean()),rmse=float(np.sqrt(np.mean(err**2)))))
        delta=variance[2]-variance[1];lo,hi=moving_interval(delta,horizon)
        intervals.append(dict(horizon=horizon,n=len(delta),rfm_minus_seasonal_mae=float(delta.mean()),block_weeks=BLOCK,bootstrap_lo=lo,bootstrap_hi=hi))
        flags=[]
        for row in horizon_table:
            t=row['origin_index']
            prior=[prev["seasonal_error"] for prev in horizon_table if prev["origin_index"]+horizon-1<t][-26:]
            if len(prior)<8:continue
            upper=row["seasonal"]+float(np.quantile(prior,.8,method="higher"));flag=upper>100000;event=row["actual"]>100000
            flags.append((flag,event))
            row.update(error_window=len(prior),seasonal_upper80=round(upper,2),reserve_alert=int(flag),actual_gt_100k=int(event))
        for row in horizon_table:
            for k in ("error_window","seasonal_upper80","reserve_alert","actual_gt_100k"):row.setdefault(k,"")
        capacity.append(dict(horizon=horizon,eligible=len(flags),actual_exceed=sum(b for a,b in flags),alerts=sum(a for a,b in flags),true_alerts=sum(a and b for a,b in flags),missed=sum(not a and b for a,b in flags),false_alerts=sum(a and not b for a,b in flags)))
    save(out/"origin_predictions.csv",outputs);save(out/"horizon_scores.csv",scores);save(out/"paired_loss_bootstrap.csv",intervals);save(out/"capacity_alerts.csv",capacity)
    profiles=read(data/"snapshot_profiles.csv");cohort=sum(int(r["customers"]) for r in profiles)
    prior_spend=sum(float(r["gross_gbp"]) for r in profiles)
    assert cohort==2661 and set(r["segment"] for r in profiles)==set(GROUPS)
    for r in profiles:
        r["customer_share"]=int(r["customers"])/cohort
        r["share_prior_gross_spend"]=float(r["gross_gbp"])/prior_spend
    save(out/"segment_profiles.csv",profiles)
    overlaps=read(data/"membership_overlap.csv");stability=[]
    for j,row in enumerate(overlaps):
        both=int(row["both_n"]);union=int(row["union_n"]);jac=both/union
        rng=np.random.default_rng(SEED+100+j)
        # A nonparametric bootstrap of binary intersection flags among union members is binomial.
        values=rng.binomial(union,jac,size=10000)/union;lo,hi=np.quantile(values,[.025,.975])
        stability.append(dict(segment=row['segment'],earlier_n=int(row['earlier_n']),later_n=int(row['later_n']),intersection=both,union=union,jaccard=jac,bootstrap_lo=float(lo),bootstrap_hi=float(hi)))
    save(out/"stability.csv",stability)
    assert len(outputs)==101 and [r["origins"] for r in scores[::3]]==[52,49]
    assert abs(scores[1]["mae"]-16965.962)<.001 and abs(scores[4]["mae"]-17272.224)<.001
    assert stability[-1]['intersection']==422 and stability[-1]['union']==1233
    result=dict(weeks=104,first=weekly[0]['origin'],last=weekly[103]['origin'],gross_units=gross,credit_units=sum(x['credit_units'] for x in weekly.values()),anonymous_units=sum(x['anonymous_units'] for x in weekly.values()),count_zero_sales_weeks=sum(x['gross_units']==0 for x in weekly.values()),forecast_origins={str(h):len([q for q in outputs if q['horizon']==h]) for h in (1,4)},case_snapshot="2010-12-06",origins_complete_forecast_coverage=True,input_zip_sha256=audit["source_sha256"])
    save_json(out/"summary.json",result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--raw-dir",type=Path);args=p.parse_args()
    if args.raw_dir:
        with TemporaryDirectory() as tmp:
            staged=Path(tmp);extract(args.raw_dir,staged)
            for f in staged.iterdir():
                if f.read_bytes()!=(ROOT/"data"/f.name).read_bytes():raise ValueError("Frozen data comparison failed for "+f.name)
            result=analyse(staged,ROOT/"outputs")
    else:result=analyse(ROOT/"data",ROOT/"outputs")
    print(json.dumps(result,sort_keys=True))
