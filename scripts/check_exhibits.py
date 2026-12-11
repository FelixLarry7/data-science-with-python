"""Validate the numbered textbook exhibit registry, cross-links and public data files."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "reproducibility/exhibits.csv"
EXHIBITS = ROOT / "outputs/manuscript"
COUNTS = {"Equation": 76, "Figure": 14, "Listing": 49, "Table": 44}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def asset(name):
    path = (ROOT / name).resolve()
    require(path.is_relative_to(ROOT) and path.is_file(), f"Missing asset {name}")
    return path


def verify(recompute):
    with REGISTRY.open(encoding="utf-8", newline="") as stream:
        manifest = list(csv.DictReader(stream))
    require(Counter(r["kind"] for r in manifest) == COUNTS, "Unexpected counts by kind")
    require(len({r["id"] for r in manifest}) == 183, "Duplicate exhibit IDs")
    require({int(r["chapter"]) for r in manifest} == set(range(1,35)), "Chapter coverage")
    listings = json.loads((ROOT / "reproducibility/listing-results.json").read_text())
    refs = {r[0] for r in rows(EXHIBITS / "sources.csv")[1:]}
    prefix = {"Listing":"list", "Table":"table", "Equation":"eq", "Figure":"fig"}
    panels = set()
    for r in manifest:
        tag = r["id"]
        require(tag == prefix[r["kind"]] + "-" + r["number"], f"Bad ID {tag}")
        require(r["section"].split(".")[0] == r["chapter"], f"Section mismatch {tag}")
        target = asset(r["output"])
        require(sha(target) == r["output_sha256"], f"Content changed {target}")
        chapter = EXHIBITS / ('ch'+r["chapter"].zfill(2))
        index = (chapter / "index.md").read_text()
        require(index.count(f'id="{tag}"') == 1, f"Chapter anchor {tag}")
        require(set(filter(None,r["reference_keys"].split(" | "))) <= refs, f"Unmatched citation {tag}")
        code = asset(r["related_code"]) if r["related_code"] else None
        supporting = [asset(p) for p in r["supporting_outputs"].split(" | ") if p]
        if r["kind"] == "Listing":
            record = listings[r["number"]]
            require(code and sha(code) == record["sha256"], f"Listing code {tag}")
            require(target.read_text() == record["stdout"] + "\n", f"Transcript {tag}")
        elif r["kind"] == "Equation":
            require(target.read_text().strip() == r["title"].strip("$"), f"TeX changed {tag}")
        elif r["kind"] == "Table":
            data = rows(target)
            require(len(data)>1 and all(len(row)==len(data[0]) for row in data), f"Table structure {tag}")
        else:
            svg = ET.parse(target).getroot()
            ns = "{http://www.w3.org/2000/svg}"
            require(svg.tag==ns+"svg" and svg.attrib.get("role")=="img", f"Accessible SVG {tag}")
            require(svg.findtext(ns+"desc")==r["alt_text"] and r["title"] in svg.findtext(ns+"title"), f"Caption {tag}")
            require(bool(supporting), f"Missing data {tag}")
            for chart in supporting:
                data=rows(chart)
                require(len(data)>1 and all(len(row)==len(data[0]) for row in data), f"Panel table {tag}")
                panels.add(chart.relative_to(EXHIBITS))
    require(len(panels) == 15,"Expected 15 chart data series")
    for doc in [EXHIBITS/"README.md", *sorted(EXHIBITS.glob("ch*/index.md"))]:
        for name in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            require((doc.parent/name).resolve().is_file(),f"Broken link {doc.name} → {name}")
    if recompute:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp)
            subprocess.run([sys.executable,str(ROOT/"scripts/chart_data.py"),"--output",str(fresh)],check=True)
            require({p.relative_to(fresh) for p in fresh.glob("ch*/*.csv")} == panels,"Rebuilt set of panels differs")
            for path in sorted(panels):
                require(sha(EXHIBITS/path)==sha(fresh/path),f"Rebuilt chart data differs in {path}")
    print(f"Verified 183 numbered exhibits across 34 chapters, 15 panel CSVs and all exhibit links.")
    if recompute:
        print("Freshly computed chart panel CSVs match the frozen edition byte for byte.")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recompute-charts",action="store_true",help="Rebuild and compare all chart data in the edition environment.")
    verify(parser.parse_args().recompute_charts)
