from itertools import product
from statistics import mean
central, outer = [0, 1], [0, 1, 1, 1]
samples = list(product(central, outer))
weighted = [(2 * c + 4 * o) / 6 for c, o in samples]
raw = [(c + o) / 2 for c, o in samples]
truth = mean(central + outer)
assert abs(mean(weighted) - truth) < 1e-12
print(f"Target {truth:.4f}, expected raw mean {mean(raw):.4f}")
