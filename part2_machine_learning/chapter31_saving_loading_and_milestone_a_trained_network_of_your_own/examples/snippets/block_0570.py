baseline = LogisticRegression(max_iter=1000).fit(scaler.transform(X_train), y_train)
baseline_acc = baseline.score(scaler.transform(X_test), y_test)
