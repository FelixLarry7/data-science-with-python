"""Least squares for a finite, full-column-rank design with an intercept in column zero."""
from dataclasses import dataclass
import numpy as np
from scipy.linalg import solve_triangular

@dataclass(frozen=True)
class Fit:
    beta: np.ndarray
    fitted: np.ndarray
    residual: np.ndarray
    leverage: np.ndarray
    classic: np.ndarray
    hc3: np.ndarray
    cook: np.ndarray
    rss: float
    df: int
    condition: float

def qr_fit(matrix, outcome):
    X, y = np.asarray(matrix, dtype=float), np.asarray(outcome, dtype=float)
    if X.ndim != 2 or y.ndim != 1 or len(X) != len(y):
        raise ValueError("expected an n by p matrix and a matching outcome vector")
    n, p = X.shape
    if not (0 < p < n) or not (np.isfinite(X).all() and np.isfinite(y).all()):
        raise ValueError("finite values and positive residual degrees of freedom required")
    if not np.all(X[:, 0] == 1):
        raise ValueError("the first column must be an explicit intercept")
    if np.linalg.matrix_rank(X) < p:
        raise ValueError("rank-deficient design")
    Q, R = np.linalg.qr(X, mode="reduced")
    beta = solve_triangular(R, Q.T @ y)
    fitted = X @ beta
    residual = y - fitted
    leverage = np.sum(Q * Q, axis=1)
    if np.any(1 - leverage <= 32 * np.finfo(float).eps):
        raise ValueError("unit leverage makes HC3 undefined")
    rss = float(residual @ residual)
    df = n - p
    if np.linalg.norm(residual) <= 32 * np.finfo(float).eps * max(1, np.linalg.norm(y)):
        raise ValueError("exact fit makes the scaled influence measure undefined")
    Rinv = solve_triangular(R, np.eye(p))
    classic = (rss / df) * (Rinv @ Rinv.T)
    # Columns are the sensitivity of beta to the corresponding response.
    A = solve_triangular(R, Q.T)
    weighted = A * (residual / (1 - leverage))
    hc3 = weighted @ weighted.T
    cook = (residual**2 / (p * (rss / df))) * leverage / (1 - leverage)**2
    return Fit(beta, fitted, residual, leverage, classic, hc3, cook,
               rss, df, float(np.linalg.cond(X)))

def design(x):
    x = np.asarray(x, dtype=float)
    return np.column_stack((np.ones(len(x)), x))
