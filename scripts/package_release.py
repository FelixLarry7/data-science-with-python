"""Create a byte-reproducible ZIP from the verified versioned file manifest."""
import argparse
import hashlib
from pathlib import Path
import zipfile
from validate_release import check
ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.0.1"
NAME = f"data-science-with-python-companion-v{VERSION}.zip"
MANIFEST = "reproducibility/file-manifest.sha256"

def build(destination):
    check(ROOT)
    destination = Path(destination)
    destination.parent.mkdir(exist_ok=True, parents=True)
    pending = destination.with_suffix(".zip.tmp")
    records = {}
    for line in (ROOT / MANIFEST).read_text(encoding="utf8").splitlines():
        digest, rel = line.split("  ", 1)
        records[rel] = digest
    records[MANIFEST] = hashlib.sha256((ROOT/MANIFEST).read_bytes()).hexdigest()
    try:
        with zipfile.ZipFile(pending, "w", compression=zipfile.ZIP_STORED) as z:
            for rel in sorted(records):
                path = ROOT / rel
                if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.relative_to(ROOT).as_posix() != rel:
                    raise ValueError(rel)
                data = path.read_bytes()
                if hashlib.sha256(data).hexdigest() != records[rel]:
                    raise ValueError(rel + " changed during packaging")
                info = zipfile.ZipInfo(rel, (2026, 12, 13, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, data)
        with zipfile.ZipFile(pending) as z:
            if z.testzip() or len(z.namelist()) != len(records):
                raise ValueError("ZIP integrity error")
        pending.replace(destination)
    finally:
        pending.unlink(missing_ok=True)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    destination.with_suffix(".zip.sha256").write_text(f"{digest}  {destination.name}\n", encoding="utf8")
    return digest

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT / "dist" / NAME)
    dest = p.parse_args().out
    print(build(dest), dest.name)
