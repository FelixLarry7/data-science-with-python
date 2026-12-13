"""Prospective-information replay of the ordered UCI bank-additional-full file. Writes aggregate results only."""
import argparse
import calendar
import csv
import hashlib
import io
import json
from collections import Counter,defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from scipy.stats import hypergeom,norm

ROOT=Path(__file__).resolve().parent
DIGEST="e0bf5f5de5b846e2f18e9d90606637267d46dfa260e0f17bb12e605db5efbeb4"
FRACTIONS=(.05,.10,.20,.40,1.)
GROUPS=("failure","nonexistent","success")


def save(path,rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n");w.writeheader();w.writerows(rows)


def read(path):
    with path.open(encoding="utf-8") as f:return list(csv.DictReader(f))


def store_json(path,obj):
    path.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")


def extract(rawdir,dest):
    path=next((rawdir/f for f in ("bank.zip","bank+marketing.zip","bank_marketing.zip") if (rawdir/f).exists()),None)
    if path is None:raise FileNotFoundError("Place the UCI Bank Marketing distribution in --raw-dir as bank.zip.")
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGEST:
            raise ValueError("The Bank Marketing ZIP differs from the edition source.")
    member="bank-additional/bank-additional-full.csv"
    with ZipFile(path) as outer,ZipFile(io.BytesIO(outer.read("bank-additional.zip"))) as inner:
        source=inner.read(member)
    frame=list(csv.DictReader(io.StringIO(source.decode()),delimiter=";"))
    monthno={calendar.month_abbr[j].lower():j for j in range(1,13)}
    cells=defaultdict(lambda:[0,0]);holds=[];last=0;year=2008
    for i,r in enumerate(frame):
        mm=monthno[r["month"]]
        if mm<last:year+=1
        last=mm;month=f"{year:04d}-{mm:02d}";g=r["poutcome"]
        assert g in GROUPS and r["y"] in ("yes","no")
        resp=int(r["y"]=="yes");cells[month,g][0]+=1;cells[month,g][1]+=resp
        if year==2010:holds.append((i,month,g,resp))
    assert len(frame)==41188 and len(holds)==2058 and year==2010
    counts=Counter();hits=Counter()
    for (month,g),(n,y) in cells.items():
        if month<"2010-01":counts[g]+=n;hits[g]+=y
    scores={g:(hits[g]+1)/(counts[g]+2) for g in GROUPS}
    def order(r):
        return (-scores[r[2]],hashlib.sha256(f"P10-v1:{r[0]}".encode()).digest())
    ranking=sorted(holds,key=order)
    ranks=[];lower=0
    for fraction in FRACTIONS:
        k=int(len(ranking)*fraction)
        bucket=ranking[lower:k]
        for group in GROUPS:
            ds=[r for r in bucket if r[2]==group]
            if ds:ranks.append(dict(upper_k=k,group=group,n=len(ds),yes=sum(r[3] for r in ds)))
        lower=k
    monthrank=[]
    for month in sorted({r[1] for r in holds}):
        design=sorted([r for r in holds if r[1]==month],key=order);k=len(design)//10
        monthrank.append(dict(month=month,k=k,selected_yes=sum(r[3] for r in design[:k])))
    dest.mkdir(parents=True,exist_ok=True)
    save(dest/"calendar_cells.csv",[dict(month=month,prior=g,n=n,yes=y) for (month,g),(n,y) in sorted(cells.items())])
    save(dest/"rank_bands.csv",ranks);save(dest/"monthly_contact_lots.csv",monthrank)
    store_json(dest/"acquisition.json",dict(source="Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5K306",licence="CC BY 4.0",source_sha256=DIGEST,member=member,member_sha256=hashlib.sha256(source).hexdigest(),source_n=len(frame),train_n=len(frame)-len(holds),holdout_n=len(holds),first="2008-05",last="2010-11",year_rule="Given the documented chronological ordering, increment year when calendar month falls. Two December-to-March boundaries; no January or February observations."))


def analyse(data,out):
    out.mkdir(parents=True,exist_ok=True);rows=read(data/"calendar_cells.csv")
    months=sorted({r["month"] for r in rows});test=[m for m in months if m>="2010-01"]
    def counts(g,ms):
        c=[r for r in rows if r["prior"]==g and r["month"] in ms]
        return sum(int(x["n"]) for x in c),sum(int(x["yes"]) for x in c)
    fit={g:counts(g,[m for m in months if m<"2010-01"]) for g in GROUPS}
    hold={g:counts(g,test) for g in GROUPS};n=sum(v[0] for v in hold.values());y=sum(v[1] for v in hold.values());rate=y/n
    nt=sum(t[0] for t in fit.values());yt=sum(t[1] for t in fit.values())
    scores={g:(yy+1)/(nn+2) for g,(nn,yy) in fit.items()};pooled=(yt+1)/(nt+2)
    ny=[counts(g,[m for m in months if m.startswith("2009")]) for g in GROUPS];recent=(sum(v[1] for v in ny)+1)/(sum(v[0] for v in ny)+2)
    calc=lambda nn,yy,p:yy*(1-p)**2+(nn-yy)*p*p
    grp=[dict(prior=g,train_n=fit[g][0],train_yes=fit[g][1],score=scores[g],test_n=hold[g][0],test_yes=hold[g][1],observed=hold[g][1]/hold[g][0]) for g in sorted(GROUPS,key=scores.get,reverse=True)]
    save(out/"calibration.csv",grp)
    brier={name:sum(calc(nn,yy,model[g]) for g,(nn,yy) in hold.items())/n for name,model in {"prior_outcome":scores,"historical_pooled":dict.fromkeys(GROUPS,pooled),"preceding_year":dict.fromkeys(GROUPS,recent)}.items()}
    auc=sum(y_a*(n_b-y_b)*(int(scores[a]>scores[b])+.5*int(scores[a]==scores[b])) for a,(_,y_a) in hold.items() for b,(n_b,y_b) in hold.items())/(y*(n-y))
    ranks=read(data/"rank_bands.csv");capac=[];ks=[int(n*f) for f in FRACTIONS]
    for k in ks:
        selected=[r for r in ranks if int(r["upper_k"])<=k];success=sum(int(r["yes"]) for r in selected);size=sum(int(r["n"]) for r in selected);assert size==k
        guaranteed=0;assigned=0;lo=hi=0
        for r in grp:
            presize=r['test_n'];positive=r['test_yes'];take=min(k-assigned,presize)
            if take==presize:guaranteed+=positive
            elif take>0:
                lo,hi=map(int,hypergeom.ppf([.025,.975],presize,positive,take))
            assigned+=take
        precision=success/k
        capac.append(dict(k=k,selected_yes=success,precision=precision,share_of_all_yes=success/y,random_counterpart_yes=k*rate,lift=precision/rate,tie_precision_lo=(guaranteed+lo)/k,tie_precision_hi=(guaranteed+hi)/k))
    save(out/"capacity.csv",capac)
    month_selection={r['month']:r for r in read(data/"monthly_contact_lots.csv")}; mperf=[]
    for m in test:
        cells={g:counts(g,[m]) for g in GROUPS};nn=sum(a for a,_ in cells.values());yy=sum(b for _,b in cells.values())
        r=month_selection[m];mperf.append(dict(month=m,n=nn,yes=yy,prevalence=yy/nn,mean_score=sum(scores[g]*a for g,(a,b) in cells.items())/nn,brier=sum(calc(a,b,scores[g]) for g,(a,b) in cells.items())/nn,k=int(r['k']),top_yes=int(r['selected_yes'])))
    save(out/"calendar_validation.csv",mperf)
    kp=capac[1];assert abs(kp["k"]-n*.10)<1
    scenario=[]
    for value in (25,50,100):
        for cost in (2,5,10,15):
            threshold=cost/value
            eligible=sum(z["test_n"] for z in grp if z["score"]>=threshold)
            selected=min(kp["k"],eligible)
            known_hits=kp["selected_yes"] if selected==kp["k"] else (0 if selected==0 else None)
            # The budget cap is inside the highest-score tier for this dataset.
            assert known_hits is not None
            scenario.append(dict(value_eur=value,cost_eur=cost,break_even_incremental_pp=100*threshold,historical_score_threshold_eligible=eligible,contacts_with_cap=selected,observed_subscriptions=known_hits,scenario_all_responses_credited_eur=value*known_hits-cost*selected,maximum_no_call_risk_for_break_even_under_observed_called_rate=kp["precision"]-threshold if selected else ""))
    save(out/"value_scenarios.csv",scenario)
    alpha=.05;power=.8;p0=.30;p1=.40;margin=2/50;pnull=p0+margin
    n0=int(np.ceil(((norm.ppf(1-alpha)*np.sqrt(p0*(1-p0)+pnull*(1-pnull))+norm.ppf(power)*np.sqrt(p0*(1-p0)+p1*(1-p1)))/(p1-p0-margin))**2))
    pilot=dict(unit="eligible unique consenting prospect",assignment="1:1 blocked by weekly intake and prior outcome, fixed before contact",outcome="term deposit within 30 days recorded in identical administrative systems for both arms",cost_eur=2,value_eur=50,assumed_control_probability=p0,assumed_contact_probability=p1,nonzero_margin=margin,one_sided_alpha=alpha,target_power=power,evaluable_per_arm=n0,assigned_per_arm_with_10pct_loss=int(np.ceil(n0/.9)),proposed_assigned_per_arm=900,weekly_calls=150,weeks=6)
    store_json(out/"pilot_design.json",pilot)
    result=dict(train_n=nt,train_yes=yt,holdout_n=n,holdout_yes=y,holdout_rate=rate,train_rate=yt/nt,historical_pooled_score=pooled,previous_year_score=recent,auc_ties_half=auc,brier=brier,monthly_top_n=sum(x["k"] for x in mperf),monthly_top_yes=sum(x["top_yes"] for x in mperf),holdout_calendar_months=len(test),monthly_prevalence_range=[min(x["prevalence"] for x in mperf),max(x["prevalence"] for x in mperf)])
    assert (nt,n)==(39130,2058) and sum(x["yes"] for x in mperf)==y and .5<auc<1 and all(0<=v<=1 for v in scores.values())
    store_json(out/"summary.json",result)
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
