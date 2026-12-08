"""curves.py — train error falls, held-out error does not have to."""
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error

rng = np.random.default_rng(0)
x = np.linspace(0, 1, 30)
y = np.sin(2 * np.pi * x) + rng.normal(0, 0.25, size=30)     # signal + noise

X_train, X_test, y_train, y_test = train_test_split(
    x.reshape(-1, 1), y, test_size=0.3, random_state=0
)
kf = KFold(n_splits=5, shuffle=True, random_state=0)

print("degree  train_rmse   cv_rmse")
for degree in (1, 2, 3, 5, 7, 9, 12):
    pipe = make_pipeline(PolynomialFeatures(degree, include_bias=False), LinearRegression())
    pipe.fit(X_train, y_train)
    train_rmse = float(np.sqrt(mean_squared_error(y_train, pipe.predict(X_train))))
    cv_rmse = -cross_val_score(pipe, X_train, y_train, cv=kf,
                               scoring="neg_root_mean_squared_error").mean()
    print(f"{degree:>6}   {train_rmse:>9.3f}   {cv_rmse:>7.3f}")

print("\ndegree 12 with a penalty:")
for alpha in (0.0, 1e-6, 1e-4, 1e-2, 1.0):
    model = LinearRegression() if alpha == 0 else Ridge(alpha=alpha)
    pipe = make_pipeline(PolynomialFeatures(12, include_bias=False), model)
    pipe.fit(X_train, y_train)
    train_rmse = float(np.sqrt(mean_squared_error(y_train, pipe.predict(X_train))))
    cv_rmse = -cross_val_score(pipe, X_train, y_train, cv=kf,
                               scoring="neg_root_mean_squared_error").mean()
    print(f"alpha {alpha:<7} train {train_rmse:.3f}  cv {cv_rmse:.3f}")
