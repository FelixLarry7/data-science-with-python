import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import (BaggingRegressor, RandomForestRegressor,
                              GradientBoostingRegressor)
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

x, y = load_diabetes(return_X_y=True, scaled=False)
tr, te = train_test_split(np.arange(len(y)), test_size=.25,
                          random_state=20)
leaf = DecisionTreeRegressor(min_samples_leaf=8)
models = [make_pipeline(StandardScaler(), Ridge(alpha=10)),
          DecisionTreeRegressor(max_depth=3, min_samples_leaf=8,
                                random_state=20),
          BaggingRegressor(leaf, n_estimators=50, random_state=20),
          RandomForestRegressor(n_estimators=50, max_features=.6,
                                min_samples_leaf=8, random_state=20),
          GradientBoostingRegressor(n_estimators=50, max_depth=2,
              min_samples_leaf=8, learning_rate=.05, random_state=20)]
for model in models:
    fitted = model.fit(x[tr], y[tr])
    print(f"{np.mean(np.abs(y[te] - fitted.predict(x[te]))):.2f}")
