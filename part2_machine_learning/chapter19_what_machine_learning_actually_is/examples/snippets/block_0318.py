import numpy as np
from sklearn.linear_model import LinearRegression

x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([35, 45, 48, 62, 68, 79], dtype=float)

model = LinearRegression()
model.fit(x.reshape(-1, 1), y)   # X must be 2-D: n rows, 1 column

print("slope:", round(model.coef_[0], 3))
print("intercept:", round(model.intercept_, 3))
print("prediction at 7 hours:", round(model.predict([[7]])[0], 1))
