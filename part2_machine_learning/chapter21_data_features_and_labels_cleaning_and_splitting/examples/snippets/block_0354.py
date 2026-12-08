"""pipeline_demo.py — audit a small table, then transform it properly."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RAW = {
    "age": [25, 32, 47, 51, 29, 38, 44, 23, 60, 35, 41, 28],
    "city": ["Nairobi", "Mombasa", "Nairobi", "Kisumu", "Mombasa", "Nairobi",
             "Kisumu", "Nairobi", "Mombasa", "Kisumu", "Nairobi", "Mombasa"],
    "income": [35000, 42000, 88000, 76000, 39000, 52000,
               71000, 31000, 96000, 48000, 67000, 37000],
    "subscribed": [0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0],
}

df = pd.DataFrame(RAW)
print("shape:", df.shape)
print(df.dtypes.to_string())
print("\nmissing:", df.isna().sum().to_dict())
print("duplicates:", int(df.duplicated().sum()))
print("\n", df.describe().T[["mean", "std", "min", "max"]].round(1).to_string())

X = df[["age", "city", "income"]]
y = df["subscribed"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

pre = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")),
                      ("scale", StandardScaler())]), ["age", "income"]),
    ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                      ("encode", OneHotEncoder(handle_unknown="ignore",
                                               sparse_output=False))]), ["city"]),
])

pre.fit(X_train)
matrix = pre.transform(X_train)
print("\nfeature names:", list(pre.get_feature_names_out()))
print("transformed shape:", matrix.shape)
print("first two rows:", matrix[:2].round(2).tolist())
