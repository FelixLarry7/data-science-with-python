"""Write the deterministic source ZIP for an exact, annotated edition tag."""
from pathlib import Path, PurePosixPath
import argparse,hashlib,io,os,subprocess,time,zipfile

ROOT=Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args])
def build(tag,destination):
    if tag!="v1.0.0":
        raise ValueError("This checkout describes the first-edition v1.0.0 release.")
    ref="refs/tags/"+tag
    if git("cat-file","-t",ref).strip()!=b"tag":
        raise ValueError("An annotated edition tag is required.")
    commit=git("rev-parse",ref+"^{commit}").decode().strip()
    stamp=int(git("show","-s","--format=%ct",commit).strip())
    date=time.gmtime(max(315532800,stamp))[:6]
    destination=Path(destination);destination.parent.mkdir(parents=True,exist_ok=True)
    temp=destination.with_suffix(".tmp")
    # Git's archive output is an input container. Rewrite it in a stable ZIP
    # representation. Stored bytes avoid platform-specific deflate variations.
    contents=git("archive","--format=zip",commit)
    try:
        with zipfile.ZipFile(io.BytesIO(contents)) as original,zipfile.ZipFile(temp,"w",zipfile.ZIP_STORED) as z:
            for name in sorted(n for n in original.namelist() if not n.endswith("/")):
                source=original.getinfo(name);path=PurePosixPath(name)
                if path.is_absolute() or ".." in path.parts:raise ValueError(name)
                data=original.read(name)
                info=zipfile.ZipInfo(name,date);info.create_system=3
                info.external_attr=(0o100755 if source.external_attr>>16 & 0o111 else 0o100644)<<16
                z.writestr(info,data)
        with zipfile.ZipFile(temp) as z:
            if z.testzip():raise ValueError("ZIP checksum failure")
        os.replace(temp,destination)
    finally:
        temp.unlink(missing_ok=True)
    return commit,hashlib.sha256(destination.read_bytes()).hexdigest()
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--tag",default="v1.0.0");p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();commit,digest=build(a.tag,a.out)
    a.out.with_suffix(a.out.suffix+".sha256").write_text(digest+"  "+a.out.name+"\n")
    print(commit,digest,a.out.name)
