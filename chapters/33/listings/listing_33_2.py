from fractions import Fraction

counts = {"A": 4, "B": 1, "C": 1}
total = sum(counts.values())
quota = {k: Fraction(1000 * v, total) for k, v in counts.items()}
floor = {k: int(q) for k, q in quota.items()}
nearest = {k: int(q + Fraction(1, 2)) for k, q in quota.items()}
order = sorted(quota, key=lambda k: (floor[k] - quota[k], k))
adjusted = floor.copy()
for key in order[:1000 - sum(floor.values())]:
    adjusted[key] += 1
for key in sorted(counts):
    print(key, f"{nearest[key] / 10:.1f}", f"{adjusted[key] / 10:.1f}")
assert sum(adjusted.values()) == 1000
