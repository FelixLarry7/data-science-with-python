"""Private household-level RD sensitivity for an authorised two-wave extract.

Run --self-test for a deterministic synthetic study. For local data, see
GHANA_RD_GUIDE.md. This program makes no network calls or policy assumptions.
"""
from argparse import ArgumentParser
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import t

REQUIRED = ("unit_id", "score", "cluster", "outcome_2015", "outcome_2017",
            "offered", "received")
NUMERIC = ("score", "outcome_2015", "outcome_2017", "offered", "received")


def numbers(series, field):
    """Only genuinely empty cells are missing. Other bad codes need explicit recoding."""
    s = series.astype("string").str.strip()
    missing = s.isna() | s.eq("")
    converted = pd.to_numeric(s.mask(missing), errors="coerce").to_numpy(
        dtype=float, na_value=np.nan)
    if np.any(~missing.to_numpy(dtype=bool) & ~np.isfinite(converted)):
        raise ValueError(f"{field}: nonnumeric or infinite values. Recode provider missing values.")
    return converted


def prepare(source, covariates, subgroup_column=None, subgroup_value=None):
    required = set(REQUIRED) | set(covariates)
    if subgroup_column:
        required.add(subgroup_column)
    if not required.issubset(source):
        raise ValueError("Missing input columns: " + ", ".join(sorted(required-set(source))))
    if len(set(covariates)) != len(covariates) or set(covariates).intersection(REQUIRED):
        raise ValueError("Specify distinct, additional pre-programme covariate columns.")
    if bool(subgroup_column) != (subgroup_value is not None):
        raise ValueError("A population column and its exact value must be supplied together.")
    frame = source
    if subgroup_column:
        frame = frame.loc[frame[subgroup_column].astype("string").eq(subgroup_value)]
    if frame.empty:
        raise ValueError("Empty analytic population.")
    ids = frame["unit_id"].astype("string").str.strip()
    if ids.isna().any() or ids.eq("").any() or ids.duplicated().any():
        raise ValueError("Require one nonmissing, unique unit_id per selected household.")
    data = {key: numbers(frame[key],key) for key in (*NUMERIC,*covariates)}
    for key in ("offered","received"):
        observed = data[key][np.isfinite(data[key])]
        if not np.isin(observed,[0,1]).all():
            raise ValueError(f"{key}: use 0 or 1 for known assignments and leave unknowns blank.")
    data["cluster"] = frame["cluster"].fillna("").astype(str).str.strip().to_numpy()
    return data


def support(distance, mask, cluster, h):
    out = {}
    for name, test in (("below",distance < 0),("above",distance > 0)):
        use = mask & test
        gaps = np.abs(distance[use])
        _, counts = np.unique(gaps,return_counts=True)
        out[name] = {
            "n": int(use.sum()), "distinct_scores": len(counts),
            "clusters": len(np.unique(cluster[use & (cluster!="")])),
            "nearest_gap": float(gaps.min()) if len(gaps) else None,
            "within_quarter_bandwidth": int(np.sum(gaps < h/4)),
            "largest_score_mass_fraction": float(counts.max()/counts.sum()) if len(counts) else None,
        }
    out["exact_ties"] = int(np.sum(mask & (distance==0)))
    return out


def counts_by_side(side, mask, data):
    out = {}
    y15, y17 = data["outcome_2015"], data["outcome_2017"]
    paired = np.isfinite(y15) & np.isfinite(y17)
    for name, value in (("eligible",True),("comparison",False)):
        use = mask & (side==value)
        known_offer = use & np.isfinite(data["offered"])
        known_receipt = use & np.isfinite(data["received"])
        out[name] = {
            "n": int(use.sum()),
            "missing_2015": int(np.sum(use & ~np.isfinite(y15))),
            "missing_2017": int(np.sum(use & ~np.isfinite(y17))),
            "paired_outcomes": int(np.sum(use & paired)),
            "missing_cluster": int(np.sum(use & (data["cluster"]==""))),
            "missing_offer": int(use.sum()-known_offer.sum()),
            "missing_receipt": int(use.sum()-known_receipt.sum()),
            "offer_rate_known": float(data["offered"][known_offer].mean()) if known_offer.any() else None,
            "receipt_rate_known": float(data["received"][known_receipt].mean()) if known_receipt.any() else None,
            "offer_disagrees_with_cutoff": int(np.sum(data["offered"][known_offer] != value)),
        }
    return out


def fit(y, in_window, distance, oriented, side, cluster, h):
    """Triangular WLS with separate slopes and a CR1 cluster covariance for the jump."""
    use = in_window & np.isfinite(y)
    sp = support(distance,use,cluster,h)
    result = {"n":int(use.sum()),"support":sp,"status":"rejected"}
    if np.any(use & (cluster=="")):
        return dict(result,reason="Missing cluster in this endpoint sample.")
    if min(sp[s]["distinct_scores"] for s in ("below","above")) < 2:
        return dict(result,reason="Fewer than two distinct non-tied scores on a strict side.")
    if min(sp[s]["clusters"] for s in ("below","above")) < 2:
        return dict(result,reason="Fewer than two independent cluster identifiers on a strict side.")
    z = oriented[use]/h
    assignment = side[use].astype(float)
    design = np.column_stack([np.ones(len(z)),assignment,z,z*assignment])
    w = 1-np.abs(z)
    root = np.sqrt(w)
    weighted_design = design*root[:,None]
    coef,_,rank,singular = np.linalg.lstsq(weighted_design,y[use]*root,rcond=None)
    n,k = design.shape
    if rank<k or n<=k or singular[0]/singular[-1]>1/np.sqrt(np.finfo(float).eps):
        return dict(result,reason="Local lines have deficient rank, insufficient residual degrees of freedom or numerical instability.")
    codes, index = np.unique(cluster[use],return_inverse=True)
    G = len(codes)
    tclusters = set(cluster[use & side])
    cclusters = set(cluster[use & ~side])
    resid = y[use]-design@coef
    # Select only the row of (X'WX)^-1 needed for the eligible-side intercept contrast.
    transform = np.linalg.solve(weighted_design.T@weighted_design,
                                np.array([0.,1.,0.,0.]))
    contribution = np.bincount(index,weights=w*resid*(design@transform),minlength=G)
    correction = G/(G-1)*(n-1)/(n-k)
    se = float(np.sqrt(correction*(contribution@contribution)))
    jump = float(coef[1])
    flags = []
    if G<10:
        flags.append("Fewer than ten independent clusters. A conventional t interval can be unreliable.")
    if min(sp[s]["distinct_scores"] for s in ("below","above"))<10:
        flags.append("Few distinct running-score values. Inspect mass points and discrete-score sensitivity.")
    if any(sp[s]["within_quarter_bandwidth"]==0 for s in ("below","above")):
        flags.append("An inner quarter-bandwidth has no observations. The intercept extrapolates across that gap.")
    exact = np.max(np.abs(resid)) <= 1e-11*max(1.0,float(np.max(np.abs(y[use]))))
    if exact:
        flags.append("Outcome fits the two local lines exactly. There is no residual variation for a stochastic interval.")
    if se<=np.finfo(float).eps and not exact:
        flags.append("Cluster score variance is degenerate. A stochastic interval is unavailable.")
    interval = None
    if not exact and se>np.finfo(float).eps:
        margin = t.ppf(.975,G-1)*se
        interval = [float(jump-margin),float(jump+margin)]
    return dict(result,status="estimated",jump_eligible_minus_comparison=jump,
                conventional_cluster_se=0.0 if exact else se, ci95=interval,
                df_cluster=G-1,clusters=G,clusters_on_both_sides=len(tclusters&cclusters),
                design_rank=int(rank),positive_kernel_weights=n,notes=flags)


def evaluate(data, cutoff, direction, ties, bandwidths, covariates):
    if not np.isfinite(cutoff) or any(not np.isfinite(h) or h<=0 for h in bandwidths):
        raise ValueError("Cutoff must be finite and all bandwidths must be finite and positive.")
    if not bandwidths or len(set(bandwidths))!=len(bandwidths):
        raise ValueError("Provide one or more distinct pre-specified bandwidths.")
    if direction not in ("below","above") or ties not in ("eligible","comparison","exclude"):
        raise ValueError("Specify the eligible direction and the handling of exact ties.")
    distance=data["score"]-cutoff
    oriented=-distance if direction=="below" else distance
    matched=np.isfinite(data["outcome_2015"]) & np.isfinite(data["outcome_2017"])
    if not np.isfinite(data["score"]).any():
        raise ValueError("Running scores are unavailable for the selected population.")
    side=(oriented>0) | ((oriented==0) & (ties=="eligible"))
    valid=np.isfinite(oriented) & ((oriented!=0) | (ties!="exclude"))
    audited = {"selected_records":len(distance),"missing_running_score":int(np.isnan(distance).sum()),
               "exact_score_ties":int(np.sum(distance==0)),
               "ties_removed":int(np.sum((distance==0) & (ties=="exclude"))),
               "missing_baseline":int(np.sum(~np.isfinite(data["outcome_2015"]))),
               "missing_followup":int(np.sum(~np.isfinite(data["outcome_2017"]))),
               "missing_cluster":int(np.sum(data["cluster"]==""))}
    y15,y17=data["outcome_2015"],data["outcome_2017"]
    endpoints = {
        "outcome_change_paired": y17-y15,
        "outcome_2017_same_pairs": np.where(matched,y17,np.nan),
        "outcome_2015_same_pairs": np.where(matched,y15,np.nan),
        "outcome_2017_all_observed": y17,
        "baseline_balance_2015_all_observed": y15,
        "offered_all_known": data["offered"],
        "receipt_first_stage_all_known": data["received"],
        "receipt_first_stage_same_pairs": np.where(matched,data["received"],np.nan),
        "observed_2017_indicator": np.isfinite(y17).astype(float),
        "paired_outcome_indicator": matched.astype(float),
    }
    for field in covariates:
        key = f"baseline_balance_{field}"
        if key in endpoints:
            raise ValueError(f"Covariate name conflicts with an existing balance endpoint: {field}")
        endpoints[key] = data[field]
    bandwidth_results=[]
    for h in bandwidths:
        window=valid & (np.abs(distance)<h)
        fits={key:fit(values,window,distance,oriented,side,data["cluster"],h)
              for key,values in endpoints.items()}
        trio=[fits[k] for k in ("outcome_change_paired","outcome_2017_same_pairs",
                                "outcome_2015_same_pairs")]
        if all(x["status"]=="estimated" for x in trio):
            change,follow,base=[x["jump_eligible_minus_comparison"] for x in trio]
            if not np.isclose(change,follow-base,atol=1e-9,rtol=1e-8):
                raise ArithmeticError("Paired outcome level and change jumps fail to reconcile.")
        bandwidth_results.append({"bandwidth":h,"score_support":support(distance,window,data["cluster"],h),
            "side_flow":counts_by_side(side,window,data),"fits":fits})
    return {"estimand":"Eligible-side minus comparison-side limit of observed household outcome change from 2015 to 2017. Level estimates and offer/receipt jumps are separate outputs.",
            "methods":"Local linear with separate side slopes, triangular kernel, strictly positive kernel weights and fixed bandwidths. CR1 cluster standard errors; t intervals with G−1 df; no smoothing-bias correction.",
            "cutoff":cutoff,"eligible_direction":direction,"exact_ties":ties,
            "primary_bandwidth":bandwidths[0],"predetermined_balance_fields":list(covariates),
            "flow":audited,"bandwidth_results":bandwidth_results}


def fixture():
    """Sixteen artificial clusters share a symmetric score grid and known effect heterogeneity."""
    rows=[]
    for cluster in range(16):
        centered=cluster-7.5
        for k in range(1,33):
            for sign in (-1,1):
                s=sign*k/32
                eligible=s<0
                base=60+1.2*s+0.1*centered
                change=2+3*eligible+0.5*s+eligible*s+0.1*centered*eligible
                rows.append([f"{cluster}/{k}/{sign}",s,f"C{cluster}",base,base+change,
                             int(eligible),int(cluster<(12 if eligible else 4)),
                             centered+2*s])
    return pd.DataFrame(rows,columns=[*REQUIRED,"baseline_covariate"])


def self_test():
    artificial=fixture()
    data=prepare(artificial,["baseline_covariate"])
    widths=[.25,.50,.75]
    res=evaluate(data,0,"below","exclude",widths,["baseline_covariate"])
    for b in res["bandwidth_results"]:
        fits=b["fits"]
        outcome=fits["outcome_change_paired"]
        n,G=outcome["n"],outcome["clusters"]
        known_se=.1*np.std(np.arange(G),ddof=1)/np.sqrt(G)*np.sqrt((n-1)/(n-4))
        for endpoint,target in [("outcome_change_paired",3),("offered_all_known",1),
                                ("receipt_first_stage_all_known",.5),
                                ("baseline_balance_baseline_covariate",0)]:
            assert np.isclose(fits[endpoint]["jump_eligible_minus_comparison"],target)
        assert np.isclose(outcome["conventional_cluster_se"],known_se)
    opposite=evaluate(data,0,"above","exclude",[.5],[])["bandwidth_results"][0]["fits"]
    assert np.isclose(opposite["outcome_change_paired"]["jump_eligible_minus_comparison"],-3)
    assert np.isclose(opposite["receipt_first_stage_all_known"]["jump_eligible_minus_comparison"],-.5)
    with_tie=artificial.iloc[[0]].copy()
    with_tie["unit_id"]="tie"
    with_tie["score"]=0.0
    plus=prepare(pd.concat([artificial,with_tie],ignore_index=True),[])
    for rule, expected in [("exclude",0),("eligible",1),("comparison",1)]:
        reported=evaluate(plus,0,"below",rule,[.5],[])["bandwidth_results"][0]
        assert reported["score_support"]["exact_ties"]==expected
        if rule!="exclude":
            assert reported["side_flow"][rule]["n"]==241
    changed=artificial.copy()
    changed.loc[0,"outcome_2017"]=np.nan
    m=evaluate(prepare(changed,[]),0,"below","exclude",[.5],[])["bandwidth_results"][0]
    assert m["side_flow"]["eligible"]["missing_2017"]==1
    assert m["fits"]["receipt_first_stage_all_known"]["n"]==m["fits"]["outcome_change_paired"]["n"]+1
    changed["cluster"]="C0"
    r=evaluate(prepare(changed,[]),0,"below","exclude",[.5],[])["bandwidth_results"][0]["fits"]
    assert r["outcome_change_paired"]["status"]=="rejected"
    sparse=evaluate(data,0,"below","exclude",[.04],[])["bandwidth_results"][0]["fits"]
    assert sparse["outcome_change_paired"]["status"]=="rejected"
    for field,value in (("unit_id",artificial.loc[1,"unit_id"]),("offered",2)):
        invalid=artificial.copy()
        invalid.loc[0,field]=value
        try:
            prepare(invalid,[])
        except ValueError:
            continue
        raise AssertionError(f"Invalid {field} passed")
    primary=res["bandwidth_results"][1]["fits"]["outcome_change_paired"]
    return {"evidence":"Synthetic self-test only. No Ghana records or estimated Ghana effects.",
            "fixture_records":len(artificial),"clusters":16,"tested_bandwidths":widths,
            "known_change_jump":3.0,"known_offer_jump":1.0,"known_receipt_jump":0.5,
            "known_balance_jump":0.0,"h_0_50_sample":primary["n"],
            "h_0_50_cluster_se":primary["conventional_cluster_se"],
            "checks":["known jumps at three bandwidths","independent closed-form CR1 variance",
                "direction reversal","three exact-tie rules","missing follow-up accounting",
                "insufficient cluster and sparse-score rejection","duplicate unit and nonbinary offer rejection"]}


def main():
    parser=ArgumentParser(description=__doc__)
    choices=parser.add_mutually_exclusive_group(required=True)
    choices.add_argument("--self-test",action="store_true")
    choices.add_argument("--input",type=Path,help="Authorised, local one-row-per-household CSV")
    parser.add_argument("--output",type=Path,help="Aggregate JSON path within the authorised private environment")
    parser.add_argument("--cutoff",type=float)
    parser.add_argument("--direction",choices=["below","above"])
    parser.add_argument("--ties",choices=["eligible","comparison","exclude"])
    parser.add_argument("--bandwidths",type=float,nargs="+",help="First width is primary; remaining widths are sensitivity checks.")
    parser.add_argument("--assignment-source",help="Document, page and release-specific score crosswalk")
    parser.add_argument("--outcome-unit",help="Common 2015 and 2017 outcome unit and price basis")
    parser.add_argument("--population",help="Analytic cohort, eligibility and geographic or sampling scope")
    parser.add_argument("--population-column")
    parser.add_argument("--population-value")
    parser.add_argument("--covariates",nargs="*",default=[])
    args=parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test(),indent=2,ensure_ascii=False))
        return 0
    if any(getattr(args,k) in (None,"") for k in ("output","cutoff","direction","ties",
                       "bandwidths","assignment_source","outcome_unit","population")):
        parser.error("An authorised local run requires --output, --cutoff, --direction, --ties, --bandwidths, --assignment-source, --outcome-unit and --population.")
    if args.input.resolve()==args.output.resolve():
        parser.error("The aggregate-output path must differ from the source CSV.")
    source=pd.read_csv(args.input,dtype=str,keep_default_na=False)
    data=prepare(source,args.covariates,args.population_column,args.population_value)
    report=evaluate(data,args.cutoff,args.direction,args.ties,args.bandwidths,args.covariates)
    report.update(run="User-supplied private extract; no provider endorsement or identification finding",
                  assignment_source=args.assignment_source, outcome_unit=args.outcome_unit,
                  population=args.population,
                  population_filter=[args.population_column,args.population_value] if args.population_column else None,
                  file_rows_before_population_filter=len(source))
    primary = report["bandwidth_results"][0]["fits"]
    essential = ("outcome_change_paired", "offered_all_known", "receipt_first_stage_all_known")
    unresolved = [name for name in essential if primary[name]["status"]!="estimated"]
    report["primary_estimators_without_support"] = unresolved
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    if unresolved:
        print("Private diagnostics written. Unsupported primary endpoints: "+", ".join(unresolved)+".")
        return 2
    print("Private aggregate report written. Primary outcome change, offer and receipt jumps estimated.")
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,OSError) as exc:
        print(f"Input or output error: {exc}",file=sys.stderr)
        sys.exit(2)
