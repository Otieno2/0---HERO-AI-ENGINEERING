import numpy as np
majority = np.bincount(y_train).argmax()
baseline_predictions = np.full(len(y_test), majority)
print("majority baseline accuracy:", round(accuracy_score(y_test, baseline_predictions), 3))
