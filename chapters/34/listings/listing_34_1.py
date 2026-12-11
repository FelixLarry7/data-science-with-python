import numpy as np

key = np.array([6, 2, 4, 0, 5, 3, 1, 7])
score = np.array([1, 2, 2, 1, 3, 2, 0, 1])
positive = np.array([0, 0, 1, 0, 1, 1, 1, 0], dtype=bool)
weight = np.where(key % 2 == 0, 1.0, 1.5)
rank = np.lexsort((key, -score))
invited = np.zeros(len(key), dtype=bool)
invited[rank[:3]] = True
tp = weight[invited & positive].sum()
fp = weight[invited & ~positive].sum()
fn = weight[~invited & positive].sum()
assert (tp, fp, fn) == (3.0, 1.0, 2.5)
print(f"Weighted exclusion {fn / (tp + fn):.3f}")
print(f"Weighted inclusion {fp / (tp + fp):.3f}")
