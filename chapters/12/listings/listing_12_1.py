import numpy as np
from scipy.stats import beta
a, b = 2, 8
n, y = 20, 6
if not (0 <= y <= n and a > 0 and b > 0):
    raise ValueError("Check binomial counts and beta shapes")
post_a, post_b = a + y, b + n - y
rng = np.random.default_rng(1201)
draws = rng.beta(post_a, post_b, size=100_000)
truth = post_a / (post_a + post_b)
mcse = draws.std(ddof=1) / np.sqrt(draws.size)
lo, hi = beta.ppf([0.025, 0.975], post_a, post_b)
print(f"Mean {truth:.4f}, simulated {draws.mean():.4f}")
print(f"MCSE {mcse:.5f}, interval {lo:.4f} {hi:.4f}")
