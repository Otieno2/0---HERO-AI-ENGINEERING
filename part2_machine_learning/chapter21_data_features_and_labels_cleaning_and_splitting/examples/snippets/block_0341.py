import pandas as pd

df = pd.read_csv("data/customers.csv")

X = df[["age", "city", "income"]]     # double brackets → DataFrame, 2-D
y = df["subscribed"]                  # single bracket  → Series, 1-D

print(X.shape, y.shape)               # (12, 3) (12,)
