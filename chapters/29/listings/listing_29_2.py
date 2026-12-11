from random import Random

n_union, n_both = 1233, 422
rng = Random(29)
values = [1] * n_both + [0] * (n_union - n_both)
replicates = []
for _ in range(2000):
    members = rng.choices(values, k=n_union)
    replicates.append(sum(members) / n_union)
replicates.sort()
lower, upper = replicates[49], replicates[1949]
print("Jaccard", f"{n_both / n_union:.3f}")
print("Percentile interval", f"{lower:.3f}", f"{upper:.3f}")
