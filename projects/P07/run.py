"""Rebuild the Nigerian crop-productivity note, with an optional licensed-input analysis."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean, stdev
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
FILES = {
    "plant": "sect11f_plantingw4.dta",
    "area": "sect11a1_plantingw4.dta",
    "harvest": "secta3i_harvestw4.dta",
    "design": "secta_plantingw4.dta",
}
KEY = ["hhid", "plotid", "cropcode"]


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_rows(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


def render_flow(path):
    rows = [
        (46, 18, 305, "Planting crop entries", "15,363 all crops; 2,712 maize"),
        (389, 18, 305, "Harvest field-crop entries", "14,197 field crops; 2,695 maize"),
        (130, 109, 480, "Match household, plot and crop across visits", "Joint maize count unavailable from published margins"),
        (130, 192, 480, "Pure-stand, full-plot maize with known seed type", "Retained number requires individual linkage"),
        (130, 275, 480, "Completed harvest or explicit loss and usable area", "Area and design retention counts also require linkage"),
        (130, 358, 480, "Yield difference and cluster-based uncertainty", "No empirical seed contrast from the released margins"),
    ]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 435" width="740" height="435" role="img" aria-labelledby="title desc"><title id="title">Attrition from planting and harvest to a matched maize-yield sample</title><desc id="desc">Separate official maize margins are 2,712 planting and 2,695 harvest records. The matched base and subsequent retention counts are unobserved without authorised records.</desc><rect width="740" height="435" fill="white"/>',
           '<g stroke="#414141" stroke-width="2.1" fill="none"><path d="M198 75V90H370V109M542 75V90H370"/><path d="M370 166V192M370 249V275M370 332V358"/></g>']
    for x, y, w, title, sub in rows:
        c = x + w/2
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="57" fill="#f6f6f6" stroke="#333"/>')
        for dy, size, value in [(23,15,title),(44,13,sub)]:
            out.append(f'<text x="{c}" y="{y+dy}" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="#111">{escape(value)}</text>')
    path.write_text("".join(out) + "</svg>\n", encoding="utf-8")


def default(out):
    data = {(r["measure"], r["level"]): int(r["count"])
            for r in read_csv(DATA / "public_margins.csv")}
    yes, no, unknown = [data["certification", x] for x in ("yes","no","unknown")]
    assert yes + no + unknown == data["field_seed_type", "improved"] == 1051
    assert (1051 + data["field_seed_type","traditional"]
            == data["planting_field_crop_records","all"] == 14275)
    assert sum(data["gps_area_status",x] for x in ("yes","no","system_missing")) == 11076
    public = [
        {"measure":"Yes, among determinate certification records","numerator":yes,"denominator":yes+no,"percent":round(100*yes/(yes+no),4)},
        {"measure":"Yes, among all routed certification categories","numerator":yes,"denominator":yes+no+unknown,"percent":round(100*yes/(yes+no+unknown),4)},
        {"measure":"GPS measurement affirmed among yes or no","numerator":6872,"denominator":8360,"percent":round(100*6872/8360,4)},
        {"measure":"GPS measurement affirmed among all plot records","numerator":6872,"denominator":11076,"percent":round(100*6872/11076,4)},
    ]
    write_rows(out / "release_diagnostics.csv", public)
    pairs=read_csv(DATA/"teaching_pairs.csv")
    evidence=[]
    for area in ("gps","reported"):
        vals = [float(r["improved_kg"])/float(r[f"improved_{area}_ha"])
                - float(r["comparator_kg"])/float(r[f"comparator_{area}_ha"])
                for r in pairs]
        mu,se=mean(vals),stdev(vals)/math.sqrt(len(vals))
        margin=3.182446305*se
        evidence.append({"source":"constructed paired teaching records",
                         "area":area,"communities":len(vals),"difference_kg_ha":round(mu,4),
                         "paired_se":round(se,4),"t3_lower":round(mu-margin,4),
                         "t3_upper":round(mu+margin,4)})
    assert math.isclose(evidence[0]["difference_kg_ha"],225)
    assert math.isclose(evidence[1]["difference_kg_ha"],66.6667)
    write_rows(out/"constructed_area_sensitivity.csv", evidence)
    stages=[("Planting crop roster","15363","all crops and plots"),("Planting maize","2712","one separate marginal file"),("Harvest field-crop roster","14197","all field crops"),("Harvest maize","2695","one separate marginal file"),("Matched maize","","requires actual keys"),("Pure full-plot and classified seed","","requires joint information"),("Usable harvest and area","","requires joint information"),("Weighted analytic plots","","requires design and common support")]
    write_rows(out/"public_sample_flow.csv",[dict(stage=a,count=b,interpretation=c) for a,b,c in stages])
    render_flow(out/"attrition.svg")
    study=json.loads((HERE/"study.json").read_text())
    title="# Extension research note\n\n"
    note=title+"\n\n".join([study["decision"],*study["findings"],study["action"]])
    note+="\n\nThe sample-flow diagram distinguishes published margins from unknown joint counts. [Attrition diagram](attrition.svg)\n\n"
    note+="Sources: "+", ".join(s["url"] for s in study["sources"])+"\n"
    (out/"extension_note.md").write_text(note,encoding="utf-8")
    benchmarks=read_csv(DATA/"published_benchmarks.csv")
    assert [float(r["value"]) for r in benchmarks[:3]]==[1946,2050,1540]
    (out/"summary.json").write_text(json.dumps({
        "scope":"Published NBS statistics; constructed results identified separately",
        "national_maize_yield_kg_ha":float(benchmarks[0]["value"]),
        "reported_manager_gap_kg_ha":float(benchmarks[1]["value"])-float(benchmarks[2]["value"]),
        "maize_plots_using_improved_seed_pct":float(benchmarks[3]["value"]),
        "matched_sample_size":None,"nigerian_yield_difference_by_seed":None},indent=2)+"\n")


def source(raw, name, columns):
    import pandas as pd
    found=list(raw.rglob(FILES[name]))
    if len(found)!=1:
        raise ValueError(f"Expected exactly one {FILES[name]}; found {len(found)}")
    return pd.read_stata(found[0],columns=columns,convert_categoricals=False)


def unique(df, key, label):
    if df[key].isna().any().any() or df.duplicated(key).any():
        raise ValueError(f"Missing or duplicated {label} key: audit source release.")


def lin_contrast(data, design, group, area):
    import pandas as pd
    import numpy as np
    from scipy.stats import t
    cell=data[data[group].isin([1,2]) & data[area].gt(0)].copy()
    empty=dict(n_plots=len(cell),n_households=cell.hhid.nunique(),
               n_psu=cell.groupby(["strata","cluster"]).ngroups,
               n_group1=int(cell[group].eq(1).sum()),n_group2=int(cell[group].eq(2).sum()),
               group1_mean=None,group2_mean=None,gap=None,pooled_gap=None,
               se=None,df=None,lower=None,upper=None,variance_status="group absent")
    if cell.empty:
        return empty
    cell["yield"]=cell["kg"]/cell[area]
    means={};ratios={}
    cell["u"]=0.
    for g,sign in [(1,1),(2,-1)]:
        mask=cell[group].eq(g)
        if not mask.any():
            return empty
        w=cell.loc[mask,"wt_wave4"]; y=cell.loc[mask,"yield"]
        means[g]=(w*y).sum()/w.sum()
        ratios[g]=(w*cell.loc[mask,"kg"]).sum()/(w*cell.loc[mask,area]).sum()
        cell.loc[mask,"u"]=sign*w*(y-means[g])/w.sum()
    # The PSU frame includes all design PSUs, including those with no domain plot.
    psu_keys=["strata","cluster"]
    totals=cell.groupby(psu_keys)["u"].sum()
    frame=design[psu_keys].drop_duplicates().set_index(psu_keys)
    totals=frame.join(totals).fillna(0)["u"]
    grouped=totals.groupby(level=0)
    sizes=grouped.size()
    df=int((sizes-1).sum())
    ok=(sizes>=2).all() and df>0
    se=float(np.sqrt((sizes*grouped.var()).sum())) if ok else None
    gap=means[1]-means[2]
    margin=t.ppf(.975,df)*se if ok else None
    return dict(n_plots=len(cell),n_households=cell.hhid.nunique(),
        n_psu=cell.groupby(psu_keys).ngroups,n_group1=int(cell[group].eq(1).sum()),
        n_group2=int(cell[group].eq(2).sum()),group1_mean=means[1],group2_mean=means[2],
        gap=gap,pooled_gap=ratios[1]-ratios[2],se=se,df=df,
        lower=gap-margin if ok else None,upper=gap+margin if ok else None,
        variance_status="with-replacement stratified PSU linearisation" if ok else "singleton original stratum")


def authorised(raw,out):
    import numpy as np
    import pandas as pd
    plant=source(raw,"plant", KEY+["s11fq0","s11fq1","s11fq2a","s11fq3b","s11fq3aa"])
    harv=source(raw,"harvest", KEY+["sa3iq3","sa3iq4","sa3iq6i","sa3iq6ii","sa3iq6_2","sa3iq6_conv","sa3iq6b"])
    area=source(raw,"area", ["hhid","plotid","s11aq4a","s11aq4aa","s11aq4b","s11aq4c"])
    design=source(raw,"design", ["hhid","wt_wave4","strata","cluster"])
    unique(plant,KEY,"planting crop");unique(harv,KEY,"harvest crop")
    unique(area,KEY[:2],"plot area");unique(design,["hhid"],"household design")
    maize=plant.loc[plant.cropcode.eq(1080)&plant.s11fq0.eq(1)].copy()
    visits=maize.merge(harv.loc[harv.cropcode.eq(1080)],on=KEY,how="outer",indicator=True,validate="1:1")
    flow=[]
    def log(stage,df):
        flow.append({"stage":stage,"plots_or_crop_keys":len(df),
                     "households":df.hhid.nunique()})
    log("Planting maize",maize);log("Harvest maize",harv.loc[harv.cropcode.eq(1080)])
    for reason in ("left_only","right_only","both"): log(reason,visits[visits["_merge"]==reason])
    matched=visits.loc[visits["_merge"].eq("both")].drop(columns="_merge")
    roster=matched.merge(area,on=KEY[:2],how="left",validate="m:1").merge(design,on="hhid",how="left",validate="m:1")
    pure=roster.loc[roster.s11fq2a.eq(1)&roster.s11fq1.eq(100)].copy()
    log("Pure-stand and full-plot matched maize",pure)
    classified=pure[pure.s11fq3b.isin([1,2])].copy();log("Determinate reported seed type",classified)
    # Conversions use only direct kg/g or provider package-to-kg factors on shelled maize.
    # Liquid units 3,4 and unknown units are excluded.
    unit=classified.sa3iq6ii
    physical_units={10,11,12,13,20,30,40,50,60,70,80,90,100,110,
                    120,130,140,150,160,170,180,190,211}
    factor=classified.sa3iq6_conv.where(unit.isin(physical_units)&classified.sa3iq6_conv.gt(0))
    factor=factor.mask(unit.eq(1),1.).mask(unit.eq(2),.001)
    complete=(classified.sa3iq3.eq(1)&classified.sa3iq6b.eq(1)&
              classified.sa3iq6_2.eq(2)&classified.sa3iq6i.gt(0))
    loss=classified.sa3iq3.eq(2)&classified.sa3iq4.isin([1,2,3,4,5])
    classified["kg"]=(classified.sa3iq6i*factor).where(complete).mask(loss,0.)
    classified["gps"]=(classified.s11aq4c/10000).where(classified.s11aq4a.eq(1)&classified.s11aq4c.gt(0))
    area_factor=classified.s11aq4b.map({5:.40468564224,6:1.,7:.0001})
    classified["reported"]=(classified.s11aq4aa*area_factor).where(classified.s11aq4aa.gt(0))
    assigned=classified[classified.kg.notna()].copy();log("Documented convertible harvest or explicit crop loss",assigned)
    valid_design=(design.wt_wave4.gt(0)&np.isfinite(design.wt_wave4)&
                  design.strata.notna()&design.cluster.notna())
    if not valid_design.any(): raise ValueError("No valid household survey design")
    analytic=assigned[assigned.hhid.isin(design.loc[valid_design,"hhid"])].copy()
    log("Design usable and harvest resolved",analytic)
    common=analytic.gps.gt(0)&analytic.reported.gt(0)
    log("Both area methods positive on common keys",analytic[common])
    results=[]
    for seed,group in [("improved versus traditional","s11fq3b"),("certified versus noncertified among improved","s11fq3aa")]:
        pool=analytic if group=="s11fq3b" else analytic[analytic.s11fq3b.eq(1)]
        for scope in ("available","common"):
            d=pool if scope=="available" else pool[pool.gps.gt(0)&pool.reported.gt(0)]
            for measure in ("gps","reported"):
                row=lin_contrast(d,design.loc[valid_design],group,measure)
                results.append(dict(comparison=seed,sample=scope,area=measure,**row))
    write_rows(out/"authorised_sample_flow.csv",flow)
    write_rows(out/"authorised_yield_contrasts.csv",results)
    diagnostics=[]
    for code,group in classified.groupby("s11fq3b"):
        diagnostics.append(dict(seed_code=int(code),pure_matched=len(group),
            gps_valid=int(group.gps.gt(0).sum()),reported_valid=int(group.reported.gt(0).sum()),
            direct_or_documented_kg=int(group.kg.notna().sum()),
            certified_known=int(group.s11fq3aa.isin([1,2]).sum())))
    write_rows(out/"authorised_selection_by_seed.csv",diagnostics)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir",type=Path);parser.add_argument("--out-dir",type=Path)
    args=parser.parse_args()
    if args.raw_dir and args.out_dir is None:
        parser.error("Provide --out-dir outside the public project for licensed-input output")
    out=(args.out_dir or HERE/"outputs").resolve()
    if args.raw_dir and out.is_relative_to(HERE):
        parser.error("Choose a private output directory outside this project")
    out.mkdir(parents=True,exist_ok=True)
    if args.raw_dir: authorised(args.raw_dir.resolve(),out)
    else: default(out)


if __name__=="__main__":
    main()
