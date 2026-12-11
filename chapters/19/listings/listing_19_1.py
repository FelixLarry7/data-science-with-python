import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso, Ridge
from sklearn.model_selection import GridSearchCV, KFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

x, y = load_diabetes(return_X_y=True, scaled=False)
dev, sealed = train_test_split(np.arange(len(y)), test_size=.2,
                               random_state=19)
outer = KFold(4, shuffle=True, random_state=91)
inner = KFold(3, shuffle=True, random_state=19)
for k, (a, b) in enumerate(outer.split(dev), 1):
    tr, va = dev[a], dev[b]
    for model, grid in [(Ridge(), [1, 30, 100]),
                        (Lasso(max_iter=20000), [.5, 2, 6])]:
        name = type(model).__name__.lower()
        pipe = make_pipeline(StandardScaler(), model)
        search = GridSearchCV(pipe, {name+"__alpha": grid}, cv=inner,
                              scoring="neg_mean_absolute_error")
        search.fit(x[tr], y[tr])
        error = np.mean(abs(search.predict(x[va]) - y[va]))
        alpha = search.best_params_[name+"__alpha"]
        print(k, name, alpha, round(-search.best_score_, 2),
              round(error, 2))
