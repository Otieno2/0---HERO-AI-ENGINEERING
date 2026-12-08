majority = int(np.bincount(y_train).argmax())
baseline_predictions = np.full(len(y_test), majority)
