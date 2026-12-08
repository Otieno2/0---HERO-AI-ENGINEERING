model.fit(X_train, y_train)                                   # 1. fit on train
thr, val_cost = best_threshold(y_val, proba_val, 20, 1)       # 2. choose on val
test_cost = cost(y_test, (proba_test >= thr).astype(int), 20, 1)  # 3. report once
