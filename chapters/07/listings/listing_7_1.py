from statistics import mean
groups = {"urban": [0, 60, 90, 120, 180, None],
          "rural": [30, 45, 60, None, None, None]}
def roster_mean(delta):
    total, count = 0.0, 0
    for group, data in groups.items():
        valid = [x for x in data if x is not None]
        if not valid or min(valid) < 0:
            raise ValueError("Check empty strata and negative purchases")
        fill = mean(valid) + delta.get(group, 0)
        total += sum(valid) + (len(data) - len(valid)) * fill
        count += len(data)
    return total / count
print(roster_mean({}), roster_mean({"rural": -30}))
