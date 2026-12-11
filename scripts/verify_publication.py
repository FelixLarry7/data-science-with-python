"""Verify the served edition ZIP and a published Zenodo version record against the tagged source ZIP."""
from pathlib import Path, PurePosixPath
import argparse,hashlib,io,json,re,urllib.parse,urllib.request,zipfile
VERSION="1.0.0"
CREATOR="essilfie"
ZIPNAME="data-science-with-python-companion-v1.0.0.zip"
def read(url):
    req=urllib.request.Request(url,headers={"User-Agent":"MetricScholar-companion-verification/1.0"})
    with urllib.request.urlopen(req,timeout=90) as r:return r.read()
def index(blob):
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        files=[i for i in z.infolist() if not i.is_dir()]
        prefix_set={PurePosixPath(i.filename).parts[0] for i in files}
        single=len(prefix_set)==1 and all(len(PurePosixPath(i.filename).parts)>1 for i in files)
        result={}
        for entry in files:
            path=PurePosixPath(entry.filename)
            if path.is_absolute() or ".." in path.parts:raise ValueError("Unexpected archive path")
            name="/".join(path.parts[1:] if single else path.parts)
            if name in result:raise ValueError("Repeated member "+name)
            result[name]=hashlib.sha256(z.read(entry)).hexdigest()
        return result
def match_archive(a,b):
    if a==b:return "byte-identical"
    if index(a)==index(b):return "all member paths and uncompressed bytes identical"
    raise ValueError("The public archive differs from the edition.")
def match_metadata(record, doi):
    metadata = record["metadata"]
    record_doi = record.get("doi") or metadata.get("doi") or record.get("pids", {}).get("doi", {}).get("identifier", "")
    if record_doi.casefold() != doi.casefold() or record.get("conceptdoi", "").casefold() == doi.casefold():
        raise ValueError("Supply the version DOI assigned to this record.")
    if str(metadata.get("version", "")).lstrip("v") != VERSION:
        raise ValueError("Different edition version.")
    title = metadata["title"].casefold()
    if "data science with python" not in title or "companion" not in title:
        raise ValueError("Different title.")
    creators = [json.dumps(c, ensure_ascii=False).casefold() for c in metadata["creators"]]
    if not any(all(n in c for n in ("felix", "larry", CREATOR)) for c in creators):
        raise ValueError("Different author.")
    rights = metadata.get("rights") or metadata.get("license")
    description = json.dumps(metadata.get("description", ""), ensure_ascii=False).casefold()
    terms = json.dumps(rights, ensure_ascii=False).casefold()
    custom = ("classroom" in terms or "custom" in terms or "other" in terms)
    if not custom or not all(word in (terms + " " + description) for word in ("download", "classroom", "reserved")):
        raise ValueError("The deposited record must identify the publisher’s custom terms and reserved rights.")

def observe(site,doi,source):
    if not site.startswith("https://"):raise ValueError("An actual HTTPS edition landing URL is required.")
    found=re.fullmatch(r"10\.5281/zenodo\.(\d+)",doi,re.I)
    if not found:raise ValueError("Expected the issued Zenodo version DOI.")
    raw=source.read_bytes(); endpoint=site.rstrip("/")+"/"
    home=read(endpoint).decode("utf-8")
    if "Data Science with Python".casefold() not in home.casefold():raise ValueError("Landing page has a different title.")
    direct=urllib.parse.urljoin(endpoint,"downloads/"+ZIPNAME)
    if read(direct)!=raw:raise ValueError("Pages ZIP digest differs from the tagged release.")
    record=json.loads(read("https://zenodo.org/api/records/"+found.group(1)))
    match_metadata(record,doi)
    candidates=[e for e in record.get("files",[]) if e["key"].lower().endswith(".zip")]
    for item in candidates:
        try:agreement=match_archive(raw,read(item["links"].get("content") or item["links"]["self"]))
        except (ValueError,zipfile.BadZipFile):continue
        return dict(site=endpoint,version_doi=doi,record=record.get("id"),file=item["key"],agreement=agreement,source_sha256=hashlib.sha256(raw).hexdigest())
    raise ValueError("No deposited ZIP matched this edition.")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--site",required=True);p.add_argument("--doi",required=True);p.add_argument("--source-zip",type=Path,required=True);p.add_argument("--out",type=Path)
    a=p.parse_args();record=json.dumps(observe(a.site,a.doi,a.source_zip),indent=2)+"\n"
    if a.out:a.out.write_text(record)
    print(record)
