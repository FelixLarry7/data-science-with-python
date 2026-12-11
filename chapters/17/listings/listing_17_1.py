import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold

x, y = load_diabetes(return_X_y=True, scaled=False)
folds = KFold(5, shuffle=True, random_state=17)
total = []
for fold, (train, test) in enumerate(folds.split(x), 1):
    base = DummyRegressor(strategy="median").fit(x[train], y[train])
    fit = LinearRegression().fit(x[train], y[train])
    loss0 = abs(y[test] - base.predict(x[test]))
    loss1 = abs(y[test] - fit.predict(x[test]))
    total.extend(zip(loss0, loss1))
    print(fold, len(test), round(np.mean(loss0 - loss1), 2))
print("Pooled MAE", np.round(np.mean(total, axis=0), 2))
