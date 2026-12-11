from math import sqrt
from statistics import mean, stdev

control = [1000, 1200, 900, 1100]
treated = [1400, 1300, 1500, 900]
for areas in ([1, 1, 1, 1], [1.2, 1, 1.5, 0.9]):
    differences = [q / a - c for q, a, c in
                   zip(treated, areas, control, strict=True)]
    se = stdev(differences) / sqrt(len(differences))
    print(f"Difference {mean(differences):.2f}; SE {se:.2f}")
