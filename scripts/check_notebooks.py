"""Execute each companion notebook in its own Python process and check its outputs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_cells(chapter):
    import nbformat
    from ipykernel.inprocess.manager import InProcessKernelManager

    notebook_path = ROOT / f"chapters/{chapter:02d}/lab.ipynb"
    book = nbformat.read(notebook_path, as_version=4)
    nbformat.validate(book)
    listings = read_json(ROOT / "reproducibility/listing-results.json")
    practices = read_json(ROOT / "reproducibility/practice-results.json")
    practice = next(row for row in practices if row["chapter"] == chapter)
    expected_ids = {i for i in listings if i.startswith(f"{chapter}.")}
    observed_ids = set()
    cases = []
    start = time.monotonic()
    kernel = InProcessKernelManager()
    kernel.start_kernel()
    try:
        for index, cell in enumerate(book.cells, start=1):
            if cell.cell_type != "code":
                continue
            buffer = StringIO()
            with redirect_stdout(buffer):
                result = kernel.kernel.shell.run_cell(cell.source, store_history=False)
            if not result.success:
                raise RuntimeError(f"Chapter {chapter}, cell {index} failed: {buffer.getvalue()}") from (
                    result.error_before_exec or result.error_in_exec
                )
            ident = cell.metadata.get("listing_id")
            extension = cell.metadata.get("practice_id")
            if not ident and not extension:
                continue
            if ident:
                if ident not in expected_ids or ident in observed_ids:
                    raise ValueError(f"Unexpected or repeated listing {ident} in chapter {chapter}")
                observed_ids.add(ident)
                data = (ROOT / listings[ident]["path"]).read_bytes()
                if sha256(data).hexdigest() != listings[ident]["sha256"]:
                    raise ValueError(f"Digest differs for listing {ident}")
                if cell.source.rstrip() != data.decode("utf-8").rstrip():
                    raise ValueError(f"Listing cell {ident} differs from standalone source")
                expected = listings[ident]["stdout"]
            else:
                if extension != practice["practice_id"]:
                    raise ValueError(f"Unexpected practice ID {extension} in chapter {chapter}")
                expected = practice["expected_stdout"]
            actual = buffer.getvalue().strip()
            if actual != expected:
                raise ValueError(f"Chapter {chapter}, {ident or extension}: expected {expected!r}, observed {actual!r}")
            cases.append({"id": ident or extension, "observed_stdout": actual, "matched": True})
    finally:
        kernel.shutdown_kernel()
    if observed_ids != expected_ids or len(cases) != len(expected_ids) + 1:
        raise ValueError(f"Chapter {chapter} cell coverage differs from its register")
    return {
        "chapter": chapter,
        "notebook_sha256": sha256(notebook_path.read_bytes()).hexdigest(),
        "elapsed_seconds": round(time.monotonic() - start, 2),
        "comparisons": cases,
    }


def run_chapter(chapter):
    with tempfile.TemporaryDirectory(prefix=f"dsp-notebook-{chapter:02d}-") as temp:
        result_path = Path(temp) / "execution.json"
        env = os.environ.copy()
        env.update(
            PATH=str(Path(sys.executable).parent) + os.pathsep + env.get("PATH", ""),
            PYTHONHASHSEED="0", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
            MKL_NUM_THREADS="1", MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1",
            PYDEVD_DISABLE_FILE_VALIDATION="1", IPYTHONDIR=str(Path(temp) / "ipython"),
        )
        worker = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--kernel-worker", str(chapter),
             "--report", str(result_path)], cwd=ROOT / f"chapters/{chapter:02d}",
            env=env, capture_output=True, text=True, timeout=600,
        )
        if worker.returncode:
            raise RuntimeError(f"Notebook {chapter} failed:\n{worker.stdout}\n{worker.stderr}")
        return read_json(result_path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", action="append", type=int, choices=range(1, 35),
                        help="chapter number to test (repeatable, default all 34)")
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, 9))
    parser.add_argument("--report", type=Path, help="write JSON execution evidence")
    parser.add_argument("--kernel-worker", type=int, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.kernel_worker:
        args.report.write_text(json.dumps(check_cells(args.kernel_worker)), encoding="utf-8")
        return
    chapters = sorted(set(args.chapter or range(1, 35)))
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(run_chapter, chapters))
    comparisons = sum(len(row["comparisons"]) for row in results)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        report = {
            "chapters_tested": len(results), "output_comparisons": comparisons,
            "python": sys.version.split()[0],
            "execution": "Separate subprocess with an IPython Jupyter kernel per chapter, "
                         "sequential execution of every code cell, exact stdout and listing-source checks",
            "notebooks": results,
        }
        args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(results)} Jupyter notebooks executed; {comparisons} outputs matched.")


if __name__ == "__main__":
    main()
