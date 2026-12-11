from collections import Counter
counts = {"A": Counter({30: 48, 45: 2, 60: 32, 90: 18}),
          "B": Counter({30: 14, 45: 16, 60: 6, 90: 64})}
for group, cells in counts.items():
    total = sum(cells.values())
    below = sum(n for value, n in cells.items() if value < 60)
    at = cells[60]
    above = total - below - at
    assert below + at + above == total
    print(group, total, below, at, above, (at + above) / total)
