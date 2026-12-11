"""Run the edition's numbered Python listings and compare them with the printed examples."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "reproducibility" / "listing-results.json"

def run(ident, record):
    path = ROOT / record["path"]
    actual_digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual_digest != record["sha256"]:
        raise RuntimeError(f"Listing {ident}: file digest differs from the edition")
    env = os.environ.copy()
    env.update(PYTHONPATH=str(ROOT / "src"), PYTHONHASHSEED="0",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1")
    process = subprocess.run([sys.executable, str(path)], cwd=ROOT, env=env,
                             capture_output=True, text=True, timeout=180)
    if process.returncode != 0:
        raise RuntimeError(f"Listing {ident}: Python exited {process.returncode}\n{process.stderr}")
    observed = process.stdout.strip()
    if observed != record["stdout"]:
        raise RuntimeError(f"Listing {ident}: printed output differs\n"
                           f"Expected:\n{record['stdout']}\nObserved:\n{observed}")
    return observed

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("chapter", nargs="?", type=int, help="chapter number, 1 through 34")
    group.add_argument("--listing", metavar="ID", help="one numbered example, such as 10.2")
    group.add_argument("--all", action="store_true", help="all 49 numbered examples")
    args = parser.parse_args()
    records = json.loads(LEDGER.read_text(encoding="utf-8"))
    if args.listing:
        if args.listing not in records:
            parser.error(f"Unknown listing {args.listing}")
        identifiers = [args.listing]
    else:
        if args.chapter is not None and not 1 <= args.chapter <= 34:
            parser.error("The chapter must be between 1 and 34.")
        identifiers = [i for i in records if args.all or i.startswith(f"{args.chapter}.")]
        identifiers.sort(key=lambda ident: tuple(map(int, ident.split("."))))
    for ident in identifiers:
        print(f"Listing {ident}\n{run(ident, records[ident])}\n", flush=True)
    print(f"{len(identifiers)} listing(s) matched the edition.")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
