import numpy as np

baseline = np.full(len(y_test), y_train.mean())     # predict the training mean
