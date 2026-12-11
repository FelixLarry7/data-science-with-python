import numpy as np

events = np.array([[1, 2], [1, 0]], dtype=float)
people = np.full_like(events, 2.0)
proportion = events.sum() / people.sum()
contribution = (events - proportion * people) / people.sum()
cluster_count = contribution.shape[1]
variance = np.sum(
    cluster_count * contribution.var(axis=1, ddof=1)
)
print(f"Proportion {proportion:.3f}")
print(f"Design standard error {np.sqrt(variance):.3f}")
