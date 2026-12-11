"""Regenerate the numerical chart data of the 14 numbered textbook figures.

Run from a release checkout: python scripts/chart_data.py --output /tmp/figure-data
Data coordinates are analytical quantities, not rounded device pixels. New folders
hold one CSV per panel; compare the results with outputs/manuscript/chNN/.
"""
import argparse
from collections import Counter
import csv
from itertools import combinations, product
from math import comb, sqrt
from pathlib import Path
from statistics import NormalDist

import numpy as np
from scipy.special import betaln
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

ROOT = Path(__file__).resolve().parents[1]


def table_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def chart_series():
    """Yield chapter, panel, column titles and a sequence of observations."""
    yield 7, "sensitivity", ["rural_departure", "mean_purchases"], [
        (d, 67.5 + d / 4) for d in range(-45, 46)
    ]
    levels = [30,45,60,90]
    cumulative = []
    for cohort, counts in (("A", (48,2,32,18)), ("B", (14,16,6,64))):
        for amount, p in zip(levels, np.cumsum(counts)/sum(counts)):
            cumulative.append((cohort,amount,p))
    yield 8,"distributions",["cohort","inclusive_threshold","cdf_at_threshold"],cumulative
    intervals=[]
    z=NormalDist().inv_cdf(.975)
    for label,events,n in [("Central A",18,20),("Central B",64,80),("Outer A",32,80),("Outer B",6,20)]:
        p=events/n
        den=1+z*z/n
        centre=(p+z*z/(2*n))/den
        half=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/den
        intervals.append((label,events,n,p,centre-half,centre+half))
    yield 8,"intervals",["group","at_least_60","n","share","wilson95_low","wilson95_high"],intervals
    prevalences=np.linspace(0,.18,181)
    yield 9,"base-rate",["defect_prevalence_pct","defect_given_alarm_pct"],[
        (100*p,100*.9*p/(.9*p+.04*(1-p))) for p in prevalences
    ]
    village_pairs=list(combinations([0,1,0,1],2))
    freqs=Counter(sum(a+b)/4 for a,b in product(village_pairs,repeat=2))
    yield 10,"sampling",["estimate","samples","probability"],[(v,k,k/36) for v,k in sorted(freqs.items())]
    outcomes=[12,15,18,20,23,28]
    totals=Counter(2*sum(arm)-sum(outcomes) for arm in combinations(outcomes,3))
    yield 11,"randomisation",["difference_points","allocations","probability"],[(v/3,k,k/20) for v,k in sorted(totals.items())]
    posteriors=[]
    for a,b in [(8,22),(7,15),(14,46)]:
        # The two replicated days share the same sampled uptake probability.
        probs=np.zeros(11)
        for i,j in product(range(11),repeat=2):
            probs[abs(i-j)]+=comb(10,i)*comb(10,j)*np.exp(betaln(a+i+j,b+20-i-j)-betaln(a,b))
        assert abs(sum(probs)-1)<1e-11
        posteriors.extend((a,b,g,v,"shown" if g<=8 else "outside plotted range") for g,v in enumerate(probs))
    yield 12,"predictive",["posterior_alpha","posterior_beta","absolute_gap","probability","display"],posteriors
    records=table_rows(ROOT/"data/raw/engel.csv")
    x=np.array([float(row["income"]) for row in records])
    y=np.array([float(row["foodexp"]) for row in records])
    design=np.column_stack([np.ones(len(x)),x])
    fitted=design@np.linalg.lstsq(design,y,rcond=None)[0]
    resid=y-fitted
    leverage=1/len(x)+(x-x.mean())**2/sum((x-x.mean())**2)
    cook=resid**2*leverage/((1-leverage)**2*2*(resid@resid/(len(x)-2)))
    star=np.argmax(cook)
    yield 13,"diagnostics",["source_row","fitted_food_francs","residual_francs","leverage","cooks_distance","highlight"],[
        (i+1,fitted[i],resid[i],leverage[i],cook[i],int(i==star)) for i in range(len(x))
    ]
    values=np.array([1,1,4,5,9,10])
    estimates=values.mean()+0.5*(np.where(np.arange(6)<=3,values[:4].mean(),values[4:].mean())-values.mean())
    yield 20,"boosting",["x","response","start","after_first_update"],list(zip(range(6),values,[values.mean()]*6,estimates))
    benefits=[]
    scores=np.array([.02,.08,.25]);population=np.array([500,300,200]);events=np.array([10,24,50])
    for s in range(5,351):
        threshold=s/1000
        for name,mask in (("model",scores>=threshold),("review all",np.ones(3,dtype=bool)),("review none",np.zeros(3,dtype=bool))):
            tp=events[mask].sum();fp=(population-events)[mask].sum()
            benefits.append((name,threshold,(tp-fp*threshold/(1-threshold))/population.sum()))
    yield 21,"benefit",["policy","risk_threshold","net_benefit"],benefits
    coords=np.array([[-2,-1],[-1,-2],[1,2],[2,1]])
    direction=np.linalg.eigh(coords.T@coords)[1][:,-1]
    projections=np.outer(coords@direction,direction)
    yield 22,"projection",["x","y","reconstructed_x","reconstructed_y"],np.column_stack((coords,projections))
    x,y=load_digits(return_X_y=True);keep=np.isin(y,[3,8]);x=x[keep]/16;y=(y[keep]==8).astype(int)
    dev,test=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=23)
    train,validation=train_test_split(dev,test_size=.25,stratify=y[dev],random_state=23)
    reference=LogisticRegression(C=1,max_iter=2000).fit(x[train],y[train])
    benchmark=log_loss(y[validation],reference.predict_proba(x[validation]))
    losses=[]
    for seed in (7,17,27):
        model=MLPClassifier((12,),solver="sgd",batch_size=24,learning_rate_init=.05,momentum=.8,alpha=.001,random_state=seed)
        best,stale=float("inf"),0
        for epoch in range(1,81):
            model.partial_fit(x[train],y[train],classes=[0,1])
            loss=log_loss(y[validation],model.predict_proba(x[validation]))
            losses.append((seed,epoch,loss,benchmark))
            if loss<best-.0005:best,stale=loss,0
            else:stale+=1
            if stale==8:break
    yield 23,"epochs",["seed","epoch","validation_log_loss","logistic_validation_log_loss"],losses
    yield 24,"outage",["group","outage_probability","sensitivity"],[
        (group,q,rate*(1-q)) for group,rate in [("A",.7),("B",.5)] for q in np.linspace(0,.6,101)
    ]
    retail=table_rows(ROOT/"data/processed/manuscript/ch29_forecast_scores.csv")
    yield 29,"forecast",["horizon_weeks","method","forecast_origins","mean_absolute_error_units"],[
        (r["horizon"],r["method"],r["n"],r["mae"]) for r in retail
    ]
    record=next(r for r in table_rows(ROOT/"data/processed/manuscript/ch30_published_aggregates.csv") if r["indicator"]=="Total consumption")
    yield 30,"consumption",["group","year","real_ghs_per_adult_equivalent_per_month"],[
        (group,year,record[stage+"_"+group]) for group in ["treatment","comparison"] for year,stage in [(2015,"baseline"),(2017,"endline")]
    ]


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output",type=Path,required=True)
    args=cli.parse_args()
    for chapter, panel, titles, rows in chart_series():
        folder=args.output/f"ch{chapter:02d}"
        folder.mkdir(parents=True,exist_ok=True)
        dest=folder/f"figure_{chapter}_1_{panel}.csv"
        with dest.open("w",newline="",encoding="utf-8") as stream:
            writer=csv.writer(stream)
            writer.writerow(titles)
            for row in rows:
                writer.writerow([format(v,".12g") if isinstance(v,(float,np.floating)) else v for v in row])
        print(f"{chapter}.1 {panel}: {len(rows)} rows")


if __name__=="__main__":
    main()
