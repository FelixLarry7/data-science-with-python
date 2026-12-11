import numpy as np

rng = np.random.default_rng(73)
values = rng.uniform(size=4000) ** 2
se = values.std(ddof=1) / np.sqrt(values.size)
print(f"Mean={values.mean():.5f}; estimated SE={se:.5f}")
print(f"Theoretical SE={np.sqrt(4 / (45 * values.size)):.5f}")
