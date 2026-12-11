import pandas as pd

person = pd.DataFrame({"hh": list("AABBBC"), "line": [1,2,1,2,3,1]})
item = pd.DataFrame({"hh": list("AABBB"), "cedis": [12,8,15,9,6]})
index = pd.Index(["A", "B", "C"], name="hh")
base = pd.DataFrame({"w": [1.5, 2, 1]}, index=index)
assert not person.duplicated(["hh", "line"]).any()
assert set(item.hh) <= set(index)
base = base.join(person.groupby("hh").size().rename("people"))
base = base.join(item.groupby("hh").cedis.sum().rename("spend"))
assert base.index[base.spend.isna()].tolist() == ["C"]
base.loc["C", "spend"] = 0  # verified completed, no purchases
print(int(base.spend.sum()), int((base.w * base.spend).sum()))
print(int((base.w * base.people).sum()))
