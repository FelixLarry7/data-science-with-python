from math import sqrt

prices = [(2, 4), (3, 2), (4, 1)]
quantities = [(10, 5), (9, 8), (8, 10)]
def value(price_year, quantity_year):
    return sum(p*q for p, q in zip(prices[price_year],
                                    quantities[quantity_year]))
def volume(a, b):
    earlier = value(a, b) / value(a, a)
    later = value(b, b) / value(b, a)
    return sqrt(earlier * later)

link1, link2 = volume(0, 1), volume(1, 2)
print("Current values:", [value(i, i) for i in range(3)])
print(f"First and second growth: {(link1-1)*100:.2f}%, "
      f"{(link2-1)*100:.2f}%")
print(f"Last-year index, start 100: chained {100*link1*link2:.2f}, "
      f"direct {100*volume(0, 2):.2f}")
