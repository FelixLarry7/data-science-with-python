import numpy as np

stratum = np.repeat([0, 1], 40)
treated = np.r_[np.arange(40) < 10, np.arange(40) < 30]
base = 10 + 8 * stratum
y = base + 3 * treated
p = np.where(stratum == 0, 0.25, 0.75)
w = np.where(treated, 1 / p, 1 / (1 - p))
for g in (False, True):
    selected = treated == g
    v = w[selected]
    print(int(g), round(np.average(y[selected], weights=v), 2),
          round(v.sum() ** 2 / (v @ v), 2))
print("Raw difference", y[treated].mean() - y[~treated].mean())
