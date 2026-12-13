"""Check sharp bounds over all small feasible allocations with at least one response."""
from itertools import product
from pathlib import Path
import runpy
import pytest
bounds=runpy.run_path(str(Path(__file__).resolve().parents[1]/"projects/P08/run.py"))["domain_margin_range"]

def test_exact_sector_bounds():
    for yes,no,missing in product(range(5),repeat=3):
        for size in range(yes+no+missing+1):
            rates=[y/(y+n) for y,n in product(range(yes+1),range(no+1))
                   if 0<=size-y-n<=missing and y+n>0]
            expected=(min(rates),max(rates)) if rates else (None,None)
            assert bounds(size,yes,no,missing)==expected
def test_infeasible():
    for row in [(-1,2,2,1),(1,0,0,0),(2,-1,3,1)]:
        with pytest.raises(ValueError):bounds(*row)
