"""clinic_model.py — a complete, honest regression report."""
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

data = load_diabetes()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

model = LinearRegression().fit(X_train, y_train)
pred_train = model.predict(X_train)
pred_test = model.predict(X_test)
baseline = np.full(len(y_test), y_train.mean())


def scores(y_true, y_pred) -> dict[str, float]:
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "R2": r2_score(y_true, y_pred),
    }


print(f"train rows {len(X_train)}   test rows {len(X_test)}")
print("model    train:", {k: round(v, 3) for k, v in scores(y_train, pred_train).items()})
print("model     test:", {k: round(v, 3) for k, v in scores(y_test, pred_test).items()})
print("baseline  test:", {k: round(v, 3) for k, v in scores(y_test, baseline).items()})

print("\nfirst patient:")
print(f"  predicted {pred_test[0]:.1f}   actual {y_test[0]:.0f}   "
      f"residual {y_test[0] - pred_test[0]:+.1f}")
