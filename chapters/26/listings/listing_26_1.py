def odds(probability):
    return probability / (1 - probability)

def transported(score, source, target):
    shifted = odds(score) * odds(target) / odds(source)
    return shifted / (1 + shifted)

missed_event_cost = 4
unnecessary_flag_cost = 1
cutoff = unnecessary_flag_cost / (
    missed_event_cost + unnecessary_flag_cost
)
for prior in (0.05, 0.10, 0.30):
    probability = transported(0.50, 0.30, prior)
    print(f"{prior:.2f} {probability:.3f} {probability >= cutoff}")
