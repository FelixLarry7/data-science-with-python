"""Rebuild the Nigerian household food-runout monitoring brief."""
import argparse
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
FILES = {
    6: "p2r6_sect_a_2_5_6_8_11b_12.dta",
    13: "p2r13_sect_a_2_5g_8_11c_12.dta",
}


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        if rows:
            w=csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


def fraction(a,b):
    return a/b if b else None


def bounds(yes,no,missing):
    total=yes+no+missing
    return fraction(yes,yes+no),fraction(yes,total),fraction(yes+missing,total)


def domain_margin_range(size,yes,no,missing):
    """Sharp arithmetic bounds on yes/(yes+no) when only sector size is known."""
    if min(size,yes,no,missing)<0 or size>yes+no+missing:
        raise ValueError("Infeasible counts or sector size")
    if size==0 or yes+no==0:
        return None,None
    if yes==0:
        return 0.0,0.0
    if no==0:
        return 1.0,1.0
    other=yes+no+missing-size
    low_yes=max(0,yes-other)
    high_no=min(no,size-low_yes)
    high_yes=min(yes,size)
    low_no=max(0,no-other)
    return fraction(low_yes,low_yes+high_no),fraction(high_yes,high_yes+low_no)


def default(out):
    rows=read(DATA/"round_margins.csv")
    diagnostics=[]
    for r in rows:
        nums={k:int(r[k]) for k in ("attempted","contacted","completed","item_yes","item_no","item_sysmiss")}
        n=nums["attempted"]; y=nums["item_yes"]; no=nums["item_no"]; m=nums["item_sysmiss"]
        assert y+no+m==n and n>=nums["contacted"]>=nums["completed"]
        selected=int(r["selected_yes"]) if r["selected_yes"] else None
        if selected is not None:
            assert selected+int(r["selected_no"])+int(r["selected_sysmiss"])==n
        cc,lo,hi=bounds(y,no,m)
        diagnostics.append(dict(round=int(r["round"]),attempted=n,completed=nums["completed"],
            determinate=y+no,yes=y,no=no,item_sysmiss=m,yes_pct_valid=round(100*cc,5),
            determinate_minus_completed=y+no-nums["completed"],
            flagged_selected=selected,minimum_valid_outside_yes_flag=max(y+no-selected,0) if selected is not None else None,
            hypothetical_all_attempts_lower_pct=round(100*lo,5),
            hypothetical_all_attempts_upper_pct=round(100*hi,5)))
    save(out/"unweighted_file_diagnostics.csv",diagnostics)
    assert diagnostics[0]["determinate_minus_completed"]==5
    assert diagnostics[1]["minimum_valid_outside_yes_flag"]==89
    sector_rows=read(DATA/"nlps_sector_totals.csv")
    identified=[]
    for r in diagnostics:
        domains=[s for s in sector_rows if int(s["round"])==r["round"]]
        assert sum(int(s["attempt_records"]) for s in domains)==r["attempted"]
        for s in domains:
            size=int(s["attempt_records"])
            lo,hi=domain_margin_range(size,r["yes"],r["no"],r["item_sysmiss"])
            identified.append(dict(round=r["round"],sector=s["sector"],
                sector_attempt_rows=size,minimum_file_yes_pct=round(100*lo,4),
                maximum_file_yes_pct=round(100*hi,4),
                scope="arithmetic limits on valid-answer share, not a survey interval"))
    save(out/"nlps_sector_identification_ranges.csv",identified)
    demos=[]
    for r in read(DATA/"teaching_bounds.csv"):
        w=[float(r[k]) for k in ("weighted_yes","weighted_no","eligible_missing_weight")]
        cc,lo,hi=bounds(*w)
        demos.append(dict(source="constructed totals, not field estimates",domain=r["domain"],
            complete_answer_pct=100*cc,lower_pct=100*lo,upper_pct=100*hi))
    save(out/"constructed_eligible_bounds.csv",demos)
    assert [(r["lower_pct"],r["upper_pct"]) for r in demos]==[(50.,70.),(20.,40.)]
    groups={r["domain"]:float(r["percent"]) for r in read(DATA/"published_subgroups.csv")}
    assert math.isclose(groups["Female-headed households"]-groups["Male-headed households"],13.9)
    gap=100*(diagnostics[1]["yes"]/diagnostics[1]["determinate"]-diagnostics[0]["yes"]/diagnostics[0]["determinate"])
    summary={"scope":"Unweighted item-response shares in two NLPS files; separately attributed GHS5 household survey context",
             "observed_difference_percentage_points":round(gap,5),"national_phone_change":None,
             "empirical_phone_subgroup_intervals":None,"national_FIES_prevalence":None,
             "other_survey_urban_minus_rural_pp":round(groups["Urban households"]-groups["Rural households"],1),
             "other_survey_female_minus_male_headed_pp":round(groups["Female-headed households"]-groups["Male-headed households"],1)}
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    study=json.loads((HERE/"study.json").read_text(encoding="utf-8"))
    s="# Household food-runout monitoring brief\n\n"+"\n\n".join([study["decision"],study["population"],*study["findings"],study["action"]])
    s+="\n\nIf every system-missing record were treated as an eligible household, an intentionally expansive sensitivity scenario gives "
    s+=f'{diagnostics[0]["hypothetical_all_attempts_lower_pct"]:.2f}–{diagnostics[0]["hypothetical_all_attempts_upper_pct"]:.2f}% in Round 6 and '
    s+=f'{diagnostics[1]["hypothetical_all_attempts_lower_pct"]:.2f}–{diagnostics[1]["hypothetical_all_attempts_upper_pct"]:.2f}% in Round 13. '
    s+="These envelopes concern all attempt records. Selection skips prevent interpreting them as official eligible-household bounds or population confidence intervals."
    s+="\n\nSources: "+", ".join(x["url"] for x in study["sources"])+"\n"
    (out/"monitoring_brief.md").write_text(s,encoding="utf-8")


def read_raw(raw,n):
    import pandas as pd
    paths=list(raw.rglob(FILES[n]))
    if len(paths)!=1: raise ValueError(f"Expected exactly one {FILES[n]}, found {len(paths)}")
    columns=["hhid","strata","cluster","sector","s12q5","s8q6",f"wt_p2round{n}",f"wt_p2round{n}_panel"]
    if n==13: columns.append("select_s8")
    df=pd.read_stata(paths[0],columns=columns,convert_categoricals=False)
    if df.hhid.isna().any() or df.hhid.duplicated().any(): raise ValueError("Household keys must be unique and nonmissing")
    return df


def domain_stat(df, frame, sector):
    from scipy.stats import t
    import numpy as np
    d=df[df.eligible.eq(1)]
    if sector is not None: d=d[d.sector.eq(sector)]
    totals=[d.loc[sel,"analysis_weight"].sum() for sel in
            [d.s8q6.eq(1),d.s8q6.eq(2),~d.s8q6.isin([1,2])]]
    cc,lo,hi=bounds(*totals)
    answer=d.s8q6.isin([1,2])
    obs=d.loc[answer].copy()
    variance_status="no determinate observations";se=lower=upper=dfree=None
    if cc is not None:
        obs["u"]=obs.analysis_weight*(obs.s8q6.eq(1).astype(float)-cc)/sum(totals[:2])
        k=["strata","cluster"]
        scores=frame[k].drop_duplicates().set_index(k).join(obs.groupby(k)["u"].sum()).fillna(0)["u"]
        sizes=scores.groupby(level=0).size()
        dfree=int((sizes-1).sum())
        if len(sizes) and (sizes>=2).all() and dfree>0:
            se=float(np.sqrt((sizes*scores.groupby(level=0).var()).sum()))
            margin=float(t.ppf(.975,dfree))*se
            lower=max(0.,cc-margin);upper=min(1.,cc+margin)
            variance_status="PSU-linearised t limits for conditional respondent ratio"
        else: variance_status="one PSU in an original design stratum or insufficient design degrees of freedom"
    return dict(domain={None:"all",1:"urban",2:"rural"}[sector],eligible_records=len(d),
        determinate_records=int(answer.sum()),represented_yes=totals[0],represented_no=totals[1],
        represented_eligible_missing=totals[2],proportion=cc,eligible_missing_lower=lo,
        eligible_missing_upper=hi,respondent_se=se,design_df=dfree,ci_lower=lower,ci_upper=upper,
        variance_status=variance_status)


def authorised(raw, out, overlay):
    import pandas as pd
    import numpy as np
    frames={}
    joint=[];design_audit=[]
    for n in (6,13):
        d=read_raw(raw,n)
        d["round"]=n
        d["flag"]=d.select_s8.fillna(-999) if n==13 else -998
        d["status"]=d.s12q5.fillna(-999)
        d["item"]=d.s8q6.fillna(-999)
        d["geo"]=d.sector.fillna(-999)
        for key,count in d.groupby(["flag","status","item","geo"],dropna=False).size().items():
            joint.append(dict(round=n,selection_code=int(key[0]),interview_code=int(key[1]),
                       item_code=int(key[2]),sector_code=int(key[3]),unweighted_count=int(count)))
        weight=d[f"wt_p2round{n}"]
        design_audit.append(dict(round=n,file_records=len(d),valid_item=int(d.s8q6.isin([1,2]).sum()),
            positive_cross_section_weights=int((np.isfinite(weight)&weight.gt(0)).sum()),
            positive_panel_weights=int(d[f"wt_p2round{n}_panel"].gt(0).sum()),
            item_valid_without_positive_cross_section_weight=int((d.s8q6.isin([1,2])&~(np.isfinite(weight)&weight.gt(0))).sum())))
        frames[n]=d
    save(out/"authorised_routing_by_sector.csv",joint)
    save(out/"authorised_weight_scope.csv",design_audit)
    matches=frames[6][["hhid","s8q6"]].merge(frames[13][["hhid","s8q6"]],on="hhid",suffixes=("_6","_13"),validate="1:1")
    save(out/"authorised_pair_scope.csv",[dict(common_attempt_ids=len(matches),
        common_determinate_ids=int((matches.s8q6_6.isin([1,2])&matches.s8q6_13.isin([1,2])).sum()),
        interpretation="file overlap only; pair-specific design or weights not established")])
    if overlay is None:
        for name in ("authorised_eligible_domain_estimates.csv","authorised_domain_notes.json"):
            (out/name).unlink(missing_ok=True)
        return
    config=json.loads((overlay/"domain_notes.json").read_text(encoding="utf-8"))
    notes=("eligibility_rule","r13_flag_resolution","item_selection_probability",
           "analysis_weight_construction","design_frame_definition","data_release")
    if any(not str(config.get(k,"")).strip() for k in notes):
        raise ValueError("A documented jurisdiction for each domain and weight decision is required")
    x=pd.read_csv(overlay/"eligibility_weights.csv",usecols=["round","hhid","eligible","analysis_weight","frame_psu"])
    if x[["round","hhid"]].isna().any().any() or x.duplicated(["round","hhid"]).any():
        raise ValueError("Overlay keys must be complete and unique")
    if set(x["round"])!={6,13} or not x.eligible.isin([0,1]).all() or not x.frame_psu.isin([0,1]).all():
        raise ValueError("Explicit 0/1 eligibility and design-frame flags for both rounds are required")
    rows=[]
    for n,d in frames.items():
        xx=x[x["round"].eq(n)].drop(columns="round")
        d=d.merge(xx,on="hhid",how="outer",indicator=True,validate="1:1")
        if not d["_merge"].eq("both").all(): raise ValueError("Overlay must cover the complete released household files exactly")
        eligible=d.eligible.eq(1)
        if not (~eligible|(d.analysis_weight.gt(0)&np.isfinite(d.analysis_weight))).all():
            raise ValueError("Positive finite weights are required for every eligible household including missing outcomes")
        frame=d[d.frame_psu.eq(1)]
        if frame.empty or frame[["strata","cluster"]].isna().any().any() or (eligible & d.frame_psu.ne(1)).any():
            raise ValueError("Missing design information: retain all design PSUs and explicitly include every eligible unit")
        d_eligible=d[eligible]
        if (~d_eligible.sector.isin([1,2])).any(): raise ValueError("Resolve missing eligible sector before reporting domains")
        for g in (None,1,2):
            rows.append(dict(round=n,**domain_stat(d,frame,g)))
    save(out/"authorised_eligible_domain_estimates.csv",rows)
    (out/"authorised_domain_notes.json").write_text(json.dumps({k:config[k] for k in notes},indent=2)+"\n")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raw-dir",type=Path);p.add_argument("--out-dir",type=Path)
    p.add_argument("--domain-dir",type=Path,help="Verified eligibility overlay and notes for weighted analysis")
    a=p.parse_args()
    if a.domain_dir and not a.raw_dir: p.error("--domain-dir requires --raw-dir")
    if a.raw_dir and not a.out_dir: p.error("--raw-dir requires a private --out-dir")
    out=(a.out_dir or HERE/"outputs").resolve()
    if a.raw_dir and out.is_relative_to(HERE): p.error("Choose private outputs outside this project")
    out.mkdir(parents=True,exist_ok=True)
    if a.raw_dir: authorised(a.raw_dir.resolve(),out,a.domain_dir)
    else: default(out)


if __name__=="__main__":
    main()
