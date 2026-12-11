"""Reproduce Project 06 from aggregate sufficient statistics or a local MEPS PUF."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import t

BASE = Path(__file__).resolve().parent
GROUPS = ("Any private", "Public only", "Uninsured all year")
BANDS = ("18–34", "35–49", "50–64")
MODELS = ("Direct", "Poisson", "NB2", "Two-part")
MOMENTS = ("records", "weight", "weighted_visits", "weighted_squared_visits",
           "weight_with_any_visit")
COV_ORDER = [f"{model}: {group}" for model in MODELS for group in GROUPS]
# Rows are ordered by coverage, then age band, then released sex code.
group, age, sex = np.indices((3,3,2)).reshape(3,-1)
X = np.stack([np.ones(18), group==1, group==2, age==1, age==2, sex==1],axis=1)


def csv_write(path, headings, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(headings)
        # Round only published output. Keep integer counts and model inputs intact.
        for row in rows:
            writer.writerow([f"{value:.9f}" if isinstance(value, (float, np.floating))
                             else value for value in row])


def regress(target, weights, family, alpha=0.0):
    """Solve survey-weighted cell score equations by Fisher scoring."""
    w = weights/weights.sum()
    beta = np.zeros(X.shape[1])
    avg = w @ target
    beta[0] = np.log(avg/(1-avg)) if family=="logit" else np.log(avg)
    for _ in range(80):
        eta = X @ beta
        if family == "logit":
            mu = expit(eta)
            score = X.T @ (w*(target-mu))
            curvature = w*mu*(1-mu)
        else:
            mu = np.exp(eta)
            scale = 1+alpha*mu
            score = X.T @ (w*(target-mu)/scale)
            curvature = w*mu/scale
        step = np.linalg.solve(X.T @ (curvature[:,None]*X), score)
        beta += step
        if np.max(np.abs(step)) < 1e-11:
            return beta
    raise ArithmeticError(f"{family} score failed to converge")


def estimate(cells):
    _, w, wy, wy2, positive = cells.T
    if np.any(w <= 0) or np.any(positive <= 0):
        raise ValueError("Missing coverage/case-mix support for this specification")
    mean = wy/w
    target = w.reshape(3,6).sum(axis=0)/w.sum()
    direct = mean.reshape(3,6) @ target
    poisson = regress(mean,w,"count")
    mu = np.exp(X@poisson)
    alpha = max(0.0,(wy2-2*mu*wy+w*mu**2-wy).sum()/(w*mu**2).sum())
    nb = regress(mean,w,"count",alpha)
    logit = regress(positive/w,w,"logit")
    beyond = regress((wy-positive)/positive,positive,"count")
    p_case = expit(X @ logit)
    mu_nb = np.exp(X @ nb)
    conditional = np.exp(X@beyond) + 1
    margins = np.array([direct, mu.reshape(3,6)@target,
                        mu_nb.reshape(3,6)@target,
                        (p_case*conditional).reshape(3,6)@target])
    zeros_nb = (1+alpha*mu_nb)**(-1/alpha) if alpha>0 else np.exp(-mu_nb)
    observed_mean = wy.sum()/w.sum()
    diagnostic = dict(alpha=float(alpha), mean=float(observed_mean),
                      variance=float(wy2.sum()/w.sum()-observed_mean**2),
                      observed_zero=float(1-positive.sum()/w.sum()),
                      poisson_zero=float(w@np.exp(-mu)/w.sum()),
                      nb_zero=float(w@zeros_nb/w.sum()),
                      two_part_zero=float(w@(1-p_case)/w.sum()))
    return margins, target, diagnostic


def direct_covariance(all_cells, cluster_cells, strata_ids):
    # Each column is influence on one directly standardized group mean.
    _, w, visits, _, _ = all_cells.T
    shares = w.reshape(3,6).sum(axis=0)/w.sum()
    mean = (visits/w).reshape(3,6)
    margin = mean@shares
    cluster_scores = np.zeros((len(cluster_cells),3))
    for g in range(3):
        for c in range(6):
            i = 6*g+c
            cell_weights = cluster_cells[:,c::6,1].sum(axis=1)
            cluster_scores[:,g] += (cell_weights*(mean[g,c]-margin[g])/w.sum()
                + shares[c]*(cluster_cells[:,i,2]-mean[g,c]*cluster_cells[:,i,1])/w[i])
    covariance = np.zeros((3,3))
    for h in np.unique(strata_ids):
        scores = cluster_scores[strata_ids==h]
        m = len(scores)
        scores = scores-scores.mean(axis=0)
        covariance += m/(m-1)*scores.T@scores
    return covariance


def raw_aggregates(directory):
    path = directory/"h243dta.zip"
    blob = path.read_bytes()
    variables = ["DUPERSID","PERWT22F","AGE22X","SEX","INSCOV22",
                 "OBTOTV22","VARSTR","VARPSU"]
    with ZipFile(BytesIO(blob)) as z:
        d = pd.read_stata(BytesIO(z.read("h243.dta")), columns=variables,
                          convert_categoricals=False)
    if not d.DUPERSID.is_unique or d.DUPERSID.isna().any():
        raise ValueError("Full-year person identifier is not complete and unique")
    w = d.PERWT22F.to_numpy()
    y = d.OBTOTV22.to_numpy(dtype=float)
    a, s, g = d.AGE22X.to_numpy(), d.SEX.to_numpy(), d.INSCOV22.to_numpy()
    positive_w = (w>0) & np.isfinite(w)
    adult = positive_w & (a>=18) & (a<=64)
    valid_count = adult & (y>=0) & np.isfinite(y)
    valid_sex = valid_count & np.isin(s,[1,2])
    dom = valid_sex & np.isin(g,[1,2,3])
    flow = dict(annual_records=len(d), positive_weight=int(positive_w.sum()),
                positive_weight_working_age=int(adult.sum()),
                valid_count=int(valid_count.sum()), valid_sex=int(valid_sex.sum()),
                eligible=int(dom.sum()), all_file_zero_visits=int((y==0).sum()),
                all_age_zero_weight=float(w[y==0].sum()), all_weight=float(w.sum()))
    design_index = pd.MultiIndex.from_frame(d[["VARSTR","VARPSU"]])
    unique = design_index.unique().sort_values()
    positions = unique.get_indexer(design_index)[dom]
    age_band = (a[dom]>=35).astype(int)+(a[dom]>=50).astype(int)
    index = (g[dom]-1)*6+age_band*2+(s[dom]-1)
    cluster = np.zeros((len(unique),18,len(MOMENTS)))
    wd, yd = w[dom], y[dom]
    stats = (np.ones(len(wd)),wd,wd*yd,wd*yd**2,wd*(yd>0))
    for j, values in enumerate(stats):
        np.add.at(cluster[:,:,j],(positions,index),values)
    full = cluster.sum(axis=0)
    stratum_ids = unique.get_level_values(0).to_numpy()
    jk = np.zeros((12,12))
    for h in np.unique(stratum_ids):
        block = cluster[stratum_ids == h]
        m = len(block)
        if m < 2:
            raise ValueError("Unresolved stratum with fewer than two variance units")
        stratum_sum = block.sum(axis=0)
        fitted_margins = []
        for removed in block:
            # Omit one PSU; inflate the other PSUs in that stratum by m/(m-1).
            replicate = full+(stratum_sum-m*removed)/(m-1)
            fitted_margins.append(estimate(replicate)[0].ravel())
        centered = np.asarray(fitted_margins)-np.mean(fitted_margins,axis=0)
        jk += (m-1)/m * centered.T @ centered
    taylor = direct_covariance(full, cluster, stratum_ids)
    return dict(source="AHRQ MEPS HC-243, 2022 full-year consolidated, August 2024",
                input_sha256={path.name:sha256(blob).hexdigest()}, flow=flow,
                design_strata=len(np.unique(stratum_ids)),design_psus=len(unique),
                cell_column_order=list(MOMENTS), cell_data=full.tolist(),
                cell_row_order=[[GROUPS[g],BANDS[a],int(s)+1]
                                for g,a,s in zip(group,age,sex)],
                margin_order=COV_ORDER,jackknife_covariance=jk.tolist(),
                direct_taylor_covariance=taylor.tolist())


def calculate(aggregates, out):
    out.mkdir(parents=True,exist_ok=True)
    a = aggregates
    assert a["margin_order"]==COV_ORDER and a["cell_column_order"]==list(MOMENTS)
    cells = np.array(a["cell_data"],dtype=float)
    assert cells.shape==(18,5) and np.all(cells[:,0]>0)
    assert list(a["cell_row_order"]) == [[GROUPS[g],BANDS[b],int(s)+1]
                                         for g,b,s in zip(group,age,sex)]
    assert int(cells[:,0].sum())==a["flow"]["eligible"]
    margins, shares, diagnostics = estimate(cells)
    assert np.isclose(shares.sum(),1) and np.all(shares>0)
    df = a["design_psus"]-a["design_strata"]
    crit = t.ppf(.975,df)
    taylor = np.asarray(a["direct_taylor_covariance"])
    jk = np.asarray(a["jackknife_covariance"])
    for covariance in (taylor,jk):
        assert np.allclose(covariance,covariance.T)
        assert np.linalg.eigvalsh(covariance).min()>-1e-10
    sums = cells.reshape(3,6,5).sum(axis=1)
    descriptive = []
    for g, (n,w,wy,_,positive) in enumerate(sums):
        descriptive.append([GROUPS[g],int(n),wy/w,positive/w,wy/positive,
                            int(cells[6*g:6*g+6,0].min())])
    csv_write(out/"coverage_descriptives.csv",
              ["coverage","n","crude_visits","fraction_any","mean_among_users",
               "smallest_case_mix_cell"],descriptive)
    print_rows, differences = [], []
    for k, model in enumerate(MODELS):
        covariance = taylor if k==0 else jk[3*k:3*k+3,3*k:3*k+3]
        method = "Taylor" if k==0 else "Stratified delete-one-PSU jackknife"
        for g, mu in enumerate(margins[k]):
            se = np.sqrt(covariance[g,g])
            print_rows.append([model,GROUPS[g],mu,se,mu-crit*se,mu+crit*se,df,method])
        for g, ref in ((0,2),(1,2),(1,0)):
            diff = margins[k,g]-margins[k,ref]
            se = np.sqrt(covariance[g,g]+covariance[ref,ref]-2*covariance[g,ref])
            differences.append([model,GROUPS[g]+" minus "+GROUPS[ref],diff,se,
                                diff-crit*se,diff+crit*se,df,method])
    csv_write(out/"standardized_margins.csv",
              ["model","coverage","annual_visits","se","ci_low","ci_high","df","design_method"],print_rows)
    csv_write(out/"standardized_contrasts.csv",
              ["model","contrast","visits_difference","se","ci_low","ci_high","df","design_method"],differences)
    mix = []
    for i,(g,b,s) in enumerate(zip(group,age,sex)):
        n,w,wy,_,positive = cells[i]
        mix.append([GROUPS[g],BANDS[b],int(s)+1,int(n),shares[2*b+s],wy/w,positive/w])
    csv_write(out/"case_mix.csv",["coverage","age_band","sex_code","n","pooled_weight_share",
                                  "mean_visits","fraction_any"],mix)
    csv_write(out/"sample_flow.csv",["audit_item","value"],a["flow"].items())
    taylor_diff = np.sqrt(taylor[0,0]+taylor[2,2]-2*taylor[0,2])
    jk_diff = np.sqrt(jk[0,0]+jk[2,2]-2*jk[0,2])
    diagnostics.update(source=a["source"], input_sha256=a["input_sha256"],
                       design_strata=a["design_strata"],design_psus=a["design_psus"],
                       df=df,direct_private_minus_uninsured_se_taylor=float(taylor_diff),
                       direct_private_minus_uninsured_se_jackknife=float(jk_diff),
                       sampling="Annual positive-weight survey domain; descriptive case-mix standardization",
                       interpretation="Descriptive margins; cover was measured across the same year as visits.")
    reported = {name: round(value, 9) if isinstance(value, (float, np.floating))
                else value for name, value in diagnostics.items()}
    (out/"diagnostics.json").write_text(json.dumps(reported,indent=2,ensure_ascii=False)+"\n")


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir",type=Path,help="Folder containing h243dta.zip with h243.dta")
    parser.add_argument("--output-dir",type=Path,default=BASE/"outputs")
    args=parser.parse_args()
    if args.raw_dir:
        a=raw_aggregates(args.raw_dir)
    else:
        a=json.loads((BASE/"data/frozen_aggregates.json").read_text())
    calculate(a,args.output_dir)
    print(f"Project 06: {('survey microdata and full jackknife refits' if args.raw_dir else 'aggregate model refits and edition design covariance')}; {a['flow']['eligible']} eligible adults.")
