from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline

curve = make_pipeline(PolynomialFeatures(degree=2, include_bias=False), LinearRegression())
curve.fit(X_train, y_train)
print("degree 2 test R2:", round(curve.score(X_test, y_test), 3))
