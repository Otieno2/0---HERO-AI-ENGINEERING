baseline = LogisticRegression().fit(scaler.transform(X_train), y_train)
print(baseline.score(scaler.transform(X_test), y_test))
