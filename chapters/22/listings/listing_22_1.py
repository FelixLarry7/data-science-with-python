import numpy as np
from sklearn.cluster import AgglomerativeClustering, DBSCAN, KMeans
from sklearn.datasets import load_wine
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler

x = load_wine().data[:, [0, -1]]
z = StandardScaler().fit_transform(x)
models = [KMeans(3, n_init=20, random_state=22),
          AgglomerativeClustering(n_clusters=3),
          DBSCAN(eps=.40, min_samples=5)]
labels = [model.fit_predict(z) for model in models]
for lab in labels:
    counts = np.unique(lab[lab >= 0], return_counts=True)[1]
    print(sorted(counts.tolist()), int((lab == -1).sum()))
print(f"{adjusted_rand_score(labels[0], labels[1]):.3f}")
