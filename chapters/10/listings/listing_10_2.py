from fractions import Fraction as F

counts = (8, 14, 10)
pairs = {(0, 1): F(1, 2), (0, 2): F(3, 10), (1, 2): F(1, 5)}
pi = [sum(p for s, p in pairs.items() if i in s) for i in range(3)]
totals = {s: sum(counts[i] / pi[i] for i in s) for s in pairs}
mean = sum(p * totals[s] for s, p in pairs.items())
variance = sum(p * (totals[s] - mean)**2 for s, p in pairs.items())
diagonal = sum(w * (1 - w) * (y / w)**2 for w, y in zip(pi, counts))
print("Pair estimates:", [int(totals[s]) for s in pairs])
print("Design mean, variance, diagonal:", mean, variance, diagonal)
