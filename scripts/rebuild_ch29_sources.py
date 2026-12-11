"""Rebuild Chapter 29 aggregates from the two original CC BY 4.0 UCI ZIPs.

Usage: python ch29_rebuild.py retail.zip bank.zip new-output-directory
Online Retail II, Chen, https://doi.org/10.24432/C5CG6D
Bank Marketing, Moro, Rita & Cortez, https://doi.org/10.24432/C5K306
The printed bank exercise uses bank-additional-full.csv. No row-level identifiers
are written. Python standard library and openpyxl are required.
"""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta
import hashlib
import io
import json
import math
from pathlib import Path
import re
from statistics import median
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from openpyxl import load_workbook

ORIGIN = date(2009, 12, 7)
STOP = date(2011, 12, 5)
CUT = date(2010, 12, 1)


def save_csv(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def retail(path, dest):
    audit = Counter()
    # Per week and identified customer: quantity, gross pounds, distinct invoices.
    sales = defaultdict(dict)
    unknown = Counter()
    credits = Counter()
    with TemporaryDirectory() as td, ZipFile(path) as archive:
        workbook = Path(td) / 'retail.xlsx'
        with archive.open('online_retail_II.xlsx') as src, workbook.open('wb') as dst:
            import shutil
            shutil.copyfileobj(src, dst)
        wb = load_workbook(workbook, read_only=True, data_only=True)
        for sheet_no, sheet in enumerate(wb.worksheets):
            rows = sheet.values
            headers = next(rows)
            assert list(headers[:8]) == ['Invoice','StockCode','Description','Quantity','InvoiceDate','Price','Customer ID','Country']
            for inv, sku, _, qty, stamp, price, person, country in rows:
                audit['source_rows'] += 1
                day = stamp.date()
                if (sheet_no == 0 and day >= CUT) or (sheet_no == 1 and day < CUT):
                    audit['excluded_sheet_overlap'] += 1
                    continue
                if not ORIGIN <= day < STOP:
                    audit['excluded_edge_weeks'] += 1
                    continue
                if country != 'United Kingdom':
                    audit['excluded_country'] += 1
                    continue
                if not re.fullmatch(r'[0-9]{5}[A-Za-z]{0,2}', str(sku)):
                    audit['excluded_code_pattern'] += 1
                    continue
                if not price or price <= 0 or not qty:
                    audit['excluded_price_or_quantity'] += 1
                    continue
                week = (day - ORIGIN).days // 7
                canc = str(inv).upper().startswith('C')
                if canc and qty < 0:
                    audit['credit_rows'] += 1
                    credits[week] += -int(qty)
                    continue
                if canc or qty < 0:
                    audit['excluded_sign_inconsistency'] += 1
                    continue
                audit['gross_rows'] += 1
                if person is None:
                    audit['positive_rows_no_customer_id'] += 1
                    unknown[week] += int(qty)
                    continue
                entry = sales[week].setdefault(int(person), [0,0.0,set()])
                entry[0] += int(qty)
                entry[1] += qty * price
                entry[2].add(str(inv))
        wb.close()
    weeks = (STOP - ORIGIN).days // 7
    series = []
    membership = {}
    for t in range(weeks):
        customers = defaultdict(lambda: [0,0,0.0])
        for j in range(max(0, t-13), t):
            for cid, (_, money, invoices) in sales[j].items():
                cust = customers[cid]
                cust[0] = t - j
                cust[1] += len(invoices)
                cust[2] += money
        regular = {c for c,(r,f,m) in customers.items() if r <= 4 and f >= 2}
        occasional = set(customers) - regular
        membership[t] = regular
        actual_regular = sum(sales[t][c][0] for c in regular if c in sales[t])
        actual_other = sum(sales[t][c][0] for c in occasional if c in sales[t])
        gross = sum(v[0] for v in sales[t].values()) + unknown[t]
        other = gross - actual_regular - actual_other
        groups = [('regular',regular,actual_regular),('occasional',occasional,actual_other)]
        rec = dict(week=(ORIGIN+timedelta(weeks=t)).isoformat(),gross_units=gross,
                   credit_units=credits[t],unknown_id_units=unknown[t],remainder_units=other)
        for name,group,actual in groups:
            rec['n_'+name]=len(group); rec[name+'_units']=actual
            rec['median_gross_gbp_'+name] = round(median(customers[c][2] for c in group),2) if group else ''
        if t>=4:
            rec['regular_jaccard_4w'] = round(len(regular & membership[t-4])/max(1,len(regular | membership[t-4])),6)
        else:
            rec['regular_jaccard_4w'] = ''
        if t>=17:
            prev=series[t-4:t]
            pred=sum(x['remainder_units'] for x in prev)/4
            for name,group,_ in groups:
                pred+=len(group)*sum(x[name+'_units'] for x in prev)/sum(x['n_'+name] for x in prev)
            rec['segment_forecast']=round(pred,6)
        else: rec['segment_forecast']=''
        series.append(rec)
    save_csv(dest/'ch29_retail_weeks.csv', series)
    acc = []
    for horizon in [1,4]:
        for n in ['last','seasonal']+(['segments'] if horizon==1 else []):
            err=[]
            for t in range(52,weeks-horizon+1):
                target=t+horizon-1
                pred=series[t-1]['gross_units'] if n=='last' else (series[target-52]['gross_units'] if n=='seasonal' else series[t]['segment_forecast'])
                err.append(series[target]['gross_units']-pred)
            acc.append(dict(horizon=horizon,method=n,n=len(err),mae=round(sum(map(abs,err))/len(err),3),bias=round(sum(err)/len(err),3)))
    save_csv(dest/'ch29_forecast_scores.csv',acc)
    return dict(audit),series[52],acc


def bank(path, dest):
    with ZipFile(path) as outer, ZipFile(io.BytesIO(outer.read('bank-additional.zip'))) as inner:
        name=next(n for n in inner.namelist() if n.endswith('/bank-additional-full.csv') and not n.startswith('__MACOSX'))
        rows=list(csv.DictReader(io.StringIO(inner.read(name).decode()),delimiter=';'))
    eligible=lambda x:x['poutcome']
    n_train=len(rows)*8//10
    train, test=rows[:n_train],rows[n_train:]
    yes=lambda x:int(x['y']=='yes')
    count=Counter(eligible(x) for x in train)
    hits=Counter(eligible(x) for x in train if yes(x))
    p={k:(hits[k]+1)/(count[k]+2) for k in count}
    base=(sum(hits.values())+1)/(n_train+2)
    ranks=sorted(range(len(test)),key=lambda i:(-p[eligible(test[i])],hashlib.sha256(f'29:{i+n_train}'.encode()).hexdigest()))
    k=len(test)//10
    top=set(ranks[:k])
    summaries=[]
    for group in sorted(count):
        sub=[(i,r) for i,r in enumerate(test) if eligible(r)==group]
        summaries.append(dict(prior_outcome=group,train=count[group],train_yes=hits[group],score=round(p[group],8),
                              test=len(sub),test_yes=sum(yes(r) for _,r in sub),top=len([1 for i,_ in sub if i in top]),top_yes=sum(yes(r) for i,r in sub if i in top)))
    save_csv(dest/'ch29_bank_groups.csv',summaries)
    return dict(train=n_train,test=len(test),top=k,train_yes=sum(hits.values()),test_yes=sum(yes(x) for x in test),top_yes=sum(yes(test[i]) for i in top),brier_group=sum((p[eligible(r)]-yes(r))**2 for r in test)/len(test),brier_constant=sum((base-yes(r))**2 for r in test)/len(test)),summaries


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('retail',type=Path);p.add_argument('bank',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=False,parents=True)
    ledger, point, scores=retail(a.retail,a.out);b,groups=bank(a.bank,a.out)
    summary=dict(raw_sha256={'retail':sha(a.retail),'bank':sha(a.bank)},retail_ledger=ledger,retail_snapshot=point,forecast_scores=scores,bank=b,bank_groups=groups)
    (a.out/'ch29_case_results.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
