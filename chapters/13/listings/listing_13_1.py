import numpy as np
from dsp_ch13.data import load_inputs
from dsp_ch13.model import design

_, rows = load_inputs("data")
X = design(rows.x)
Q, R = np.linalg.qr(X, mode="reduced")
beta = np.linalg.solve(R, Q.T @ rows.y)
u = rows.y.to_numpy() - X @ beta
print(beta.round(2), round(u @ u, 2), len(u) - 2)
