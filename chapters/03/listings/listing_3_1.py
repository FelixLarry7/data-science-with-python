from dataclasses import dataclass
from fractions import Fraction

@dataclass(frozen=True)
class Interview:
    key: str
    spending: int
    residents: int

def derive(row):
    if row.residents <= 0 or row.spending < 0:
        raise ValueError(f"invalid values for {row.key}")
    return (row.key, Fraction(row.spending, row.residents))

rows = (Interview("A", 40, 2), Interview("B", 30, 3))
before = tuple((r.key, r.spending, r.residents) for r in rows)
print([(key, str(rate)) for key, rate in map(derive, rows)])
assert tuple((r.key, r.spending, r.residents) for r in rows) == before
