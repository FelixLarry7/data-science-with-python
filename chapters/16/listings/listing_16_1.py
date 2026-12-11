import numpy as np
from statsmodels.datasets import macrodata

levels = macrodata.load_pandas().data.realgdp.to_numpy()
growth = 100 * np.diff(np.log(levels))
for h in (1, 4):
    records = []
    for end in range(171, len(growth) - 3):
        train = growth[:end]
        lag, y = train[:-1], train[1:]
        X = np.column_stack((np.ones(len(lag)), lag))
        a, r = np.linalg.lstsq(X, y, rcond=None)[0]
        pred = train[-1]
        for step in range(h):
            pred = a + r * pred
        sigma = np.sqrt(sum((y - a - r * lag)**2) / (len(y) - 2))
        width = 1.96 * sigma * np.sqrt(sum(r**(2*j) for j in range(h)))
        actual = growth[end + h - 1]
        err = abs(actual - np.array([train[-1], train.mean(), pred]))
        records.append([*err, abs(actual - pred) <= width])
    print(h, len(records), np.round(np.mean(records, axis=0), 4))
