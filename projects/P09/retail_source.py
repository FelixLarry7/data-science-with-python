"""Derive anonymous merchant-week sufficient statistics from D. Chen's UCI Online Retail II (CC BY 4.0)."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import date, timedelta
from hashlib import file_digest
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import csv
import json
import re
import shutil

ROOT=Path(__file__).resolve().parent
FIRST=date(2009,12,7)
END=date(2011,12,5)
SHEET_BOUNDARY=date(2010,12,1)
GROUPS=("high","standard","other")
DIGEST="572e36277c2390fbfde10664750731e0a86f55e33470d91919085f0408e67bfb"
STOCK=re.compile(r"[0-9]{5}[A-Za-z]{0,2}")


def save(path, rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def monday(i):
    return (FIRST+timedelta(weeks=int(i))).isoformat()


def extract(rawdir, directory):
    from openpyxl import load_workbook
    candidates=(rawdir/"retail.zip",rawdir/"online+retail+ii.zip",rawdir/"online_retail_ii.zip")
    path=next((p for p in candidates if p.is_file()),None)
    if path is None:raise FileNotFoundError("Place the UCI Online Retail II distribution in --raw-dir as retail.zip.")
    with path.open("rb") as f:
        if file_digest(f,"sha256").hexdigest()!=DIGEST:raise ValueError("The retail ZIP differs from the documented release.")
    directory.mkdir(parents=True,exist_ok=True)
    audit=Counter();weeks=104;sales=[{} for _ in range(weeks)];anonymous=Counter();credits=Counter()
    with TemporaryDirectory() as tmp, ZipFile(path) as archive:
        book=Path(tmp)/"retail.xlsx"
        with archive.open("online_retail_II.xlsx") as src,book.open("wb") as dst:shutil.copyfileobj(src,dst)
        workbook=load_workbook(book,read_only=True,data_only=True)
        for sheetnum,sheet in enumerate(workbook):
            lines=sheet.values
            assert list(next(lines)[:8])==["Invoice","StockCode","Description","Quantity","InvoiceDate","Price","Customer ID","Country"]
            for inv,sku,_,qty,stamp,price,cid,country in lines:
                audit["source_rows"]+=1;day=stamp.date()
                if (sheetnum==0 and day>=SHEET_BOUNDARY) or (sheetnum==1 and day<SHEET_BOUNDARY):
                    audit["excluded_sheet_overlap"]+=1;continue
                if not FIRST<=day<END:audit["excluded_edge_weeks"]+=1;continue
                if country!="United Kingdom":audit["excluded_country"]+=1;continue
                if not STOCK.fullmatch(str(sku)):audit["excluded_code_pattern"]+=1;continue
                if not price or price<=0 or not qty:audit["excluded_price_or_quantity"]+=1;continue
                week=(day-FIRST).days//7;canc=str(inv).upper().startswith("C")
                if canc and qty<0:audit["credit_rows"]+=1;credits[week]+=-int(qty);continue
                if canc or qty<0:audit["excluded_inconsistent_sign"]+=1;continue
                audit["gross_rows"]+=1
                if cid is None:
                    audit["positive_rows_no_customer_id"]+=1;anonymous[week]+=int(qty);continue
                rec=sales[week].setdefault(int(cid),[0,0.,set()]);rec[0]+=int(qty);rec[1]+=float(qty*price);rec[2].add(str(inv))
        workbook.close()
    assert sum(v for k,v in audit.items() if k not in ("source_rows","positive_rows_no_customer_id"))==audit["source_rows"]
    rows=[];profiles=[];stability=[];snap={}
    for t in range(weeks):
        rfm=defaultdict(lambda:[0,0,0.0])
        for j in range(max(0,t-13),t):
            for ident,(_,money,invoices) in sales[j].items():
                f=rfm[ident];f[0]=t-j;f[1]+=len(invoices);f[2]+=money
        members={name:set() for name in GROUPS}
        for ident,(r,f,m) in rfm.items():
            name=("high" if m>=1000 else "standard") if r<=4 and f>=2 else "other"
            members[name].add(ident)
        if t in (48,52):
            snap[t]={**members,"all_frequent":members['high']|members['standard']}
        if t==52:
            for g,ids in members.items():
                vals=[rfm[uid] for uid in ids]
                profiles.append(dict(cutoff=monday(t),segment=g,customers=len(ids),median_weeks=int(median([v[0] for v in vals])) if len(vals)%2 else median([v[0] for v in vals]),median_invoices=median([v[1] for v in vals]),median_gbp=round(median([v[2] for v in vals]),2),gross_gbp=round(sum(v[2] for v in vals),2)))
            for g in snap[t]:
                a,b=snap[48][g],snap[t][g]
                stability.append(dict(earlier=monday(48),later=monday(52),segment=g,earlier_n=len(a),later_n=len(b),both_n=len(a&b),union_n=len(a|b)))
        for h in (1,4):
            target=t+h-1
            if target>=weeks:continue
            act=sales[target];gross=sum(v[0] for v in act.values())+anonymous[target]
            row=dict(origin=monday(t),origin_index=t,horizon=h,target=monday(target),gross_units=gross,credit_units=credits[target],anonymous_units=anonymous[target])
            covered=0
            for g,ids in members.items():
                units=sum(act[uid][0] for uid in ids if uid in act);row[g+"_n"]=len(ids);row[g+"_units"]=units;covered+=units
            row["remainder_units"]=gross-covered
            assert row["remainder_units"]>=anonymous[target]
            rows.append(row)
    assert len(rows)==205 and sum(v['customers'] for v in profiles)==2661
    save(directory/"vintage_week_groups.csv",rows);save(directory/"snapshot_profiles.csv",profiles);save(directory/"membership_overlap.csv",stability)
    (directory/"acquisition.json").write_text(json.dumps(dict(source="Chen, D. (2012). Online Retail II. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5CG6D",licence="CC BY 4.0",source_sha256=DIGEST,workbook_member="online_retail_II.xlsx",sample_flow=audit),indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    parser=ArgumentParser();parser.add_argument("raw_dir",type=Path);parser.add_argument("destination",type=Path)
    args=parser.parse_args();extract(args.raw_dir,args.destination)
