from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import subprocess
import sys
import nbformat as nb

raw = ("record_id,case_id,channel\nr01,c01,A\nr02,c02,A\n"
       "r03,c03,A\nr04,c04,B\nr05,c05,C\nr06,c01,A\n")
digest = ("e74c2c1c9c5887f577da3314ec7529f"
          "2d5eb781f81b7c928f55ab673295cce7c")
cell = """from collections import Counter
from csv import DictReader
from pathlib import Path
with open('ch33_records.csv', newline='') as source:
    rows = list(DictReader(source))
cases = {}
for row in rows:
    key, value = row['case_id'], row['channel']
    assert cases.setdefault(key, value) == value
record = Counter(r['channel'] for r in rows)
case = Counter(cases.values())
claim = f"Channel A accounted for {case['A']} of {len(cases)} distinct cases."
cells = ''.join(f'<tr><th scope="row">{k}</th>'
                f'<td>{record[k]}/{len(rows)}</td>'
                f'<td>{case[k]}/{len(cases)}</td></tr>' for k in 'ABC')
html = ('<!doctype html><html lang="en"><title>Case entry</title>'
        '<main><h1>Case entry</h1><p>' + claim + '</p>'
        '<a href="#shares">Compare channel shares</a>'
        '<table id="shares"><caption>Channel shares</caption>'
        '<tr><th scope="col">Channel</th><th scope="col">Records</th>'
        '<th scope="col">Distinct cases</th></tr>' + cells
        + '</table></main></html>')
Path('report.html').write_text(html, encoding='utf-8')
"""
runner = """import nbformat as nb
from ipykernel.inprocess.manager import InProcessKernelManager
kernel = InProcessKernelManager()
kernel.start_kernel()
try:
    for cell in nb.read('report.ipynb', as_version=4).cells:
        if cell.cell_type == 'code':
            result = kernel.kernel.shell.run_cell(cell.source, silent=True)
            result.raise_error()
finally:
    kernel.shutdown_kernel()
"""
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    data = raw.encode("utf-8")
    assert hashlib.sha256(data).hexdigest() == digest
    (root / "ch33_records.csv").write_bytes(data)
    book = nb.v4.new_notebook(cells=[nb.v4.new_code_cell(cell)])
    nb.write(book, root / "report.ipynb")
    command = [sys.executable, "-Xfrozen_modules=off", "-c", runner]
    subprocess.run(command, cwd=root, check=True)
    page = (root / "report.html").read_text(encoding="utf-8")
    print(page.split("<p>", 1)[1].split("</p>", 1)[0])
