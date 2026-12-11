import numpy as np
from sklearn.calibration import CalibratedClassifierCV
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, log_loss
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

x, y = make_classification(n_samples=700, n_features=6,
    n_informative=4, n_redundant=1, weights=[.88, .12],
    flip_y=.02, random_state=21)
tr, te = train_test_split(np.arange(len(y)), test_size=.30,
                          stratify=y, random_state=21)
base = make_pipeline(StandardScaler(), LogisticRegression(C=.3))
folds = StratifiedKFold(4, shuffle=True, random_state=7)
cal = CalibratedClassifierCV(base, method="sigmoid",
                             cv=folds, ensemble=False)
for model in (base, cal):
    p = model.fit(x[tr], y[tr]).predict_proba(x[te])[:, 1]
    print(f"{brier_score_loss(y[te], p):.4f}",
          f"{log_loss(y[te], p):.4f}")
