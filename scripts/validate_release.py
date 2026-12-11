"""Verify the source distribution's recorded members and listing/source relationship."""
from pathlib import Path
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(path):
    with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def check(root):
    root=root.resolve();mf=root/"reproducibility/file-manifest.sha256"
    count=0;paths=set()
    for row in mf.read_text().splitlines():
        ref,name=row.split("  ",1)
        p=(root/name).resolve()
        if not p.is_relative_to(root) or name in paths or not p.is_file() or digest(p)!=ref:
            raise ValueError("Invalid or changed release member: "+name)
        paths.add(name);count+=1
    ledger=json.loads((root/"reproducibility/listing-results.json").read_text())
    if len(ledger)!=49:raise ValueError("Expected 49 numbered examples.")
    for ident,row in ledger.items():
        if digest(root/row["path"])!=row["sha256"]:raise ValueError("Listing "+ident)
    return count
if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__);cli.add_argument("--root",type=Path,default=ROOT)
    print(check(cli.parse_args().root),"declared files and all 49 numbered sources matched")
