records = {
    "A": (3, 1), "B": (2, 1), "C": (1, 0), "D": (1, 1),
    "E": (2, 1), "F": (2, 1), "G": (2, 0), "H": (3, 0),
}
poor = sum(w * y for w, y in records.values())
for name, chosen in [("Incumbent", "ABC"), ("Fitted", "ADE")]:
    awards = sum(records[k][0] for k in chosen)
    reached = sum(records[k][0] * records[k][1] for k in chosen)
    assert awards == 6
    inclusion = (awards - reached) / awards
    exclusion = (poor - reached) / poor
    print(name, f"coverage {reached / poor:.0%}",
          f"inclusion {inclusion:.1%}, exclusion {exclusion:.0%}")
