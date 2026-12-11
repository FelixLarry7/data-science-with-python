import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

train = pd.DataFrame({"balance": [90., 110., 130., np.nan],
                      "channel": ["branch", "app", "branch", "app"]})
new = pd.DataFrame({"balance": [np.nan, 170.],
                    "channel": ["agent", "branch"]})
num = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
cat = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
features = ColumnTransformer([("b", num, ["balance"]),
                              ("c", cat, ["channel"])])
features.fit(train)
print(features.get_feature_names_out().tolist())
print(np.round(features.transform(new), 3))
