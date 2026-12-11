from csv import DictReader
from io import StringIO

text = "id,p,n\nA,10000,3\nB,0,2\nC,,1\nD,900,0\nE,10001,2\n"
accepted, rejected = [], []
for row in DictReader(StringIO(text)):
    size = int(row["n"])
    if size <= 0:
        rejected.append((row["id"], "invalid size"))
    elif row["p"] == "":
        rejected.append((row["id"], "missing amount"))
    else:
        amount = int(row["p"])
        if amount < 0:
            raise ValueError("negative cash purchase")
        accepted.append((row["id"], amount, size))
print([row[0] for row in accepted], rejected)
print(sum(row[1] for row in accepted), sum(row[2] for row in accepted))
