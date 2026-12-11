from fractions import Fraction as F

first_stage, outcome_change = F(30, 100), F(6, 100)
for defiers in (F(0), F(5, 100), F(10, 100)):
    compliers = first_stage + defiers
    low = max(F(-1), (outcome_change - defiers) / compliers)
    high = min(F(1), (outcome_change + defiers) / compliers)
    print(f"Defier share {float(defiers):.2f}: "
          f"complier effect [{float(low):.3f}, {float(high):.3f}]")
