from itertools import combinations
from math import comb
scores = [12, 15, 18, 20, 23, 28]
def numerator(indices):
    return 2 * sum(scores[i] for i in indices) - sum(scores)
observed = numerator((3, 4, 5))
null = [numerator(ids) for ids in combinations(range(6), 3)]
assert len(null) == comb(6, 3)
two = sum(abs(v) >= abs(observed) for v in null) / len(null)
one = sum(v >= observed for v in null) / len(null)
print(f"Difference {observed / 3:.3f}, p {two:.3f}, upper {one:.3f}")
