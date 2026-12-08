"""sweep.py — how many clusters are there, by two measures."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score

X, y_true = make_blobs(n_samples=300, centers=3, cluster_std=1.0, random_state=0)

print(" k   inertia   silhouette   sizes")
for k in range(2, 7):
    model = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    score = silhouette_score(X, model.labels_)
    sizes = np.bincount(model.labels_).tolist()
    print(f"{k:>2}  {model.inertia_:>9.1f}   {score:>9.3f}   {sizes}")

best = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)
print("\ncentres:", best.cluster_centers_.round(2).tolist())
print("agreement with the generating labels:",
      round(float(np.mean(best.labels_ == y_true)), 3))
