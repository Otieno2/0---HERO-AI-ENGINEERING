from sklearn.impute import SimpleImputer

imputer = SimpleImputer(strategy="median")     # "mean", "most_frequent", "constant"
imputer.fit(X_train)                           # learns one median per column
X_train_filled = imputer.transform(X_train)    # applied to train
X_test_filled = imputer.transform(X_test)      # the SAME medians, unchanged
