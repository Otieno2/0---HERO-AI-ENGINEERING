from sklearn.model_selection import learning_curve

sizes, train_scores, val_scores = learning_curve(
    model, X_train, y_train, train_sizes=[0.2, 0.4, 0.6, 0.8, 1.0],
    cv=5, scoring="r2", shuffle=True, random_state=0,
)
for n, tr, va in zip(sizes, train_scores.mean(axis=1), val_scores.mean(axis=1)):
    print(f"n={n:>4}  train {tr:.3f}  val {va:.3f}  gap {tr - va:+.3f}")
