from decimal import Decimal as D

t0, t1 = D("113.160"), D("82.295")
c0, c1 = D("120.581"), D("81.194")
direct = (t1 - t0) - (c1 - c0)
effect, se = D("8.466"), D("2.90")
margin = D("1.96") * se
print("Difference of changes", direct)
print("Published adjusted value", effect)
print("Normal limits", round(effect - margin, 2),
      round(effect + margin, 2))
for label, kept, base in [("T", 1185, 1262), ("C", 1146, 1235)]:
    print(label, "retained", f"{kept / base:.1%}")
