from fractions import Fraction

def per_resident(pesewas, residents):
    if type(residents) is not int or residents <= 0:
        raise ValueError("residents must be a positive integer")
    if pesewas is None:
        return None
    if type(pesewas) is not int or pesewas < 0:
        raise ValueError("pesewas must be a nonnegative integer")
    return Fraction(pesewas, residents)

assert per_resident(0, 2) == 0
assert per_resident(None, 1) is None
rate = per_resident(10000, 3)
print(rate, "pesewas per resident-week")
