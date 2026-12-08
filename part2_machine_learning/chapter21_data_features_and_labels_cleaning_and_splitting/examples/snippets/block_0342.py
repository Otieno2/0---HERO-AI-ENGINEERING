mask = df["income"] > 40000
X_filtered = X[mask]
model.fit(X_filtered, y)      # ValueError: inconsistent numbers of samples
