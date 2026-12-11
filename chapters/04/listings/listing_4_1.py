import numpy as np
from scipy.linalg import solve_triangular

x = np.array([-1., 0., 1.])
X = np.column_stack((np.ones(3), x))
y = np.array([1., 2., 6.])
Q, R = np.linalg.qr(X, mode="reduced")
b = solve_triangular(R, Q.T @ y)
other, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
r = y - X @ b
np.testing.assert_allclose(b, other, atol=1e-12)
np.testing.assert_allclose(X.T @ r, 0, atol=1e-12)
print(b.round(3).tolist(), rank, round(r @ r, 3))
