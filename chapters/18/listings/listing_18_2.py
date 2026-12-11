import numpy as np
from sklearn.model_selection import GroupKFold
from sklearn.tree import DecisionTreeClassifier

group = np.repeat(np.arange(18), 8)
risk = np.tile([0]*4 + [1]*4, 18)
y = np.tile([0, 0, 0, 1, 0, 1, 1, 1], 18)
fee = 12 * y
splits = list(GroupKFold(3).split(risk, y, group))
for X in [risk[:, None], np.column_stack((risk, fee))]:
    p = np.empty(len(y))
    for tr, va in splits:
        assert not set(group[tr]) & set(group[va])
        tree = DecisionTreeClassifier(max_depth=1, random_state=18)
        p[va] = tree.fit(X[tr], y[tr]).predict_proba(X[va])[:, 1]
    print(round(np.mean((p >= .5) != y), 4),
          round(np.mean((p - y)**2), 4))
