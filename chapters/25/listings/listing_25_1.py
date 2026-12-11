import numpy as np
welfare = np.array([50, 85, 100, 130], dtype=float)
weight = np.array([2, 1, 3, 2])
size = np.array([1, 4, 2, 3])
line = 100
gap = np.maximum(1 - welfare / line, 0)
scores = np.column_stack([welfare < line, gap, gap**2])
for mass in (weight, weight * size):
    print(np.round(np.average(scores, axis=0, weights=mass), 5))
