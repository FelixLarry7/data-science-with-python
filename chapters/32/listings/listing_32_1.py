from collections import Counter
from fractions import Fraction

reach = {"A": 1, "B": 0, "C": 1, "D": 0}
addresses = ["A", "A", "B", "C", "C", "D"]
counts = Counter(addresses)
assert set(counts) == set(reach)
row_rate = Fraction(sum(reach[k] for k in addresses), len(addresses))
household_rate = Fraction(sum(reach.values()), len(reach))
print("row and household rates:", row_rate, household_rate)
try:
    assert all(counts[k] == 1 for k in reach), "grain changed"
except AssertionError as error:
    print("deliberate negative test:", error)
