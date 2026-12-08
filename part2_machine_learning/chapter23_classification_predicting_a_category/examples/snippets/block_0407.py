pred = model.predict(X_test)
proba_benign = model.predict_proba(X_test)[:, 1]
