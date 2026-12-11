from collections import Counter

spending = {"A": 40, "B": 30}
contacts = ["A", "A", "B"]
frequency = Counter(contacts)
wrong = sum(spending[key] * n for key, n in frequency.items())
fixed = [(key, amount, frequency[key])
         for key, amount in spending.items()]
assert sum(amount for _, amount, _ in fixed) == 70
assert {key: n for key, _, n in fixed} == {"A": 2, "B": 1}
print(wrong, sum(row[1] for row in fixed), len(fixed))
