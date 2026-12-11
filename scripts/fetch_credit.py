"""Retrieve the edition's open South German Credit archive, or validate a local copy."""
import argparse,hashlib,os,shutil,urllib.request
from pathlib import Path
from tempfile import NamedTemporaryFile
ROOT=Path(__file__).resolve().parents[1]
SOURCE="https://archive.ics.uci.edu/static/public/522/south+german+credit.zip"
REFERENCE=ROOT/"projects/P03/data/south_german_credit.zip"
def sha(p):
    with p.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()
def obtain(output,source=None):
    reference=sha(REFERENCE);output=Path(output)
    if output.exists():
        if sha(output)==reference:return reference
        raise ValueError("Destination contains a different file. Choose a new output path.")
    output.parent.mkdir(parents=True,exist_ok=True)
    with NamedTemporaryFile(dir=output.parent,delete=False) as handle:tmp=Path(handle.name)
    try:
        if source:shutil.copyfile(source,tmp)
        else:
            request=urllib.request.Request(SOURCE,headers={"User-Agent":"MetricScholar educational companion/1.0"})
            with urllib.request.urlopen(request,timeout=60) as response,tmp.open("wb") as target:shutil.copyfileobj(response,target)
        if sha(tmp)!=reference:raise ValueError("File differs from the edition vintage.")
        try:os.link(tmp,output)
        except FileExistsError:
            if sha(output)!=reference:raise
    finally:tmp.unlink(missing_ok=True)
    return reference
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",required=True,type=Path);p.add_argument("--from-local",type=Path,help="Verify a supplied copy of the same archive.");a=p.parse_args()
    print(obtain(a.out,a.from_local),a.out)
