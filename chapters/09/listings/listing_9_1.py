import numpy as np
rng = np.random.default_rng(701)
n = 100_000
defect = rng.random(n) < 0.02
alarm = rng.random(n) < np.where(defect, 0.90, 0.04)
if not alarm.any():
    raise ValueError("No alarms in this simulation")
rate = defect[alarm].mean()
target = (0.02 * 0.90) / (0.02 * 0.90 + 0.98 * 0.04)
print(f"Alarms {alarm.sum()}, predictive value {rate:.4f}")
print(f"Analytical predictive value {target:.4f}")
