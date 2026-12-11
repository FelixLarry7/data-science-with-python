from math import prod
from statistics import mean

records = {2019: 6.5, 2020: 0.5, 2021: 5.1, 2022: 3.8}
assert sorted(records) == list(range(2019, 2023))
rates = list(records.values())
factor = prod(1 + value / 100 for value in rates)
print(f"Mean: {mean(rates):.3f} percent")
print(f"Equivalent: {100 * (factor ** .25 - 1):.3f} percent")
changed = records.copy()
changed[2020] = 5.0
print(f"Shift: {mean(changed.values()) - mean(rates):.3f} points")
