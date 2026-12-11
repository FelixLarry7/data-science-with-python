import copy
import numpy as np
from sklearn.datasets import load_digits
from sklearn.metrics import log_loss
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

x, y = load_digits(return_X_y=True)
keep = np.isin(y, [3, 8])
x, y = x[keep] / 16, (y[keep] == 8).astype(int)
dev, test = train_test_split(range(len(y)), test_size=.2,
                             stratify=y, random_state=23)
tr, va = train_test_split(dev, test_size=.25, stratify=y[dev],
                          random_state=23)
for seed in [7, 17, 27]:
    net = MLPClassifier((12,), solver="sgd", batch_size=24,
        learning_rate_init=.05, momentum=.8, alpha=.001,
        random_state=seed)
    best, stale = float("inf"), 0
    for epoch in range(1, 81):
        net.partial_fit(x[tr], y[tr], classes=[0, 1])
        val = log_loss(y[va], net.predict_proba(x[va]))
        if val < best - .0005:
            best, saved = val, copy.deepcopy(net)
            chosen, stale = epoch, 0
        else:
            stale += 1
        if stale == 8:
            break
    loss = log_loss(y[test], saved.predict_proba(x[test]))
    print(seed, chosen, epoch, f"{loss:.4f}")
