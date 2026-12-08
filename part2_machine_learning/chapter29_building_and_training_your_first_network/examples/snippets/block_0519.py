from sklearn.linear_model import LogisticRegression
baseline = LogisticRegression().fit(X_train_s, y_train)
print(baseline.score(X_test_s, y_test))
