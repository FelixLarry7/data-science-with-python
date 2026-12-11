from fractions import Fraction as F
from pathlib import Path
import hashlib,io,json,sys,zipfile
import pytest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from verify_publication import match_archive,match_metadata
from fetch_credit import obtain
def test_registered_sources():
    rows=json.loads((ROOT/"reproducibility/listing-results.json").read_text())
    assert len(rows)==49
    assert {int(k.split(".")[0]) for k in rows}==set(range(1,35))
    for rec in rows.values():assert hashlib.sha256((ROOT/rec["path"]).read_bytes()).hexdigest()==rec["sha256"]
def test_design_variance():
    totals=(30,30,40);probs=(F(1,2),F(3,10),F(1,5))
    mean=sum(p*y for p,y in zip(probs,totals))
    expected=json.loads((ROOT/"reproducibility/listing-results.json").read_text())["10.2"]["stdout"]
    assert mean==32 and sum(p*(y-mean)**2 for p,y in zip(probs,totals))==16
    assert "32 16 200" in expected
def zipsample(prefix,data):
    memory=io.BytesIO()
    with zipfile.ZipFile(memory,"w") as archive:
        archive.writestr(prefix+"README.md",data);archive.writestr(prefix+"data/sample.csv",b"a,b")
    return memory.getvalue()
def test_matching_archives():
    a=zipsample("",b"edition");b=zipsample("owner-name-tag/",b"edition")
    assert match_archive(a,a)=="byte-identical"
    assert "member" in match_archive(a,b)
    with pytest.raises(ValueError):match_archive(a,zipsample("wrapped/",b"other edition"))
def test_version_identity():
    doi="10.5281/zenodo.12345"
    rec=dict(doi=doi,metadata=dict(rights=[{"title":{"en":"MetricScholar companion licence — Free download and classroom use; all other rights reserved"}}],title="Data Science with Python companion",version="v1.0.0",creators=[{"name":"Essilfie, Felix Larry"}]))
    match_metadata(rec,doi)
    with pytest.raises(ValueError):match_metadata(rec,"different")
    rights=rec["metadata"].pop("rights")
    rec["metadata"]["license"]={"id":"cc-by-4.0"}
    with pytest.raises(ValueError):match_metadata(rec,doi)
    rec["metadata"]["rights"]=rights
    rec["metadata"]["version"]="1.1.0"
    with pytest.raises(ValueError):match_metadata(rec,doi)
def test_open_input_copy(tmp_path):
    src=ROOT/"projects/P03/data/south_german_credit.zip";dest=tmp_path/"credit.zip"
    assert obtain(dest,src)==hashlib.sha256(src.read_bytes()).hexdigest()
    assert obtain(dest,src)==obtain(dest,src)
    wrong=tmp_path/"unrelated.txt";wrong.write_text("another vintage")
    with pytest.raises(ValueError):obtain(wrong,src)
    assert wrong.read_text()=="another vintage"
