import numpy as np
from matplotlib.figure import Figure
x = np.array([[0., 0.], [0., 0.], [1., 1.], [1., 1.]])
y = x[:, 0].copy()
def score(rows):
    return rows.mean(axis=1)
def mse(rows):
    return np.mean((y - score(rows)) ** 2)
order = [2, 3, 0, 1]
single = x.copy()
single[:, 0] = x[order, 0]
print("MSE", mse(x), mse(single), mse(x[order]))
grid, means = [0., 1.], []
for value in grid:
    changed = x.copy()
    changed[:, 0] = value
    means.append(score(changed).mean())
    outside = np.mean(changed[:, 0] != changed[:, 1])
    print(f"{value:.0f} {means[-1]:.2f} {outside:.2f}")
fig = Figure(figsize=(4, 2.5))
ax = fig.subplots()
ax.plot(grid, means, "o")
ax.set(xlabel="First field", ylabel="Mean prediction", xticks=grid)
