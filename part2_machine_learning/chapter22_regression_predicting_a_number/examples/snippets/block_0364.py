from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

data = load_diabetes()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

model = LinearRegression().fit(X_train, y_train)
for name, coef in sorted(zip(data.feature_names, model.coef_),
                         key=lambda pair: abs(pair[1]), reverse=True):
    print(f"{name:>4}: {coef:>8.1f}")
print(f"  intercept: {model.intercept_:.1f}")
