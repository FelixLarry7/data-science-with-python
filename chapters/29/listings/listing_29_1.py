regular, occasional, remainder = 51993, 25727, 30983
unknown, credits = 20368, 1865
gross = regular + occasional + remainder
previously_unseen = remainder - unknown
assert gross == 108703
assert 0 <= unknown <= remainder
print("Gross units", gross)
print("Credit units", credits)
print("Known-ID units outside lookback", previously_unseen)
print("Missing-ID share", f"{unknown / gross:.1%}")
