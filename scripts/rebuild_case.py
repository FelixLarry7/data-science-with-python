"""Rebuild, compare and render one applied project with the edition's local inputs."""
import argparse
import csv
import hashlib
import json
import math
import os
from html import escape
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
AUTHOR = "Felix Larry Essilfie, PhD"
PROJECTS = tuple(f"P{i:02}" for i in range(1, 13))


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inventory(folder):
    return {f.relative_to(folder).as_posix(): digest(f) for f in sorted(folder.rglob("*")) if f.is_file()}


def selected_values(outputs, chart):
    with (outputs / chart["file"]).open(encoding="utf-8-sig", newline="") as handle:
        rows = [row for row in csv.DictReader(handle)
                if all(row[key] == val for key, val in chart["where"].items())]
    if not rows:
        raise ValueError("The chart selection contains no rows")
    values = []
    for row in rows:
        label = row[chart["label"]]
        fields = [chart["value"], chart["low"], chart["high"]]
        estimate, low, high = [float(row[col])*chart["multiplier"] if col else None for col in fields]
        if not all(math.isfinite(v) for v in (estimate, low, high) if v is not None):
            raise ValueError("Chart contains a non-finite measurement")
        if low is not None and not low <= estimate <= high:
            raise ValueError("The estimate falls outside its stated uncertainty bounds")
        values.append((chart["labels"].get(label, label), estimate, low, high))
    if len({v[0] for v in values}) != len(values):
        raise ValueError("More than one chart observation has the same displayed label")
    return values


def short(value, places):
    return format(value, f",.{places}f")


def chart_svg(chart, values):
    places = chart["places"]
    width = 870
    left, right, top, step = 220, 685, 24, 38
    lo = min(0, *(a if b is None else b for _, a, b, _ in values))
    hi = max(0, *(a if c is None else c for _, a, _, c in values))
    if hi == lo:
        hi += 1
    def x(v):
        return left+(right-left)*(v-lo)/(hi-lo)
    height = top+step*len(values)+36
    details = "; ".join(f"{label} {short(v, places)}" for label, v, _, _ in values)
    items = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="chart-title chart-desc">',
             f'<title id="chart-title">{escape(chart["title"])}</title>',
             f'<desc id="chart-desc">{escape(chart["unit"])}. {escape(details)}. The adjacent data table gives the complete numerical values.</desc>',
             '<style>text{font:16px sans-serif;fill:#17343b}.val{font-variant-numeric:tabular-nums}.small{font-size:14px}</style>',
             f'<rect width="{width}" height="{height}" fill="white"/>',
             f'<path d="M {x(0):.3f} 8 V {top+step*(len(values)-1)+13}" fill="none" stroke="#8b9ea1" />']
    for i, (label, val, low, high) in enumerate(values):
        y = top+i*step
        items.append(f'<text text-anchor="end" x="{left-12}" y="{y+5}">{escape(label)}</text>')
        if low is None:
            items.append(f'<rect x="{min(x(val),x(0)):.3f}" y="{y-8}" width="{abs(x(val)-x(0)):.3f}" height="16" fill="#22586a"/>')
        else:
            items.append(f'<path d="M {x(low):.3f} {y} H {x(high):.3f} M {x(low):.3f} {y-5} v 10 M {x(high):.3f} {y-5} v 10" fill="none" stroke="#275666" stroke-width="2"/>')
            items.append(f'<circle cx="{x(val):.3f}" cy="{y}" r="5" fill="#143a42"/>')
        items.append(f'<text class="val" x="{right+14}" y="{y+5}">{short(val,places)}</text>')
    axis_y=top+step*(len(values)-1)+19
    items.append(f'<path d="M {left} {axis_y} H {right}" stroke="#94a7ac"/>')
    items.append(f'<text class="small" x="{left}" y="{axis_y+20}">{short(lo,places)}</text>')
    items.append(f'<text class="small" x="{right}" y="{axis_y+20}" text-anchor="end">{short(hi,places)}</text>')
    return "\n".join(items+["</svg>"])+"\n"


STYLE = """html{color:#1b333a;font:18px/1.5 Georgia,serif;background:#fff}
body{max-width:48rem;margin:2rem auto;padding:0 1.25rem 2rem}
header{border-bottom:2px solid #175b69;margin-bottom:1.4rem}
h1,h2,dt,caption{font-family:system-ui,sans-serif}h1{font-size:2rem;line-height:1.15}
h2{font-size:1.24rem;margin:1.55rem 0 .35rem}p{margin:.35rem 0 .8rem}
a{color:#07546b;text-decoration:underline}a:focus-visible{outline:3px solid #ab4c14}
figure{margin:1rem 0}img{width:100%;height:auto}figcaption{font-size:.92rem}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;margin:1rem 0}
caption{text-align:left;font-weight:600;margin:.5rem 0}th,td{padding:.35rem .55rem;border-bottom:1px solid #c9d4d7;text-align:right}
th:first-child{text-align:left}thead th{background:#e1eded}header p,footer,small{font-family:system-ui,sans-serif;font-size:.89rem}
@media(max-width:640px){html{font-size:16px}h1{font-size:1.7rem}body{padding:0 .75rem}.chart{overflow-x:auto}.chart img{min-width:545px}}"""


def render_report(result, meta):
    output = result / "outputs"
    report = result / "report"
    report.mkdir()
    chart = meta["chart"]
    values = selected_values(output, chart)
    with (report/"figure-data.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(("group", "estimate", "lower_95", "upper_95", "unit"))
        writer.writerows([(label, val, low, high, chart["unit"]) for label, val, low, high in values])
    (report/"figure.svg").write_text(chart_svg(chart, values), encoding="utf-8")
    limits = chart["low"] is not None
    headings = ["Group", "Estimate"] + (["Lower 95%", "Upper 95%"] if limits else [])
    header = "".join(f'<th scope="col">{name}</th>' for name in headings)
    body = []
    for label, val, low, high in values:
        observed = [val, low, high] if limits else [val]
        cells = "".join(f"<td>{short(v,chart['places'])}</td>" for v in observed)
        body.append(f'<tr><th scope="row">{escape(label)}</th>{cells}</tr>')
    downloads = "".join(f'<li><a href="../outputs/{escape(f.name,quote=True)}">{escape(f.name)}</a></li>'
                        for f in sorted(output.iterdir()) if f.is_file())
    with (ROOT/"projects"/meta["id"]/"sources-and-permissions.csv").open(encoding="utf-8-sig",newline="") as f:
        years = {row["Source URL"]:row["Source year or version"] for row in csv.DictReader(f)}
    sources = "".join(f'<li>{escape(s["provider"])} ({escape(years[s["url"]])}) · <a href="{escape(s["url"],quote=True)}">{escape(s["title"])}</a></li>'
                      for s in meta["sources"])
    objectives = "".join(f'<li>{escape(s)}</li>' for s in meta["objectives"])
    cap = escape(chart["title"])+" · "+escape(chart["unit"])
    interval_note = " Horizontal lines mark the reported 95% bounds." if limits else ""
    text = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(meta['title'])} · {meta['id']} · Data Science with Python</title><style>{STYLE}</style></head><body>
<header><p>MetricScholar Press · Data Science with Python · Project {meta['id']}</p>
<h1>{escape(meta['title'])}</h1><p>{AUTHOR} · First edition</p></header><main>
<h2>Research question</h2><p>{escape(meta['question'])}</p>
<h2>Decision</h2><p>{escape(meta['decision'])}</p>
<h2>Result</h2><figure><div class="chart"><img src="figure.svg" alt="{cap}. Values appear in the table below."></div>
<figcaption>{cap}.{interval_note} <a href="figure-data.csv">Download the plotted values</a>.</figcaption></figure>
<table><caption>{cap}</caption><thead><tr>{header}</tr></thead><tbody>{''.join(body)}</tbody></table>
<p><a href="../outputs/{escape(chart['file'])}">Complete source table</a></p>
<h2>Evidence and limits</h2><p>{escape(meta['status'])}. {escape(meta['limit'])}</p>
<h2>Use this case</h2><ul>{objectives}</ul><h2>Analytical outputs</h2><ul>{downloads}</ul>
<h2>Source records</h2><ul>{sources}</ul></main><footer>MetricScholar · Advanced Data Science</footer></body></html>
"""
    (report/"index.html").write_text(text, encoding="utf-8")


def rebuild(code, destination):
    source = ROOT/"projects"/code
    meta = json.loads((source/"project.json").read_text(encoding="utf-8"))
    records = json.loads((ROOT/"reproducibility/project-output-sha256.json").read_text())[code]
    expected = {Path(name).name:checksum for name,checksum in records.items()}
    destination = destination.resolve()
    destination.parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(prefix="msp-project-",dir=destination.parent) as temp:
        base = Path(temp)
        analysis = base/"analysis"
        analysis.mkdir()
        for name in ("data", "study.json"):
            f = source/name
            if f.is_dir():
                shutil.copytree(f, analysis/name)
            elif f.is_file():
                shutil.copy2(f, analysis/name)
        for path in source.glob("*.py"):
            shutil.copy2(path,analysis/path.name)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0",
                   OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", MPLBACKEND="Agg")
        proc = subprocess.run([sys.executable,str(analysis/"run.py")],cwd=analysis,
                              env=env,capture_output=True,text=True)
        if proc.returncode:
            raise SystemExit(proc.stderr or proc.stdout)
        result = base/"publication"
        result.mkdir()
        verified = inventory(analysis/"outputs")
        if verified != expected:
            differences = sorted(n for n in set(expected)|set(verified) if expected.get(n)!=verified.get(n))
            raise ValueError(f"{code} output differs from the edition: {', '.join(differences)}")
        (analysis/"outputs").rename(result/"outputs")
        render_report(result, meta)
        if destination.exists():
            if not destination.is_dir() or inventory(destination)!=inventory(result):
                raise FileExistsError(f"{destination} contains different files. Select a fresh --output directory.")
        else:
            try:
                result.rename(destination)
            except OSError:
                if not destination.is_dir() or inventory(destination)!=inventory(result):
                    raise
    print(f"{code}: {len(expected)} edition outputs verified. Open {destination/'report/index.html'}")


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project",choices=PROJECTS)
    cli.add_argument("--output",type=Path,help="Destination for outputs/ and report/; defaults to build/projects/PROJECT")
    args=cli.parse_args()
    rebuild(args.project,args.output or ROOT/"build/projects"/args.project)


if __name__=="__main__":
    main()
