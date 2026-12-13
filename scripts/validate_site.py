"""Validate links, print locators, releases and source identity after Quarto rendering."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib, csv, zipfile, re, sys
from urllib.parse import urlsplit, unquote
ROOT=Path(__file__).resolve().parents[1]
class Tree(HTMLParser):
    def __init__(self,page):
        super().__init__(convert_charrefs=True)
        self.links=[]; self.ids=set(); self.titles=[]; self.h1=0; self.alt=0; self.main=0; self.content=[]
        self.feed(page.read_text(encoding="utf8"))
        self.close()
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if d.get("id"):self.ids.add(d["id"])
        if tag=="h1":self.h1+=1
        if tag=="main":self.main+=1
        if tag=="img" and "alt" not in d:self.alt+=1
        for k in ("href","src"):
            if d.get(k):self.links.append(d[k])
    def handle_data(self,txt):self.content.append(txt)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(site,archive):
    site=site.resolve()
    dom={p:Tree(p) for p in [*site.glob("*.html"),*site.glob("chapters/*.html"),*site.glob("projects/*.html")]}
    if len(dom)!=56:raise ValueError(f"Found {len(dom)} reader pages.")
    local=targets=0
    for page,tree in dom.items():
        if tree.h1!=1 or tree.main!=1 or tree.alt or "quarto-document-content" not in tree.ids:
            raise ValueError(f"Check main landmark, heading and image text on {page.name}")
        for href in tree.links:
            url=urlsplit(href)
            if url.netloc or url.scheme or (not url.path and url.fragment in ("","!")):continue
            f=(page.parent/unquote(url.path)).resolve() if url.path else page
            if f.is_dir():f/="index.html"
            if not f.is_relative_to(site) or not f.is_file():raise ValueError(f"Unresolved resource on {page.name} at {href}")
            local+=1
            if f in dom and url.fragment:
                if unquote(url.fragment) not in dom[f].ids:raise ValueError(f"Unknown anchor {href} on {page.name}")
                targets+=1
    rows=list(csv.DictReader((ROOT/"reproducibility/print-locators.csv").open(encoding="utf8")))
    if len(rows)!=34:raise ValueError("Missing chapter locators")
    for row in rows:
        n=int(row["chapter"])
        page=site/f"chapters/ch{n:02}.html"
        span=row["printed_start"]+"–"+row["printed_end"]
        if "Printed pages "+span not in " ".join(dom[page].content):raise ValueError(f"Check chapter {n} print range")
    folder=site/"downloads"
    if digest(archive)!=digest(folder/archive.name) or digest(archive)!=(folder/(archive.name+".sha256")).read_text().split()[0]:
        raise ValueError("Mismatch in main ZIP or its checksum")
    files=list(csv.DictReader((folder/"resource-checksums.csv").open(encoding="utf8")))
    checks=0
    if len(set(r['Download'] for r in files))!=46:raise ValueError("Expected 34 chapter and 12 project downloads")
    for row in files:
        file=folder/row["Download"]
        if int(row["Bytes"])!=file.stat().st_size or digest(file)!=row["SHA-256"]:raise ValueError(str(file))
        with zipfile.ZipFile(file) as z:
            if z.testzip():raise ValueError(str(file))
            for name in z.namelist():
                src=ROOT/name
                if not src.resolve().is_relative_to(ROOT) or z.read(name)!=src.read_bytes():raise ValueError(name)
                checks+=1
    print(f"Verified {len(dom)} pages, {local} local resources, {targets} HTML anchors, 34 chapter ranges, {len(files)} resource ZIPs with {checks} member checks, and the complete download.")
if __name__=="__main__":verify(Path(sys.argv[1]),Path(sys.argv[2]))
